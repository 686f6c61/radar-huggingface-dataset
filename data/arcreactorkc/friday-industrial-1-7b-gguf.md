# ArcReactorKC/Friday-Industrial-1.7B-GGUF

## Resumen

Friday Industrial 1.7B es un ajuste fino (fine-tune) experimental de Qwen3-1.7B desarrollado por ArcReactorKC, orientado a tareas de lectura e interpretación de instrumentación industrial: devolver la magnitud solicitada a partir de un contexto y responder `UNKNOWN` cuando el dato no está presente. No es un modelo fundacional nuevo, sino una adaptación LoRA fusionada sobre la base Qwen3-1.7B, con 1.720.574.976 parámetros y una ventana de contexto declarada de 16.384 tokens en la configuración de evaluación.

Su relevancia es acotada pero ilustrativa: demuestra que un ajuste fino pequeño (4.000 ejemplos sintéticos, una época, 250 pasos de optimizador, LoRA de rango 16 sobre las proyecciones Q/K/V/O) puede mejorar de forma medible la adherencia a un formato de respuesta estricto frente al modelo base, pasando de 26/54 a 41/54 respuestas correctas en el conjunto de evaluación del autor. Esta ficha cubre la versión cuantizada en GGUF, publicada bajo licencia Apache 2.0.

El modelo se distribuye exclusivamente en inglés y está etiquetado como experimental y baseline v0.1.0-alpha. El propio autor advierte explícitamente que no debe emplearse en control en vivo, ajustes de protecciones ni decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-1.7B (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración usada en la evaluación del autor) |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_K_M (según la tabla de benchmarks del autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,9 GB); el modelo base fusionado se publica por separado en formato safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parámetros. El ajuste se realizó con LoRA de rango 16 (alpha 32, dropout 0,05) dirigido a las proyecciones de atención Q/K/V/O, en precisión BF16, con el optimizador AdamW a una tasa de aprendizaje de 0,0002, pérdida calculada solo sobre los tokens de completado (completion-only loss) y tamaño de lote efectivo de 16. El entrenamiento consumió 4.000 ejemplos sintéticos durante una época y 250 pasos de optimizador, ejecutados en una única RTX 4070 SUPER. El autor declara que no se emplearon registros de planta ni datos de clientes.

La innovación no reside en la arquitectura, sino en el objetivo de entrenamiento: forzar al modelo a extraer la lectura solicitada y a emitir `UNKNOWN` ante datos ausentes, evitando sustituciones silenciosas de magnitudes. La evaluación se hizo con el prompt de sistema industrial activado, modo de razonamiento desactivado (etiquetas think deshabilitadas en la API de chat con `think: false`), temperatura 0 y una ventana de 16.384 tokens.

## Capacidades

- Generación de texto en inglés con formato conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Extracción de lecturas y magnitudes a partir de un contexto textual, devolviendo `UNKNOWN` cuando el dato no está disponible.
- Seguimiento de instrucciones de sistema específicas del dominio industrial (prompt de sistema incluido en el script de benchmark del autor).
- Modo de razonamiento compatible con Qwen3 (etiquetas think), aunque la evaluación del autor se realizó con razonamiento desactivado; con razonamiento activado, la mejor configuración del modelo base alcanzó 35/54 y cuatro respuestas se truncaron por el límite de 768 tokens.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o agentes multi-paso: no disponibles.

## Casos de uso

- Extracción de lecturas de instrumentación en texto: el modelo recibe un bloque de contexto con valores de sensores y devuelve la magnitud solicitada; es el caso de uso para el que fue entrenado y donde muestra la mejora más clara frente al modelo base (41/54 frente a 26/54).
- Detección de datos ausentes en informes: al emitir `UNKNOWN` en lugar de inventar una cifra, resulta útil como filtro previo en pipelines de extracción donde una lectura inventada es peor que una ausencia declarada.
- Prototipado y evaluación local en GGUF: con Q8_0 se obtiene el mismo total que en F16 (41/54) y una velocidad de decodificación de 193,5 tokens/s frente a 125,4 tokens/s en F16, lo que lo hace adecuado para pruebas en una estación de trabajo con GPU de consumo.
- Generación de borradores de informes técnicos en inglés: puede redactar resúmenes estructurados a partir de lecturas proporcionadas, siempre que un humano revise las cifras.
- Benchmarking de cuantizaciones: el repo incluye un `Modelfile` para Ollama y un script `bench.py`, lo que permite reproducir la comparativa F16/Q8_0/Q4_K_M en local.
- Educación y demos sobre ajuste fino: sirve como ejemplo reproducible de LoRA de rango 16 sobre Qwen3-1.7B con 4.000 ejemplos sintéticos y 250 pasos, útil para ilustrar el coste real de un fine-tune pequeño.

## Benchmarks y rendimiento

Datos publicados por el autor: 54 prompts, prompt de sistema industrial activado, razonamiento desactivado, una ejecución greedy por configuración. Las puntuaciones provienen de un extractor automático de respuesta final, no de evaluación experta.

| Modelo | Aciertos parseados | Familias de tarea nuevas | Tokens/s de decodificación (mediana) |
|---|---:|---:|---:|
| Qwen3-1.7B F16 | 26/54 | 15/24 | 121,5 |
| Friday F16 | 41/54 | 20/24 | 125,4 |
| Friday Q8_0 | 41/54 | 20/24 | 193,5 |
| Friday Q4_K_M | 33/54 | 16/24 | 248,4 |

Notas del autor sobre estos resultados: Q8_0 iguala el total de F16 pero no respuesta por respuesta; falla los seis casos de decodificación de registros y resuelve solo dos de seis problemas de transformadores de corriente. Q4_K_M sustituyó una lectura de succión por una presión de descarga no informada en tres de seis pruebas sin razonamiento. Las 864 peticiones corresponden a 16 configuraciones de las mismas 54 preguntas, no a 864 preguntas independientes. El mejor ajuste con razonamiento activado alcanzó 35/54, con cuatro respuestas truncadas por el límite de 768 tokens.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,8 GB en Q4_K_M, 2,0 GB en Q8_0 y 3,5 GB en F16 para los pesos, más la caché KV correspondiente a 16.384 tokens de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q8_0; el autor entrenó en una RTX 4070 SUPER (12 GB) y la inferencia cabe holgadamente en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Cabe en GPU de consumo: sí, en todas las gamas medias y altas con al menos 4 GB de VRAM; también es viable en CPU con llama.cpp para Q4_K_M y Q8_0.
- Opciones de despliegue: Ollama (el repo incluye un `Modelfile`), llama.cpp y cualquier runtime compatible con GGUF; el autor menciona endpoints compatibles.
- Rendimiento: 125,4 tokens/s en F16, 193,5 tokens/s en Q8_0 y 248,4 tokens/s en Q4_K_M según la mediana medida por el autor en su entorno local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aciertos en el benchmark del autor | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Friday Industrial 1.7B (Q8_0) | 1,72 B | 16.384 | 41/54 | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Qwen3-1.7B (F16) | 1,72 B | no disponible en la información | 26/54 | Apache 2.0 | Hugging Face |
| Friday Industrial 1.7B (Q4_K_M) | 1,72 B | 16.384 | 33/54 | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita al modelo base y a las propias cuantizaciones del ajuste; no hay datos de otros modelos del mismo tamaño en la información disponible.

## Limitaciones y advertencias

- Es un baseline v0.1.0-alpha: el autor indica explícitamente que no es una calculadora de ingeniería validada.
- Prohibido para control en vivo, ajustes de protecciones y decisiones de seguridad.
- Riesgo de sustitución de magnitudes: en Q4_K_M se documentaron tres casos de seis en los que se devolvió una lectura de succión en lugar de una presión de descarga no informada.
- El parser de evaluación se refinó tras revisar las salidas del modelo base y se aplicó a todos los modelos, lo que introduce un sesgo de evaluación no ciego.
- Los resultados se basan en 54 prompts y 864 peticiones derivadas de 16 configuraciones, no en un conjunto de evaluación independiente y amplio.
- El modo de razonamiento con límite de 768 tokens truncó cuatro respuestas en la mejor configuración del modelo base.
- Limitado al inglés; no se declara soporte multilingüe.
- Publicado con 0 descargas y 0 likes en el momento de la consulta: no hay validación de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad del autor siguen siendo aplicables.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ArcReactorKC/Friday-Industrial-1.7B-GGUF
- Modelo fusionado: https://huggingface.co/ArcReactorKC/Friday-Industrial-1.7B
- Repositorio de código y benchmark: https://github.com/ArcReactorKC/Friday-Industrial
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
