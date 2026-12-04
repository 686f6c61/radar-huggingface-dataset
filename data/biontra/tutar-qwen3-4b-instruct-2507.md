# Biontra/TUTAR-Qwen3-4B-Instruct-2507

## Resumen

TUTAR-Qwen3-4B-Instruct-2507 es un adaptador LoRA (PEFT) publicado por Biontra sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El adaptador especializa un asistente de texto para tres tareas concretas del ecosistema TUTAR Studio: consulta de resultados de benchmarks publicos, comparacion de modelos y sugerencias de control de video. El propio autor aclara que el adaptador no procesa entrada de video; solo genera texto y llamadas a herramientas que Studio valida despues.

El entrenamiento se realizo con QLoRA de 4 bits sobre el checkpoint cuantizado de Unsloth, con rango 16, alpha 16, learning rate 0.0002, dos epocas, longitud de secuencia 2048 y un total de 265 dialogos, de los cuales 29 dialogos etiquetados por humanos se reservaron para evaluacion. El adaptador ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, en turco e ingles.

Es relevante ahora como ejemplo de adaptacion ligera y de bajo coste (entrenamiento de 1.114 segundos en una Tesla T4) para tool calling acotado a un dominio. Sin embargo, la propia evaluacion del autor muestra que el ajuste mejoro el formato de las llamadas pero empeoro la seleccion de herramienta correcta frente al modelo base, lo que lo convierte en un caso de estudio sobre los limites del fine-tuning con pocos datos mas que en un adaptador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara numero de parametros (rango 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 2048 tokens; el contexto nativo depende del modelo base) |
| Tipos de cuantizacion | El adaptador se entreno sobre base bnb-4bit; no se declaran cuantizaciones del adaptador |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se hizo con QLoRA de 4 bits (Unsloth) sobre el checkpoint `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, con rango 16, alpha 16, learning rate 0.0002, dos epocas, batch size 1, acumulacion de gradientes 8, longitud de secuencia 2048 y semilla 42. El entrenamiento completo duro 1.114 segundos en una GPU Tesla T4.

El conjunto de datos consta de 265 dialogos orientados a tres funciones: consulta de resultados de benchmarks publicos, comparacion de modelos y sugerencias de control de video. No se documenta composicion detallada del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio ajuste LoRA. La evaluacion se realizo sobre 29 dialogos etiquetados por humanos, con 12 casos centrados en seleccion de herramienta y 42 comprobaciones de formato.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Tool calling / function calling acotado al dominio TUTAR: consulta de resultados de benchmarks, comparacion de modelos y sugerencias de control de video.
- Reduccion drastica de errores de formato en las llamadas a herramienta (de 13/42 en el modelo base a 1/42 tras el ajuste).
- Reduccion de llamadas innecesarias (de 3 a 1 en la evaluacion).
- No procesa entrada de video: solo sugiere acciones de control en texto.
- No se documentan capacidades de razonamiento multi-paso, agentes autonomos, vision, audio ni modo thinking mas alla de las que herede el modelo base.

## Casos de uso

- Consulta de resultados de benchmarks: el adaptador responde a preguntas sobre resultados publicos de TUTAR emitiendo una llamada a herramienta con el identificador del benchmark; Studio valida la llamada y devuelve los datos. Adecuado porque el formato de salida es muy consistente tras el ajuste.
- Comparacion de modelos: dado un par de modelos, el adaptador genera una llamada de comparacion que Studio resuelve contra su base de datos. Util en interfaces de exploracion de modelos donde el usuario pregunta en lenguaje natural.
- Sugerencia de control de video: el modelo propone acciones (por ejemplo, pausar, avanzar o seleccionar una seccion) en forma de llamadas a herramienta que el reproductor de Studio ejecuta tras validacion.
- Asistente interno de documentacion de benchmarks: integrado en un chat de soporte para desarrolladores que necesitan localizar cifras concretas sin navegar por tablas.
- Prototipo de evaluacion de tecnicas de fine-tuning: sirve como referencia reproducible de QLoRA con Unsloth en T4 para equipos que quieran medir el efecto del ajuste en tool calling con pocos datos.
- Filtro previo de intencion en pipelines de agentes: puede clasificar la peticion del usuario y emitir la llamada correspondiente antes de pasar a un modelo mayor, siempre con validacion posterior de argumentos.

## Benchmarks y rendimiento

Evaluacion retenida publicada por el autor (29 dialogos etiquetados por humanos):

| Metrica | Base | LoRA |
|---|---:|---:|
| Herramienta correcta | 9 / 12 | 6 / 12 |
| Herramienta y argumentos correctos | 7 / 12 | 5 / 12 |
| Errores de formato | 13 / 42 | 1 / 42 |
| Llamadas innecesarias | 3 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que estas cifras son especificas de la evaluacion archivada y no permiten inferir calidad en analisis de video.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base de 4B requiere aproximadamente 8-9 GB en FP16, unos 4-5 GB en cuantizacion de 4 bits y alrededor de 3 GB en 4 bits con overhead reducido.
- GPU recomendadas: cualquier GPU con al menos 8 GB para FP16; Tesla T4, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el modelo base; para servicio se puede usar vLLM o TGI fusionando el adaptador, o llama.cpp/Ollama tras convertir a GGUF. El entrenamiento se hizo con Unsloth.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato de rendimiento es el tiempo de entrenamiento (1.114 segundos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TUTAR-Qwen3-4B-Instruct-2507 (este) | 4B + LoRA r16 | No disponible | Tool calling acotado a TUTAR | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | Asistente general con tool calling | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de tool calling sobre Qwen3-4B | 4B + LoRA | Depende del base | Tool calling generico o de dominio | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste empeoro la seleccion de herramienta correcta frente al modelo base (6/12 frente a 9/12) y la combinacion herramienta-argumentos (5/12 frente a 7/12); debe validarse siempre la eleccion y los valores antes de usar la respuesta.
- El adaptador no procesa video; las puntuaciones no permiten inferir calidad en analisis de video.
- Entrenado con solo 265 dialogos, lo que limita la generalizacion fuera del dominio TUTAR.
- Idiomas limitados a turco e ingles; no se documenta comportamiento en castellano.
- Riesgo de alucinacion en cifras de benchmarks si Studio no valida la llamada contra su base de datos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el adaptador depende del modelo base, que se obtiene por separado.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Biontra/TUTAR-Qwen3-4B-Instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint de entrenamiento: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
