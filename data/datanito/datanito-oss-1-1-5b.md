# datanito/Datanito-OSS-1-1.5B

## Resumen

Datanito-OSS-1-1.5B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-2B, desarrollado por Datanito, orientado especificamente al despliegue local en dispositivos de borde (edge). Se distribuye unicamente en formato GGUF cuantizado a IQ4_XS con imatrix, lo que reduce el peso del modelo a aproximadamente 1,2 GB, y se complementa con un proyector de vision de unos 640 MB (mmproj-F16) que habilita la entrada de imagenes. La licencia es Apache-2.0 tanto para el modelo base como para el ajuste.

El modelo resuelve el problema de ejecutar un LLM con capacidades de tool calling, salida estructurada JSON y comprension de imagenes en hardware de consumo modesto, como un portatil de 16 GB de RAM. Segun la model card, alcanza velocidades de 40-60 tok/s en Apple Silicon usando el runtime propio del autor (llm-edge-runtime), aunque estas cifras dependen del hardware y no se han verificado de forma independiente.

Es relevante en el contexto de la IA local y la privacidad: el runtime asociado no envia telemetria y almacena conversaciones solo en disco local. No obstante, el propio autor advierte de que el modelo aun no ha superado las puertas de evaluacion completas de la version (validez JSON y exact-match de herramientas), por lo que su madurez en produccion es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B; vision via proyector mmproj) |
| Parametros totales | 1,5B (denominacion comercial; modelo base de 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de arranque con `-c 8192`) |
| Tipos de cuantizacion | IQ4_XS con imatrix (unico publicado); KV cache q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal) + mmproj (proyector de vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ha ajustado para tool calling determinista, salida estructurada con JSON Schema y comprension de imagenes mediante un proyector multimodal (mmproj-F16 del modelo base). La cuantizacion IQ4_XS con imatrix prioriza la reduccion de tamano y VRAM a costa de cierta precision, lo que lo hace apto para equipos de 16 GB.

Los datos de entrenamiento declarados son exclusivamente de fuentes permisivas (Apache-2.0 / CC-BY-4.0), con revisiones fijadas, deduplicacion y control de licencia: nvidia/Nemotron-SFT-SWE-v3 (CC-BY-4.0), NousResearch/hermes-function-calling-v1 (Apache-2.0) y txchmechanicus/qwen3.5-toolcalling-v2 (Apache-2.0). No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El modelo emplea etiquetas think para el razonamiento (se activan con `--reasoning-format deepseek` en llama.cpp).

## Capacidades

- Generacion de texto y conversacion local con memoria persistente, proyectos y conversaciones enlazables por hash.
- Tool calling determinista (acceso a ficheros, busqueda y descarga web) con solicitudes de permiso al usuario.
- Salida estructurada mediante JSON Schema.
- Comprension de imagenes a traves del proyector mmproj (experimental en esta escala).
- Razonamiento con etiquetas think (modo de razonamiento configurable en el runtime).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio ni de agentes multi-paso prolongados.

## Casos de uso

- Asistente de chat local con memoria persistente: el modelo almacena conversaciones y proyectos en disco local, sin telemetria, lo que lo hace adecuado para usuarios que priorizan la privacidad y trabajan en un portatil de 16 GB.
- Automatizacion de tareas de ficheros con tool calling: mediante el runtime, el modelo puede leer y escribir ficheros y ejecutar busquedas web con confirmacion humana, util para scripts de productividad personal.
- Extraccion de datos estructurados: con soporte de JSON Schema, puede convertir texto libre en registros JSON validos para pipelines ligeros de ingestion de datos en local.
- Descripcion y analisis basico de imagenes: con el proyector mmproj puede responder preguntas sobre capturas o fotos, aunque con detalle espacial grueso, adecuado para tareas de clasificacion sencilla.
- Prototipado rapido de agentes en el borde: su tamano reducido y el runtime OpenAI-compatible permiten levantar un endpoint local en minutos para probar flujos de herramientas.
- Educacion y demos offline: al ejecutarse sin conexion y con licencia Apache-2.0, sirve para talleres y demostraciones de IA local en aulas o entornos sin red.
- Integracion en aplicaciones de escritorio: el binario GGUF y el servidor llama.cpp permiten embeber el modelo en apps de escritorio con requisitos de VRAM minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo aun no se ha medido contra las puertas de evaluacion completas (validez JSON y exact-match de herramientas) y que los resultados se publicaran tras la revision. La unica cifra de rendimiento declarada es de 40-60 tok/s en Apple Silicon con el runtime del autor, sin verificacion independiente.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,2 GB para el modelo IQ4_XS mas unos 640 MB del proyector de vision; con KV cache q8_0 y contexto de 8192 tokens el consumo total es modesto, apto para equipos de 16 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU/GPU integrada y Apple Silicon. Cabe en GPUs de consumo con 4-8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050) y en portatiles con 16 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`, `--jinja`, `-fa on`), y el runtime propio llm-edge-runtime con backend llamacpp y API compatible con OpenAI. No se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput: 40-60 tok/s en Apple Silicon segun el autor; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Datanito-OSS-1-1.5B | 1,5B (base 2B) | 8192 | GGUF + mmproj | Apache-2.0 | Vision experimental, tool calling, runtime propio |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | safetensors/GGUF | Apache-2.0 | Modelo base sin ajuste de herramientas |
| Alternativas de 1-2B con vision | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Escala de borde de 1,5B: el razonamiento multi-paso largo y los documentos muy extensos degradan la calidad; se recomienda priorizar herramientas y tareas cortas.
- La cuantizacion IQ4_XS sacrifica precision a cambio de tamano y VRAM.
- La vision es funcional pero experimental a esta escala; se espera detalle espacial grueso.
- El modelo no ha superado aun las puertas de evaluacion completas (validez JSON y exact-match de herramientas); los resultados se publicaran tras revision.
- Riesgo de alucinacion inherente a modelos pequenos; no se documentan sesgos conocidos.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue uniforme.
- Licencia Apache-2.0 permite uso comercial, pero los nombres y el logo Datanito / LLM Edge Runtime son marcas registradas (ver NOTICE del repositorio del runtime).
- El autor declara alineamiento con el RGPD y el Reglamento Europeo de IA (informacion de transparencia estilo Art. 50), pero no es un modelo de IA de proposito general con riesgo sistemico.

## Enlaces

- Hugging Face: https://huggingface.co/datanito/Datanito-OSS-1-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime: https://github.com/datanito/llm-edge-runtime
- Sitio del autor: https://datanito.com
- Contacto de seguridad: info@miladsaraf.com
