# Biontra/Llama-3.2-3B-TUTAR

## Resumen

TUTAR Studio LoRA es un adaptador de bajo rango (LoRA) publicado por Biontra sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. Su proposito es especializar un asistente de texto para tres tareas concretas del dominio TUTAR: consulta de resultados de benchmarks publicos, comparacion de modelos y sugerencias de control de video. El adaptador no procesa video; solo genera llamadas a herramientas que el entorno Studio valida contra datos de benchmark que el propio entorno aporta.

El entrenamiento se realizo con QLoRA de 4 bits en una unica GPU Tesla T4 durante 761 segundos, con rango 16, alpha 16, learning rate 0.0002, dos epocas y longitud de secuencia 2048 sobre 265 dialogos. El conjunto de evaluacion retenido consta de 29 dialogos etiquetados manualmente. Se trata, por tanto, de un adaptador muy pequeno y de dominio estrecho, no de un modelo generalista.

La relevancia de esta ficha es acotada: el adaptador mejora la precision de seleccion de herramienta respecto al modelo base en la evaluacion archivada (de 0/12 a 4/12 aciertos de herramienta y argumentos), pero introduce mas llamadas innecesarias (2 frente a 1) y en pruebas locales intento consultas invalidas sobre informacion oculta o no disponible. Es un ejemplo de adaptador de tool-use de bajo coste con rendimiento modesto, util solo dentro del ecosistema TUTAR y con validacion externa obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso secuencia de 2048) |
| Tipos de cuantizacion | el adaptador se entreno sobre checkpoint bnb-4bit; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento se realizo con Unsloth en QLoRA de 4 bits sobre una Tesla T4, con learning rate 0.0002, dos epocas, longitud de secuencia 2048, batch size 1 y acumulacion de gradientes 8, semilla 42. El conjunto de entrenamiento consta de 265 dialogos orientados a tool-use en el dominio TUTAR; el conjunto de evaluacion retenido tiene 29 dialogos etiquetados manualmente.

No se documentan datos sobre volumen de tokens, composicion del dataset, ni fases de RLHF o DPO. La innovacion tecnica es la especializacion mediante PEFT de bajo coste (761 segundos de entrenamiento) para un dominio de herramientas muy concreto, con validacion de las llamadas por parte del entorno Studio. No se mencionan tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (heredada del modelo base Llama 3.2 3B Instruct).
- Tool calling / function calling orientado a consulta de resultados de benchmarks publicos TUTAR.
- Comparacion de modelos dentro del dominio TUTAR.
- Sugerencias de control de video (generacion de llamadas, no analisis de video).
- Soporte multilingue limitado a turco e ingles.
- No dispone de vision ni audio: el adaptador no acepta entrada de video.
- No se documentan capacidades de razonamiento multi-paso ni modo thinking.

## Casos de uso

- Consulta de resultados de benchmark en el ecosistema TUTAR: el adaptador genera llamadas de herramienta para recuperar metricas publicas, que Studio valida contra su base de datos antes de responder.
- Comparacion de modelos dentro de TUTAR: dado un par de modelos, el adaptador emite la llamada de comparacion y el entorno devuelve las metricas; adecuado porque el dominio esta acotado y las herramientas estan predefinidas.
- Sugerencia de control de video en Studio: el adaptador propone acciones de control (no analiza el video) que el entorno ejecuta tras validacion.
- Asistente de consola para desarrolladores TUTAR: responde consultas sobre resultados archivados usando tool calling, con la ventaja de que el entorno filtra llamadas invalidas.
- Prototipo de agente de tool-use de bajo coste: sirve como referencia para evaluar el salto de 0/12 a 4/12 en acierto de herramienta respecto al base en un dominio estrecho.
- Base para experimentos de PEFT: el adaptador y su receta (r=16, alpha=16, QLoRA 4-bit, T4) son reproducibles y utiles como punto de partida para otros dominios de herramientas.
- Filtrado previo en pipelines de evaluacion: puede usarse para generar candidatos de llamada que un validador posterior acepta o rechaza, dado que el propio autor advierte de llamadas innecesarias e invalidas.

## Benchmarks y rendimiento

Evaluacion retenida publicada por el autor (29 dialogos etiquetados manualmente; 12 casos de herramienta):

| Metrica | Base | LoRA |
|---|---:|---:|
| Herramienta correcta | 0 / 12 | 4 / 12 |
| Herramienta y argumentos correctos | 0 / 12 | 4 / 12 |
| Errores de formato | 4 / 42 | 3 / 42 |
| Llamadas innecesarias | 1 | 2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son especificas de la evaluacion archivada y, segun el autor, no permiten inferir calidad de analisis de video.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB (tamano del repositorio); requiere cargar el modelo base Llama 3.2 3B Instruct por separado.
- VRAM estimada para inferencia del base en 4 bits: alrededor de 2-3 GB, mas overhead de contexto; en FP16, en torno a 6-7 GB.
- GPU recomendadas: el entrenamiento se hizo en una Tesla T4; para inferencia cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en A100/H100 para despliegues concurrentes.
- Despliegue: PEFT con transformers, vLLM con soporte LoRA, TGI o llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool-use | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Biontra/Llama-3.2-3B-TUTAR (este) | 3B (base) + LoRA r=16 | no disponible | Especializado en TUTAR; 4/12 aciertos en evaluacion propia | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k (segun model card oficial) | Generico; 0/12 en la evaluacion del autor | llama3.2 | Hugging Face |
| Adaptadores LoRA de tool-use genericos | variable | depende del base | Generico, sin validacion de dominio | variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otros adaptadores en la informacion proporcionada; la comparativa se limita al modelo base y a la categoria de adaptadores LoRA de tool-use.

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador emite mas llamadas innecesarias que el base (2 frente a 1) y que en pruebas locales intento consultas invalidas sobre informacion oculta o no disponible.
- Precision baja en terminos absolutos: 4/12 aciertos de herramienta y argumentos en la evaluacion retenida.
- Las metricas son especificas de la evaluacion archivada y no permiten inferir calidad en analisis de video ni en otros dominios.
- No procesa video; solo sugiere llamadas de control que Studio valida.
- Cobertura linguistica limitada a turco e ingles.
- Riesgo de alucinacion en valores de herramientas y argumentos; es obligatorio validar herramienta y valores antes de usar la respuesta.
- Licencia Llama 3.2 Community License: uso comercial sujeto a sus terminos y a las restricciones de la licencia de Meta.
- El repositorio solo contiene el adaptador; el modelo base, tokenizer y runtime se obtienen por separado.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta; madurez y soporte comunitario nulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Biontra/Llama-3.2-3B-TUTAR
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Checkpoint de entrenamiento: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
