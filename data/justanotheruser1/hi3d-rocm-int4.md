# JustAnotherUser1/Hi3D-ROCm-INT4

## Resumen

Hi3D-ROCm-INT4 es una versión cuantizada del modelo Hi3Dv1.0 de hi3d-official, un sistema de refinamiento de geometría 3D condicionado por imagen (pipeline image-to-3d). El autor, JustAnotherUser1, aplica una cuantización RoundBit (estilo AutoRound) al transformer de refinamiento en INT4 con tamaño de grupo 64, y cuantiza el condicionador (DINOv2 + CLIP) en INT8, manteniendo el VAE sin cuantizar. La motivación es reducir el consumo de VRAM y el tamaño en disco para hacer viable la inferencia en GPUs de consumo y en entornos ROCm.

La cuantización cubre solo la ruta de 512 (transformer_512), que pasa de 6,48 GB en stock a 2,17 GB con RoundBit (factor 3,0×, −67 %). El pico de VRAM con offload baja de 3,81 GiB a 1,50 GiB, con un tiempo de inferencia similar (22 s frente a 20 s) para el objeto "fox" con semilla 42. La calidad se mide como distancia chamfer frente a la malla stock, con valores entre 0,0021 y 0,0036 en objetos no vistos, cerca del ruido de dos ejecuciones stock con semillas distintas (0,0017–0,0021).

El modelo no es un LLM ni un modelo multimodal de texto: es un módulo de refinamiento geométrico 3D. Su relevancia radica en demostrar que la cuantización agresiva INT4 con calibración por bloques es viable en pipelines de generación 3D, aunque el paquete no es autocontenido y requiere los pesos originales de Hi3Dv1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de refinamiento 3D condicionado por imagen, con condicionador DINOv2 + CLIP y VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con tamaño de grupo 64 (transformer, 168 capas lineales, ~4,25 bits por peso incl. escalas); INT8 (condicionador DINOv2 + CLIP) |
| Idiomas soportados | no disponible (modelo de imagen a 3D, no de texto) |
| Licencia | hi3d-open-license-agreement-1.0 (derivada de Hi3Dv1.0); el código runtime RoundBit tiene sus propios términos |
| Formato de pesos | Estados de ajuste RoundBit en PyTorch (.pt), no safetensors; contienen `{"layers", "info"}` y se cargan como capas `Int4Linear` |

## Arquitectura y entrenamiento

El modelo base Hi3Dv1.0 es un sistema de refinamiento de geometría 3D condicionado por imagen, con un transformer de refinamiento, un condicionador basado en DINOv2 y CLIP, y un VAE para decodificación. La versión cuantizada aplica RoundBit, una técnica de cuantización por bloques estilo AutoRound con redondeo aprendido y escalas por grupo: INT4 con grupo de 64, 50 iteraciones por bloque, ~4,25 bits por peso incluyendo escalas, sobre 168 capas lineales del transformer de la ruta 512. El condicionador se cuantiza a INT8.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La calibración de RoundBit se realizó sobre un objeto ("dragon") para el archivo por defecto `int_smoke`, y sobre "dragon" más 6 objetos de TRELLIS.2 para el archivo alternativo `int_multi`. La ruta de 1024 no está convertida: el transformer_1024 (3,68 GB) sigue en stock, por lo que el ahorro total contando ambas rutas es de 10,2 GB a 5,8 GB (1,7×).

## Capacidades

- Refinamiento de geometría 3D condicionado por imagen (pipeline image-to-3d).
- Generación de mallas 3D a partir de una imagen de entrada mediante el pipeline Hi3D.
- Dos rutas de resolución: 512 (cuantizada) y 1024 (no cuantizada, en stock).
- Condicionamiento visual mediante DINOv2 + CLIP (cuantizado a INT8).
- Decodificación mediante VAE (sin cuantizar).
- No es un modelo de texto: no tiene generación de lenguaje, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Refinamiento de mallas 3D en GPUs de consumo: el pico de VRAM con offload es de 1,50 GiB, lo que permite ejecutar el refinamiento de la ruta 512 en tarjetas con 4–8 GB de VRAM, ampliando el acceso a la generación 3D frente a los 7,1 GiB del stock sin offload.
- Prototipado rápido de activos 3D: el paquete de 2,17 GB (frente a 6,48 GB) reduce el tiempo de descarga y el espacio en disco, adecuado para iterar sobre objetos individuales con la ruta 512.
- Evaluación comparativa de cuantización en pipelines 3D: los archivos `int_smoke` e `int_multi` permiten medir el impacto de la calibración (chamfer 0,0021–0,0036) frente a los pesos stock en objetos no vistos como fox, throne y police robot.
- Despliegue en entornos ROCm: el modelo está orientado a GPUs AMD con ROCm, donde las alternativas cuantizadas en INT4 para pipelines 3D son escasas.
- Integración en pipelines de generación 3D de dos etapas: usar la ruta 512 cuantizada para una pasada rápida de refinamiento y, si se necesita mayor resolución, recurrir a la ruta 1024 en stock.
- Investigación sobre cuantización post-entrenamiento: el método RoundBit (redondeo aprendido, escalas por grupo, 50 iteraciones por bloque) es reproducible y sirve como referencia para cuantizar otros transformers de refinamiento 3D como TRELLIS.2 o Pixal3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. Los datos de calidad y rendimiento proporcionados son:

| Metrica | Stock | RoundBit |
|---|---|---|
| Tamano ruta 512 (total) | 6,48 GB | 2,17 GB (3,0×, −67 %) |
| Transformer 512 | 3,68 GB (fp16) | 0,91 GB + 0,26 GB |
| Condicionador (DINOv2 + CLIP) | 2,43 GB (fp32) | 0,62 GB (INT8) |
| VAE | 0,38 GB | 0,38 GB |
| Pico VRAM (fox, seed 42, con offload) | 3,81 GiB | 1,50 GiB |
| Tiempo (fox, seed 42, con offload) | 22 s | 20 s |
| Pico VRAM (police robot, decode VAE) | no disponible | 2,20 GiB |

Calidad medida como distancia chamfer frente a la malla stock (dos ejecuciones stock con semillas distintas difieren en 0,0017–0,0021):

| Objeto | Chamfer vs stock (int_smoke) | Chamfer vs stock (int_multi) |
|---|---|---|
| fox (no visto) | 0,0021 | 0,0023 |
| throne (no visto) | 0,0029 | 0,0035 |
| police robot (no visto) | 0,0036 | 0,0031 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,50 GiB de pico con offload en la ruta 512 (fox, seed 42); 2,20 GiB en objetos grandes por la decodificación del VAE (police robot); 3,81 GiB en stock con offload; 7,1 GiB en stock sin offload.
- GPU recomendadas: no se especifican modelos concretos; el nombre del repositorio indica orientación a ROCm (AMD). Por el perfil de VRAM, cabe en GPUs de consumo con 4 GB o más.
- Cabe en GPU de consumo: sí, con 4 GB de VRAM o más usando offload en la ruta 512.
- Opciones de despliegue: script de evaluación de RoundBit (`hi3d/roundbit_hi3d.py eval`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje. El runner MCP `3d_creator` sigue cargando los pesos stock, no los cuantizados.
- Latencia y throughput: 20 s por objeto (fox, seed 42, con offload) en RoundBit frente a 22 s en stock con offload; sin dato de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hi3D-ROCm-INT4 | Refinamiento 3D cuantizado INT4/INT8 | 2,17 GB (ruta 512) | no disponible | Chamfer 0,0021–0,0036 vs stock | hi3d-open-license-agreement-1.0 | Hugging Face (0 descargas) |
| Hi3Dv1.0 (stock) | Refinamiento 3D | 6,48 GB (ruta 512) | no disponible | Referencia | hi3d-open-license-agreement-1.0 | Hugging Face (oficial) |
| TRELLIS.2-ROCm-INT4 | Generación 3D cuantizado (mismo autor y método) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Pixal3D-ROCm-INT4 | Generación 3D cuantizado (mismo autor y método) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización solo cubre la ruta 512; la ruta 1024 (transformer_1024, 3,68 GB) no está convertida y sigue en stock.
- El paquete no es autocontenido: los archivos `.pt` reemplazan solo las capas cuantizadas y el resto se carga desde `hi3d-official/Hi3Dv1.0`, que debe estar presente.
- Los pesos están en formato PyTorch (.pt) con estructura `{"layers", "info"}`, no en safetensors; requieren el runtime RoundBit para cargarse como capas `Int4Linear`.
- El runner MCP `3d_creator` sigue usando pesos stock, no los cuantizados; la integración cuantizada solo está en el script de evaluación.
- La calidad en objetos no vistos está ligeramente por encima del ruido de ejecución (throne 0,0029–0,0035, police robot 0,0031–0,0036 frente a 0,0017–0,0021 de ruido), por lo que puede haber diferencias geométricas perceptibles.
- La licencia hi3d-open-license-agreement-1.0 impone condiciones específicas de uso (no es una licencia permisiva estándar); el código runtime RoundBit tiene términos propios. Verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de validación comunitaria ni de soporte mantenido.
- No se dispone de información sobre sesgos, idiomas (no aplica, es un modelo de imagen a 3D) ni sobre el dataset de entrenamiento del modelo base.
- El pico de VRAM en objetos grandes lo marca la decodificación del VAE (2,20 GiB en police robot), no el transformer cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/JustAnotherUser1/Hi3D-ROCm-INT4
- Modelo base: https://huggingface.co/hi3d-official/Hi3Dv1.0
- Licencia: https://huggingface.co/hi3d-official/Hi3Dv1.0/blob/main/LICENSE
- TRELLIS.2-ROCm-INT4: https://huggingface.co/JustAnotherUser1/TRELLIS.2-ROCm-INT4
- Pixal3D-ROCm-INT4: https://huggingface.co/JustAnotherUser1/Pixal3D-ROCm-INT4
