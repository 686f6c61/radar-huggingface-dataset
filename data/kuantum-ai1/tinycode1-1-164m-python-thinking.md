# Kuantum-ai1/TinyCode1.1-164M-Python-Thinking

## Resumen

TinyCode1.1-164M-Python-Thinking es un modelo de lenguaje especializado en generacion de codigo Python desarrollado por Kuantum-ai1. Se trata de un ajuste fino del modelo Kuantum-ai1/TinyCode1.1-164M-Python-Instruct, que a su vez deriva de la familia GPT-BigCode de BigCode. El modelo incorpora un bloque de razonamiento previo a la respuesta (etiquetas think) de hasta 1000 tokens, pensado para que el modelo articule su logica antes de emitir el codigo final.

Con 164.144.128 parametros totales, es un modelo deliberadamente pequeno, disenado para tareas acotadas de generacion de codigo Python en entornos con recursos limitados. Su ventana de contexto es de 2048 tokens, lo que restringe tanto la longitud de las entradas como la del razonamiento y el codigo generado en una sola pasada.

El modelo es relevante como ejemplo de aplicacion de tecnicas de razonamiento explicito (estilo chain-of-thought) a modelos de muy baja escala, y por su publicacion en formatos GGUF cuantizados (desde Q4_0 hasta Q8_0) que permiten su despliegue en hardware de consumo. No obstante, sus resultados en MBPP (4,6% pass@1) son inferiores a los de su modelo base Instruct, lo que sugiere que el razonamiento anadido no mejora el rendimiento en esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BigCode (transformer decoder-only) |
| Parametros totales | 164.144.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q4_0; safetensors en fp16 |
| Idiomas soportados | ingles (en) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-BigCode, un transformer decoder-only con atencion multi-cabeza estandar y sesgo en las capas lineales, caracteristica de la familia StarCoder/TinyStarCoder. El entrenamiento se realizo durante 1 epoca sobre aproximadamente 21 millones de tokens, partiendo del modelo Instruct ya ajustado.

Los datos de entrenamiento se componen de dos fuentes: 15,0 millones de tokens de razonamiento procedentes del dataset KodCode-V1-SFT-R1 (split train), filtrados para muestras con razonamiento de entre 10 y 1000 tokens y respuesta Python valida; y 6,0 millones de tokens de datos de replay de las mismas fuentes que el modelo Instruct (python_code_instructions_18k_alpaca, Evol-Instruct-Code-80k, self-oss-instruct-sc2-exec-filter-50k, Magicoder-OSS-Instruct-75K y Python plano de starcoderdata-python-edu). El filtrado incluyo `ast.parse`, limites de longitud y eliminacion de muestras que compartieran lineas normalizadas de 40 o mas caracteres con cualquier split de MBPP, para evitar contaminacion en la evaluacion. La perdida se calculo unicamente sobre la respuesta.

El entrenamiento se ejecuto en 2x T4 con DDP y precision mixta fp16, longitud de secuencia 2048, batch de 32k tokens, LR pico de 2e-05 y schedule coseno. El formato de prompt requiere pre-rellenar la etiqueta think de apertura para que el modelo genere su razonamiento, seguido de la etiqueta de cierre, un bloque de codigo Python delimitado y el token EOS.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural.
- Razonamiento explicito previo a la respuesta mediante etiquetas think, con un maximo de 1000 tokens de razonamiento en entrenamiento.
- Generacion de un unico bloque de codigo Python delimitado tras el razonamiento.
- Capacidad conversacional basica segun los tags del modelo.
- Soporte de plantilla de chat (`apply_chat_template`) con roles user/assistant.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni multi-step reasoning mas alla del bloque de razonamiento unico.
- Capacidades multilingues limitadas al ingles (idioma declarado).
- Sin capacidades de vision ni audio.

## Casos de uso

- Generacion de funciones Python sencillas en entornos educativos: el modelo puede producir funciones cortas (Fibonacci, ordenacion, manipulacion de cadenas) a partir de una instruccion, con un bloque de razonamiento visible que ayuda a explicar el proceso a estudiantes.

- Prototipado rapido en notebooks con hardware limitado: gracias a sus cuantizaciones GGUF (desde 120 MB en Q4_0), puede ejecutarse en CPU o en GPUs de consumo para generar snippets de codigo en fases tempranas de desarrollo.

- Autocompletado de codigo en editores ligeros: con su contexto de 2048 tokens puede integrarse en plugins de autocompletado para sugerir lineas o funciones Python, aceptando la limitacion de contexto para archivos grandes.

- Generacion de ejemplos de codigo para documentacion tecnica: util para producir fragmentos ilustrativos de API o funciones de ejemplo en documentacion, siempre con revision humana posterior.

- Filtrado y clasificacion de snippets Python: el modelo puede emplearse como generador de candidatos en pipelines de sintesis de datos, donde un modelo mayor filtra o valida las salidas.

- Experimentacion en investigacion sobre razonamiento en modelos pequenos: sirve como caso de estudio para analizar si el chain-of-thought mejora el rendimiento en modelos de 164M de parametros (los resultados de MBPP sugieren que no en esta configuracion).

- Despliegue en entornos con restricciones de memoria extrema: con 120-186 MB en GGUF, es viable en dispositivos embebidos o contenedores con pocos recursos para tareas de generacion de codigo acotadas.

## Benchmarks y rendimiento

Evaluacion en MBPP (500 problemas de test), decodificacion greedy, pass@1 (%), zero-shot con la tarea y el primer test en el prompt. El modelo Thinking recibe la etiqueta think pre-rellenada y hasta 2048 tokens nuevos (razonamiento + codigo, limitado por el contexto de 2048); el resto de modelos usan hasta 200 tokens nuevos. Mismo harness de tests unitarios para todas las filas.

| Modelo | Parametros | MBPP |
|---|---|---|
| Kuantum-ai1/TinyCode1.1-164M-Python-Instruct (raw prompt) | 164M | 12,6 |
| Kuantum-ai1/TinyCode1.1-164M-Python-Instruct (instruct template) | 164M | 12,0 |
| Kuantum-ai1/TinyCode1.1-164M-Python (previous) | 164M | 9,8 |
| Base: bigcode/tiny_starcoder_py | 164M | 4,8 |
| Kuantum-ai1/TinyCode1.1-164M-Python-Thinking (thinking, prefilled think) | 164M | 4,6 |

El modelo Thinking obtiene 4,6% en MBPP, por debajo del modelo Instruct del que deriva (12,0-12,6%) y del modelo Python anterior (9,8%), y ligeramente por debajo del modelo base tiny_starcoder_py (4,8%). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 330 MB solo para pesos, mas overhead de activaciones y cache KV (contexto de 2048 tokens); en la practica cabe en cualquier GPU con 1 GB o mas.
- Cuantizaciones GGUF: Q8_0 (186 MB), Q6_K (149 MB), Q5_K_M (138 MB), Q4_K_M (127 MB), Q4_K_S (121 MB), Q4_0 (120 MB).
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, T4, A100 o H100; el modelo es tan pequeno que la GPU no es un cuello de botella.
- Cabe en GPU de consumo sin problema, e incluso en CPU mediante llama.cpp con las cuantizaciones GGUF.
- Opciones de despliegue: transformers (safetensors), llama.cpp y derivados (Ollama, LM Studio) con los GGUF, y text-generation-inference segun los tags del modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la generacion de 1500 tokens nuevos es viable en tiempo interactivo incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCode1.1-164M-Python-Thinking | 164M | 2048 | 4,6 | bigcode-openrail-m | HF (safetensors + GGUF) |
| TinyCode1.1-164M-Python-Instruct | 164M | no disponible | 12,0-12,6 | bigcode-openrail-m (presumible) | HF |
| TinyCode1.1-164M-Python (previous) | 164M | no disponible | 9,8 | no disponible | HF |
| bigcode/tiny_starcoder_py | 164M | no disponible | 4,8 | bigcode-openrail-m | HF |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. El modelo Thinking no supera a su predecesor Instruct en MBPP y queda por debajo del modelo Python anterior, lo que indica que el razonamiento explicito no aporta mejoras en esta escala. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno (164M de parametros): comete errores frecuentes y su razonamiento corto no es fiable, segun la propia model card.
- Ventana de contexto de 2048 tokens: limita la longitud de entrada, el razonamiento y el codigo generado en una sola pasada; insuficiente para archivos o tareas complejas.
- Rendimiento inferior en MBPP (4,6%) respecto al modelo Instruct base (12,0-12,6%), lo que cuestiona el valor del bloque de razonamiento a esta escala.
- Riesgo elevado de alucinacion en APIs, funciones de libreria y logica de codigo; se recomienda revision humana antes de usar el codigo generado.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Restricciones de licencia: bigcode-openrail-m, con la nota adicional de que los datos de razonamiento proceden de KodCode, licenciado CC BY-NC 4.0; debe verificarse la licencia antes de un uso comercial.
- Requiere pre-rellenar la etiqueta think de apertura en el prompt para activar el modo de razonamiento; sin ella el comportamiento no esta documentado.
- Sin soporte documentado de tool calling, function calling ni capacidades de agente.
- No apto para produccion sin validacion exhaustiva: la propia model card advierte de errores frecuentes y recomienda revisar el codigo generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1.1-164M-Python-Thinking
- Modelo base Instruct: https://huggingface.co/Kuantum-ai1/TinyCode1.1-164M-Python-Instruct
- Dataset de razonamiento KodCode-V1-SFT-R1: https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-R1
- Modelo base original de BigCode: https://huggingface.co/bigcode/tiny_starcoder_py
