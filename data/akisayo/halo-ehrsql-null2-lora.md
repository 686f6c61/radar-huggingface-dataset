# Akisayo/halo-ehrsql-null2-lora

## Resumen

Halo-ehrsql-null2-lora es un adaptador LoRA de PEFT desarrollado por Akisayo (equipo White Circle Halo, liderado por @SayokoAkiike) sobre el modelo base Qwen3-4B-Instruct-2507. Su proposito es la generacion de SQL sobre bases de datos SQLite en el dominio sanitario (text-to-SQL), con una particularidad clave: el modelo esta entrenado para abstenerse de responder cuando la pregunta no puede resolverse con el esquema disponible, en lugar de generar una consulta plausible pero incorrecta.

El adaptador se ha entrenado en el contexto de la competicion Halo (categoria ft-hf) y se distribuye como un checkpoint de desarrollo, concretamente el checkpoint 768 de una ejecucion con sobremuestreo de filas nulas (null-oversampled), no la version SFT simple anterior. El entrenamiento combina el conjunto de preguntas de entrenamiento de EHRSQL 2024 (tras eliminar solapamientos, con las filas nulas duplicadas) y las primeras 1.000 filas de UltraChat 200k.

Se trata de un artefacto de investigacion de pequeno tamano (0,1 GB de repositorio), pensado para evaluacion sobre datos publicos de demostracion y no para uso clinico. Su relevancia radica en el enfoque de "abstencion consciente" aplicado a text-to-SQL, un problema poco cubierto en adaptadores abiertos y critico en dominios donde una consulta mal generada puede tener consecuencias graves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 16 y alpha 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponible (el modelo base Qwen3 soporta multiples idiomas, pero el adaptador no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo con LoRA de rango 16 y alpha 32 mediante la herramienta Halo 1.3.0 sobre una unica GPU H200, con dos epocas, batch efectivo de 16, longitud maxima de secuencia de 4.096 y tasa de aprendizaje de 1e-4. El checkpoint publicado es el 768, correspondiente a la ejecucion con sobremuestreo de filas nulas.

Los datos de entrenamiento proceden de EHRSQL 2024 (commit f9e1aa02160d39e3f8df52bf5c69c5cf2e472499), tras eliminar solapamientos y duplicar las filas nulas, resultando en 5.199 filas, mas las primeras 1.000 filas de train_sft de UltraChat 200k (revision 8049631c405ae6576f93f445c6b8166f76f5505a). La receta de entrenamiento es ft_tool_use/configs/l_ehrsql_sft2null2.yaml y la generacion de datos ft_tool_use/make_ehrsql_sft.py. No se menciona RLHF ni DPO; el entrenamiento es SFT con LoRA. La innovacion destacable es el sobremuestreo explicito de filas nulas para ensenar al modelo a abstenerse.

## Capacidades

- Generacion de SQL para SQLite a partir de preguntas en lenguaje natural en el dominio sanitario (esquema tipo EHRSQL/MIMIC-IV Demo).
- Abstencion explicita: el modelo puede declinar generar una consulta cuando la pregunta no es respondible con el esquema, comportamiento reforzado por el sobremuestreo de filas nulas.
- Generacion de texto general heredada del base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la informacion del adaptador (el base Qwen3 lo soporta, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible para el adaptador.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el adaptador es solo de texto.

## Casos de uso

- Evaluacion de investigacion en text-to-SQL sanitario: el adaptador sirve para medir la tasa de abstencion y la exactitud de ejecucion sobre el conjunto de validacion de EHRSQL 2024, usando la politica de seis muestras con acuerdo de ejecucion descrita por el autor.
- Prototipado de asistentes de consulta sobre datos clinicos de demostracion: permite construir un pipeline que traduzca preguntas de analistas a SQL sobre la base publica MIMIC-IV Demo v2.2, con acceso de solo lectura y revision humana de cada consulta.
- Estudio de calibracion y abstenccion: util para investigar como un modelo pequeno decide no responder y que senales acompanan a esa decision, comparando con el base sin adaptador.
- Generacion de consultas en entornos de formacion: sirve para ensenar a estudiantes de informatica medica como se construyen consultas SQL sobre esquemas clinicos, con la salvaguarda de que el modelo puede abstenerse.
- Benchmarking de adaptadores LoRA en dominios especializados: referencia para comparar recetas de SFT con y sin sobremuestreo de nulos en tareas de text-to-SQL.
- Integracion en pipelines de evaluacion automatizada: el adaptador puede desplegarse con PEFT sobre el base para generar predicciones que luego se validan por ejecucion contra una base SQLite de prueba.

## Benchmarks y rendimiento

El autor reporta una evaluacion de desarrollo sobre los tres pares de evaluacion emparejados en H200 (semillas de inferencia 0, 1 y 2), con una politica fija de seis muestras y acuerdo de ejecucion aplicada tanto al base como al adaptador. La metrica RS(10) se calcula sobre la validacion completa y sobre un conjunto fijo B.

| Metrica | Base Qwen3-4B-Instruct-2507 | Adaptador null2 |
|---|---|---|
| RS(10) medio, validacion completa | -130,90 | 53,22 |
| RS(10) medio, conjunto fijo B | -117,61 | 53,24 |

El autor advierte que estos valores describen la politica y el adaptador conjuntamente y no la exactitud de una unica generacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 4B en bf16 requiere aproximadamente 8-9 GB; en cuantizacion de 4 bits, alrededor de 3-4 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia basta una GPU con al menos 8-10 GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) usando cuantizacion o bf16.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar y convertir el adaptador, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akisayo/halo-ehrsql-null2-lora | 4B (base) + LoRA | 4.096 (entrenamiento) | Text-to-SQL sanitario con abstenccion | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la informacion | Generacion general | Apache-2.0 | Hugging Face |
| Otros adaptadores EHRSQL publicos | variable | variable | Text-to-SQL sanitario | variable | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre EHRSQL 2024 y UltraChat 200k puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: el SQL generado puede ser incorrecto aunque sea ejecutable o aunque varias muestras coincidan; la abstenccion no elimina este riesgo.
- Limitaciones de contexto e idioma: la longitud de secuencia de entrenamiento es de 4.096 tokens y el adaptador no declara idiomas soportados.
- Restricciones de licencia: el adaptador y el base son Apache-2.0, pero el repositorio EHRSQL incluye terminos CC BY 4.0, la base MIMIC-IV Demo v2.2 esta sujeta a ODbL v1.0 y UltraChat 200k figura como MIT; deben conservarse las atribuciones y avisos aplicables.
- Uso previsto: exclusivamente investigacion sobre datos publicos de demostracion; no es un sistema de soporte a la decision clinica ni de diagnostico.
- Produccion: usar acceso de solo lectura a la base de datos, no emplear con registros reales de pacientes sin autorizacion y revision adecuadas, y auditar cada consulta en contextos de alto riesgo.
- El adaptador debe evaluarse junto con la politica de seis muestras; los valores de RS(10) no reflejan la exactitud de una generacion unica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akisayo/halo-ehrsql-null2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Datos de entrenamiento: https://huggingface.co/datasets/Akisayo/halo-ehrsql-null2-training-data
- Writeup: https://huggingface.co/spaces/Akisayo/halo-ehrsql-2026-writeup
- Repositorio EHRSQL 2024: https://github.com/glee4810/ehrsql-2024
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
