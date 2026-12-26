# gorpix/Hieronymus-2.4M

## Resumen

Hieronymus-2.4M es un modelo de lenguaje de 2,4 millones de parámetros desarrollado por gorpix (bajo el nombre de proyecto "Hieronymus 1.0"), pensado como un asistente conversacional mínimo que quepa en un disquete de 1,44 MB y funcione sin conexión en un PC con Windows 3.1 y un 486DX2. Deriva de Tiny 2.1 de WollyMonjac (licencia MIT) y se distribuye en safetensors FP32, en binarios cuantizados propios y como imágenes de disquete de 3,5 pulgadas.

El modelo resuelve el problema de demostrar que un transformer decodificador completo puede entrenarse con cuantización desde el primer paso (QAT) y ejecutarse en hardware de los años 90. Incorpora innovaciones poco habituales a esta escala: atención con consultas agrupadas (GQA), ReLU² en la FFN, bucle de capas (layers 2–3 se ejecutan dos veces con gates aprendidos, 9 pasadas de capa por token) y una memoria de n-gramos hash opcional llamada Engram de 2,1 M de parámetros adicionales.

Su relevancia actual es de investigación y didáctica: es un caso extremo de eficiencia, con contexto de 256 tokens, vocabulario BPE de 1.024 tokens, entrenamiento mayoritariamente sintético y resultados modestos en benchmarks (32,3 % en ARC-Easy, 65,6 % en BLiMP). No está pensado para uso en producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador solo, pre-norm con RMSNorm, embeddings posicionales rotatorios (RoPE), embeddings de entrada/salida ligados, 7 capas físicas con bucle en las capas 2–3 (9 pasadas por token), anchura 192, GQA 6 cabezas de consulta / 2 de clave-valor con tamaño de cabeza 32, FFN de 576 ocultas con ReLU², más memoria n-gram (Engram) opcional de 32.768 × 64 en tabla hash de 2-, 3- y 4-gramos leída tras el bucle |
| Parámetros totales | 2.436.674 (backbone) + 2.109.442 (Engram opcional) |
| Parámetros activos | No aplica: no es MoE (todas las capas se ejecutan en cada token; 9 pasadas de capa por token) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | IQ4_NL_M (etiqueta del proyecto, no un tipo de llama.cpp): mezcla de 4 bits no uniforme (entrada de FFN), 5 bits no uniforme (atención y salida de FFN) y 7 bits uniforme (embeddings y última capa), con escalas por fila. Engram a 4 bits. Backbone en FP32 sin cuantizar también disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), binarios cuantizados propios (`.BIN`), imágenes de disquete de 1,44 MB (`.IMG`); GGUF disponible en el repositorio de onicubag (no ejecutable en llama.cpp según la model card) |

## Arquitectura y entrenamiento

El backbone es un transformer decodificador pre-norm con RMSNorm, RoPE y embeddings ligados. Cuenta con 7 capas físicas de anchura 192; las capas 2 y 3 se recorren una segunda vez con ganancias de normalización propias y gates de mezcla aprendidos (0,29 y 0,58), lo que da 9 pasadas de capa por token. La atención usa GQA con 6 cabezas de consulta y 2 de clave-valor, con tamaño de cabeza 32. La FFN tiene 576 unidades ocultas con ReLU al cuadrado. Opcionalmente se añade Engram, una tabla hash de 32.768 entradas de dimensión 64 con buckets de 2-, 3- y 4-gramos, leída tras el bucle de capas y sumada mediante un gate coseno aprendido. El vocabulario es BPE a nivel de carácter de 1.024 tokens (97 caracteres base y 927 fusiones).

El entrenamiento partió de pesos aleatorios durante 350.000 pasos con batch de 64 y el optimizador SNOO, usando QAT desde el paso 1 (las filas de embedding se limitan a ±44 códigos). Los datos son mayoritariamente generados por programa: ejercicios de razonamiento, historias con trazas, llamadas a herramientas y diálogo, con respuestas y trazas calculadas por código, más grupos de hechos curados y un 16 % de prosa limpia. Los tres últimos checkpoints se promediaron, se pulieron 25.000 pasos con tasa de aprendizaje baja y se promediaron al 50 % con el promedio sin pulir. Existen dos modos: STD (solo backbone) y PRO (añade la memoria Engram, que mejora sobre todo el recuerdo de hechos y formulaciones entrenadas).

## Capacidades

- Generación de texto y respuestas factuales cortas sobre ciencia, geografía, animales y temas cotidianos, en una a tres frases.
- Razonamiento escrito para puzzles de ordenación y problemas narrativos de varios pasos, con trazas explícitas que terminan en "So ...".
- Llamada a herramientas integradas: calculadora aritmética, temporizador/reloj y fecha, notas, cuenta atrás, dados y lanzamiento de monedas, y conversión entre hexadecimal, binario y decimal.
- Conversación de corto alcance: mantiene el turno anterior y recuerda datos del usuario dentro de la ventana de 256 tokens.
- Reconocimiento de entidades desconocidas: responde explícitamente que no conoce a la persona inventada.
- Generación de chistes y respuestas conversacionales simples.
- Modo PRO con memoria de n-gramos para recuperación de hechos aprendidos.
- No dispone de capacidades de visión, audio, tool calling externo ni agentes multi-paso fuera de las herramientas integradas.

## Casos de uso

- Demostración de IA en hardware retro: ejecución completa del modelo desde un disquete en Windows 3.1 sobre un 486DX2, útil para exhibiciones de historia de la informática y material docente.
- Investigación en QAT extremo: reproducción de un pipeline de cuantización desde el paso 1 con un modelo que cabe en 2,10 MB, como banco de pruebas de técnicas de compresión a escala mínima.
- Estudio de arquitecturas con bucle de capas: el diseño de reutilización de capas 2–3 con gates aprendidos permite analizar el compromiso entre profundidad efectiva y número de parámetros.
- Análisis de memorias n-gram hash: comparación entre los modos STD y PRO para medir cuánto aporta una tabla de 2,1 M de parámetros a la recuperación de hechos en un modelo de 2,4 M.
- Asistente de escritorio sin conexión para tareas acotadas: respuestas a preguntas breves, conversión de bases numéricas, reloj y notas en entornos aislados.
- Evaluación de tokenizadores BPE pequeños: el vocabulario de 1.024 tokens sirve para estudiar la relación entre granularidad del tokenizador y calidad en tareas de razonamiento.
- Educación en mecánica de transformers: el motor Python de 42 KB (`hieronymus.py`, Python + NumPy) permite inspeccionar cada paso de inferencia en un aula.
- Banco de pruebas de cuantización mixta no uniforme: la mezcla de 4, 5 y 7 bits con escalas por fila puede evaluarse frente a cuantizaciones uniformes en tareas de perplejidad y precisión.

## Benchmarks y rendimiento

Datos declarados por el autor, no verificados (`verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Elección múltiple | ARC-Easy (subconjunto de test de 300 preguntas, allenai/ai2_arc) | accuracy, normalizada por byte | 32,3 |
| Elección múltiple | SciQ (subconjunto de test de 300 preguntas, sin contexto, allenai/sciq) | accuracy, normalizada por byte | 34,3 |
| Generación de texto | bAbI tareas 1 y 15 (50 de cada, facebook/babi_qa) | accuracy greedy, palabra dorada en la respuesta | 27,0 |
| Clasificación de texto | BLiMP (500 pares mínimos, nyu-mll/blimp) | accuracy | 65,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. No hay comparaciones con modelos similares en la model card.

## Requisitos de hardware

- Inferencia en el objetivo de diseño: Windows 3.1 sobre 486DX2, con el modelo desempaquetado íntegramente desde un disquete de 3,5 pulgadas a RAM; el descompresor, el motor y la tabla de n-gramos opcional ocupan un segundo disquete.
- Huella en memoria en PC moderno: el backbone cuantizado ocupa 2,10 MB y la memoria Engram cuantizada 1,19 MB; en FP32, 9,75 MB y 8,44 MB respectivamente. Cabe en cualquier GPU consumer, incluidos segmentos integrados, con un consumo de VRAM insignificante.
- Formatos de ejecución: motor Python autónomo `hieronymus.py` (42 KB, Python + NumPy) e imágenes `.IMG` para el entorno retro. Los binarios `.BIN` solo funcionan en los motores propios de Hieronymus, no en llama.cpp. Existe un GGUF en https://huggingface.co/onicubag/Hieronymus-2.4M, pero la model card no confirma su compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hieronymus-2.4M | 2,4 M backbone + 2,1 M Engram opcional | 256 tokens | MIT | Transformer con bucle, GQA, ReLU², QAT desde el paso 1, ejecutable en 486DX2 con Windows 3.1 |
| Tiny 2.1 (WollyMonjac) | no disponible | no disponible | MIT | Modelo base del que deriva Hieronymus; resto de especificaciones no disponibles |
| Alternativas comparables de otros autores | no disponible | no disponible | no disponible | No hay modelos comparables identificados en la información proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la información dada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Riesgo alto de alucinación fuera de los dominios entrenados: con 2,4 M de parámetros el conocimiento factual es muy limitado, aunque en el ejemplo de la model card admite no conocer a una persona inventada.
- Sesgos: no hay documentación sobre sesgos; el entrenamiento con datos generados por programa y prosa curada puede sesgar las respuestas hacia los hechos y formatos del dataset.
- Idioma: solo inglés; no hay soporte multilingüe.
- Contexto de 256 tokens: insuficiente para documentos largos, conversaciones prolongadas o tareas de varios pasos con estado extenso.
- Licencia MIT: permite uso comercial y modificación, pero la model card está marcada como WIP (trabajo en curso) y las instrucciones de uso en producción no están documentadas.
- Cuantización no estándar: los archivos `.BIN` usan códigos propios y no funcionan en llama.cpp; los pesos en safetensors son la opción portable.
- Motor Python de referencia: pensado para PCs modernas y verificación, no como servidor de producción; no se documenta soporte en vLLM, TGI, Ollama o llama.cpp.
- Benchmarks declarados por el autor y sin verificar; los valores de ARC-Easy (32,3 %) y SciQ (34,3 %) están normalizados por byte, una métrica que no es directamente comparable con accuracy estándar.
- La memoria Engram solo mejora el recuerdo de hechos vistos durante el entrenamiento y puede reforzar errores memorizados.
- Herramientas integradas (calculadora, reloj, etc.) se ejecutan en el motor del proyecto; no hay interfaz de tool calling estándar para integrarse con marcos externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gorpix/Hieronymus-2.4M
- GGUF en Hugging Face: https://huggingface.co/onicubag/Hieronymus-2.4M
- Modelo base citado (Tiny 2.1, WollyMonjac): no disponible URL
- Papers y blogs: no disponibles
- Repositorios de código y demos: no disponibles
