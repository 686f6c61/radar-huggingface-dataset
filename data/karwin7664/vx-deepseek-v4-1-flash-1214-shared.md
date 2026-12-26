# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Shared es un repositorio de pesos complementarios (sidecar) publicados por karwin7664 para el modelo DeepSeek-V4.1-Flash-1214 en sus variantes base y sin censura (OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored). No es un modelo completo: contiene exclusivamente las tablas de memoria condicional del mecanismo Engram y los pesos de visión (ViT de 32 capas más alineador 3x3), empaquetados en GGUF y utilizados por los motores de inferencia del ecosistema Xceed (CUDAXceed, VoltaXceed y sus forks por arquitectura).

La relevancia del repositorio radica en que la variante sin censura solo modifica 70 tensores densos del tronco (capas 0 a 39 de atención y capas 10 a 39 de expertos compartidos de la FFN), por lo que los pesos de Engram y visión son idénticos bit a bit (SHA-256) a los del modelo original de DeepSeek. Esto permite reutilizar un único conjunto de sidecars para ambos modelos. Con un tamaño de repo de 203,7 GB y 202.758.161.784 parámetros totales declarados en los metadatos del Hub, está orientado a despliegues en GPU NVIDIA Volta (V100) y arquitecturas posteriores mediante cuantización vectorial VTQ y FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y memoria condicional Engram; torre de visión ViT de 32 capas con alineador 3x3 |
| Parametros totales | 202.758.161.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF FP8 E4M3 + UE8M0 (Engram); GGUF BF16 (visión); cuantización vectorial VTQ 1.0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (v3), safetensors en el modelo base |

## Arquitectura y entrenamiento

El paquete contiene dos ficheros: `DeepSeek-V4.1-Flash-1214-Engram-FP8.gguf` (188,83 GiB), con las tablas completas de memoria condicional Engram de las capas 1 y 14 en FP8 E4M3 con escalas UE8M0 y tablas hash I32/I64 precalculadas, y `DeepSeek-V4.1-Flash-1214-Vision-BF16.gguf` (925,6 MiB), con la torre ViT de 32 capas, el alineador 3x3 y los tokens delimitadores de imagen en BF16 sin pérdida. El modelo base emplea un tronco MoE con expertos compartidos en la FFN, según se deduce de la nomenclatura de los tensores modificados en la variante sin censura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. La única innovación técnica documentada en esta ficha es el sistema Engram de memoria condicional con tablas hash, junto con la herramienta VTQ 1.0 de cuantización vectorial y en retículo sin calibración que genera los GGUF v3.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base DeepSeek-V4.1-Flash-1214.
- Capacidad de visión: la torre ViT de 32 capas con alineador 3x3 y tokens delimitadores de imagen permite entrada multimodal de imágenes.
- Memoria condicional Engram para recuperación de información mediante tablas hash en las capas 1 y 14.
- Compatibilidad con ejecución en GPUs NVIDIA Volta (`sm_70`), Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`) y Blackwell (`sm_100a/120a/121a`) a través de los motores Xceed.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1214 en V100: los sidecars en FP8 y BF16 permiten ejecutar el modelo completo en Volta con VoltaXceed como build primario nativo, evitando reconvertir los pesos de Engram y visión.
- Inferencia multimodal en producción: el fichero de visión BF16 (925,6 MiB) añade entrada de imágenes a un modelo de texto sin pérdida de precisión, adecuado para clasificación y descripción de imágenes.
- Servicio dual base/sin censura: al ser los pesos de Engram y visión idénticos SHA-256 en ambas variantes, se puede mantener un único almacén de sidecars y servir tanto la versión base como la variante sin censura sin duplicar 190 GiB de disco.
- Recuperación de conocimiento con Engram: las tablas hash I32/I64 precalculadas de las capas 1 y 14 permiten consultas de memoria condicional de baja latencia en tareas de pregunta-respuesta sobre dominios extensos.
- Investigación en cuantización: el toolchain VTQ 1.0, sin calibración, permite comparar fidelidad FP8 E4M3 frente a BF16 en los mismos tensores de referencia.
- Pipelines de evaluación de modelos sin censura: al conocerse exactamente los 70 tensores modificados (atención `wo_b` en capas 0-39 y `shared_experts.w2` en capas 10-39), se pueden aislar los efectos del ajuste sobre el rendimiento sin variaciones en visión ni Engram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 188,83 GiB para Engram en FP8 y 925,6 MiB para visión en BF16 solo en los sidecars; el tronco MoE completo requiere además su propio presupuesto de memoria, no disponible en la información.
- GPU recomendadas: V100 / Titan V (`sm_70`, build primario nativo con VoltaXceed); A100 y RTX 30 (`sm_80/86`, AmpereXceed); RTX 40 y L40S (`sm_89`, AdaXceed); B200, RTX PRO 6000, RTX 50 y DGX Spark (`sm_100a/120a/121a`, BlackwellXceed).
- GPU de consumo: compatible de forma portable en Turing (`sm_75`: T4, 2080 Ti, Quadro RTX 6000/8000) con TuringXceed; la viabilidad en GPUs de consumo depende del tronco MoE y de la cuantización VTQ elegida, dato no disponible.
- Opciones de despliegue: CUDAXceed (hub unificado, `sm_61..sm_121a`), VoltaXceed, AmpereXceed, AdaXceed, BlackwellXceed, TuringXceed y VTQ 1.0 como cuantizador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VX-DeepSeek-V4.1-Flash-1214-Shared (este repositorio) | 202.758.161.784 (metadatos) | no disponible | MIT | Hugging Face, GGUF | Sidecars de Engram y visión para DeepSeek-V4.1-Flash-1214 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Modelo base de DeepSeek | Pesos completos de referencia |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | Variante sin censura | Modifica 70 tensores densos del tronco |

No se dispone de datos de contexto ni de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo autónomo: sin el tronco MoE de DeepSeek-V4.1-Flash-1214 no puede ejecutarse.
- La variante sin censura elimina restricciones de contenido; en producción implica riesgo de generar contenido sensible o inapropiado y responsabilidad legal del operador.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos e idiomas soportados: no disponibles.
- La licencia MIT se aplica a este repositorio; no consta la licencia del modelo base de DeepSeek ni de la variante sin censura, por lo que el uso comercial debe verificarse en los repositorios originales.
- La ejecución depende de los motores propietarios del ecosistema Xceed (CUDAXceed y forks); no se documenta compatibilidad con runtimes estándar como vLLM o llama.cpp.
- El tamaño de 203,7 GB exige almacenamiento NVMe y un presupuesto de VRAM muy superior al de una GPU de consumo para el conjunto completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante sin censura: OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork primario para V100): https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- VTQ (cuantizador vectorial): https://github.com/wjsghk7664/VTQ
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
