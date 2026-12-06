# Henil1/gpt-oss-20b-medical-hindi-english-v1-GGUF

## Resumen

gpt-oss-20b-medical-hindi-english-v1-GGUF es la version cuantizada en formato GGUF (Q8_0) de un ajuste fino del modelo openai/gpt-oss-20b, un transformer con arquitectura Mixture-of-Experts de 20.914.757.184 parametros totales y aproximadamente 3.600 millones activos por token. El autor, Henil1, fusiono un adaptador LoRA entrenado para responder preguntas medicas de opcion multiple en hindi e ingles sobre el modelo base de OpenAI, y posteriormente convirtio el modelo fusionado a GGUF para su uso con llama.cpp. El resultado es un unico archivo de 22,26 GB que constituye el modelo completo, no solo el adaptador.

El modelo esta disenado especificamente para tareas de evaluacion medica tipo MedMCQA en dos idiomas: hindi e ingles. Su proposito es acercar el rendimiento del modelo base en preguntas medicas en hindi, un idioma con menor representacion en los corpus de entrenamiento habituales, y mejorar ligeramente la precision en ingles. No obstante, el propio autor advierte que se trata de un modelo de investigacion y educacion, no de un dispositivo medico, y que la tasa de error es elevada: un 48,5% en hindi y un 41,5% en ingles sobre el benchmark empleado.

La relevancia de esta ficha reside en que documenta un caso de ajuste fino bilingue de bajo coste sobre un modelo MoE abierto, con resultados medidos de forma transparente y con limitaciones explicitas. La licencia Apache-2.0 heredada del modelo base permite uso comercial, aunque las advertencias del autor desaconsejan cualquier aplicacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 20.914.757.184 (aprox. 21B) |
| Parametros activos | Aprox. 3.6B por token |
| Longitud de contexto | No disponible (la configuracion de prueba usa 4096 tokens) |
| Tipos de cuantizacion | Q8_0 (unica disponible) |
| Idiomas soportados | Hindi (hi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico Q8_0 de 22,26 GB) |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer con capas Mixture-of-Experts: de los aproximadamente 21.000 millones de parametros totales, solo unos 3.600 millones se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre este base, el autor entreno un adaptador LoRA orientado a preguntas medicas de opcion multiple en hindi e ingles, que posteriormente se fusiono en los pesos del modelo base. El resultado fusionado se convirtio a GGUF mediante el script `convert_hf_to_gguf.py` de llama.cpp con `--outtype q8_0`.

El entrenamiento se realizo sobre datos medicos en ambos idiomas; segun la model card, los datos en hindi fueron traducidos automaticamente y no fueron revisados por profesionales medicos, lo que constituye una limitacion importante de calidad. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que no genero una version en el formato nativo de 4 bits (MXFP4) del modelo gpt-oss porque, segun advirtio Unsloth, solo se conservaria aproximadamente el 18% de la actualizacion del LoRA, por lo que la unica cuantizacion publicada es Q8_0.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple en hindi e ingles, en el formato de examen medico MedMCQA.
- Razonamiento en modo "thinking" con etiquetas think, segun la plantilla de chat del modelo base (aunque el autor solo valido el scoring del siguiente token, no la generacion larga).
- Soporte de conversacion multi-turno mediante la plantilla de chat del tokenizer (chat template) del modelo base.
- Capacidad multilingue limitada a hindi e ingles para la tarea ajustada.
- Formato de respuesta controlado: la prediccion se extrae como la opcion (A, B, C o D) con mayor log-probabilidad del siguiente token tras la linea "Correct answer:" o "सही उत्तर:".
- No se documenta soporte especifico de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Evaluacion academica de modelos medicos bilingues: el modelo sirve como referencia para medir la mejora de un ajuste fino LoRA sobre el base en hindi e ingles usando MedMCQA-Indic, con el protocolo de scoring del siguiente token descrito por el autor.
- Investigacion sobre cuantizacion GGUF: permite estudiar como afecta la conversion a Q8_0 al rendimiento en tareas de opcion multiple, comparando con el base GGUF no publicado.
- Generacion de preguntas de practica para estudiantes de medicina: el modelo puede producir explicaciones y respuestas en hindi e ingles, siempre que se valide el contenido por un profesional.
- Prototipado de asistentes de educacion medica en entornos de bajo recursos: al ejecutarse con llama.cpp en GPUs consumer o en la nube economica (2x T4), es adecuado para experimentos sin infraestructura dedicada.
- Analisis de brechas linguisticas: util para estudiar el comportamiento de modelos MoE abiertos en hindi frente a ingles en dominios especializados.
- Base para nuevos ajustes finos: al estar en GGUF y con licencia Apache-2.0, puede servir como punto de partida para experimentos de destilacion o ajuste adicional en otros dominios medicos.
- Docencia sobre pipelines de cuantizacion: el repositorio documenta el flujo completo (LoRA, fusion, conversion a GGUF, servidor llama.cpp) y es util como ejemplo reproducible.

## Benchmarks y rendimiento

Resultados de precision en respuesta directa sobre MedMCQA-Indic (split test, configuraciones `hi` y `en`, mezcladas con semilla 0, primeras 400 preguntas por idioma). Base y ajustado se evaluaron sobre las mismas preguntas:

| Idioma | gpt-oss-20b (base) GGUF | Este GGUF | Cambio |
|---|---|---|---|
| Hindi | 49,75% | 51,50% | +1,75 puntos (7 preguntas) |
| Ingles | 56,25% | 58,50% | +2,25 puntos (9 preguntas) |

Notas del autor: el base GGUF se convirtio desde unsloth/gpt-oss-20b (revision 30061408d1b88e5da5a2ca4583adc4ee93028781) con `convert_hf_to_gguf.py --outtype q8_0` (12,11 GB) y no esta publicado. El runtime fue `llama-server` compilado con CUDA sobre 2x T4 de Kaggle, todas las capas en GPU y flash attention desactivado. El scoring usa los ids de token y la log-probabilidad del siguiente token. Estos resultados no son comparables con la primera tabla de la pagina principal del modelo, que usa otro runtime (Unsloth) y otra cuantizacion del base.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 22,26 GB, por lo que se necesita al menos esa cantidad de memoria para cargar todas las capas en GPU. El autor indica que el archivo es mayor que la memoria de una sola T4 y que las pruebas se ejecutaron con todas las capas en GPU sobre 2x T4.
- GPU recomendadas: 2x Tesla T4 (16 GB cada una) para el setup validado; una A100 de 40 GB o 80 GB, o una H100, permiten cargar el modelo completo en una sola GPU con holgura. En consumer, una RTX 4090 (24 GB) podria alojar el archivo Q8_0 al limite, aunque no esta verificado por el autor.
- Cabe en consumer GPU: solo en modelos con 24 GB o mas de VRAM (RTX 4090, RTX 3090), y con riesgo de quedarse justo de memoria. En GPUs de 16 GB o menos seria necesario descargar capas a CPU, lo que degrada la latencia.
- Opciones de despliegue: llama.cpp (`llama-server`), que es el runtime validado; tambien es compatible con otras herramientas que consumen GGUF, como Ollama o llama-cpp-python, aunque no estan verificadas por el autor.
- Latencia y throughput estimados: no disponibles. El autor no publica metricas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MedMCQA-Indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Henil1/gpt-oss-20b-medical-hindi-english-v1-GGUF | 21B totales / 3,6B activos | No disponible | 51,50% hindi / 58,50% ingles (400 preguntas) | Apache-2.0 | GGUF Q8_0 |
| openai/gpt-oss-20b (base) | 21B totales / 3,6B activos | No disponible | 49,75% hindi / 56,25% ingles (mismo protocolo) | Apache-2.0 | Safetensors y GGUF (unsloth) |
| Henil1/gpt-oss-20b-medical-hindi-english-v1 (adaptador) | 21B totales / 3,6B activos | No disponible | Resultados en la pagina principal, no comparables con esta tabla | Apache-2.0 | Adaptador LoRA |

No se dispone de datos de benchmarks de otros modelos medicos bilingues hindi-ingles en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Precision limitada: el modelo falla el 48,5% de las preguntas en hindi y el 41,5% en ingles sobre el benchmark empleado. No es apto para diagnostico, tratamiento ni ninguna decision clinica.
- Ganancias marginales: la mejora frente al base es de 7 preguntas en hindi y 9 en ingles sobre 400 por idioma, dentro del margen de variacion estadistica de una muestra de ese tamano.
- Validacion incompleta: solo se probo el scoring del siguiente token; el chat, el modo de razonamiento y la generacion larga con este GGUF no fueron evaluados.
- Datos de entrenamiento en hindi traducidos automaticamente y no revisados por profesionales medicos, lo que puede introducir errores terminologicos y sesgos.
- Un unico benchmark (MedMCQA-Indic) con 400 preguntas por idioma; no hay evidencia de generalizacion a otras tareas medicas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar respuestas plausibles pero incorrectas, especialmente en un dominio de alta exigencia como el medico.
- Limitacion idiomatica: el ajuste esta orientado a hindi e ingles; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las advertencias del autor y la ausencia de validacion clinica desaconsejan cualquier despliegue en produccion sanitaria.
- Cuantizacion unica: solo existe Q8_0; no hay versiones de 4 bits por la perdida de calidad del LoRA al convertir a MXFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Henil1/gpt-oss-20b-medical-hindi-english-v1-GGUF
- Modelo principal (adaptador y datos de entrenamiento): https://huggingface.co/Henil1/gpt-oss-20b-medical-hindi-english-v1
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Base cuantizado de referencia: https://huggingface.co/unsloth/gpt-oss-20b
- Dataset de evaluacion: https://huggingface.co/datasets/ekacare/MedMCQA-Indic
- llama.cpp: https://github.com/ggml-org/llama.cpp
