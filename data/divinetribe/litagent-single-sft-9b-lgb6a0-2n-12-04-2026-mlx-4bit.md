# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B es un modelo multimodal de tipo image-text-to-text desarrollado por el Allen Institute for AI (allenai). Esta ficha concreta no es el modelo original, sino una conversion a formato MLX con cuantizacion de 4 bits realizada por el usuario divinetribe, pensada para ejecutarse en Macs con Apple Silicon. El modelo resuelve tareas de conversacion multimodal: recibe imagenes y texto y genera respuestas textuales, incluyendo razonamiento aritmetico basico y descripcion de imagenes.

La arquitectura subyacente es Qwen3_5ForConditionalGeneration (identificador qwen3_5), con 9.409.813.744 parametros totales segun los safetensors del repositorio (la model card indica 9.7B, una cifra ligeramente superior). El repositorio ocupa 6,0 GB distribuidos en 2 shards y 1260 tensores, e incorpora la torre de vision intacta tras la cuantizacion. La ventana de contexto, los idiomas y los detalles del entrenamiento no estan disponibles en la informacion proporcionada.

Su relevancia es practica: permite ejecutar localmente un modelo multimodal de ~9B en un Mac con 16 GB o mas de memoria unificada, algo historicamente reservado a GPUs dedicadas. La cuantizacion de 4 bits con group size 64 reduce el peso a 6 GB y, segun las pruebas del autor, alcanza 102,5 tokens/s en texto y 101,6 tokens/s con imagen, con un pico de memoria de 6,9 GB en un M5 de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), transformer multimodal con torre de vision |
| Parametros totales | 9.409.813.744 (segun safetensors); la model card indica 9.7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (esta version); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors en formato MLX (2 shards, 1260 tensores, 6,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3_5 con tarea image-text-to-text: combina un decodificador de lenguaje con una torre de vision que procesa imagenes y las proyecta al espacio del modelo. Esta conversion MLX mantiene la torre de vision intacta y cuantiza el resto a 4 bits con group size 64, lo que explica el tamano de 6 GB frente a los ~19 GB que ocuparia en precision completa (fp16). La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26 y transformers 5.24.1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El sufijo "SFT" del nombre sugiere un ajuste supervisado, pero no hay detalles publicados en la informacion disponible. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento aritmetico basico: en la prueba del autor respondio correctamente 391 a "17 por 23".
- Comprension de imagenes: descripcion de formas, colores y texto presente en la imagen (verificado con una imagen de prueba con circulo rojo, cuadrado azul y el texto "MLX 42").
- Procesamiento conjunto de imagen y texto en una misma peticion (image-text-to-text).
- Modo solo texto: funciona con num_images=0 y sin argumento image.
- Ejecucion local en Apple Silicon mediante mlx-vlm o LM Studio (motor MLX).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponibles en la informacion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo puede analizar capturas, fotos o diagramas y generar descripciones textuales sin enviar datos a la nube, adecuado para flujos con requisitos de privacidad en Macs de 16 GB o mas.
- Asistente de accesibilidad: lectura de imagenes y generacion de descripciones en voz o texto para usuarios con discapacidad visual, ejecutandose en el propio portatil.
- Prototipado rapido de aplicaciones multimodales: desarrolladores que quieran validar un pipeline image-text-to-text en Apple Silicon antes de desplegar en infraestructura mayor, usando el snippet de mlx-vlm de la model card.
- Extraccion de texto en imagenes (OCR ligero): la prueba del autor demuestra que reconoce texto impreso en la imagen ("MLX 42"), util para digitalizar notas o capturas.
- Educacion y tutoria: resolucion de operaciones aritmeticas y explicacion de conceptos a partir de una foto de un ejercicio, con baja latencia (mas de 100 tokens/s) para interaccion conversacional fluida.
- Chat multimodal de escritorio: integracion en una app local tipo LM Studio para conversaciones que alternan texto e imagenes, aprovechando el bajo consumo de memoria (pico de 6,9 GB).
- Analisis de diagramas tecnicos o esquemas: descripcion de formas, colores y etiquetas en figuras, util para documentacion tecnica asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta pruebas cualitativas y de velocidad:

| Prueba | Resultado |
|---|---|
| Aritmetica: "17 x 23" | 391 (correcto) |
| Vision: descripcion de imagen de prueba | Correcta (formas, colores y texto) |
| Velocidad en texto | 102,5 tokens/s |
| Velocidad con imagen | 101,6 tokens/s |
| Memoria pico | 6,9 GB |
| Hardware de prueba | MacBook Pro M5 con 128 GB, decodificacion greedy |

## Requisitos de hardware

- Memoria unificada: 16 GB o mas en un Mac con Apple Silicon (M1 o superior), segun la model card.
- VRAM/memoria estimada: el repositorio pesa 6,0 GB; el pico medido en inferencia fue de 6,9 GB.
- GPU recomendadas: no aplica GPU discreta; requiere Apple Silicon. En Windows, Linux, Nvidia o AMD el autor remite al build GGUF.
- Cabe en consumer hardware: si, en cualquier Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (Python) o LM Studio con motor MLX en Mac; build GGUF para otras plataformas.
- Latencia y throughput: 102,5 tokens/s en texto y 101,6 tokens/s con imagen en un M5 de 128 GB con decodificacion greedy; no hay datos para otros chips.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A nivel de categoria, se puede situar frente a otros modelos multimodales de ~9B ejecutables en local:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LitAgent-Single-SFT-9B (MLX 4-bit) | 9,4B | no disponible | other | MLX (Apple Silicon) y GGUF |
| Modelo base allenai (sin cuantizar) | 9,4B (segun safetensors del derivado) | no disponible | other | safetensors originales |
| Alternativas multimodales de ~9B | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los terminos del modelo base allenai antes de cualquier uso comercial; la model card no detalla restricciones.
- Modelo cuantizado a 4 bits: la cuantizacion puede degradar la precision en tareas complejas (razonamiento largo, matematicas avanzadas, OCR denso) respecto al modelo original.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir descripciones de imagen inexactas o inventar detalles.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Ventana de contexto: no disponible, lo que impide planificar cargas de documentos largos.
- Plataforma restringida: esta build MLX solo funciona en Apple Silicon; para otras plataformas hay que usar el build GGUF.
- Validacion limitada: las pruebas del autor son dos casos cualitativos, no una evaluacion sistematica.
- Sin soporte de tool calling ni agentes documentado: no se debe asumir para pipelines de produccion que lo requieran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- mlx-vlm (repositorio): https://github.com/Blaizzy/mlx-vlm
- Perfil del autor: https://huggingface.co/divinetribe
