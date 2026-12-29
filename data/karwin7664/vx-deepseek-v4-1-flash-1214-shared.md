# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Shared es un repositorio de pesos auxiliares ("sidecar") compartidos para el modelo DeepSeek-V4.1-Flash-1214, en sus variantes Base y sin censura (`OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`). Lo publica el usuario `karwin7664` con licencia MIT y lo distribuye en formato GGUF (v3), empaquetando dos componentes que no forman parte del backbone denso: las tablas de memoria condicional Engram (capas 1 y 14) y el codificador visual (ViT de 32 capas + aligner 3x3).

La particularidad del paquete es que, según la model card, la variante sin censura solo modifica 70 tensores del backbone denso (`layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`), de modo que los pesos Engram y Vision son bit-idénticos (SHA-256) entre la versión Base y la no censurada. Esto permite reutilizar un único conjunto de archivos de 188,83 GiB (Engram) + 925,6 MiB (Vision) con ambos modelos y con cualquier nivel de cuantización VTQ, lo que reduce drásticamente la duplicación de descarga.

El modelo hereda el tamaño del metadato del Hub (202.758.161.784 parámetros, ~202,8 mil millones) y se orienta a ejecución en GPUs NVIDIA de arquitectura Volta (`sm_70`, V100) en adelante mediante el ecosistema propietario Xceed (CUDAXceed, VoltaXceed, AmpereXceed, etc.) y un cuantizador propio VTQ. Es relevante ahora porque demuestra una estrategia de distribución modular para modelos MoE grandes con memoria condicional y visión, aunque el soporte real depende completamente de toolchain de terceros no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; este repo almacena pesos auxiliares Engram y Vision en GGUF) |
| Parametros totales | 202.758.161.784 (~202,8 B) según metadatos del Hub del modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF v3 con VTQ 1.0 (cuantizador vector/lattice, libre de calibración); Engram en FP8 E4M3 + UE8M0 + tablas hash I32/I64 precalculadas; Vision en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT (la de este repo); licencia del modelo base no indicada en la información disponible |
| Formato de pesos | GGUF (`DeepSeek-V4.1-Flash-1214-Engram-FP8.gguf` y `DeepSeek-V4.1-Flash-1214-Vision-BF16.gguf`) |
| Tamano del repo | 203,7 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |

## Arquitectura y entrenamiento

Por la información disponible, este repositorio no contiene un modelo completo sino dos conjuntos de pesos complementarios a integrar sobre el backbone denso y los expertos de DeepSeek-V4.1-Flash-1214 (arquitectura MoE, dado que la model card menciona `shared_experts`). El componente Engram corresponde a tablas de memoria condicional ubicadas en las capas 1 y 14, almacenadas en FP8 E4M3 con escalas UE8M0 y tablas hash I32/I64 precalculadas, lo que sugiere un mecanismo de recuperación de memoria externa o condicional evaluada por hash. El componente Vision es un ViT de 32 capas seguido de un aligner 3x3 y tokens delimitadores de imagen, en BF16.

No se ha publicado información sobre el volumen de tokens de entrenamiento, composición del dataset, ni sobre etapas de RLHF, DPO o refinamiento por preferencias. La model card tampoco describe innovaciones de decodificación (especulativa, attention lineal, etc.) más allá de mencionar que las tablas Engram son "lossless" y que los pesos Vision son bit-idénticos entre Base y Uncensored. Toda la cadena de inferencia depende de los motores del ecosistema Xceed (CUDAXceed / VoltaXceed / AmpereXceed / AdaXceed / HopperXceed / BlackwellXceed / TuringXceed) y del cuantizador VTQ.

## Capacidades

- Generación de texto y razonamiento dentro de las capacidades heredadas del modelo base (no detalladas en la información disponible).
- Capacidad multimodal: el componente Vision (ViT 32 capas + aligner 3x3) permite procesar imágenes cuando se combina con el backbone.
- Memoria condicional Engram: el backend puede enrutar consultas hacia tablas de memoria por hash en las capas 1 y 14.
- Ejecución en GPUs NVIDIA Volta (`sm_70`, p. ej. V100 / Titan V) como objetivo primario, y compatibilidad portable/nativa en Turing, Ampere, Ada, Hopper y Blackwell según el fork del motor.
- Soporte de cuantización VTQ 1.0 libre de calibración.
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponibles.
- Modo "thinking" u otras etiquetas de razonamiento: no disponible.

## Casos de uso

- Inferencia de DeepSeek-V4.1-Flash-1214 en clústeres con V100 (`sm_70`): el repo aporta los pesos Engram y Vision en formato GGUF para ejecutar el modelo grande en GPU Volta usando VoltaXceed, sin requerir hardware Ampere u Hopper.
- Despliegue multimodal con una sola descarga de pesos auxiliares: al ser los tensores Vision y Engram idénticos entre Base y Uncensored, un operador puede servir ambas variantes compartiendo los archivos de `karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared`.
- Evaluación comparativa de variantes censurada vs. no censurada: reutilizar los mismos pesos Vision/Engram reduce el espacio de almacenamiento a ~190 GiB por duplicado y permite comparar únicamente el efecto de los 70 tensores modificados en `attn.wo_b` y `shared_experts.w2`.
- Investigación sobre memoria condicional (Engram): analizar cómo las tablas hash I32/I64 en capas 1 y 14 afectan a retrieval o memorización en tareas de contexto largo.
- Pipeline de cuantización VTQ: usar los GGUF generados como base para producir niveles T1/T2/T3 del cuantizador VTQ 1.0 y validar pérdida de calidad.
- Integración en tooling de terceros del ecosistema Xceed (AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, TuringXceed) para ajustar el tier de ejecución (native/portable) según la GPU objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Como referencia de almacenamiento, el repo ocupa 203,7 GB (188,83 GiB de Engram + 925,6 MiB de Vision) y el modelo base declara ~202,8 B de parámetros.
- GPU objetivo: NVIDIA Volta (`sm_70`, V100 / Titan V) como tier primario; compatibilidad con Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`) a través de los forks del ecosistema Xceed.
- ¿Cabe en consumer GPU? No disponible; el modelo base (~202,8 B) y el tamaño del repo indican que no es viable en GPUs de consumo razonables, aunque no se aportan cifras de cuantización mínima.
- Opciones de despliegue: motores del ecosistema Xceed (CUDAXceed, VoltaXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, TuringXceed). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | VX-DeepSeek-V4.1-Flash-1214-Shared | DeepSeek-V4.1-Flash-1214 (Base) | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |
|---|---|---|---|
| Tipo de repo | Pesos auxiliares compartidos (Engram + Vision) en GGUF | Modelo completo base | Modelo base sin censura |
| Componentes vision/Engram | Los proporciona | Requiere sus propios pesos | Requiere sus propios pesos |
| Licencia | MIT | No disponible | No disponible |
| Motores | Xceed (CUDAXceed y forks) | No disponible | No disponible |
| Idiomas | No disponibles | No disponibles | No disponibles |
| Descargas | 473 | No disponible | No disponible |

## Limitaciones y advertencias

- Es un paquete de pesos auxiliares (sidecar), no un modelo autónomo: no puede ejecutarse sin los pesos del modelo base DeepSeek-V4.1-Flash-1214 correspondiente.
- Dependencia fuerte del ecosistema Xceed (CUDAXceed y forks) y del cuantizador VTQ; no se documenta soporte en runtimes habituales (llama.cpp, vLLM, TGI, Ollama).
- La model card afirma que los pesos Engram y Vision son bit-idénticos entre Base y Uncensored, pero esta aseveración no está verificada en esta ficha más allá de lo declarado por el autor.
- La variante `Uncensored` puede producir contenido que los filtros del modelo base evitaban; el licenciamiento MIT del repo no sustituye a las condiciones de uso del modelo base, cuya licencia no se detalla.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados y longitudes de contexto: no disponibles.
- El listado de descargas es bajo (473), lo que se traduce en menor validación comunitaria y trazabilidad del proceso de conversión.

## Enlaces

- Repositorio HF: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (antes Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Modelo base (referencia): deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante sin censura (referencia): OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
