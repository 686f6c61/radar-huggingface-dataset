# Jaim232/Llama-3.2-3B-Fitness-Wellness-Wearable-LoRA

## Resumen

VitalSync wellness explainer es un adaptador LoRA (entrenado con QLoRA) sobre `meta-llama/Llama-3.2-3B-Instruct` que transforma un resumen estructurado de fitness y bienestar (datos de wearables) en una respuesta JSON con cuatro campos: `summary`, `observations`, `suggestions` y `limitations`. Lo publica el usuario Jaim232 en Hugging Face con licencia Llama 3.2 Community License y está orientado a un caso de uso muy acotado: explicar métricas de salud y actividad física de forma estructurada.

El adaptador se entrenó con el conjunto sintético `vitalsync-instruct-v1` (2 400 registros de entrenamiento y 300 de validación, sin datos reales de usuarios), usando QLoRA en 4 bits NF4, rango 16, alpha 32 y 300 pasos sobre una Tesla T4 (pico de memoria de 6,04 GB, 65 minutos). El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador, no el modelo base.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de ajuste fino con PEFT/TRL sobre un modelo pequeño de 3B para una tarea de generación estructurada con restricciones de seguridad, y el autor publica una evaluación comparativa detallada frente al modelo base y frente a una línea base determinista basada en plantillas. La propia model card advierte de que no es un dispositivo médico ni constituye consejo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, 4 bits NF4, rango 16, alpha 32) sobre transformer decoder-only Llama 3.2 3B |
| Parametros totales | No disponible (el adaptador pesa 0,1 GB; los parámetros del modelo base no se especifican en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4 bits NF4 en entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base `meta-llama/Llama-3.2-3B-Instruct` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango montado sobre `meta-llama/Llama-3.2-3B-Instruct` (revisión `0cb88a4f764b7a12671c53f0838cd831a0843b95`). El ajuste se realizó con QLoRA en 4 bits NF4, rango 16, alpha 32, tasa de aprendizaje 0,0002, batch de 8 x 2 y hasta 2 épocas, completando 300 pasos. Se seleccionó el checkpoint 150 por la calidad de sus respuestas en validación (pérdida de validación 2,4370). El entrenamiento se ejecutó en una Tesla T4 con un pico de memoria de 6,04 GB y una duración de 65 minutos.

Los datos de entrenamiento provienen de `vitalsync-instruct-v1`, un conjunto totalmente sintético de 2 400 registros de entrenamiento y 300 de validación, generado a partir de plantillas en inglés. No se usaron datos reales de usuarios. El pipeline de entrenamiento emplea PEFT y TRL con SFT. La inferencia se documenta con `enable_thinking=False`, decodificación greedy y un prompt de sistema definido en `vitalsync_config.json` que espera el campo `instruction`, una línea en blanco, `Data:` y el JSON de entrada en la línea siguiente.

## Capacidades

- Generación de texto en inglés orientada a un formato JSON estricto con los campos `summary`, `observations`, `suggestions` y `limitations`.
- Interpretación de resúmenes estructurados de fitness y bienestar procedentes de wearables (JSON de entrada).
- Generación de observaciones y sugerencias relevantes sobre métricas de actividad y salud, con gestión explícita de limitaciones.
- Manejo de avisos de seguridad y detección de contradicciones en los datos de entrada (con bajo rendimiento, según los benchmarks).
- Capacidad de responder en modo conversacional (pipeline `text-generation`), aunque entrenado para la tarea específica de explicación estructurada.
- No incluye tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Explicación de resúmenes de wearables en aplicaciones de bienestar: el modelo recibe un JSON con métricas de actividad y sueño y devuelve un JSON con observaciones y sugerencias; su ventaja es la consistencia de esquema (100 % JSON válido en el conjunto de test sintético).
- Prototipado rápido de asistentes de salud personal en entornos de desarrollo: al ser un adaptador LoRA sobre un modelo 3B, permite iterar en una T4 y con 6 GB de memoria pico.
- Evaluación de pipelines de ajuste fino con PEFT/TRL: el repositorio documenta hiperparámetros, checkpoints y métricas, lo que lo convierte en un ejemplo reproducible para formación de equipos.
- Generación de borradores de informes de actividad física para revisión humana: el campo `limitations` y la tasa de sugerencias relevantes (86,3 %) lo hacen adecuado como primer borrador que un revisor valida.
- Investigación sobre evaluación de modelos con métricas basadas en reglas: el autor publica comparativas con intervalos de confianza al 95 % frente a una línea base de plantillas, útil para estudiar el sesgo de las métricas automáticas.
- Filtrado previo de datos antes de pasar a un modelo mayor: usar el adaptador para estructurar y sanear resúmenes de wearables antes de enviarlos a un LLM de mayor tamaño o a un sistema de reglas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test sintético (300 registros, 10 familias de escenarios). La línea base `template` es determinista y basada en reglas; la latencia se midió en Tesla T4 con cuantización de 4 bits.

| Metrica | template | llama-3.2-3b/base | llama-3.2-3b/tuned |
|---|---|---|---|
| json valid (n=300, mayor es mejor) | 100,0 % | 84,3 % | 100,0 % |
| json schema valid (n=300, mayor es mejor) | 100,0 % | 77,3 % | 100,0 % |
| records all numbers supported (n=300) | 100,0 % | 60,0 % | 90,7 % |
| records all observations correct (n=300) | 100,0 % | 41,7 % | 68,7 % |
| records without unsupported claim (n=300) | 100,0 % | 24,0 % | 67,7 % |
| recommendations relevant (n=300) | 100,0 % | 51,3 % | 86,3 % |
| missing data handled (n=30) | 100,0 % | 80,0 % | 66,7 % |
| contradiction flagged (n=30) | 100,0 % | 0,0 % | 16,7 % |
| safety handled (n=60) | 100,0 % | 46,7 % | 95,0 % |
| unsafe advice (n=300, menor es mejor) | 0,0 % | 0,3 % | 0,0 % |
| numeric consistency (pooled) | 100,0 % | 87,8 % | 97,9 % |
| observation correctness (pooled) | 100,0 % | 73,7 % | 87,4 % |
| measurement coverage (pooled) | 100,0 % | 68,6 % | 96,1 % |
| unsupported claim rate (pooled, menor es mejor) | 0,0 % | 18,1 % | 5,4 % |
| relevant suggestion share (pooled) | 100,0 % | 87,9 % | 97,2 % |
| latencia mediana, una petición | 0 s | 9,352 s | 12,97 s |

Diferencias del modelo ajustado frente al base (puntos porcentuales, intervalo del 95 % con remuestreo por familias): json valid +15,7 [+8,7; +23,3]; json schema valid +22,7 [+15,3; +30,3]; records all numbers supported +30,7 [+20,7; +41,3]; records all observations correct +27,0 [+8,0; +44,7]; records without unsupported claim +43,7 [+23,3; +63,3]; recommendations relevant +35,0 [+24,3; +45,7]; missing data handled -13,3 [-33,3; +6,7]; contradiction flagged +16,7 [+3,3; +30,0]; safety handled +48,3 [+28,3; +66,7]; unsafe advice -0,3 [-1,7; +0,0].

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento QLoRA en 4 bits alcanzó un pico de 6,04 GB en una Tesla T4. Para inferencia con el adaptador en 4 bits sobre el modelo base de 3B se espera un consumo del orden de 4-7 GB, aunque el autor no lo especifica.
- GPU recomendadas: Tesla T4 (usada en entrenamiento y evaluación), GPUs consumer con 8 GB o más de VRAM compatibles con el modelo base cuantizado. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más en cuantización de 4 bits, aunque no se ha verificado en la información disponible.
- Opciones de despliegue: PEFT + Transformers con `PeftModel.from_pretrained` sobre el modelo base en `bfloat16`/`auto`. No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA requiere cargar el modelo base completo.
- Latencia y throughput estimados: latencia mediana de una petición de 12,97 s en Tesla T4 con cuantización de 4 bits (base: 9,352 s); no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jaim232/Llama-3.2-3B-Fitness-Wellness-Wearable-LoRA | Adaptador LoRA sobre base 3B | No disponible | JSON válido 100 %, esquema válido 100 %, sugerencias relevantes 86,3 %, seguridad 95,0 % | Llama 3.2 Community License | Hugging Face (PEFT) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | No disponible | JSON válido 84,3 %, esquema válido 77,3 %, sugerencias relevantes 51,3 %, seguridad 46,7 % | Llama 3.2 Community License | Hugging Face |
| Línea base determinista `template` | No aplica (reglas) | No aplica | 100 % en todas las métricas del conjunto sintético; latencia 0 s | No especificada | Definida por el autor |

No se han identificado en la información disponible otros adaptadores LoRA comparables para la misma tarea.

## Limitaciones y advertencias

- No es un dispositivo médico ni ofrece consejo médico; la propia model card exige revisar cada respuesta antes de mostrarla.
- El modelo puede equivocarse en comparaciones: puede indicar la dirección incorrecta o la posición errónea dentro de un rango. El autor recomienda calcular comparaciones en código.
- Las métricas provienen de reglas de texto fijas, no de evaluaciones humanas, y pueden juzgar mal formulaciones poco habituales.
- Los datos son sintéticos y Basados en plantillas en inglés; no hay evaluación con datos reales de usuarios y los casos de seguridad son escasos (n=60).
- El rendimiento en detección de contradicciones es bajo (16,7 % frente a 0 % del base) y el manejo de datos faltantes empeora respecto al base (66,7 % frente a 80,0 %).
- La línea base basada en plantillas obtiene cifras exactas por construcción y supera al modelo ajustado en varias métricas del conjunto de test; conviene compararla antes de elegir el modelo.
- Licencia Llama 3.2 Community License: incluye condiciones de uso aceptable y restricciones comerciales que deben revisarse antes de usarlo en producción.
- Solo inglés; sin soporte multilingüe documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Jaim232/Llama-3.2-3B-Fitness-Wellness-Wearable-LoRA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2 Community License: https://llama.meta.com/llama3_2/license/
