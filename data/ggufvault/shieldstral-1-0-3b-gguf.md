# ggufvault/Shieldstral-1.0-3B-GGUF

## Resumen

Shieldstral-1.0-3B-GGUF es la conversion cuantizada en formato GGUF del modelo multimodal mistralai/Shieldstral-1.0-3B, publicada por el usuario ggufvault el 21 de diciembre de 2026. El modelo base pertenece a la familia Mistral 3 y desciende de mistralai/Ministral-3-3B-Base-2512, con una arquitectura Mistral3ForConditionalGeneration de tipo imagen-texto que combina un backbone de lenguaje de aproximadamente 3,43 mil millones de parametros con un proyector visual (mmproj) para entrada de imagenes.

El repositorio ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Ademas de los pesos cuantizados, incluye el proyector multimodal y una plantilla de chat Mistral con soporte para herramientas, lo que permite ejecutar un modelo de vision y lenguaje de 3,4B en hardware de consumo.

Su relevancia actual reside en que reduce drásticamente los requisitos de memoria de un modelo multimodal respecto a los pesos originales en safetensors (el repositorio cuantizado ocupa 11,9 GB en total, sumando todas las variantes), facilita la inferencia offline en GPU consumer y mantiene la licencia Apache 2.0 del modelo base, apta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal imagen-texto con proyector mmproj) |
| Parametros totales | 3.429.006.336 (metadatos del Hub); la model card indica 3,85B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj incluido para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral3ForConditionalGeneration, propia de la generacion Mistral 3, en la que un modelo de lenguaje transformer de aproximadamente 3,4B parametros se acopla a un codificador visual y a un proyector multimodal (mmproj) que transforma las imagenes en tokens que el LLM consume junto al texto. El pipeline declarado en el Hub es image-text-to-text, y el modelo base declarado es mistralai/Shieldstral-1.0-3B, a su vez derivado de mistralai/Ministral-3-3B-Base-2512.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el entrenamiento del modelo base. Respecto a la cuantizacion, la model card indica un metodo de conversion K-Quant estatica mediante llama.cpp, calibrada con el corpus "bartowski_v6" en su variante GGUFVault v6 Hybrid (chat, tool calling, codigo y chain-of-thought), compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Se incluye una plantilla de chat Mistral de 13.222 caracteres con soporte Jinja2, tokens de parada [/INST] y </s>, y una plantilla que gestiona mensajes de sistema, herramientas (AVAILABLE_TOOLS), llamadas a herramientas (TOOL_CALLS), bloques de imagen y bloques de razonamiento mediante etiquetas think.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (image-text-to-text) mediante proyector mmproj.
- Soporte de tool calling / function calling: la plantilla de chat incluye la seccion AVAILABLE_TOOLS y el formato de respuesta TOOL_CALLS con JSON de nombre y argumentos.
- Soporte de chat multi-turno con mensajes de sistema, usuario y asistente.
- Capacidad de razonamiento extenso opcional: la plantilla admite bloques de tipo "thinking" delimitados por etiquetas think.
- Multilingue: ocho idiomas declarados (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino).
- Compatible con el ecosistema mistral-common para tokenizacion y plantillas.
- Compatible con endpoints y con vLLM para despliegue en servidor, segun las etiquetas del repositorio.
- No se declaran en la informacion disponible capacidades de audio ni de generacion de imagen.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, fotos de productos o documentos, usando el proyector mmproj para describir e interpretar la imagen y responder en castellano u otros siete idiomas.
- Extraccion de informacion de documentos escaneados: ejecutado en local con Ollama o llama.cpp, permite leer facturas, tickets o formularios a partir de imagenes y devolver campos estructurados en JSON, sin enviar datos a la nube.
- Asistentes de accesibilidad: descripcion de imagenes y lectura de contenido visual para usuarios con discapacidad visual, integrable en aplicaciones de escritorio o moviles mediante llama.cpp con cuantizacion Q4_K_M en hardware de consumo.
- Revision de codigo asistida por capturas: el modelo puede recibir imagenes de errores de compilacion o de interfaces de usuario y ayudar a diagnosticar problemas, dado que la calibracion de la cuantizacion incluye codigo Python y el formato de chat soporta tool calling para invocar herramientas de ejecucion.
- Agentes locales con herramientas: con la plantilla AVAILABLE_TOOLS y TOOL_CALLS, se puede construir un agente 3,4B que consulte APIs o ejecute funciones en un entorno de escritorio, util cuando se necesita que los datos permanezcan en la maquina.
- Documentacion tecnica y traduccion multilingue: soporta ocho idiomas y puede usar imagenes de diagramas como contexto para generar explicaciones o traducciones de documentacion tecnica.
- Prototipado de investigacion en multimodalidad: por su tamano reducido y licencia Apache 2.0, es adecuado para experimentar con pipelines VLM en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones de vision para el modelo cuantizado; unicamente documenta el corpus de calibracion y las variantes de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa a partir del tamano de 3,43B parametros, las cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0 se distribuyen en un rango de aproximadamente 2 GB a 3,7 GB de pesos, a lo que se suma el proyector mmproj y la cache KV; los ficheros concretos no detallan tamanos en la informacion disponible.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, modelos de 3-4B encajan habitualmente en GPU consumer; la model card no confirma cuáles.
- GPU consumer: si cabe en GPU consumer en general, aunque la lista concreta de tarjetas no esta disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; las etiquetas indican tambien compatibilidad con vLLM y endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Shieldstral-1.0-3B-GGUF | 3,43B (metadatos Hub) / 3,85B (model card) | no disponible | Si (image-text-to-text) | apache-2.0 | Cuantizaciones K-Quants; variants i1-GGUF separadas |
| mistralai/Shieldstral-1.0-3B | no disponible | no disponible | Si (pipeline heredado) | apache-2.0 | Modelo base en safetensors |
| mistralai/Ministral-3-3B-Base-2512 | no disponible | no disponible | no disponible | no disponible | Lineage upstream del modelo base |
| ggufvault/Shieldstral-1.0-3B-i1-GGUF | 3,43B (metadatos Hub) | no disponible | Si | apache-2.0 | Variante con cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al igual que otros modelos entrenados sobre datos web, puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: no se describe; la cuantizacion K-Quant puede introducir perdida adicional de precision frente a los pesos originales, especialmente en Q4_K_M.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada en la informacion disponible; el soporte multilingue se declara para ocho idiomas, sin garantias de calidad especificas por idioma.
- Restricciones de licencia: licencia apache-2.0, sin restricciones de uso comercial conocidas; debe verificarse igualmente la licencia del modelo base mistralai/Shieldstral-1.0-3B en su repositorio.
- Caveats para produccion: es una cuantizacion de terceros (ggufvault) y no el modelo oficial; para despliegue en servidor conviene validar el comportamiento frente al modelo en safetensors. La discrepancia entre los parametros del Hub (3,43B) y la model card (3,85B) debe tenerse en cuenta al dimensionar recursos. El modelo no cuenta con descargas masivas ni likes (694 descargas, 0 likes en el momento de la consulta), lo que reduce la validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Lineage upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Variante iQuants: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
