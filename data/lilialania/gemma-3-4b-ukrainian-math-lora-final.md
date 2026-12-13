# lilialania/gemma-3-4b-ukrainian-math-lora-final

## Resumen

El modelo `lilialania/gemma-3-4b-ukrainian-math-lora-final` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `google/gemma-3-4b-it`, desarrollado por el usuario lilialania. Su proposito es resolver problemas de matematicas escolares de quinto grado en ucraniano, un nicho muy concreto que no cubren bien los modelos generalistas en ese idioma. El adaptador se entrena mediante destilacion de conocimiento de un profesor (`Qwen/Qwen3-4B` en modo no-thinking) sobre un conjunto de 1220 problemas, de los que se aceptaron 1169 soluciones y se retuvieron 1166 ejemplos finales de entrenamiento.

La relevancia del modelo es acotada: no es un modelo de proposito general, sino una pieza dentro de un pipeline de evaluacion competitiva (Kaggle). El adaptador por si solo alcanza un 93,46% de acierto en validacion y un 94,007% en la leaderboard publica de Kaggle, mientras que el pipeline completo con ensemble llega al 95,505%. Es, por tanto, un ejemplo de especializacion mediante LoRA sobre un modelo pequeno de 4B parametros para una tarea de razonamiento matematico en un idioma de recursos limitados.

Conviene subrayar que el repositorio solo contiene los pesos del adaptador (0,1 GB), no el modelo base, que debe descargarse por separado desde Google. La licencia del adaptador no esta declarada, aunque se indica que aplican los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Gemma 3 4B IT) |
| Parametros totales | No disponible (el adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Gemma 3 4B IT) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con computo FP32 (segun indicaciones de uso) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible (aplican terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre `google/gemma-3-4b-it` (revision `093f9f388b31de276ce2de164bdc2081324b9767`), aplicando cuantizacion 4-bit NF4 y computo en FP32. La estrategia de entrenamiento es destilacion de conocimiento: se genera un profesor `Qwen/Qwen3-4B` en modo no-thinking, se filtran sus soluciones por coincidencia exacta con la respuesta canonica y se conservan 1166 ejemplos de 1220 problemas originales. El split de validacion consta de 306 problemas, ninguno usado para el ajuste de pesos.

El autor advierte explicitamente de que la coincidencia de la respuesta final no garantiza un razonamiento intermedio correcto, una limitacion relevante en destilacion para matematicas. El adaptador se evalua con prompting de 3 ejemplos (3-shot CoT) seleccionados por similitud, y el pipeline completo incorpora tecnicas adicionales como PAL (Program-Aided Language) y un ensemble con consenso protegido (guarded consensus), que elevan el resultado hasta el 95,505% en la leaderboard publica.

## Capacidades

- Resolucion de problemas de matematicas escolares de quinto grado en ucraniano.
- Generacion de cadenas de razonamiento (CoT) para justificar la respuesta.
- Funcionamiento con prompting few-shot (3-shot) seleccionado por similitud.
- Integracion en pipelines con PAL (generacion y ejecucion de codigo auxiliar) y ensembles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ucraniano segun los metadatos del modelo.

## Casos de uso

- Evaluacion academica automatizada: el adaptador puede corregir o resolver ejercicios de matematicas de quinto grado en ucraniano, con un acierto validado del 93,46%, adecuado para sistemas de tutorizacion escolar.
- Generacion de material didactico: producir soluciones paso a paso en ucraniano para bancos de ejercicios, usando el modo CoT para explicar el razonamiento.
- Investigacion en destilacion de conocimiento: sirve como caso de estudio reproducible de como destilar un profesor mayor (Qwen3-4B) en un adaptador LoRA sobre un modelo pequeno para un idioma de bajos recursos.
- Baseline para competiciones de razonamiento matematico: el pipeline documentado (LoRA + PAL + ensemble) es una referencia concreta para equipos que participen en retos tipo Kaggle.
- Filtrado y validacion de datasets: el criterio de coincidencia canonica usado en el entrenamiento puede reutilizarse para limpiar corpus de problemas matematicos en ucraniano.
- Despliegue ligero en entornos con poca VRAM: al ser un adaptador sobre un base de 4B cuantizado en 4-bit, puede ejecutarse en GPUs de consumo, lo que facilita prototipos educativos locales.

## Benchmarks y rendimiento

| Metodo | Validacion | Kaggle publica |
|---|---:|---:|
| Gemma base con few-shot CoT | 90,85% | 90,168% |
| QLoRA inicial (573 ejemplos) | 90,52% | - |
| QLoRA final (1166 ejemplos) | 93,46% | 94,007% |
| QLoRA con seleccion adaptativa + PAL | 94,44% | 94,288% |
| Ensemble con consenso protegido | 95,42% | 95,505% |

El adaptador por si solo obtiene 286/306 en validacion con 3-shot CoT por similitud. El 95,505% corresponde al pipeline completo de ensemble, no al adaptador aislado. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,1 GB; el modelo base Gemma 3 4B IT debe descargarse aparte.
- VRAM estimada para inferencia en 4-bit NF4: en torno a 3-4 GB para los pesos del base, mas overhead de contexto y activaciones (no confirmado en la informacion disponible).
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; tambien en A100/H100 para despliegues de mayor volumen.
- Opciones de despliegue: PEFT + Transformers (metodo documentado por el autor), y potencialmente vLLM o TGI con soporte de adaptadores LoRA (no confirmado para este adaptador concreto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-ukrainian-math-lora-final | 4B (base) + LoRA | No disponible | Matematicas escolares en ucraniano, destilacion | No disponible | Hugging Face |
| google/gemma-3-4b-it | 4B | No disponible | Proposito general, multilingue | Gemma Terms | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible | Proposito general, razonamiento | No disponible en la informacion | Hugging Face |

La comparacion cuantitativa con alternativas especializadas en matematicas en ucraniano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para matematicas escolares en ucraniano; su uso fuera de ese dominio no esta validado.
- Puede producir respuestas incorrectas, segun reconoce el autor.
- La destilacion por coincidencia de respuesta final no garantiza razonamiento intermedio correcto.
- La seleccion repetida de estrategias sobre validacion puede introducir sesgo de seleccion.
- El rendimiento en la leaderboard privada de Kaggle no se conoce.
- La licencia del adaptador no esta declarada; aplican los terminos y la licencia del modelo base Gemma, con posibles restricciones para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- El pipeline de mayor rendimiento (95,505%) requiere PAL y ensemble, no solo el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/lilialania/gemma-3-4b-ukrainian-math-lora-final
- Repositorio del proyecto: https://github.com/LiliAlania/Ukrainian-School-Math-with-Small-LLMs
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
