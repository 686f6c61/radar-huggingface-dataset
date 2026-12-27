# ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF

## Resumen

Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF es una cuantizacion en formato GGUF, con cuantizacion estatica Q6_K, del modelo multimodal huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated, publicada por el usuario ggufvault. El modelo original deriva de yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1, una variante de la familia Gemma 4 orientada a generacion de codigo, razonamiento y modo "thinking", a la que huihui-ai ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo del modelo y obtener una version sin censura.

La arquitectura declarada es Gemma4UnifiedForConditionalGeneration (gemma4_unified), con 11.907.350.576 parametros de pesos completos (11,96 B) y pipeline image-text-to-text, lo que indica soporte de vision: el modelo acepta imagenes y texto como entrada. El repositorio pesa 10,2 GB e incluye el chat template de Gemma 4 Turn Format embebido en cada fichero GGUF, junto con ficheros mmproj para el proyector multimodal.

Su relevancia practica radica en que permite ejecutar localmente, mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, un modelo de ~12 B con capacidades de codigo, razonamiento, herramientas (tool calling) y vision, en GPUs de consumo, sin depender de APIs externas. Al estar basado en una variante "abliterated", el modelo no aplica filtros de contenido, lo que puede interesar a investigadores que estudian el comportamiento de modelos sin salvaguardas, pero implica riesgos importantes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal image-text-to-text |
| Parametros totales | 11.907.350.576 (11,96 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (esta edicion estatica K-Quant); el autor indica que Q8_0, Q6_K, Q5_K_M y Q4_K_M se generan con llama.cpp; los iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) estan en un repositorio separado `-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (estaticos K-Quants), con ficheros `mmproj` para el proyector multimodal; chat template Jinja2 embebido (17.466 caracteres) |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4UnifiedForConditionalGeneration`, una variante unificada de la familia Gemma 4 que integra texto y vision en un mismo modelo condicional de generacion (pipeline `image-text-to-text`). El modelo cuenta con 11,96 B de parametros y se distribuye con un proyector multimodal (`mmproj`) que permite procesar imagenes junto con texto. El chat template embebido utiliza el formato Gemma 4 Turn Format, con tokens de parada `<turn|>` y `<eos>`, y soporta la definicion de funciones y parametros en JSON segun se observa en la plantilla Jinja2 incluida.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset original ni si se emplearon tecnicas de RLHF o DPO en el modelo base. Lo que si se documenta es el proceso de cuantizacion: ggufvault genera los GGUF estaticos mediante llama.cpp y utiliza un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). La variante "abliterated" aplicada por huihui-ai sobre el modelo de yuxinlu1 no describe en la informacion disponible el metodo exacto de abliteracion ni los datos empleados.

Los parametros de muestreo por defecto en `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propietaria (Gemma 4 Turn Format).
- Generacion y asistencia de codigo, segun los tags `coding` y `code` y el linaje `coder` del modelo.
- Razonamiento y modo "thinking" (etiquetas think) segun los tags `reasoning` y `thinking`.
- Capacidades multimodales de vision: entrada de imagen y texto (pipeline `image-text-to-text`, tag `vision`, ficheros `mmproj`).
- Soporte de definicion de funciones y llamadas a herramientas: el chat template contiene macros de formateo de parametros y tipos, orientadas a tool calling.
- Capacidades "uncensored": al estar abliteado, el modelo no aplica rechazos basados en politicas de contenido.
- Compatibilidad de despliegue local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de programacion local sin conexion: el modelo puede generar y revisar codigo en IDE o terminal mediante llama.cpp u Ollama, usando el chat template embebido y la opcion de cuantizacion Q6_K para caber en GPU de consumo, sin enviar codigo propietario a servicios externos.
- Revision de capturas de pantalla y errores: al soportar entrada de imagen, puede recibir una captura de un stack trace, un diagrama de arquitectura o una interfaz de usuario y devolver una explicacion o propuesta de correccion, usando el proyector `mmproj` junto con el GGUF.
- Automatizacion de agentes con tool calling: la plantilla incluye macros para definir funciones y parametros en JSON, lo que permite construir agentes locales que llamen a herramientas (ejecucion de comandos, consulta de APIs) dentro de LM Studio u Open WebUI.
- Generacion de codigo en pipelines de CI/CD con validacion humana obligatoria: puede producir tests, parches o scripts a partir de descripciones, aunque por su naturaleza sin salvaguardas debe integrarse con revision y sandbox.
- Analisis de documentacion tecnica con imagenes: extraer informacion de diagramas, tablas escaneadas o capturas de documentacion y convertirla en texto estructurado o codigo de ejemplo.
- Investigacion sobre alineacion y abliteration: al comparar esta variante con el modelo base de yuxinlu1 y con la version no abliteada, se puede estudiar el efecto de la eliminacion de rechazos en el comportamiento, util en trabajos academicos de seguridad de IA.
- Chatbot interno sin restricciones tasadas de dominio tecnico: para equipos que necesitan respuestas sobre temas sensibles de seguridad ofensiva o analisis de malware en un entorno aislado, donde el uso de modelos sin filtros es un requisito funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion Q6_K y ~11,96 B de parametros, el fichero principal ocupa una fraccion sustancial de los 10,2 GB totales del repositorio; se estima en torno a 9-10 GB de VRAM para pesos, mas overhead de contexto KV y el proyector `mmproj`. No se dispone de cifras oficiales de ggufvault.
- GPU recomendadas: para Q6_K, GPUs con 12-16 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090, RTX 3090). En GPUs de 24 GB como A100 80GB, H100 o RTX 4090 se puede ejecutar con contexto amplio.
- Cabe en consumer GPU: si, en GPUs de 12 GB o superiores para Q6_K; para equipos mas modestos, los iQuants IQ4_NL, IQ4_XS o IQ3_M del repositorio `-i1-GGUF` reducen el requisito, aunque no se especifican tamanos exactos en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los tags indican compatibilidad con endpoints y `lmstudio`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Vision |
|---|---|---|---|---|---|
| ggufvault/Huihui-gemma-4-12B-...-abliterated-GGUF (esta ficha) | 11,96 B | no disponible | GGUF Q6_K | Apache-2.0 | Si (mmproj) |
| huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated | 11,96 B (modelo base) | no disponible | safetensors (inferido) | Apache-2.0 | Si |
| yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| ggufvault/Huihui-gemma-4-12B-...-abliterated-i1-GGUF | 11,96 B | no disponible | GGUF iQuants | Apache-2.0 | Si |

La comparativa se limita a las variantes del mismo linaje documentadas en la informacion disponible; no se dispone de datos de rendimiento ni de otros modelos de la misma categoria para una comparacion numerica.

## Limitaciones y advertencias

- Modelo "abliterated" sin salvaguardas: puede generar contenido dañino, ilegal o sensible sin rechazo, por lo que no debe exponerse sin moderacion adicional en produccion ni a usuarios no supervisados.
- Riesgo de alucinacion: al ser un modelo de 11,96 B orientado a codigo y sin datos de benchmarks, no hay evidencia en la informacion disponible de su fiabilidad factual; las salidas deben verificarse.
- Longitud de contexto no disponible: no se puede dimensionar el uso en tareas de repositorios grandes o documentos extensos.
- Idiomas soportados no disponibles: no se garantiza un rendimiento multilingue consistente, especialmente en castellano.
- Licencia Apache-2.0 indicada por ggufvault, pero el linaje incluye modelos de terceros (huihui-ai, yuxinlu1, y la familia Gemma); conviene verificar las condiciones de licencia de todos los eslabones antes de un uso comercial.
- La cuantizacion Q6_K introduce perdida de precision respecto al modelo en punto flotante; el impacto concreto en calidad no esta documentado.
- Sin resultados de benchmarks: no hay numeros publicados para evaluar su rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni de validacion independiente.
- Los ficheros iQuants y otras cuantizaciones estan en repositorios separados, lo que hay que tener en cuenta al automatizar descargas.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated
- Linaje upstream: https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1
- Repositorio i-GGUF (iQuants): https://huggingface.co/ggufvault/Huihui-gemma-4-12B-coder-fable5-composer2.5-v1-abliterated-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
