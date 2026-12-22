# ggufvault/Shieldstral-1.0-3B-GGUF

## Resumen

Shieldstral-1.0-3B-GGUF es la version cuantizada en formato GGUF del modelo multimodal mistralai/Shieldstral-1.0-3B, publicada por el usuario ggufvault. El modelo original pertenece a la familia Mistral 3 y deriva de mistralai/Ministral-3-3B-Base-2512, con arquitectura Mistral3ForConditionalGeneration y capacidad de procesar texto e imagenes (pipeline image-text-to-text). Esta version GGUF esta pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

El modelo resuelve el problema de ejecutar un modelo multimodal de ~3.400 millones de parametros en hardware de consumo mediante cuantizacion estatica K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M). Su relevancia actual radica en que combina vision, soporte multilingue en ocho idiomas (incluido espanol) y licencia Apache 2.0 permisiva para uso comercial, todo en un repositorio de 11,9 GB que incluye los distintos archivos de cuantizacion y el proyector multimodal (mmproj).

El repositorio acumula 306 descargas y fue creado el 21 de diciembre de 2026. La model card indica un tamano de 3,85B parametros en la insignia, mientras que los metadatos del Hub registran 3.429.006.336 parametros de pesos completos; esta discrepancia no se explica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (multimodal, vision + texto) |
| Parametros totales | 3.429.006.336 (metadatos del Hub); la model card indica 3,85B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la parte de vision |

## Arquitectura y entrenamiento

La arquitectura es Mistral3ForConditionalGeneration, un transformer multimodal de la familia Mistral 3 que acepta entradas de texto e imagen (pipeline image-text-to-text) y genera texto. La model card no detalla el numero de capas, dimensiones de atencion ni la arquitectura del codificador visual; el modelo base es mistralai/Shieldstral-1.0-3B y su linaje upstream es mistralai/Ministral-3-3B-Base-2512.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion relacionada con datos es la del corpus de calibracion usado por ggufvault para generar las cuantizaciones: "bartowski_v6", una mezcla estratificada de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientada a chat multi-turno, tool calling, razonamiento matematico y codigo. La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Mistral (tokens de parada `[/INST]` y `</s>`).
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector mmproj incluido en el repositorio.
- Soporte de tool calling / function calling: la plantilla incluye secciones `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` con argumentos en JSON.
- Soporte de razonamiento con etiquetas think dentro de la plantilla de chat (bloques `thinking`).
- Capacidades multilingues en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Compatibilidad con endpoints y con el ecosistema mistral-common y vLLM (etiquetas del repositorio).
- Modo conversacional multi-turno con mensajes de sistema, usuario y desarrollador.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con plantilla Mistral y tool calling para consultar sistemas internos (pedidos, incidencias) desde un despliegue local con Ollama o llama.cpp. La longitud de contexto no esta publicada, por lo que habria que validarla antes de fijar politicas de truncado.
- Clasificacion y extraccion de informacion de documentos con imagenes: gracias a la entrada image-text-to-text y al proyector mmproj, puede procesar capturas, formularios o tickets y devolver campos estructurados en JSON, ejecutandose en una estacion de trabajo sin GPU de datacenter.
- Asistente de codigo en local: el corpus de calibracion incluye instrucciones de codigo Python y el modelo soporta tool calling, lo que permite integrarlo en editores o pipelines de CI/CD para revisiones y generacion de parches en entornos con requisitos de privacidad.
- Agente de automatizacion con function calling: la plantilla define `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`, de modo que puede encadenar llamadas a herramientas en flujos de varios pasos dentro de frameworks compatibles con el formato Mistral.
- Despliegue multilingue para soporte en Europa: cubre espanol, frances, aleman, italiano, portugues y neerlandes, lo que permite un unico modelo para varios mercados con cuantizacion Q4_K_M para reducir huella de memoria.
- Prototipado rapido en LM Studio, Jan u Open WebUI: al estar en GGUF con plantilla Jinja embebida, se puede cargar directamente en interfaces de escritorio para evaluar calidad antes de decidir un despliegue en servidor con vLLM.
- Razonamiento matematico asistido: el modelo incluye soporte de etiquetas think y el corpus de calibracion incorpora gsm8k, por lo que es adecuado para problemas aritmeticos de varios pasos en un asistente educativo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia por tamano de pesos (3,43B parametros), Q8_0 ronda los 3,5-4 GB de pesos, Q6_K en torno a 2,8-3 GB, Q5_K_M cerca de 2,4-2,6 GB y Q4_K_M aproximadamente 2-2,2 GB, a lo que hay que sumar el proyector mmproj y la cache KV.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en A100, H100 y L40S para despliegues de servidor.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas segun la cuantizacion elegida (Q4_K_M es la opcion mas ligera del repositorio).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (etiqueta vllm y mistral-common) y transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shieldstral-1.0-3B-GGUF (este) | 3,43B (3,85B segun model card) | no disponible | Si (image-text-to-text) | apache-2.0 | GGUF en Hugging Face |
| mistralai/Shieldstral-1.0-3B (base) | 3,43B | no disponible | Si | apache-2.0 | Pesos originales en Hugging Face |
| mistralai/Ministral-3-3B-Base-2512 (linaje) | ~3B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| ggufvault/Shieldstral-1.0-3B-i1-GGUF | 3,43B | no disponible | Si | apache-2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo derivado de Mistral 3 con datos de calibracion de codigo y chat, cabe esperar sesgos tipicos de ese tipo de corpus, pero no hay evidencia publicada en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de 3B, la fiabilidad en tareas de razonamiento largo o hechos especificos debe validarse con evaluaciones propias.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada, lo que impide garantizar ventanas largas; los idiomas soportados son ocho y no se detalla el nivel de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base mistralai/Shieldstral-1.0-3B y de su linaje Ministral-3-3B-Base-2512, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: las cuantizaciones K-Quant estaticas pueden degradar ligeramente la calidad frente a los pesos originales, especialmente en Q4_K_M; el repositorio ocupa 11,9 GB por incluir varias cuantizaciones y el mmproj, por lo que hay que seleccionar solo los archivos necesarios. La discrepancia entre 3,43B y 3,85B parametros debe verificarse antes de dimensionar memoria. El repositorio tiene pocas descargas (306) y ningun "like", por lo que su validacion comunitaria es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Linaje upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
