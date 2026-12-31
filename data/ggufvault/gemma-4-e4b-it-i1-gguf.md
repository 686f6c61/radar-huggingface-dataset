# ggufvault/gemma-4-E4B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-i1-GGUF` es una cuantización GGUF en formato iMatrix (perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`) del modelo multimodal `google/gemma-4-E4B-it`, publicada por el usuario ggufvault el 14 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. El objetivo es permitir la ejecución local del modelo original en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo el proyector multimodal (`mmproj`) necesario para las capacidades de visión.

El modelo base pertenece a la familia Gemma 4 de Google y emplea la arquitectura `Gemma4ForConditionalGeneration`, con unos 8.000 millones de parámetros según la model card (7.518.069.290 parámetros según los metadatos del Hub) y una longitud de contexto no especificada en la información disponible. Su relevancia actual radica en que ofrece una vía práctica de despliegue local de un modelo instruido con soporte de imagen y texto, bajo licencia Apache 2.0, lo que elimina las restricciones habituales de las licencias Gemma.

La cuantización se ha generado con pesos ponderados por iMatrix usando un corpus de calibración híbrido (chat, tool calling, código y chain-of-thought) denominado `bartowski_v6`, con `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración. El repositorio ocupa 17,5 GB e incluye la plantilla de chat Jinja2 canónica de Gemma 4 lista para `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal imagen-texto) |
| Parametros totales | 8,00B (model card); 7.518.069.290 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, mas fichero mmproj para el componente de vision |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | google/gemma-4-E4B-it |
| Linea upstream | google/gemma-4-E4B |
| Metodo de cuantizacion | iMatrix ponderado con llama.cpp + mmproj |
| Perfil de proteccion de tensores | sota_protect (corpus de referencia bartowski_v6) |
| Corpus de calibracion | bartowski_v6: Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca |
| Parametros de calibracion | --chunks 40, --chunk 512 (~20.480 tokens) |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja) |
| Tokens de parada | `<turn|>` y `<eos>` |
| Defaults de generacion | temperature=1.0, top_p=0.95, top_k=64 |
| Tamano del repositorio | 17,5 GB |
| Descargas y likes | 8.047 descargas, 3 likes |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un modelo condicional de Google con arquitectura `Gemma4ForConditionalGeneration`, orientada a tareas image-text-to-text y any-to-any. La model card no detalla la composición interna de bloques (tipo de atención, capas, dimensiones ocultas) ni el número total de tokens de entrenamiento, por lo que esos datos figuran como no disponibles. Lo que sí se documenta es el formato de conversación Gemma 4 Turn Format, con roles `system`, `user` y `model`, tokens de cierre `<turn|>` y token de fin `<eos>`, además de una plantilla Jinja2 con macros específicas para formatear parámetros de herramientas (tipos, enumeraciones, arrays y objetos anidados), lo que indica soporte nativo y cuidado de tool calling.

El entrenamiento del modelo base (RLHF, DPO, mezcla del dataset) no se describe en la información proporcionada. La parte de entrenamiento documentada corresponde al proceso de cuantización: ggufvault genera los ficheros GGUF con llama.cpp aplicando una ponderación iMatrix que protege los tensores sensibles (`sota_protect`) usando el corpus `bartowski_v6`, una mezcla estratificada de conversación multiturno, llamadas a funciones, matemáticas con cadena de pensamiento (GSM8K) e instrucciones de código Python. La calibración se ejecuta con 40 fragmentos de 512 tokens, lo que supone unos 20.480 tokens. El repositorio separa además el proyector multimodal en un fichero `mmproj`, necesario para que llama.cpp pueda procesar imágenes junto al texto.

## Capacidades

- Generación de texto conversacional en formato turno a turno, con plantilla Gemma 4 Turn Format y soporte de roles de sistema, usuario y modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text y etiqueta any-to-any), mediante el proyector multimodal `mmproj` incluido en el repositorio.
- Instrucciones y diálogo multiturno (variante `-it`), con tokens de parada propios.
- Tool calling y function calling: la plantilla Jinja2 define macros de formateo de parámetros con descripciones, tipos, enumeraciones, arrays y objetos anidados, lo que indica soporte estructurado de herramientas.
- Razonamiento con cadena de pensamiento (el corpus de calibración incluye chain-of-thought matemático y la plantilla menciona el orden de contenido de "thinking"; no se usan aquí las etiquetas literales).
- Matemáticas y resolución de problemas (la calibración incluye GSM8K).
- Generación de código e instrucciones de programación (la calibración incluye Python code instructions).
- Capacidades multilingües: no disponibles como dato explícito en la información proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` figura en el repositorio.

## Casos de uso

- Asistente local de visión para escritorio: usando el fichero GGUF y el `mmproj` en llama.cpp o LM Studio, un usuario puede enviar capturas de pantalla junto con preguntas en lenguaje natural. Es adecuado porque el repositorio empaqueta ambos componentes y la cuantización IQ4 permite ejecutarlo en equipos consumer.
- Automatización de atención al cliente con soporte multimodal: el modelo puede gestionar conversaciones multiturno en las que el cliente adjunta imágenes (por ejemplo, fotografías de un producto defectuoso) y combinar esa información con la plantilla de roles sistema/usuario/modelo. La licencia Apache 2.0 facilita el uso comercial sin las cláusulas adicionales de las licencias Gemma anteriores.
- Punto de entrada de datos con tool calling: la plantilla incorpora macros para describir funciones con parámetros tipados, por lo que el modelo puede emitir llamadas estructuradas a APIs internas en flujos de integración de datos, con el backend llama.cpp validando la salida.
- Generación de código en local: al haberse calibrado con instrucciones de Python y razonamiento matemático, resulta útil para autocompletar o explicar scripts en entornos sin conexión, con la salvedad de que no se publican benchmarks de HumanEval ni similares en esta ficha.
- Docencia e investigación sobre cuantización: el repositorio documenta de forma explícita el corpus de calibración, los parámetros `--chunks 40 --chunk 512` y el perfil `sota_protect`, lo que lo convierte en un material reproducible para estudiar el impacto de iMatrix frente a K-quants estáticas en modelos multimodales de ~8B.
- Despliegue en servidores con Open WebUI o Jan: la compatibilidad con `--jinja` y la plantilla embebida permiten exponer el modelo tras una interfaz conversacional, útil en equipos con una única GPU de consumo o incluso CPU con IQ3_M.
- Filtrado y catalogación de imágenes en pipelines internos: el modelo puede recibir una imagen y un texto descriptivo y devolver una clasificación o resumen, como etapa previa a un sistema de gestión documental, dado que el coste de inferencia local con IQ4 es sustancialmente menor que el de un modelo en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un perfil de cuantizacion protegido y un corpus de calibracion, así como la etiqueta `eval-results`, pero no incluye tablas con valores concretos de MMLU, HumanEval, GSM8K ni métricas de visión, por lo que no es posible proporcionar cifras fiables.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según el tamaño de los ficheros GGUF, no confirmada en la información proporcionada):
  - IQ3_M: aproximadamente 3,5-4,5 GB de pesos, más el overhead de contexto y del proyector mmproj.
  - IQ4_XS: aproximadamente 4,3-5 GB.
  - IQ4_NL: aproximadamente 4,5-5,5 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de modelo (~8B en 4 bits), encajan GPUs consumer con 8 GB o más de VRAM, como RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070 o superiores; en entornos server, A10G, L4, A100 o H100 permitirían mayor contexto y concurrencia.
- ¿Cabe en GPU consumer? Con IQ3_M e IQ4_XS es razonable en GPUs de 8 GB; con IQ4_NL conviene disponer de 10-12 GB o más para dejar margen al contexto y al proyector de visión.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, tal como enumera la model card. El repositorio es compatible con plantilla Jinja2 (`--jinja`). No se documenta compatibilidad con vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles.
- Nota: el repo ocupa 17,5 GB porque contiene varias cuantizaciones; el usuario solo necesita descargar la variante y el `mmproj` que vaya a utilizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-i1-GGUF (esta ficha) | ~8B | no disponible | GGUF i1 (IQ4_NL, IQ4_XS, IQ3_M) + mmproj | Apache 2.0 | Hugging Face, uso con llama.cpp/Ollama/LM Studio |
| ggufvault/gemma-4-E4B-it-GGUF (K-quants estaticas) | ~8B | no disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Hugging Face, referenciado en la model card |
| google/gemma-4-E4B-it (modelo base) | ~8B | no disponible | transformers (safetensors, no confirmado en la ficha) | Apache 2.0 | Hugging Face, modelo oficial de Google |
| google/gemma-4-E4B (pre-entrenado) | ~8B | no disponible | transformers | Apache 2.0 | Hugging Face, linea upstream |

La comparativa se limita a variantes del mismo modelo base y a su pre-entrenado, ya que la información proporcionada no incluye resultados de rendimiento de terceros ni modelos equivalentes de otros fabricantes. No se dispone de datos para afirmar superioridad de la versión iMatrix frente a las K-quants estaticas en tareas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos en la información proporcionada; al proceder de un modelo base de Google y de un corpus de calibración mixto, cabe esperar los sesgos habituales de los datos web y de instrucciones, pero no hay evidencia cuantificada.
- Riesgo de alucinación: no documentado. Al ser un modelo de ~8B cuantizado a 4 y 3 bits, la precisión puede degradarse respecto a la versión en punto flotante, especialmente con IQ3_M.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada en la información disponible y los idiomas soportados figuran como no disponibles. No se puede confirmar el comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero es obligatorio conservar los avisos de licencia y atribución; conviene verificar la licencia del modelo base `google/gemma-4-E4B-it`, que la model card también declara como apache-2.0.
- Cuantización a 3 y 4 bits: la calibración se realizó con solo ~20.480 tokens; los modelos multimodales suelen ser sensibles a la cuantización del proyector de visión, y no hay evaluación publicada del impacto de IQ3_M e IQ4_XS en tareas de imagen.
- Formato y plantilla: el uso correcto requiere cargar la plantilla de chat embebida con `--jinja`; una plantilla incorrecta o la ausencia de los tokens de parada `<turn|>` y `<eos>` puede provocar respuestas mal formateadas o generación infinita.
- Compatibilidad del runtime: la model card cita llama.cpp, Ollama, LM Studio, Jan y Open WebUI, pero no garantiza el funcionamiento en vLLM, TGI u otros servidores; la etiqueta `endpoints_compatible` apunta a endpoints del Hub, no a un servidor de inferencia propio.
- Repositorio de terceros: `ggufvault` no es el autor del modelo original; los datos de calibración, la cuantización y los perfiles de protección son responsabilidad del cuantizador y no han sido auditados por Google.
- Sin benchmarks: no se han publicado métricas que respalden el rendimiento; no debería usarse en producción sin evaluación previa en el dominio objetivo.

## Enlaces

- Página del modelo: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de K-quants estaticas: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea upstream pre-entrenada: https://huggingface.co/google/gemma-4-E4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
