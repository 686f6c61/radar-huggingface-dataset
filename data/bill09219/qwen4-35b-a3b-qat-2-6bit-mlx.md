# Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX

## Resumen

Qwen4-35B-A3B-QAT-2.6bit-MLX es una cuantizacion extrema de 2,6 bits por peso (bpw) del modelo Qwen4-35B-A3B, publicada por el usuario Bill09219 en Hugging Face. Se trata de un modelo MoE de 35 mil millones de parametros con aproximadamente 3 mil millones activos por token (denominacion "A3B"), disenado originalmente para tareas multimodales de imagen-texto y uso agente. Esta version emplea cuantizacion consciente de cuantizacion (QAT), destilacion KL y ajuste DPO para reducir el impacto de la compresion.

El objetivo principal de esta variante es permitir la inferencia de un modelo de 35B en equipos Apple Silicon con 16 GB o incluso 8 GB de memoria unificada, algo imposible con cuantizaciones tradicionales de 4 bits. El autor reporta un backbone multimodal de 13,56 GB y un total en disco de 25,08 GB, incluyendo una tabla `ple4` de 11,52 GB en 4 bits que se transmite desde SSD. La relevancia radica en que propone una metodologia concreta (proteccion asimetrica de capas `down_proj` en 3 y 4 bits con escalas BF16 nativas) para exprimir hardware consumer sin sacrificar en exceso la calidad.

La ficha se basa exclusivamente en la informacion publicada por el autor en la model card y en los metadatos de Hugging Face. No existen datos independientes de terceros que validen las cifras declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B), multimodal |
| Parametros totales | 35B (segun nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | ~3B (segun nombre "A3B"); no disponible cifra exacta |
| Longitud de contexto | 64K (mencionado en la matriz de rendimiento) |
| Tipos de cuantizacion | 2,6 bpw en expertos (2 bits en `gate/up`, 3 y 4 bits en `down_proj`), 2,82 bpw en backbone, `lm_head` a 5 bits, escala nativa BF16 |
| Idiomas soportados | no disponible (etiqueta en HF: no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (con `ple4` en 4 bits separada, transmitida desde SSD) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del modelo base Qwen/Qwen4-35B-A3B, con 40 capas principales y enrutamiento de mezcla de expertos. La cuantizacion aplicada es asimetrica: las capas `gate/up` de los expertos se comprimen a 2 bits, mientras que las `down_proj` se protegen a 3 o 4 bits (37 capas en 3 bits con grupo 128, 2 capas en 3 bits con grupo 64 y 1 capa en 4 bits con grupo 128). Todas las escalas se almacenan en BF16 nativo (876/876 escalas), sin cast a F16. Los expertos ocupan 10,45 GB y el backbone multimodal 13,56 GB.

El entrenamiento combina tres tecnicas segun la model card: QAT con destilacion KL asimetrica por etapa, ajuste por DPO y refinamiento RFT (reinforcement fine-tuning). El autor reporta una perplejidad KL de 0,1100 frente al profesor BF16 y superioridad en perplejidad frente al profesor en 6 de las 8 areas evaluadas. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset. El pipeline de inferencia se apoya en una tabla `ple4` de 11,52 GB en 4 bits almacenada en disco, de la que solo se mantiene en RAM una cache de 32 a 64 MB, y en un modelo draft oficial (`incoai/Qwen4-35B-A3B-DFlash2`) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento multi-paso y comportamiento agente (`agentic`).
- Generacion de codigo (el autor reporta 20/35 en LiveCodeBench v6 con `effort=high`).
- Uso de etiquetas think para modo de razonamiento configurable (segun descripcion del modelo base; la card no entra en detalle).
- Capacidad multilingue parcial: el autor reporta pruebas en chino, pero no se especifica la lista oficial de idiomas.
- Funcionamiento en perfil textual y perfil multimodal, ambos con 64K de contexto.

## Casos de uso

- Asistentes de codigo en portatiles Apple Silicon de 16 GB: el modelo cabe en ~12 GB residentes con 4,2 GB libres para el sistema, lo que permite generar codigo en un MacBook Air sin nube.
- Atencion al cliente multimodal en local: su pipeline imagen-texto admite capturas y fotos dentro de conversaciones multi-turno con contexto de hasta 64K tokens.
- Automatizacion de tareas agenticas en estaciones de trabajo: al soportar razonamiento multi-paso y tool calling del modelo base, se puede usar como planificador local en flujos con varias llamadas.
- Prototipado de modelos MoE en investigacion: la cuantizacion a 2,6 bpw permite estudiar el efecto de la compresion en calidad y perplejidad sin clúster GPU.
- Despliegue en entornos con 8 GB de RAM: con ~5,3 GB residentes y streaming de expertos desde SSD, se pueden ejecutar asistentes de texto o multimodal en MacBooks basicos.
- Evaluacion comparativa de tecnicas QAT/DPO/KL: la disponibilidad de escalas BF16 nativas y la separacion backbone/expertos facilita reproducir analisis de sensibilidad por capa.
- Complemento como modelo profesor o alumno en pipelines de destilacion: el tamaño reducido y la salida multimodal permiten generar datasets sinteticos sin depender de una GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Hard30 (`temp=0`, cap 16 GB) | 30/30 (100 %) | Comparado por el autor con un Q4 comunitario de 22,5 GB (29/30) |
| LiveCodeBench v6 (subconjunto 35 problemas) | 20/35 (57,14 %) | Easy 11/12, Med 6/8, Hard 3/15 |
| 8 dominios Top-1 frente a profesor BF16 | 88,89 % | KL64 = 0,1100; superior en perplejidad en 6/8 dominios |
| Throughput texto, M5 Pro (307 GB/s), 16 GB | 147,2 tok/s | Perfil "Text-Only Tuned" |
| Throughput multimodal, M5 Pro, 16 GB | 120,9 tok/s | Perfil "Multimodal Tuned" |
| Throughput texto, M5 Pro, 8 GB | 39,0 tok/s | Expertos residentes 7 % + SSD |
| Throughput multimodal, M5 Pro, 8 GB | 33,6 tok/s | Perfil 8 GB multimodal |

El resto de benchmarks publicados por el autor (proyecciones para M4 Pro, M5, M4 y M1-M3) son estimaciones, no medidas. No se han publicado evaluaciones independientes de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11-12 GB residentes en perfil texto 16 GB; 11 GB en perfil multimodal 16 GB; 5,3-5,6 GB en perfil texto 8 GB; 6,2-6,5 GB en perfil multimodal 8 GB.
- Almacenamiento: 25,08 GB en disco (backbone 13,56 GB + tabla `ple4` 11,52 GB).
- GPU recomendadas: Apple Silicon con al menos 16 GB (M1 a M5); 8 GB funciona con streaming desde NVMe y velocidad reducida.
- Cabe en GPU consumer dedicadas? No disponible: el formato es MLX, orientado a Apple Silicon; no se reportan pruebas en GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX (libreria `mlx` en Apple Silicon), toolkit del autor `qwen4-mlx-qat` en GitHub, y modelo draft `incoai/Qwen4-35B-A3B-DFlash2` para decodificacion especulativa. No hay pesos GGUF ni compatibilidad anunciada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: segun autor, 147,2 tok/s (texto) y 120,9 tok/s (multimodal) en M5 Pro con 16 GB; 39,0 y 33,6 tok/s en 8 GB.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Precision | Hard30 | LCB-35 | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-2.6bit-MLX (este) | 25,08 GB (13,56 GB backbone) | 2,6 bpw | 30/30 | 20/35 | Apache 2.0 |
| Qwen4-35B-A3B-QAT-3.5bit-MLX (mismo autor) | 28,76 GB (17,24 GB backbone) | 3,5 bpw | 29/30 | 27/35 | Apache 2.0 |
| Qwen4-35B-A3B-DPO-4.5bit-MLX (mismo autor) | 35,02 GB (23,50 GB backbone) | 4,5 bpw | 30/30 | 108/175 (61,71 %) | Apache 2.0 |
| Profesor BF16 Qwen/Qwen4-35B-A3B | no disponible | BF16 | no disponible | no disponible | Apache 2.0 |

No se han publicado comparativas independientes en la informacion disponible.

## Limitaciones y advertencias

- Las cifras de benchmarks son autoinformadas por el autor; no hay replicaciones externas.
- La cuantizacion a 2 bits en `gate/up` degrada tareas de algoritmia complejas: el propio autor reconoce 3/15 en problemas "Hard" de LiveCodeBench, frente a 4,5 bits con el mismo esquema.
- El perfil de 8 GB depende de streaming desde SSD, por lo que el rendimiento real varia con la velocidad del NVMe y la gestion de cache.
- El modelo se distribuye exclusivamente en formato MLX: no hay conversion disponible a GGUF, safetensors estandar para PyTorch ni vLLM, lo que limita su uso fuera de Apple Silicon.
- La tabla `ple4` (11,52 GB) debe residir en disco junto con el resto de pesos; sin ella el backbone no se carga completo.
- Riesgo de alucinacion no evaluado formalmente en la card.
- No se detalla la cobertura multilingue; solo se mencionan pruebas en chino e ingles tecnicos.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor no aclara condiciones sobre redistribucion de la tabla `ple4` ni del toolkit de conversion.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la ficha: no hay historial de uso comunitario que valide su estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
- Coleccion Apple Silicon Precision Suite: https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Repositorio GitHub del toolkit: https://github.com/heerte869-droid/qwen4-mlx-qat
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Variante 3,5 bit: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Variante 4,5 bit DPO: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
