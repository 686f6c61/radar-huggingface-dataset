# karwin7664/VX-Hy4.1-flash-Shared

## Resumen

VX-Hy4.1-flash-Shared es un repositorio de pesos auxiliares en GGUF v3 derivados de tencent/Hy4.1-flash (revisión `0db369642c55`), un modelo multimodal de mezcla de expertos con 220,26B de parámetros totales y 12B activos según la model card. Lo publica el usuario `karwin7664` dentro del ecosistema CUDAXceed/VoltaXceed y no contiene los pesos principales del transformer, sino los tres archivos compartidos entre las distintas cuantizaciones del autor: las tablas de memoria condicional Engram (63,36B parámetros), el codificador de visión SigLIP2 adaptado de 27 capas (0,47B) y el borrador especulativo DFly2.1 de 5 capas (0,85B).

El objetivo es evitar duplicar 64,52 GiB en cada repositorio de tier (`3.1bpw`, `4.2bpw`, `5.1bpw`), ya que estos componentes son idénticos en todas las cuantizaciones. El repositorio ocupa 69,3 GB e incluye verificación independiente de precisión (SQNR) frente a los safetensors BF16 originales.

Resulta relevante ahora porque permite ejecutar inferencia multimodal con decodificación especulativa y memoria condicional en GPU Volta (V100, `sm_70`) mediante los motores CUDAXceed/VoltaXceed, un segmento habitualmente excluido de los kernels modernos de atención y MoE. Su uso requiere los archivos de tier del mismo autor para completar los pesos del transformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base tencent/Hy4.1-flash) + memoria condicional Engram de 4 capas + codificador visual ViT SigLIP2 de 27 capas + borrador especulativo DFly2.1 de 5 capas |
| Parámetros totales | 220,26B en el modelo base; los archivos de este repo suman 63,36B + 0,467B + 0,852B |
| Parámetros activos | 12B (modelo base) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantización | Q8_0 (Engram y DFly2.1), BF16/F32 sin pérdida (Vision); el repo corresponde a los tiers VTQ de 3.1bpw, 4.2bpw y 5.1bpw |
| Idiomas soportados | en, zh, ko, ja y multilingüe |
| Licencia | tencent-hy-license (etiquetada como `other`, con enlace a LICENSE) |
| Formato de pesos | GGUF v3 (`Hy4.1-flash-Engram-Q8_0.gguf`, `Hy4.1-flash-Vision-BF16.gguf`, `VX-Hy4.1-flash-DFly21-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 220,26B de parámetros totales con 12B activos y 1M de contexto, según la model card. Sobre él, este repositorio aloja tres módulos: las tablas Engram de memoria condicional (4 capas concatenadas `[L1, L11, L21, L31]`, un único tensor de dimensiones `ne=[96, 660006416]`), un codificador de visión de 27 capas ViT con `rmsnorm_mlp_adapter` derivado de SigLIP2 (441 tensores: 162 en BF16 y 279 en F32, con `v.position_embd` recortado a `[1:]` de 16.384 × 1.152) y el borrador especulativo DFly2.1 (96 tensores, `schema_version=2`, `mtp_fusion="fuse012"`, corrección de logits de rango 128 mediante `out_proj` y `slot_scale`, más `confidence_head`).

La conversión se validó con un lector GGUF v3 independiente contra los safetensors BF16 originales: la tabla Engram mide 45,27–45,44 dB de SQNR en cortes de inicio, medio y fin de las cuatro capas (global 45,41 dB); el codificador visual coincide con `vit.embeddings.position_embedding.weight[1:]` con `max_diff = 0.0`; y el borrador DFly2.1 valida 96/96 tensores con 45,33 dB en `dfly_correction_out.weight` y coincidencia bit a bit en `dfly_correction_slot_scale`. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto e imagen-a-texto (`image-text-to-text`) mediante el codificador visual incluido.
- Razonamiento y generación multilingüe en inglés, chino, coreano y japonés.
- Decodificación especulativa con el borrador DFly2.1 y fusión MTP (`fuse012`), orientada a reducir latencia.
- Memoria condicional Engram de 4 capas para ampliar el acceso a conocimiento sin activar todos los parámetros.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión: descripción e interpretación de imágenes con ViT de 27 capas.
- Ejecución nativa en GPU Volta (`sm_70`, V100/Titan V) y compatibles Turing, Ampere, Ada y Blackwell mediante los forks de CUDAXceed.

## Casos de uso

- Inferencia multimodal en V100: desplegar modelos visión-lenguaje en servidores con GPU Volta mediante VoltaXceed, un hardware sin soporte en la mayoría de stacks actuales; los archivos BF16 del codificador visual evitan degradación en la percepción de imágenes.
- Descripción automática de imágenes multilingüe: generar pies de foto y alt-text en inglés, chino, coreano y japonés para catálogos, accesibilidad web o moderación de contenido.
- Despliegue con latencia reducida: combinar el borrador DFly2.1 con el tier correspondiente para acelerar la generación autoregresiva mediante decodificación especulativa, útil en asistentes interactivos.
- Documentación técnica con contexto largo: aprovechar los 1M de tokens del modelo base para analizar repositorios, informes o manuales extensos en inglés o chino.
- Atención al cliente en mercados asiáticos: conversaciones multi-turno en zh, ko, ja y en con contexto amplio, con el modelo completo ensamblado desde este sidecar y un tier VTQ.
- Investigación sobre cuantización vectorial: comparar los tiers de 3.1, 4.2 y 5.1 bpw reutilizando estas tablas compartidas sin duplicar 64,52 GiB por experimento.
- Evaluación de precisión de cuantización: usar los valores SQNR documentados y los checksums SHA-256 como referencia reproducible en estudios de cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo constan métricas de fidelidad de la conversión:

| Componente | Métrica | Valor |
|---|---|---|
| Engram Q8_0 | SQNR global / por capa | 45,41 dB (L01 45,40; L11 45,41; L21 45,41; L31 45,42) |
| Engram Q8_0 | SQNR por cortes de filas | 45,27–45,44 dB |
| Vision BF16 | Tensores validados | 441/441, `max_diff = 0.0` en posición |
| DFly2.1 Q8_0 | SQNR medio / mínimo | 45,34 dB / 43,86 dB |
| DFly2.1 Q8_0 | `slot_scale` | coincidencia bit a bit (`max_diff = 0.0`) |

## Requisitos de hardware

- VRAM: este repositorio suma 64,52 GiB (69,28 GB) en disco; hay que añadir el tier VTQ del transformer (no incluido), por lo que la VRAM total depende de la cuantización elegida y no está detallada en la información disponible.
- GPU recomendadas: V100 o Titan V (`sm_70`) como objetivo principal de VoltaXceed; también Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Blackwell (B200, RTX 50) y GPUs `sm_61` en adelante con CUDAXceed.
- Consumer GPU: posible en RTX 3090/4090 o superiores solo si el tier VTQ seleccionado cabe junto a estos 64,52 GiB; con 24 GB de VRAM no es viable sin descarga a memoria del sistema, dato no confirmado.
- Despliegue: motores CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed; el cuantizador VTQ 1.0 genera los GGUF. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Hy4.1-flash-Shared (este repo) | 63,36B + 0,47B + 0,85B en auxiliares (base 220,26B / 12B activos) | 1M | tencent-hy-license | GGUF v3 para CUDAXceed/VoltaXceed |
| tencent/Hy4.1-flash | 220,26B totales / 12B activos | 1M | tencent-hy-license | Safetensors BF16 en Hugging Face |
| Tiers VX-Hy4.1-flash-VTQ-* (3.1/4.2/5.1 bpw) | Transformer cuantizado, parámetros no disponibles | 1M | tencent-hy-license | GGUF VTQ del mismo autor |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: faltan los pesos del transformer MoE, que residen en los repositorios de tier `VX-Hy4.1-flash-VTQ-*`.
- Licencia `tencent-hy-license`: hay que revisar el archivo LICENSE antes de cualquier uso comercial; las condiciones específicas no están detalladas en la información proporcionada.
- El codificador visual y el borrador especulativo están optimizados para los motores CUDAXceed; su uso en otros runtimes GGUF (llama.cpp, Ollama) no está confirmado.
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación publicada del modelo base en esta ficha.
- La cuantización Q8_0 introduce pérdida medida (SQNR mínimo 43,86 dB en el borrador), aunque la fidelidad declarada es alta.
- El repositorio tiene 0 likes y 654 descargas, con verificación realizada por el propio autor; conviene reproducir los checksums SHA-256 antes de confiar en los pesos.
- Idiomas: la ficha declara en, zh, ko, ja y multilingüe; el rendimiento en castellano no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
