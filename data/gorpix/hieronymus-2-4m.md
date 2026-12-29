# gorpix/Hieronymus-2.4M

## Resumen

Hieronymus-2.4M (tambien referido como Hieronymus 1.1) es un modelo de lenguaje asistente de tipo decoder-only transformer con solo 2.436.674 parametros en su backbone, desarrollado por el usuario gorpix y derivado de Tiny 2.1 de WollyMonjac (licencia MIT). El objetivo explicito del proyecto es un modelo asistente que quepa en dos disquetes de 1,44 MB y sea capaz de ejecutarse de forma offline bajo Windows 3.1 sobre un procesador 486DX2, ademas de disponer de un motor Python en un unico archivo (NumPy) para su uso en equipos modernos.

El modelo esta disenado para responder preguntas cortas, mantener una conversacion breve, emitir trazas de razonamiento en acertijos pequenos y llamar a herramientas internas (calculadora, reloj, notas, dados y conversion de bases). Su relevancia actual es retroinformatica y de investigacion: demuestra una arquitectura muy compacta con tecnicas modernas (GQA, ReLU², transformer con bucle o "looped", memoria n-grama Engram y entrenamiento consciente de cuantizacion) bajo un presupuesto de computo y memoria extremadamente reducido.

La version 1.1-1226 (26 de diciembre de 2026) es un pulido de 25.000 pasos sobre la 1.0 inicial, orientado a corregir anos de eventos historicos (pre-2000), recuperacion de hechos en formato libre y colisiones de sufijos en paises inventados. La ventana de contexto es de 256 tokens y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con pre-norm (RMSNorm), embeddings posicionales rotatorios (RoPE) y embeddings de entrada/salida compartidos; bucle en capas 2-3; memoria n-grama opcional (Engram) |
| Parametros totales | 2.436.674 (backbone) + 2.109.442 adicionales en la memoria n-grama opcional |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | QAT con etiqueta de proyecto IQ4_NL_M (receta mixta: 4-bit no uniforme en entrada FFN, 5-bit no uniforme en atencion y salida FFN, 7-bit uniforme en embeddings y ultima capa, con escalas por fila); memoria Engram en 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, model.safetensors y engram.safetensors), binarios propios cuantizados (HIERONYM.BIN, ENGRAM.BIN), imagenes de disquete .IMG, y GGUF de la version 1.0 en repositorio de terceros (onicubag/Hieronymus-2.4M) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only con normalizacion previa RMSNorm, embeddings posicionales rotatorios y pesos de embedding de entrada y salida compartidos. Consta de 7 capas fisicas de anchura 192, atencion con 6 cabezas de consulta y 2 cabezas clave-valor (GQA) con tamano de cabeza 32, y un bloque feed-forward de 576 unidades ocultas con ReLU al cuadrado. Las capas 2-3 se ejecutan una segunda vez con ganancias de normalizacion propias y compuertas de mezcla aprendidas (0,29 y 0,58), dando 9 pasadas de capa por token. Ademas, el modelo incorpora una memoria n-grama ("Engram") opcional: una tabla hash de 32.768 entradas por 64 dimensiones de buckets de 2, 3 y 4 gramas, leida despues del bucle y anadida mediante una compuerta coseno aprendida, almacenada en 4 bits. El tokenizador es un BPE de 1.024 tokens a nivel de caracter (97 caracteres base y 927 fusiones).

El entrenamiento parte de pesos aleatorios durante 350.000 pasos (batch 64, optimizador SNOO) sobre datos mayoritariamente generados por programa: ejercicios de razonamiento, historias con trazas, llamadas a herramientas y dialogos, con respuestas y trazas calculadas por codigo. Se anaden colecciones curadas de hechos y un 16 % de prosa limpia. Los tres ultimos checkpoints se promedian, se pulen durante 25.000 pasos con tasa de aprendizaje baja y se promedian al 50/50 con el promedio sin pulir. La cuantizacion se aplica con entrenamiento consciente de cuantizacion desde el paso 1 y se limitan las filas de embedding a codigos de +-44. No se mencionan fases de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y respuestas cortas factuales sobre ciencia, geografia, animales y temas cotidianos.
- Mantenimiento de una conversacion breve con memoria de nombre y preferencias a lo largo de varios turnos, dentro de los 256 tokens de contexto.
- Razonamiento paso a paso en acertijos pequenos con emision de trazas de razonamiento (por ejemplo, ordenaciones de altura).
- Llamada a herramientas internas: calculadora, reloj, notas, dados y conversion de bases numericas.
- Capacidad de reconocer que no sabe determinada informacion ("Sorry, I do not know that person").
- Escritura de chistes y respuesta de identidad caracterizada.
- Dos modos de ejecucion: STD (solo backbone) y PRO (anade la memoria n-grama, util para recuperar hechos y redactado entrenados).
- Capacidades multilingues: solo ingles declarado.
- No hay soporte de vision, audio ni agentes multi-paso complejos documentado.

## Casos de uso

- Demostracion de IA en hardware retroinformatico: ejecucion offline bajo Windows 3.1 en un 486DX2 desde dos disquetes de 1,44 MB, valido para exhibiciones de museos, educacion historica de la informatica y articulos sobre IA embebida.
- Asistente de proposito general para preguntas cortas en entornos sin red: da respuestas factuales breves y reconoce cuando no sabe, con un pie de modelo inferior a 20 MB en formato cuantizado.
- Calculo asistido y conversion de unidades: las llamadas a la herramienta de calculadora permiten resolver multiplicaciones y conversiones hexadecimales de forma determinista en lugar de depender de la aritmetica del modelo.
- Practica docente de arquitecturas transformer compactas: el repositorio incluye config.json, tokenizador y un motor Python de 42 KB, lo que facilita su estudio y modificacion en asignaturas de deep learning.
- Chat de baja latencia en microcontroladores o sistemas embebidos: el backbone cuantizado ocupa 2,10 MB y la memoria n-grama 1,19 MB, adecuado para demostraciones de inferencia en dispositivos con poca RAM.
- Juegos y simuladores retro: por su pequeno tamano y velocidad, puede integrarse en recreativas o emuladores para generar dialogos de personajes sin conexion y sin GPU.
- Evaluacion de tecnicas QAT a baja precision: permite comprobar el efecto de esquemas mixtos de 4/5/7 bits sobre un modelo entrenado con compuertas y bucle.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos con verified: false):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Multiple-choice | ARC-Easy (subconjunto de 300 preguntas) | Accuracy (per-byte normalized) | 32,7 |
| Multiple-choice | SciQ (subconjunto de 300 preguntas, closed book) | Accuracy (per-byte normalized) | 33,7 |
| Text-generation | bAbI tasks 1 + 15 (50 cada una) | Accuracy greedy, palabra dorada en la respuesta | 36,0 |
| Text-classification | BLiMP (500 pares minimos) | Accuracy | 65,4 |

Datos adicionales de la model card para la version 1.1-1226: Public Fair 31,2 -> 34,1; bAbI 1+15 27,0 -> 36,0; tasa de alucinacion 39,2 -> 35,0 (AUC 0,768 -> 0,807); auditoria de anos de evento 4/18 -> 11/18 PRO; auditoria TXT libre 23,8 % -> 49,7 % PRO. No se proporcionan resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada: practicamente nula en GPU. El backbone cuantizado ocupa 2,10 MB y la memoria n-grama 1,19 MB; los safetensors en FP32 ocupan 9,75 MB y 8,44 MB respectivamente.
- GPU recomendadas: no se requieren; el modelo esta pensado para CPU 486DX2 en Windows 3.1. En equipos modernos funciona con Python y NumPy sin aceleracion por GPU.
- Cabida en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU, pero no es el objetivo del proyecto.
- Opciones de despliegue: motor hieronymus.py (Python + NumPy) para equipos modernos; im genes de disquete HIERDSK1.IMG y HIERDSK2.IMG para Windows 3.1; existe un GGUF de la version 1.0 publicado por onicubag, pero el autor aclara que los binarios cuantizados propios no se ejecutan en llama.cpp. No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. No se publican cifras de tokens por segundo ni de latencia en la documentacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Hieronymus-2.4M | 2,44 M (+2,11 M Engram) | 256 tokens | Ingles | MIT | safetensors, binarios propios, IMG, GGUF (v1.0 de terceros) | Loop en capas 2-3, GQA, ReLU², QAT desde el paso 1 |
| Tiny 2.1 (WollyMonjac) | no disponible | no disponible | no disponible | MIT | no disponible | Modelo base del que deriva Hieronymus-2.4M |
| Modelos tipo GPT-2 small | 124 M | 1.024 tokens | Ingles | MIT | safetensors, GGUF | Tamano ~50 veces mayor; no cabe en disquete |
| Modelos sub-1M tipo SmolLM-135M | 135 M | 2.048 tokens | Multilingue | Apache 2.0 | safetensors, GGUF | Orientados a inferencia en movil, no a retroinformatica |

No se dispone de datos para añadir otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: la model card reporta una tasa de alucinacion del 35,0 % en la version 1.1, y de 39,2 % en la 1.0.
- Ventana de contexto muy reducida (256 tokens), lo que impide conversaciones largas o procesamiento de documentos.
- Solo soporta ingles; no se declara ni garantiza ningun otro idioma.
- Vocabulario BPE de 1.024 tokens a nivel de caracter, lo que limita la representacion y la cobertura linguistica frente a tokenizadores estandar.
- La memoria n-grama Engram puede favorecer la repeticion literal de textos y hechos vistos en entrenamiento; el autor advierte de que el modo PRO ayuda principalmente a la recuperacion memorizada.
- Datos de benchmarks sin verificacion independiente (verified: false); las cifras corresponden a subconjuntos reducidos (300 preguntas en ARC-Easy y SciQ, 50 por tarea en bAbI, 500 pares en BLiMP).
- Los binarios cuantizados propios no son compatibles con llama.cpp; el GGUF disponible corresponde a la version 1.0 y esta alojado en un repositorio de terceros.
- Limitacion de hardware epoca: las imagenes de disquete y el binario de la version 1.1 no estan documentados como ejecutables en sistemas distintos de los motores Hieronymus.
- Licencia MIT: permite uso comercial, pero el modelo hereda tecnicas y base de Tiny 2.1; conviene revisar las condiciones del proyecto original.
- No hay datos publicados de latencia, throughput ni coste energetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gorpix/Hieronymus-2.4M
- GGUF de la version 1.0 en terceros: https://huggingface.co/onicubag/Hieronymus-2.4M
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
