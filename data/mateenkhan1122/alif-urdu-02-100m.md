# Mateenkhan1122/alif-urdu-02-100m

## Resumen

MSSE-100M-Urdu-2 (identificador de repositorio `alif-urdu-02-100m`) es un modelo de lenguaje causal en urdu desarrollado por Abdul Mateen (usuario `Mateenkhan1122`) dentro de la familia MSSE (Multi-scale Sparse Expert). Se trata de un Mixture-of-Experts (MoE) disperso de 98.550.272 parametros totales construido y entrenado desde cero, sin etapa de instruction tuning ni alineamiento de seguridad. Su objetivo es servir como base preentrenada para investigacion en modelos MoE pequenos y como punto de partida para fine-tuning en urdu.

El modelo combina atencion global y local por capas (ventana deslizante de 4096 tokens en las capas locales y atencion global en las capas 3, 7 y 11) con un vocabulario de 48.000 tokens, 12 capas, dimension oculta 512 y atencion grouped-query con 8 cabezas de consulta y 2 de clave-valor. Por cada token se activan aproximadamente 61 millones de parametros, gracias a un experto compartido y 6 expertos enrutados de los que se seleccionan los 2 mejores.

Su relevancia radica en la escasez de modelos abiertos para urdu en el rango de los 100 millones de parametros y en el uso intensivo de tokens de entrenamiento respecto al tamano: la familia apunta a 625 millones de tokens por variante. La licencia CC-BY-4.0 facilita la reutilizacion comercial con atribucion, aunque el modelo carece de benchmarks publicados y solo reporta una perdida aproximada de entre 2 y 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo Mixture-of-Experts disperso (MSSE), atencion multi-escala (local con ventana deslizante de 4096 y global por capas), GQA 8 cabezas de consulta y 2 de clave-valor, RMSNorm pre-norm, RoPE con theta 500.000, embeddings de entrada y salida atados, sin sesgo en capas lineales |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 en safetensors) |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `safetensors` (FP16), con codigo propio en `model.py` |
| Tamano del repositorio | 0,2 GB |
| Vocabulario | 48.000 tokens (tokenizer propio MSSE-Tokenizer) |
| Capas y dimension | 12 capas, hidden size 512 |
| Expertos | 1 compartido siempre activo + 6 enrutados con top-2 por token por capa; bloque SwiGLU con tamano intermedio 512 |
| Perdida auxiliar de enrutamiento | Coeficiente 0,01 |
| Tokens de entrenamiento | 625 millones (objetivo) |
| Descargas y likes | 139 descargas, 0 likes (a fecha de consulta del Hub) |

## Arquitectura y entrenamiento

La arquitectura sigue un diseno MoE disperso de 12 capas con dimension oculta 512. Cada capa incorpora un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se activan los 2 de mayor puntuacion, con bloques SwiGLU de tamano intermedio 512 y un coeficiente de perdida auxiliar de balanceo de carga de 0,01. La atencion es grouped-query con 8 cabezas de consulta y 2 de clave-valor; las capas locales usan una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 (numeracion desde 0) aplican atencion global. El desglose de parametros es: 66.060.288 en expertos, 24.576.000 en el embedding atado, 7.864.320 en atencion, 36.864 en enrutadores y 12.800 en normalizacion, hasta totalizar 98.550.272.

El entrenamiento se realizo desde cero, sin modelo base, con AdamW (betas 0,9 y 0,95), tasa de aprendizaje maxima de 6e-4 con 200 pasos de warmup y decaimiento coseno hasta el 10% del pico, weight decay 0,1, clipping de gradiente 1,0, 131.072 tokens por paso de optimizador y aproximadamente 4.769 pasos planificados, en precision mixta (bfloat16 o float16) con semilla de inicializacion 1234 compartida en toda la familia. Los datos provienen del dataset MSSE-Dataset-Urdu: el texto se extrae de cada registro, los campos como instruccion y respuesta se unen con saltos de linea, cada documento se tokeniza y se cierra con el token de fin de secuencia, y despues se empaqueta en secuencias de longitud fija de 2048 tokens. No se menciona ninguna etapa de RLHF, DPO ni instruction tuning.

## Capacidades

- Generacion de texto en urdu de forma autoregresiva sobre secuencias de hasta 2048 tokens.
- Modelado de lenguaje base: continuacion de texto y completado de documentos.
- Vocabulario y tokenizer especificos para urdu (48.000 tokens, MSSE-Tokenizer).
- Atencion multi-escala: ventana local de 4096 tokens combinada con capas de atencion global, que en teoria permite mantener informacion de largo alcance, aunque el entrenamiento no supero los 2048 tokens.
- Punto de partida para fine-tuning supervisado y para investigacion en enrutamiento MoE.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No tiene capacidades multimodales (vision, audio) ni de agentes multi-paso.
- No es un modelo instruido: no se garantiza el seguimiento de instrucciones.

## Casos de uso

- Investigacion academica sobre MoE esparsos de baja escala: el modelo hace disponible un checkpoint de 98,5 millones de parametros con configuracion MoE completa (experto compartido, top-2, perdida auxiliar 0,01) para estudiar el enrutamiento, el impacto del balanceo de carga y el coste computacional de distintos esquemas de seleccion de expertos.
- Experimentos de fine-tuning en urdu: al ser una base preentrenada con licencia CC-BY-4.0, sirve como inicializacion para tareas de clasificacion de texto, etiquetado o respuesta a preguntas en urdu, siempre que se aplique una etapa posterior de instruccion o adaptacion.
- Generacion de texto de dominio especifico en entornos de investigacion: continuacion de articulos, parrafos o documentos en urdu cuando el objetivo es analizar la coherencia de una base MoE pequena y sin alineamiento, no para publicacion directa.
- Comparacion de familias de modelos: las ocho variantes de MSSE-100M-Urdu permiten estudiar la influencia de la semilla de inicializacion y de distintas ejecuciones de entrenamiento (misma arquitectura, mismo objetivo de 625 millones de tokens, misma semilla 1234 declarada) sobre la perdida final y la calidad del texto generado.
- Desarrollo y depuracion de infraestructura de inferencia MoE: su tamano reducido (0,2 GB en FP16) y su codigo propio (`model.py`) facilitan probar rutas de cargas, atencion multi-escala y enrutamiento top-2 antes de escalar a modelos MoE mayores.
- Prototipado educativo: permite ilustrar en un aula o laboratorio los conceptos de atencion grouped-query, ventana deslizante, expertos compartidos, embeddings atados y empaquetado de secuencias, con un coste de computo minimo.
- Evaluacion de tokenizadores para urdu: al ir acompanado de MSSE-Tokenizer con 48.000 tokens, puede usarse para medir la eficiencia de compresion y el comportamiento del tokenizador en corpus reales de urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una perdida aproximada de entre 2 y 3, sin detallar el conjunto de evaluacion ni las condiciones de medida, e indica que la perdida por si sola no muestra la utilidad ni la exactitud de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos mas el estado de activaciones y la cache KV, en torno a 0,3 a 0,6 GB en total segun la longitud de secuencia vigente (maximo 2048 tokens en funcionamiento).
- Cabe en cualquier GPU de consumo con al menos 1 GB de memoria libre, incluidas GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU, con un rendimiento inferior.
- GPU recomendadas para experimentacion a escala: RTX 4090, A100 o H100 para entrenamiento e investigacion con lotes grandes; para inferencia no se requiere hardware profesional.
- Opciones de despliegue: al usar codigo propio (`model.py`) y no `AutoModelForCausalLM`, no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el ejemplo oficial carga los pesos con `safetensors` y el tokenizer con `tokenizers` en Python y PyTorch.
- Latencia y throughput: no disponibles. Con 98,5 millones de parametros y aproximadamente 61 millones activos por token, se espera una generacion rapida en GPU de consumo, pero no se han publicado mediciones oficiales.
- Almacenamiento: el repositorio ocupa 0,2 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. La alternativa mas directa en la informacion disponible es la propia familia MSSE, que comparte arquitectura y presupuesto de entrenamiento.

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Benchmark publicado |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-2 | 98.550.272 | 2048 entrenado, 8192 configurado | Urdu | CC-BY-4.0 | No disponible |
| MSSE-100M-Urdu-1 | mismo diseno (no detallado) | 2048 entrenado, 8192 configurado | Urdu | CC-BY-4.0 | No disponible |
| MSSE-100M-Urdu-3 | mismo diseno (no detallado) | 2048 entrenado, 8192 configurado | Urdu | CC-BY-4.0 | No disponible |

| Modelo | Tokens de entrenamiento (objetivo) | Estrategia de expertos | Uso previsto |
|---|---|---|---|
| MSSE-100M-Urdu-2 | 625 millones | 1 compartido + 6 enrutados, top-2 | Base preentrenada para investigacion y fine-tuning |
| MSSE-100M-Urdu-1 | 625 millones | 1 compartido + 6 enrutados, top-2 | Base preentrenada para investigacion y fine-tuning |
| MSSE-100M-Urdu-3 | 625 millones | 1 compartido + 6 enrutados, top-2 | Base preentrenada para investigacion y fine-tuning |

No se conocen modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base de pequeno tamano: puede generar texto falso, repetitivo o incoherente.
- No ha recibido instruction tuning ni alineamiento de seguridad, por lo que no sigue instrucciones de forma fiable.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado para una unica categoria (urdu): los resultados fuera de ese idioma seran debiles.
- Aunque la configuracion admite 8192 tokens, el entrenamiento no supero los 2048; no se garantiza calidad por encima de esa longitud.
- No hay benchmarks ni evaluaciones independientes; el unico dato de calidad es una perdida aproximada de 2 a 3 reportada por el autor, insuficiente para validar el uso en produccion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; las recomendaciones de uso responsable de la model card no anaden condiciones a la licencia.
- Usos explicitamente fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad, y cualquier aplicacion en la que una respuesta errónea pueda causar dano.
- El modelo requiere cargar codigo propio (`model.py`) desde el repositorio; `AutoModelForCausalLM` no lo soporta, lo que implica revisar y confiar en dicho codigo antes de ejecutarlo.
- En el ejemplo oficial se enlaza el tokenizer con el identificador `mateenkhan1122/MSSE-Tokenizer` en minusculas, mientras que la tabla de la model card usa `mateenkhan1122/MSSE-Tokenizer` con distinto uso de mayusculas en el nombre de usuario; conviene verificar la ruta exacta para evitar errores de descarga.
- Conviene revisar la salida por parte de una persona cualificada antes de utilizarla y avisar a los lectores de que el texto es generado por una maquina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-02-100m
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Tokenizer MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
