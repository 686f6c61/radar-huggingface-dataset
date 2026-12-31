# ggufvault/gemma-4-E4B-i1-GGUF

## Resumen

gemma-4-E4B-i1-GGUF es un paquete de cuantizaciones GGUF del modelo multimodal google/gemma-4-E4B, publicado por el usuario ggufvault. Los pesos originales de Google se han convertido a formatos IQ4_NL, IQ4_XS e IQ3_M mediante llama.cpp con calibración iMatrix, de modo que el modelo pueda ejecutarse en equipos locales con Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de centro de datos. El repositorio suma cerca de 17,5 GB y los metadatos del Hub indican 7.518.069.290 parámetros en los pesos originales.

El modelo base pertenece a la familia Gemma 4 de Google, tiene arquitectura Gemma4ForConditionalGeneration y se etiqueta como image-text-to-text (entrada de imagen y texto, salida de texto), con soporte de proyector multimodal (mmproj) en los archivos GGUF. La cuantización IQ4_XS de 5,93 GB se presenta como la opción recomendada para equilibrio entre calidad, velocidad y memoria, con un mínimo estimado de unos 7,2 GB de VRAM o RAM, por lo que es apta para GPU de consumo de gama media.

La relevancia práctica reside en que permite desplegar un modelo multimodal en local con requisitos de memoria moderados y licencia apache-2.0, algo útil para equipos que no pueden enviar imágenes o texto a servicios en la nube. Esta ficha describe la cuantización, no el modelo original, y muchos datos de entrenamiento o benchmarks del modelo base no aparecen en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, imagen y texto) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub; la model card indica 8,00 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de Ollama usa num_ctx 8192 |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); el autor remite a otra repo con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible (el campo de idiomas del Hub no esta cumplimentado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, con archivo proyector multimodal mmproj |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Gemma4ForConditionalGeneration y la tarea como image-text-to-text, con etiquetas que mencionan multimodal, vision y mmproj. Es decir, se trata de un modelo condicional de Gemma 4 con un componente visual adicional que se carga junto a los pesos principales mediante el proyector mmproj de llama.cpp. No se detallan en la información proporcionada el tipo de atención, el número de capas, la dimensión oculta ni si el modelo es denso o utiliza mezcla de expertos.

El proceso de cuantización sí está documentado: GGUFVault v6 Hybrid (chat, herramientas, código y cadena de pensamiento), corpus de calibración bartowski_v6 compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 fragmentos de 512 tokens (unos 20.480 tokens de calibración). Se aplica protección de tensores (sota_protect) y cuantización iMatrix para IQ4_NL, IQ4_XS e IQ3_M. Los valores de muestreo por defecto del modelo base son temperature=1.0, top_p=0.95 y top_k=64. El formato de turno usa las etiquetas de turno de Gemma 4 y los tokens de parada `<turn|>` y `<eos>`. No hay datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento conversacional en formato de turnos de Gemma 4.
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text, con proyector mmproj).
- Soporte de tool calling y function calling mediante el modo `--jinja` de llama-server, según la model card.
- Uso en flujos de agentes y razonamiento multi-paso, siempre que el servidor exponga la API compatible con OpenAI.
- Capacidad multilingüe: no disponible (el Hub no declara idiomas).
- Capacidades de cadena de pensamiento: la calibración incluye datos de CoT, pero la model card no describe un modo de pensamiento explícito.
- Ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de atención al cliente con imágenes: el modelo puede recibir capturas de pantalla o fotos de producto junto a la consulta y responder en local; el ejemplo de configuración usa 8192 tokens de contexto, suficiente para conversaciones multi-turno moderadas.
- Extracción de información de documentos escaneados: enviar una imagen de factura o formulario y obtener un resumen estructurado, sin salida de datos a terceros.
- Análisis de imágenes técnicas en entornos aislados: inspección de fotografías de equipos o diagramas en plantas industriales o laboratorios sin conexión a internet.
- Agente local con herramientas: llama-server con `--jinja` permite exponer function calling a Open WebUI o a un cliente OpenAI-compatible para consultar bases de datos o ejecutar acciones.
- Generación y revisión de código en portátiles: la cuantización IQ4_XS (5,93 GB) cabe en GPU de consumo de 8 GB, por lo que se puede usar para autocompletado y revisión de fragmentos de código.
- Prototipado de aplicaciones multimodales: desarrolladores que necesitan validar un pipeline image-text-to-text antes de pasar a un modelo mayor pueden usar IQ4_NL o IQ4_XS en un equipo de sobremesa.
- Educación y demostraciones: ejecución en un portátil o mini-PC con Ollama para mostrar capacidades de visión y texto sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones cualitativas entre cuantizaciones (por ejemplo, IQ4_NL supera a Q4_K_S con tamaño similar e IQ3_M supera a Q3_K_M), sin cifras de MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM o RAM mínima estimada: IQ3_M 5,56 GB de pesos y unos 6,8 GB totales; IQ4_XS 5,93 GB de pesos y unos 7,2 GB totales; IQ4_NL 6,05 GB de pesos y unos 7,3 GB totales.
- GPU recomendadas: no hay recomendaciones explícitas del autor; por tamaño, las tres cuantizaciones caben en GPU de consumo de 8 GB (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070) y con holgura en 12 GB o más. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con las cuantizaciones IQ4; IQ3_M reduce el margen a unos 6,8 GB.
- Opciones de despliegue: llama-mtmd-cli y llama-server de llama.cpp (con `--mmproj-auto` y `--jinja`), Ollama mediante Modelfile, LM Studio, Jan, Open WebUI y llama-swap.
- Latencia y throughput: no disponibles. La model card no publica mediciones; el rendimiento dependerá de la GPU, del número de capas offload con `-ngl` y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-i1-GGUF (IQ4_XS) | 7,52 B segun Hub | no disponible | GGUF multimodal | apache-2.0 | Cuantizacion iMatrix, 5,93 GB, recomendada para 8 GB |
| ggufvault/gemma-4-E4B-i1-GGUF (IQ4_NL) | 7,52 B segun Hub | no disponible | GGUF multimodal | apache-2.0 | 6,05 GB, ligeramente mayor que IQ4_XS |
| ggufvault/gemma-4-E4B-i1-GGUF (IQ3_M) | 7,52 B segun Hub | no disponible | GGUF multimodal | apache-2.0 | 5,56 GB, menor huella de memoria |
| ggufvault/gemma-4-E4B-GGUF (K-quants) | 7,52 B segun Hub | no disponible | GGUF multimodal | apache-2.0 | Q8_0, Q6_K, Q5_K_M y Q4_K_M; repositorio separado del mismo autor |
| google/gemma-4-E4B | no disponible | no disponible | pesos originales | apache-2.0 | Modelo base sin cuantizar |

No hay datos de rendimiento de benchmarks para establecer comparaciones cuantitativas con modelos de otros proveedores de la misma categoría.

## Limitaciones y advertencias

- Al tratarse de una cuantización IQ4 o IQ3, existe pérdida de precisión frente a los pesos originales; el autor indica que IQ3_M es de 3 bits y puede degradar tareas sensibles.
- No hay benchmarks publicados que cuantifiquen la degradación en visión o tool calling tras la cuantización.
- El modelo base se distribuye con licencia apache-2.0, pero la model card no incluye términos adicionales de uso aceptable; conviene revisar la licencia del repositorio original google/gemma-4-E4B antes de uso comercial.
- Aunque los tags mencionan any-to-any, el pipeline declarado es image-text-to-text; no hay evidencia de salida de audio o imagen.
- Riesgo de alucinación habitual en modelos de lenguaje y multimodal; no se documentan mecanismos de mitigación en la información disponible.
- El ejemplo de Ollama fija temperature a 0,7 y los valores por defecto del modelo base a 1,0, mientras que el formato de turno usa etiquetas específicas de Gemma 4; un prompt mal formateado puede degradar las respuestas.
- El contexto efectivo no está confirmado en la fuente; el ejemplo de configuración usa 8192 tokens.
- Los datos de idiomas no están disponibles, por lo que no se garantiza cobertura multilingüe más allá de la que ofrezca el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de cuantizaciones K-quant: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Archivo IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_NL.gguf
- Archivo IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_XS.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
