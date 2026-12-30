# apiraj/job-ad-extractor-lora

## Resumen

El modelo `apiraj/job-ad-extractor-lora` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` que convierte anuncios de empleo en JSON estructurado con campos como habilidades (skills), salario, tipo de contrato e idiomas. Lo desarrolla el usuario de Hugging Face `apiraj` y se publica bajo licencia Apache 2.0 en formato PEFT/safetensors.

Su relevancia practica radica en que demuestra un caso de ajuste fino muy especializado (extraccion de informacion estructurada) sobre un modelo pequeno de 1.5B parametros, con un salto de F1 de 71.4% a 98.0% respecto al modelo base sin ajustar segun la propia model card. El adaptador esta disenado para ingles y frances, con el dataset sintetico `apiraj/job-ads-to-json`, y su tamano de repo es de aproximadamente 0.1 GB, lo que lo hace ligero y desplidable.

El modelo esta orientado a pipelines de extraccion de ofertas laborales y comparado en la model card con un modelo grande (`openai/gpt-oss-120b`), resultando en un coste por 1.000 anuncios de 0.059 USD frente a 0.228 USD del modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (modelo base de 1.5B; parametros del adaptador no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros. El adaptador se distribuye como pesos safetensors y requiere cargar el modelo base junto con el adaptador para la inferencia.

El autor indica que el entrenamiento se realizo sobre el dataset `apiraj/job-ads-to-json` y que el modelo se entreno exclusivamente con anuncios sinteticos. La model card no detalla el numero de tokens, el regimen de hiperparametros, si se uso DPO/RLHF ni tecnicas adicionales como decodificacion especulativa. El repo completo ocupa aproximadamente 0.1 GB.

## Capacidades

- Extraccion de informacion estructurada: convierte anuncios de empleo en JSON con campos de habilidades, salario, contrato e idiomas.
- Generacion de JSON valido: segun la model card, la tasa de JSON valido es del 100% tanto en el modelo base como en el ajustado.
- Razonamiento y generacion de texto heredados del modelo base Qwen2.5-1.5B-Instruct.
- Soporte multilingue limitado a ingles y frances.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se menciona un modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Extraccion masiva de ofertas laborales: el adaptador convierte anuncios en JSON con salario, habilidades, idioma y tipo de contrato en aproximadamente 0.51 segundos por anuncio, segun la model card, lo que lo hace util para procesar lotes de vacantes en plataformas de empleo.
- Alimentacion de motores de busqueda laboral: los campos JSON (skills, salary, languages) permiten indexar ofertas en bases de datos estructuradas con un esquema consistente, reduciendo el trabajo de limpieza posterior.
- Analisis de mercado salarial: al extraer salarios en euros de forma estructurada, se pueden agregar ofertas por region y sector para estudios comparativos, con la advertencia de que el modelo se entreno con anuncios sinteticos.
- Integracion en pipelines de scraping: el adaptador se puede ejecutar sobre el modelo base en un pipeline que descarga anuncios y produce registros JSON, con un coste estimado de 0.059 USD por 1.000 anuncios segun la model card.
- Prototipado de clasificacion de contratos: la extraccion del tipo de contrato facilita el filtrado previo en aplicaciones de reclutamiento o portales de empleo, aunque la model card reporta un 66.7% de acierto en "contract right".
- Investigacion sobre ajuste fino de modelos pequenos: el repositorio asociado compara un modelo de 1.5B ajustado con un modelo de 120B, sirviendo como referencia reproducible para experimentos de extraccion de informacion con LoRA.
- Normalizacion multilingue en ingles y frances: el modelo cubre anuncios en ambos idiomas, util para plataformas con ofertas en esos dos idiomas.

## Benchmarks y rendimiento

Resultados reportados en la model card (F1 y otras metricas) para anuncios sinteticos:

| Metrica | Qwen2.5-1.5B-Instruct sin ajustar | Adaptador LoRA (este modelo) | openai/gpt-oss-120b |
|---|---|---|---|
| F1, todos los hechos | 71.4% | 98.0% | 100.0% |
| Rango 95% | 57.1% - 88.9% | 94.1% - 100.0% | 100.0% - 100.0% |
| F1, anuncios sinteticos | 71.4% | 98.0% | 100.0% |
| Skills F1 | 63.2% | 100.0% | 100.0% |
| Languages F1 | 88.9% | 100.0% | 100.0% |
| Salario totalmente correcto | 33.3% | 100.0% | 100.0% |
| Contrato correcto | 66.7% | 66.7% | 100.0% |
| Anuncio completo correcto | 0.0% | 66.7% | 100.0% |
| JSON valido | 100.0% | 100.0% | 100.0% |
| Segundos por anuncio | 0.49 | 0.51 | 0.36 |
| Coste por 1.000 anuncios | 0.057 USD | 0.059 USD | 0.228 USD |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 1.5B parametros, cabe en GPU de consumo, aunque la cifra concreta no esta en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: si, al ser un modelo base de 1.5B parametros con un adaptador de 0.1 GB, es viable en GPU de consumo; no se especifica el modelo exacto.
- Opciones de despliegue: la libreria indicada es PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 0.51 segundos por anuncio segun la model card (0.49 segundos sin ajustar, 0.36 segundos para el modelo grande).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 todos los hechos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apiraj/job-ad-extractor-lora | Base 1.5B + LoRA | No disponible | 98.0% | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (sin ajustar) | 1.5B | No disponible | 71.4% | No disponible en la informacion | Hugging Face |
| openai/gpt-oss-120b | 120B | No disponible | 100.0% | No disponible en la informacion | No disponible en la informacion |

La comparativa de la model card muestra que el adaptador iguala o supera al modelo base en todas las metricas de extraccion y se acerca al modelo de 120B con un coste por 1.000 anuncios de 0.059 USD frente a 0.228 USD.

## Limitaciones y advertencias

- Entrenado exclusivamente con anuncios sinteticos: el propio autor advierte que la calidad sera menor en anuncios reales.
- Idiomas limitados a ingles y frances; no se garantiza rendimiento en otros idiomas.
- Salarios restringidos a euros.
- El autor indica explicitamente que no debe usarse para tomar decisiones sobre candidatos.
- Acierto en tipo de contrato de solo 66.7% y anuncio completo correcto en 66.7%, segun la model card.
- No se documentan sesgos conocidos ni evaluaciones formales de alucinacion en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-1.5B-Instruct, cuya licencia no se detalla en la informacion proporcionada.
- Requiere cargar el modelo base junto con el adaptador PEFT; no es un modelo autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/apiraj/job-ad-extractor-lora
- Dataset: https://huggingface.co/datasets/apiraj/job-ads-to-json
- Codigo y metodo: https://github.com/apira-j/small-model-vs-big-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
