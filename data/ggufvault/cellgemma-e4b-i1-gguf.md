# ggufvault/cellgemma-e4b-i1-GGUF

## Resumen

cellgemma-e4b-i1-GGUF es la version cuantizada en formato GGUF del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en biologia celular y transcriptomica de un solo celular (prediccion de perturbaciones y expresion genica). Lo publica el usuario ggufvault, que aplica cuantizaciones iMatrix con llama.cpp para permitir despliegue local en Ollama, LM Studio, llama.cpp y Jan.

El modelo deriva de la familia Gemma 4 (arquitectura Gemma4ForCausalLM, variante gemma4_text) con 7.730.531.626 parametros totales y una ventana de contexto maxima de 131.072 tokens (128K). Incluye la plantilla de chat oficial de Gemma 4 Turn Format, copiada de google/gemma-4-E4B-it, con soporte para tool calling y modo de razonamiento, y mantiene la licencia Apache 2.0 del modelo base.

Su relevancia actual reside en que ofrece una via practica de ejecucion local de un modelo de fundacion biologica de tamanio medio-grande, con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M calibradas con un corpus mixto de chat, herramientas, codigo y razonamiento matematico, lo que reduce el consumo de VRAM sin renunciar a la ventana de 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text) |
| Parametros totales | 7.730.531.626 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-Quants estandar disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 18,3 GB |
| Metodo de cuantizacion | IQ no lineales compactas con proteccion de tensores Q8_0 en output y embedding |
| Perfil de cuantizacion | Tensor-protegido (sota_protect, corpus de referencia bartowski_v6) |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja) |
| Tokens de parada | etiquetas turn y eos |
| Defaults de generacion (fuente) | temperature=1.0, top_p=0.95, top_k=64 |
| Modelo base | google/cellgemma-e4b |
| Linaje ascendente | google/gemma-4-E4B-it |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal (Gemma4ForCausalLM, subvariante gemma4_text) con 7,73 mil millones de parametros, inspirado en la familia Gemma 4 y adaptado al dominio biologico. El modelo base google/cellgemma-e4b esta integrado en la tarea de prediccion de perturbaciones y expresion genica a partir de datos de transcriptomica de celula unica. No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset biologico ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion la realiza ggufvault con llama.cpp mediante el metodo iMatrix, que usa un corpus de calibracion denominado bartowski_v6 Hybrid (chat + herramientas + codigo + CoT). La composicion del corpus incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion se ejecuta con --chunks 40 y --chunk 512, es decir, aproximadamente 20.480 tokens de calibracion, y protege los tensores Q8_0 de salida y embedding. Un aspecto tecnico relevante es la inclusion de la plantilla Jinja2 oficial de Google Gemma 4 (publicada el 2026-07-09) dentro del tensor tokenizer.chat_template, con correcciones para bucles de tool calling, cierre de turnos y orden de contenido de razonamiento.

## Capacidades

- Generacion de texto en contexto biologico, especialmente prediccion de perturbaciones y analisis de expresion genica.
- Razonamiento multimodal de dominio cientifico segun las etiquetas del modelo (transcriptomica, single-cell, biologia), aunque no se detalla en la informacion disponible el soporte real de entradas no textuales.
- Tool calling y function calling, avalado por la plantilla de chat de Gemma 4 con formato de parametros y soporte de bucles de herramientas.
- Razonamiento encadenado (CoT), mediante etiquetas think.
- Soporte de agentes y razonamiento multi-paso gracias al formato de turnos y a la ventana de 128K tokens.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Generacion de codigo y matematicas: no es su especialidad declarada, pero la calibracion de la cuantizacion incluye codigo Python y GSM8K, y el linaje Gemma 4 aporta capacidades generales de generacion, razonamiento y codigo.
- Compatibilidad de endpoints (tag endpoints_compatible).

## Casos de uso

- Prediccion de perturbaciones en celulas: el modelo puede recibir descripciones de expresion genica de celula unica y predecir el efecto de perturbaciones experimentales, con la ventana de 128K tokens permitiendo perfiles genicos extensos en un solo prompt.
- Analisis de transcriptomica a gran escala: procesamiento de conjuntos de genes con anotaciones funcionales y generacion de resumenes interpretables para investigadores.
- Asistente de laboratorio: conversaciones multi-turno sobre disenio experimental, identificacion de genes marcadores o interpretacion de resultados de secuenciacion, gracias a la plantilla de chat con tool calling.
- Pipelines agenticos de bioinformatica: integracion del modelo en flujos que consultan bases de datos genomicas mediante function calling, con el formato Gemma 4 que gestiona bucles de herramientas.
- Generacion y revision de codigo de analisis: el modelo puede asistir en scripts de Python para analisis de datos de celula unica (Scanpy, Seurat) gracias a la herencia de Gemma 4 y a la calibracion con codigo Python.
- Despliegue local en estaciones de trabajo sin conexion: ejecucion con Ollama, LM Studio o llama.cpp en portatiles o equipos con VRAM limitada, importante en entornos de laboratorio con datos sensibles que no pueden salir al exterior.
- Educacion y documentacion cientifica: explicacion de conceptos de biologia celular y molecular en conversaciones largas aprovechando los 131.072 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los archivos IQ4_NL e IQ4_XS ocupan aproximadamente 4-5 GB para 7,73B parametros; IQ3_M baja a unos 3,5-4 GB. Con KV cache para 131.072 tokens la memoria crece de forma significativa (decenas de GB en contexto completo, dependiendo de la implementacion y de si se usa kv cache en cuantizacion 8 o 16 bits).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para contexto largo; RTX 4090 (24 GB) para contexto medio.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) usando las cuantizaciones IQ4_NL o IQ3_M con contexto moderado; en 24 GB (RTX 4090) con contexto mas largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; libreria transformers como referencia del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/cellgemma-e4b-i1-GGUF | 7,73B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Repo GGUF, 7.096 descargas |
| ggufvault/cellgemma-e4b-GGUF | 7,73B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Repo separado |
| google/cellgemma-e4b | 7,73B | 131.072 | Apache 2.0 | pesos originales (no confirmado) | Modelo base |
| google/gemma-4-E4B-it | no disponible | 131.072 | no disponible | no disponible | Modelo ascendente |

La comparativa de rendimiento entre cuantizaciones no esta disponible en la informacion.

## Limitaciones y advertencias

- Riesgo de alucinacion en contenido biologico especializado: el modelo puede inventar genes, rutas metabolicas o predicciones de perturbacion plausibles pero incorrectas. Cualquier uso cientifico requiere validacion experimental.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados no documentados; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la licencia del modelo base google/cellgemma-e4b y del linaje Gemma 4, que pueden incluir condiciones adicionales no listadas en la model card.
- Perdida de precision por cuantizacion: las cuantizaciones IQ3_M e IQ4_XS reducen la calidad frente a los pesos originales; en tareas de prediccion biologica, con margen de error estrecho, conviene usar IQ4_NL o los K-Quants estandar del repo ggufvault/cellgemma-e4b-GGUF.
- La calibracion se hizo con un corpus general (chat, codigo, GSM8K) y no con datos biologicos; la precision en el dominio puede verse afectada frente a los pesos originales.
- Contexto largo: el uso completo de los 131.072 tokens requiere recursos de memoria considerables y puede degradar la calidad de la atencion en el centro del contexto.
- El repositorio ocupa 18,3 GB por contener varias cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje ascendente: https://huggingface.co/google/gemma-4-E4B-it
- Repo de K-Quants estandar: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
