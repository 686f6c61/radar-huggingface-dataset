# muzammilsoft/Zool-AI-FT_g3n

## Resumen
Zool-AI-FT_g3n es un ajuste fino (QLoRA con Unsloth) de Gemma 3n E4B-it, el modelo multimodal abierto de Google orientado a dispositivos con arquitectura MatFormer y atencion lineal/parcial. Lo publica el usuario `muzammilsoft` como parte del proyecto Zool-AI, con el objetivo de obtener un asistente conversacional que entienda y responda en dialecto sudanes, sin perder las capacidades del modelo base en arabe estandar e ingles.

La version actual es la v3, marcada explicitamente como experimental por el autor. El entrenamiento se hizo con un conjunto reducido de datos sinteticos (240 ejemplos SFT, 60 de replay general y 12 de replay con imagen), congelando las torres de vision y audio y ajustando unicamente las capas de lenguaje. El repositorio incluye pesos completos combinados en safetensors, un adaptador LoRA, una cuantizacion GGUF Q4_K_M y una pequena variante LiteRT-LM para telefono derivada de Gemma 3 1B-it, no del E4B.

Su relevancia practica es doble: por un lado ejemplifica el flujo real de fine-tuning ligero sobre un modelo multimodal y cuantizado, incluyendo evaluaciones antes/despues y criterios de rechazo de versiones degradadas; por otro, documenta de forma honesta las limitaciones del dialogo dialectal arabe, donde los datos revisados por nativos son el cuello de botella, no el ajuste de hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Google Gemma 3n (familia MatFormer, torres de vision y audio congeladas en el ajuste) |
| Parametros totales | No disponible de forma verificada (no se infieren a partir del tamano del repo; el autor indica alcance del recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para la version E4B; la variante de telefono LiteRT-LM se exporta con cache de 1024 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M; LiteRT-LM con `dynamic_wi4b32_afp32` (y una variante int8 de 1,04 GB probada aparte); LoRA sin cuantizar en safetensors |
| Idiomas soportados | Arabe (con ajuste a dialecto sudanes) e ingles |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (modelo combinado), adapter LoRA, GGUF, `.litertlm` (variante de telefono) |

## Arquitectura y entrenamiento
El modelo parte de Gemma 3n E4B-it, un modelo instructivo de Google disenado para ejecucion en dispositivos, con torres de vision y audio y una arquitectura basada en MatFormer (submodelos elastically extraibles) junto con mecanismos de atencion eficiente en memoria. El ajuste se realizo con QLoRA mediante Unsloth, aplicando LoRA solo a las capas de lenguaje mientras se congelaban las torres de vision y audio.

La receta concretada en la model card: rango LoRA r=8, learning rate 5e-5, dos epocas, entrenamiento de tipo completion-only y dropout de 0,05. La perdida de evaluacion paso de 2,096 a 1,837. Los datos son sinteticos y propios: 240 ejemplos de SFT en dialecto sudanes (variantes de este, norte, oeste y jerga juvenil), 60 ejemplos de replay general para preservar capacidades y 12 ejemplos de imagen para evitar el olvido de la torre multimodal. Se reservo una evaluacion ciega de 40 ejemplos fuera de entrenamiento. El autor documenta que la v1 se rechazo por degradacion de respuestas y que la v2 fue segura pero con efecto minimo; no se menciona RLHF ni DPO.

Ademas, el repositorio incluye una version de telefono LiteRT-LM construida desde un modelo base distinto y mucho mas pequeno (Gemma 3 1B-it) con LoRA sobre los mismos datos, exportada con librit-torch a `dynamic_wi4b32_afp32` y cache 1024. La conversion de la variante E4B a `.litertlm` no se completo: el proceso de exportacion fue abortado por falta de memoria (OOM) en Kaggle en dos ocasiones.

## Capacidades
- Generacion de texto conversacional en arabe (con aproximacion al dialecto sudanes) e ingles.
- Capacidades heredadas del modelo base: razonamiento general, codigo y aritmetica basica, que el autor reporta preservadas en la comparacion antes/despues de 20 preguntas.
- Multimodalidad heredada del base (vision y audio), con las torres congeladas y solo 12 ejemplos de replay de imagen, por lo que la calidad multimodal no esta evaluada de forma detallada.
- Adaptacion de estilo a contextos cotidianos sudaneses: mercado, electricidad, reuniones familiares y correccion de frases.
- Identidad controlada mediante prompt de sistema: el autor advierte que la identidad de Zool-AI no emerge de los pesos por si sola.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en agentes.
- No se documenta modo de razonamiento extendido, etiquetas think ni decodificacion especulativa especifica del ajuste.

## Casos de uso
- Asistente conversacional en dialecto sudanes orientado a comunidad local: el modelo responde en registro cercano al habla cotidiana gracias al SFT sobre 240 ejemplos de variantes regionales, y mantiene el arabe estandar como respaldo cuando la consulta es formal.
- Prototipos de atencion al cliente en mercados araboparlantes: conversaciones multi-turno cortas sobre tramites, precios o servicios, con el modelo base E4B ejecutado en servidor mediante safetensors o GGUF.
- Evaluacion de metodologias de fine-tuning ligero: el repositorio funciona como caso de estudio reproducible con QLoRA r=8, dos epocas y un conjunto de evaluacion ciega de 40 ejemplos, util para equipos que quieran medir el efecto real de un ajuste dialectal.
- Generacion de codigo y apoyo a la programacion en contexto arabe: el autor verifica que las habilidades de codigo del base se mantienen tras el ajuste, por lo que sirve para asistentes de programacion que ademas respondan en arabe conversacional.
- Despliegue en escritorio o instancias pequenas con llama.cpp: la cuantizacion Q4_K_M permite servidores ligeros y pruebas locales sin GPU de gran formato (latencia no documentada).
- Aplicacion movil sin conexion con la variante LiteRT-LM: el archivo de 0,58 GB se importa en el motor LiteRT/MediaPipe para dispositivos de gama baja, con prefill medido de 82,45 tok/s y decode de 21,41 tok/s en CPU compartida.
- Investigacion de datos sinteticos para dialectos arabes: el repositorio documenta que las lagunas en vocabulario dialectal (palabras concretas del sudanes) requieren datos revisados por nativos o una capa RAG, lo que lo convierte en punto de partida para curar nuevos corpora.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor proporciona unicamente metricas propias: eval_loss de 2,096 a 1,837 en el ajuste y una comparacion cualitativa antes/despues sobre 20 preguntas, con respuestas v3 mas cortas y mas cercanas al sudanes en contextos de mercado, electricidad, tertulia y correccion de frases. Para la variante de telefono LiteRT-LM se reportan cifras de rendimiento del runtime en CPU compartida: prefill 82,45 tok/s, decode 21,41 tok/s y 0,82 s hasta el primer token tras la inicializacion, que el propio autor advierte que variaran en telefono real.

## Requisitos de hardware
- La model card no incluye VRAM estimada y advierte de forma explicita que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar ni del tamano del repositorio (21,3 GB, que incluye multiples formatos y artefactos).
- Para el archivo GGUF Q4_K_M el autor indica expresamente que esta destinado a llama.cpp en servidor, ordenador o InstaBox, no como formato de aplicacion movil; no se dan cifras de memoria.
- El modelo combinado en safetensors esta pensado para ejecucion con transformers en la nube o en escritorio, segun la propia model card.
- Para la variante de telefono LiteRT-LM (0,58 GB) se asume un dispositivo movil con motor LiteRT/MediaPipe; el autor la describe como experimental para telefonos de gama baja y no como sustituto del E4B.
- Opciones de despliegue documentadas: llama.cpp sobre GGUF, transformers sobre safetensors y el motor LiteRT/MediaPipe del ecosistema de la aplicacion Zool-AI; no se mencionan vLLM, TGI, Ollama ni otros banners.
- La conversion del E4B a `.litertlm` fallo por OOM en Kaggle con int4, lo que segun el autor indica requisito de una maquina con mas memoria o de un base E2B.
- No hay datos de latencia ni throughput para la version E4B; solo las cifras citadas para la variante LiteRT-LM en CPU compartida.

## Comparativa con modelos similares

| Modelo | Base / tamano | Contexto | Ajuste dialectal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zool-AI-FT_g3n v3 | Gemma 3n E4B-it (tamano no disponible de forma verificada) | No disponible (cache 1024 en la variante de telefono) | Si, 240 ejemplos sinteticos de sudanes | Gemma Terms of Use | Hugging Face, safetensors, LoRA, GGUF y `.litertlm` parcial |
| google/gemma-3n-E4B-it | Modelo base multimodal de Google | No disponible | No | Gemma Terms of Use | Hugging Face y canales oficiales de Google |
| Variante de telefono incluida (derivada de Gemma 3 1B-it) | Menor y solo texto | 1024 | Si, datos sinteticos similares | Gemma Terms of Use | Incluida en el repositorio como `.litertlm` |
| Otros ajustes dialectales sobre Gemma 3n | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Version experimental v3: el autor la declara explicitamente como no final y advierte que el sudanes solo mejora parcialmente en estilo y partes del significado.
- Vocabulario dialectal incompleto: palabras concretas como ciertas expresiones habituales del sudanes no se aprenden con los datos actuales; el autor indica que hacen falta datos revisados por nativos o una capa RAG, no mas iteraciones de entrenamiento.
- Identidad inestable: sin prompt de sistema, las variantes pueden atribuirse a Google o no adoptar la identidad prevista; el comportamiento debe fijarse por instrucciones.
- La variante de telefono es sensiblemente peor que la version E4B: arabe comprensible en general, sudanes parcial, numerosas palabras extranas o erroneas, y la identidad sigue atribuyendose a Google sin prompt de sistema.
- La aplicacion de telefono Zool-AI no admite GGUF, y la conversion de la version E4B a `.litertlm` no esta terminada; los archivos del repo sirven para pruebas en nube o escritorio, no para instalacion directa en la app.
- Licencia Gemma: el uso esta sujeto a los Gemma Terms of Use, con obligaciones de redistribucion y aviso que deben respetarse; el repositorio incluye `GEMMA_TERMS_OF_USE.txt`.
- Riesgo de alucinacion: al derivar de un modelo base instructivo con ajuste minimo y datos sinteticos pequenos, no hay evaluacion sistematica de veracidad ni de tasas de alucinacion.
- Sin benchmarks publicos ni datos de seguridad; la evaluacion es cualitativa sobre 20 preguntas y una validacion ciega de 40 ejemplos.
- Seleccionencias y sesgos del base no corregidos: el ajuste congelado de las torres y el uso de datos sinteticos no mitigan sesgos heredados de Gemma 3n.
- Advertencia del propio autor: no inferir el tamano de parametros ni la memoria necesaria a partir del recuento de parametros sin verificar ni del tamano del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/muzammilsoft/Zool-AI-FT_g3n
- Modelo base: https://huggingface.co/google/gemma-3n-E4B-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Pagina oficial de Gemma (documentacion): https://ai.google.dev/gemma
- Repositorio de Unsloth (herramienta de QLoRA citada por el autor): https://github.com/unslothai/unsloth
- llama.cpp (runtime para GGUF): https://github.com/ggml-org/llama.cpp
- LiteRT-LM / MediaPipe (runtime de la aplicacion movil): https://ai.google.dev/edge
- No se han encontrado articulos, papers, demos ni repositorios independientes del proyecto Zool-AI en la informacion disponible.
