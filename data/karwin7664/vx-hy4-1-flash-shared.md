# karwin7664/VX-Hy4.1-flash-Shared

## Resumen

VX-Hy4.1-flash-Shared es un repositorio de cuantizaciones GGUF v3 derivadas de tencent/Hy4.1-flash, un modelo multimodal de tipo MoE con 220,26B de parámetros totales y 12B activos, ventana de contexto de 1M tokens y soporte de entrada imagen-texto. Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed, orientado a ejecutar modelos MoE y densos en GPUs NVIDIA antiguas (Volta, sm_70) con motores de inferencia propios.

El repositorio no contiene los pesos completos del modelo, sino los ficheros auxiliares compartidos entre los distintos niveles de cuantización VTQ (3,1/4,2/5,1 bpw): las tablas de memoria condicional Engram (4 capas, 63,36B de parámetros), el codificador visual SigLIP2 adaptado (27 capas ViT, 0,47B) y el borrador especulativo DFly2.1 (5 capas, 0,85B). Al ser idénticos en todas las variantes, se alojan una sola vez para evitar duplicar 64,52 GiB en cada repositorio de tier.

Su relevancia práctica es acotada pero concreta: permite disponer del componente de memoria condicional en Q8_0 (SQNR global de 45,41 dB), el encoder de visión en BF16 sin pérdida y el drafter especulativo en Q8_0 para los forks de VoltaXceed. No es un checkpoint autónomo: requiere los ficheros de núcleo VX-Hy4.1-flash-VTQ-* del mismo autor para poder ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de tencent/Hy4.1-flash; incluye 4 capas de memoria condicional Engram, vision encoder ViT de 27 capas adaptado de SigLIP2 y drafter especulativo DFly2.1 de 5 capas |
| Parametros totales | 220,26B en el modelo base; 63.360.615.936 en los pesos de este repositorio (Engram 63,361B + visión 0,467B + drafter 0,852B) |
| Parametros activos | 12B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | GGUF v3: Q8_0 y BF16/F32 en este repositorio; tiers VTQ de 3,1, 4,2 y 5,1 bpw distribuidos en repositorios separados |
| Idiomas soportados | en, zh, ko, ja, multilingüe |
| Licencia | tencent-hy-license (etiquetada como "other"; incluye LICENSE en el repo) |
| Formato de pesos | GGUF (Q8_0, BF16, F32) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE de 220,26B parámetros totales con 12B activos y contexto de 1M tokens, con capacidad image-text-to-text. Sobre esa base, este repositorio agrupa tres componentes: una tabla Engram concatenada `[L1, L11, L21, L31]` de 63,361B parámetros en un único tensor de forma `ne=[96, 660006416]` cuantizado a Q8_0, un codificador visual de 27 capas ViT con `rmsnorm_mlp_adapter` (441 tensores: 162 en BF16 y 279 en F32, con `v.position_embd` recortado a `[1:]`, forma 16.384 × 1.152) y un drafter DFly2.1 de 5 capas (96 tensores: 55 en Q8_0 y 41 en F32) con `schema_version=2`, `mtp_fusion="fuse012"`, corrección de logits de rango 128 (`out_proj`, `slot_scale`) y `confidence_head`.

La cuantización se realizó con VTQ, un cuantizador vectorial/retículo GGUF v3 sin calibración. El autor reporta métricas de fidelidad: SQNR global de 45,41 dB para la tabla Engram (por capa: L01 45,40, L11 45,41, L21 45,41, L31 45,42 dB) y SQNR medio de 45,34 dB (mínimo 43,86 dB) para el drafter DFly2.1 en Q8_0. No se detallan en la información disponible la composición del dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto multimodal image-text-to-text (entrada de imagen y texto) herencia del modelo base.
- Razonamiento y generación de texto en contexto largo, con ventana de hasta 1M tokens según el modelo base.
- Memoria condicional Engram en 4 capas, pensada para recuperación de información de forma condicional durante la inferencia.
- Decodificación especulativa mediante el drafter DFly2.1 de 5 capas, con cabeza de confianza y fusión MTP (`fuse012`).
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Ejecución nativa en GPUs Volta (sm_70) y compatibilidad declarada con Turing, Ampere, Ada, Hopper y Blackwell mediante los forks de CUDAXceed.
- Tool calling, function calling y comportamiento de agente: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en infraestructura Volta: desplegar el encoder de visión BF16 y el drafter Q8_0 junto con los tiers VTQ del núcleo para servir consultas sobre imágenes en V100 o Titan V, donde los motores convencionales no ofrecen ejecución nativa para sm_70.
- Aceleración de generación con decodificación especulativa: cargar el drafter DFly2.1 (0,85 GiB) para proponer tokens candidatos y validarlos con el modelo principal, reduciendo la latencia por token en tareas de texto largo.
- Procesamiento de documentos extensos: aprovechar la ventana de 1M tokens del modelo base para analizar manuales, contratos o informes completos con preguntas multi-turno.
- Atención al cliente multilingüe: atender consultas en inglés, chino, coreano y japonés con un único modelo y una sola carga de los componentes auxiliares compartidos.
- Evaluación e investigación de cuantización: usar las métricas SQNR reportadas (45,41 dB en Engram, 45,34 dB medio en el drafter) como punto de referencia para estudiar el impacto de la cuantización Q8_0 en componentes específicos del modelo.
- Integración en pipelines de despliegue con CUDAXceed: reutilizar los mismos ficheros sidecar entre los tiers de 3,1, 4,2 y 5,1 bpw para reducir el almacenamiento (ahorro de 64,52 GiB por tier) y simplificar la gestión de artefactos.
- Prototipado de sistemas de memoria condicional: aislar y estudiar la tabla Engram concatenada de cuatro capas en experimentos de recuperación de conocimiento sin recargar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas proporcionadas son de fidelidad de cuantización:

| Componente | Formato | Metrica | Valor |
|---|---|---|---|
| Tabla Engram | Q8_0 | SQNR global | 45,41 dB |
| Tabla Engram | Q8_0 | SQNR por capa (L01/L11/L21/L31) | 45,40 / 45,41 / 45,41 / 45,42 dB |
| Drafter DFly2.1 | Q8_0 / F32 | SQNR medio | 45,34 dB |
| Drafter DFly2.1 | Q8_0 / F32 | SQNR mínimo | 43,86 dB |
| Encoder de visión | BF16 / F32 | Diferencia vs. fuente (`v.position_embd`) | 0,0 |

## Requisitos de hardware

- VRAM para este repositorio: aproximadamente 64,52 GiB (69,28 GB) para cargar los tres ficheros (67,32 GB Engram + 1,04 GB visión + 0,91 GB drafter).
- VRAM total para inferencia completa: no disponible; debe sumarse el tamaño del tier VTQ del núcleo (3,1, 4,2 o 5,1 bpw) que se elija.
- GPUs objetivo principales: NVIDIA Volta (V100, Titan V, sm_70), con soporte nativo en VoltaXceed.
- GPUs compatibles declaradas: Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU de consumo: no en una sola tarjeta para el conjunto completo; el drafter (0,85 GiB) y el encoder de visión (0,97 GiB) sí caben individualmente en cualquier GPU de consumo, pero la tabla Engram de 62,70 GiB exige varias tarjetas o memoria agregada.
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles. El ahorro por decodificación especulativa no está cuantificado en la información proporcionada.
- Opciones de nube: plantillas de despliegue en Vast.ai y RunPod enlazadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Shared (este repo) | 63,36B en pesos sidecar (base: 220,26B / 12B) | 1M (base) | tencent-hy-license | Hugging Face, GGUF v3 | Solo componentes auxiliares; requiere tiers VTQ del núcleo |
| tencent/Hy4.1-flash | 220,26B / 12B | 1M | tencent-hy-license | Hugging Face | Modelo base original en precisión completa |
| VX-Hy4.1-flash-VTQ-* (3,1 / 4,2 / 5,1 bpw) | Núcleo del MoE cuantizado | 1M | tencent-hy-license | Repositorios del mismo autor | Tiers de cuantización que consumen este sidecar |
| Otros modelos MoE con contexto largo | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables verificados en la información proporcionada |

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: solo contiene los ficheros compartidos (Engram, visión, drafter) y no puede ejecutarse sin un tier VTQ del núcleo del mismo autor.
- Licencia tencent-hy-license: es una licencia personalizada ("other"), por lo que las condiciones de uso comercial deben revisarse en el fichero LICENSE antes de cualquier despliegue en producción.
- La cuantización Q8_0 introduce pérdidas medibles (SQNR de 45,41 dB en Engram y mínimo de 43,86 dB en el drafter), con impacto no cuantificado en la calidad final de las respuestas.
- El drafter DFly2.1 está orientado a decodificación especulativa; su tasa de aceptación y su efecto neto en latencia no están documentados.
- La model card está redactada principalmente en inglés, coreano, chino y japonés, con estructura promocional del ecosistema CUDAXceed; no incluye evaluación de sesgos ni de alucinación.
- No hay información sobre sesgos conocidos, tasas de alucinación, restricciones idiomáticas adicionales ni límites prácticos del contexto de 1M tokens.
- Los motores compatibles son forks propios del autor (CUDAXceed y derivados), lo que reduce la portabilidad frente a stacks estándar como vLLM o llama.cpp.
- El repositorio tiene 771 descargas y 0 likes en el momento de la ficha; no hay evidencia pública de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork principal para sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Hy4.1-flash-Shared
- RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
