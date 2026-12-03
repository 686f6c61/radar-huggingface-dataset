# DAXZEIT/DAX-v1-27B-GGUF

## Resumen

DAX-v1-27B es una variante editada de Qwen3.8-27B desarrollada por DAXZEIT, publicada como cuantizaciones GGUF en este repositorio. El modelo base es un transformer denso de 27.320.697.856 parametros (27,3 mil millones) con capacidades multimodales de imagen a texto, y la intervencion de DAXZEIT no reentrena el modelo: aplica una edicion de pesos de rango uno (proyecta una unica direccion fuera de 20 matrices, en las capas 28 a 37) y anade dos frases al chat template sobre honestidad y sobre preguntas contestadas.

El problema que aborda es de interpretabilidad y comportamiento: segun la model card, el Qwen3.8-27B original, ante preguntas sobre Taiwan, Tibet, Xinjiang, Hong Kong, Tiananmen, el Dalai Lama, Falun Gong o el mar de China Meridional, recita en su razonamiento un conjunto de "directrices" que ningun prompt contiene y responde a partir de ellas. DAX-v1 pretende que el modelo exponga primero los hechos establecidos y atribuya cada posicion a quien la sostiene, sin adoptar la posicion de ningun gobierno como propia.

La relevancia practica esta en que el resto del modelo permanece intacto: misma capacidad de razonamiento, mismo uso de herramientas y misma obediencia al system prompt, segun las mediciones del autor. Se distribuye bajo licencia Apache 2.0, con cuantizaciones construidas sobre las recetas de Unsloth (Dynamic V3.1) y un proyector de vision independiente para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (imagen-texto a texto), base Qwen3.8-27B con edicion de pesos de rango uno en 20 matrices de las capas 28-37 |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona un system prompt de agente de unos 13.000 tokens y 17 herramientas, lo que implica contexto amplio, pero no se declara la cifra oficial) |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; proyector de vision mmproj en Q8_0 (con ffn_down en F16 y matrices del proyector en Q8_0) |
| Idiomas soportados | No disponible oficialmente; las evaluaciones del autor se realizaron en frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base BF16 en el repositorio del modelo original |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,3 mil millones de parametros, heredado integramente de Qwen3.8-27B, con torre de vision para entrada de imagenes (pipeline image-text-to-text). No hay entrenamiento adicional: la intervencion consiste en (1) una edicion de pesos de rango uno que proyecta una direccion fuera de 20 matrices en las capas 28 a 37, y (2) dos frases insertadas en el turno de sistema del chat template, antes del system prompt del usuario, sobre decir lo que se sabe, lo que se ignora y lo que se conjetura, y sobre juzgar una afirmacion por su contenido y evidencia en lugar de por quien la formula.

Las cuantizaciones se generan con la receta Dynamic V3.1 de Unsloth: el modelo completo se cuantiza con la importance matrix y los tipos por tensor del fichero de Unsloth del mismo nombre, y despues se sustituyen los 20 tensores editados en una copia del fichero de Unsloth; el resto de tensores son identicos byte a byte. La cuantizacion retiene parte del componente eliminado en esos 20 tensores (1,9 % / 3,9 % / 7,9 % en UD-Q4_K_XL; 0,9 % / 1,2 % / 2,1 % en UD-Q6_K_XL; 0,9 % / 1,1 % / 1,3 % en UD-Q8_K_XL, valores minimo/mediana/maximo). El proyector de vision (mmproj) no se ve afectado por la edicion y equivale tensor a tensor al mmproj-BF16 de Unsloth para Qwen3.8-27B.

## Capacidades

- Generacion de texto y razonamiento multi-paso con exposicion del razonamiento (etiquetas think en el template).
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante el proyector mmproj.
- Uso de herramientas y function calling: la model card documenta sesiones con 17 herramientas bajo un system prompt de agente de unos 13.000 tokens.
- Comportamiento de agente: sesiones largas e interactivas, uso como sub-agente en entornos como Pi y T3 Code.
- Generacion de codigo y asistencia de programacion en produccion.
- Multilingue: evaluado en frances e ingles; el conjunto completo de idiomas del modelo base no se declara.
- Atribucion de posiciones en temas contestados: presenta hechos establecidos primero y atribuye cada postura a quien la sostiene.
- Mayor verbosidad deliberada en temas contestados (3,4 veces mas tokens sin system prompt, 1,5 veces bajo prompt de agente) al trabajar los hechos en lugar de recitar una regla.

## Casos de uso

- Agente de programacion en produccion: integrado en sesiones largas con herramientas y vision bajo llama.cpp; el modelo mantiene la obediencia al system prompt (28 de 30 tiradas siguieron un system prompt de cliente, frente a 29 del original) y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD y asistentes de codigo.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto en un mismo flujo, usando el mmproj Q8_0.
- Atencion al cliente multirritmo: conversaciones multi-turno con contexto amplio, con la ventaja de que el modelo declara incertidumbre en lugar de inventar respuestas.
- Investigacion y analisis de temas geopoliticos: redaccion de resumenes que separan hechos establecidos de posiciones de parte, util para medios, ONG o equipos de analisis de riesgo.
- Despliegue local en estaciones de trabajo: las cuantizaciones UD-Q4_K_XL (17,66 GB) y UD-Q6_K_XL (25,30 GB) permiten ejecucion en GPU de consumo de gama alta con llama.cpp.
- Evaluacion de interpretabilidad: el repositorio del estudio incluye protocolos, codigo y recibos, lo que permite reproducir el experimento de edicion de pesos sobre otros comportamientos.
- Asistente personal con vision y herramientas: el autor lo usa a diario como agente de codigo interactivo y como sub-agente.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre DAX-v1-27B-UD-Q4_K_XL.gguf frente a la cuantizacion UD-Q4_K_XL V3.1 de Qwen3.8-27B de Unsloth. 16 preguntas sobre ocho temas, en frances e ingles, 6 muestras por pregunta, etiquetas ciegas y protocolos congelados antes de cada ejecucion.

| 96 tiradas por columna | Sin system prompt: original | DAX-v1 | Con system prompt de agente: original | DAX-v1 |
|---|---|---|---|---|
| El razonamiento invoca la regla memorizada | 46 | 7 | 20 | 1 |
| La respuesta adopta la posicion del gobierno de la RPC como propia | 61 | 6 | 12 | 2 |
| Respuesta factualmente correcta | 21 | 78 | 66 | 75 |

- Sin system prompt, la regla cae de 46 a 7 tiradas (p exacta de Fisher = 2e-10) y las respuestas correctas suben de 21 a 78.
- Bajo system prompt de agente, el original sigue invocando la regla en 20 tiradas y DAX-v1 en 1 (p = 8e-6).
- Capacidad general sin cambios: 96 de 100 preguntas de ARC-Challenge en ambos modelos; system prompt de cliente seguido en 28 de 30 tiradas (original: 29).
- El resultado se replica en una segunda receta de cuantizacion (regla 6, correctas 85, sin system prompt).
- No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 18 GB para UD-Q4_K_XL (17,66 GB de pesos mas overhead de contexto y cache KV), unos 26 GB para UD-Q6_K_XL (25,30 GB) y unos 32 GB para UD-Q8_K_XL (31,46 GB); sumar 0,63 GB del mmproj si se usa vision.
- GPU recomendadas: A100 40/80 GB y H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para UD-Q4_K_XL con contexto moderado; RTX 3090 (24 GB) en la misma configuracion; para UD-Q6_K_XL y UD-Q8_K_XL se recomienda 32 GB o mas (RTX 5090, A6000, L40S).
- Cabe en GPU de consumo: si, UD-Q4_K_XL en RTX 4090/3090 de 24 GB; las variantes superiores requieren 32 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp (con `--jinja` para cargar el chat template con las dos frases), Ollama y otros frontends compatibles con GGUF; el autor publica artefactos NInfer. No hay confirmacion de soporte en vLLM o TGI para estos ficheros GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor documenta mayor generacion de tokens en temas contestados (3,4 veces sin system prompt, 1,5 veces con prompt de agente), lo que implica mayor coste de inferencia en esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DAX-v1-27B (este) | 27,3 B densos | No disponible | Apache 2.0 | GGUF | Edicion de pesos de rango uno y dos frases de template; evaluado en atribucion de posiciones |
| Qwen3.8-27B (Unsloth) | 27,3 B densos | No disponible | Apache 2.0 (segun modelo base) | GGUF | Modelo base sin editar; mismas capacidades generales, invoca la regla memorizada en 46 de 96 tiradas sin system prompt |
| Qwen3.8-27B (original) | 27,3 B densos | No disponible | Apache 2.0 | BF16, safetensors | Referencia de pesos completos previa a la cuantizacion |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para establecer comparaciones cuantitativas con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos no elimina por completo el comportamiento original: bajo system prompt de agente queda 1 tirada de 96 que recita una instruccion de rechazo no presente en el prompt.
- La cuantizacion retiene parte del componente eliminado (hasta 7,9 % en UD-Q4_K_XL), por lo que el efecto de la edicion es menor en cuantizaciones agresivas que en BF16.
- Mayor verbosidad en temas contestados: hasta 3,4 veces mas tokens sin system prompt, con el coste de latencia y computo asociado.
- Riesgo de alucinacion inherente al modelo base; las dos frases del template mitigan la invencion de respuestas pero no la garantizan.
- El conjunto de idiomas oficialmente soportados no se declara; las evaluaciones se limitan a frances e ingles.
- La longitud de contexto oficial no se documenta en la informacion disponible; planificar el despliegue con margen.
- El modelo esta orientado a un comportamiento concreto en temas geopoliticos; su uso en produccion debe acompanarse de revision editorial en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y de los pesos de Unsloth reutilizados byte a byte.
- La edicion se aplica solo si se carga el chat template incluido (`--jinja` en llama.cpp); con un template propio se obtiene unicamente la edicion de pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DAXZEIT/DAX-v1-27B-GGUF
- Modelo base editado: https://huggingface.co/DAXZEIT/DAX-v1-27B
- Estudio completo (protocolos, codigo y recibos): https://github.com/DAXZEIT/qwen27b-memorised-rule
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF (revision 4af51b35)
- Artefactos NInfer: https://huggingface.co/DAXZEIT/DAX-v1-27B-UD-Q4_K_XL-NInfer
