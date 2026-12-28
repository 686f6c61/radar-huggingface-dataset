# ggufvault/Qwen3.5-0.8B-i1-GGUF

## Resumen

Qwen3.5-0.8B-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3.5-0.8B, generada por el usuario ggufvault mediante llama.cpp. El modelo base es un modelo multimodal de tipo image-text-to-text de 0,8B de parametros (772.845.888 parametros segun los metadatos del Hub; la model card indica 873M), con arquitectura Qwen3_5ForConditionalGeneration y licencia Apache 2.0. La cuantizacion emplea iMatrix con los perfiles IQ4_NL, IQ4_XS e IQ3_M, orientados a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El interes de esta publicacion reside en que permite ejecutar un modelo multimodal con capacidades de razonamiento y tool calling en hardware de consumo, reduciendo el peso del repositorio a 1,8 GB. Incluye un proyector multimodal (mmproj) para vision y una plantilla de chat ChatML con soporte de think y de llamadas a herramientas, lo que facilita su integracion en pipelines de agentes.

La ficha se refiere exclusivamente a la variante cuantizada i1-GGUF; no se dispone de datos sobre la longitud de contexto ni sobre los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, segun model card) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M segun la model card |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en el repo ggufvault/Qwen3.5-0.8B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

La model card indica que el modelo base emplea la clase Qwen3_5ForConditionalGeneration, propia de la familia Qwen3.5, con pipeline image-text-to-text y soporte de vision mediante un proyector mmproj. La plantilla Jinja2 incrustada en el GGUF gestiona contenido multimodal con marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), ademas de bloques `<tools>` para function calling. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion se realizo con llama.cpp usando iMatrix (Weighted iMatrix GGUF) y un perfil de proteccion de tensores denominado `sota_protect`, con el corpus de referencia `bartowski_v6`. El corpus de calibracion se compone de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Esta mezcla esta disenada para cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno mediante plantilla ChatML.
- Modalidad imagen-texto (image-text-to-text) con proyector mmproj; la plantilla admite marcadores de imagen y video.
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Soporte de modo think (la plantilla se describe como Thinking-Ready); las etiquetas think se gestionan en la plantilla del modelo base.
- Razonamiento matematico y generacion de codigo, evidenciados por el corpus de calibracion (gsm8k y python_code_instructions).
- Compatible con endpoints y con los runtimes Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizacion IQ4_XS o IQ3_M el modelo cabe en VRAM reducida y permite chat multi-turno con plantilla ChatML, sin depender de la nube.
- Analisis de imagenes en escritorio: usando el proyector mmproj, se puede pasar una imagen al modelo para describirla o responder preguntas sobre ella en aplicaciones integradas con LM Studio u Open WebUI.
- Agente ligero con tool calling: la plantilla incluye soporte nativo de `<tool_call>`, lo que permite conectar el modelo a herramientas locales (calendario, busqueda, ejecucion de scripts) mediante un runtime compatible con llama.cpp.
- Autocompletado y generacion de codigo en IDE offline: el modelo se calibro con instrucciones de codigo Python y puede integrarse en asistentes locales tipo Continue o plugins de VS Code que hablen con un servidor llama.cpp.
- Prototipado de pipelines RAG en entornos sin GPU dedicada: al ocupar menos de 1 GB en IQ3_M, se puede levantar junto a una base vectorial en la misma maquina y servir peticiones de razonamiento sobre documentos cortos.
- Filtrado y clasificacion de imagenes en lotes pequenos: el modelo image-text-to-text puede etiquetar imagenes por lotes en scripts locales, usando llama.cpp como backend y evitando costes de API.
- Educacion y demostraciones: su tamano reducido lo hace adecuado para talleres y demos donde se necesita ejecutar un modelo multimodal en CPU o GPU de gama media sin descargas de varios GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results`, pero no incluye tablas de resultados de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 0,5-0,7 GB en IQ3_M, 0,6-0,8 GB en IQ4_XS y 0,7-0,9 GB en IQ4_NL, a los que se anade el proyector mmproj si se usa vision.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien funciona en CPU mediante llama.cpp.
- Uso en GPU de consumo: cabe holgadamente en tarjetas de 4-8 GB (GTX 1650, RTX 3050, RTX 4060, Apple Silicon M1 en adelante).
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan y Open WebUI, segun la model card; compatible con endpoints.
- Throughput y latencia: no disponibles en la informacion proporcionada. Para un modelo de menos de 1B de parametros en IQ4_XS sobre GPU de gama media se espera decenas de tokens por segundo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-i1-GGUF | 772.845.888 (~873M) | Imagen-texto, texto | no disponible | apache-2.0 | GGUF (IQ) | Hugging Face |
| ggufvault/Qwen3.5-0.8B-GGUF | no disponible | Imagen-texto, texto | no disponible | apache-2.0 | GGUF (K-quants) | Hugging Face |
| Qwen/Qwen3.5-0.8B | no disponible | Imagen-texto, texto | no disponible | apache-2.0 | safetensors (formato original) | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | no disponible | base de texto (lineage) | no disponible | apache-2.0 | safetensors | Hugging Face |

Los datos de la comparativa se limitan a lo declarado en la model card y en los metadatos del Hub; no se dispone de resultados de benchmark comparativos.

## Limitaciones y advertencias

- El modelo tiene menos de 1B de parametros, lo que limita su fiabilidad en tareas complejas de razonamiento, matematicas avanzadas y contextos muy largos.
- Riesgo de alucinacion presente como en cualquier modelo de su tamano; conviene validar salidas en produccion.
- No se especifican sesgos conocidos ni composicion detallada del entrenamiento en la informacion disponible.
- No consta la longitud de contexto soportada; planificar integraciones asumiendo ventanas cortas hasta confirmar.
- No consta la lista de idiomas; aunque la familia Qwen suele ser multilingue, no hay garantia documentada en esta ficha.
- La cuantizacion IQ3_M introduce perdidas mayores que IQ4_XS e IQ4_NL; en tareas sensibles a precision conviene usar la variante IQ4_NL o los K-quants del repositorio hermano.
- El proyector multimodal mmproj debe descargarse e integrarse correctamente en llama.cpp; sin el, las capacidades de vision no estan disponibles.
- Licencia Apache 2.0: permite uso comercial, pero revisar siempre la licencia del modelo base Qwen/Qwen3.5-0.8B.
- El autor de la cuantizacion es un tercero (ggufvault) y no Qwen; la calidad numerica depende del corpus y del perfil iMatrix usados.

## Enlaces

- Repositorio principal: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Repositorio de K-quants: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Lineage base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
