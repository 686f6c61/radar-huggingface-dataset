# dangnhan15550/tuaha2-1.0

## Resumen

tuaha2 1.0 es un modelo de lenguaje en vietnamita desarrollado por dangnhan15550 y construido integramente desde cero: ni los pesos ni el tokenizador provienen de modelos preentrenados. Se trata de un transformer decoder-only de 11.413.248 parametros, 6 capas, 8 cabezas de atencion y dimension 384, con atencion rotatoria (RoPE), normalizacion Pre-LN, activaciones GELU y embeddings atados. El tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado sobre texto vietnamita.

El modelo se entreno con AdamW sobre 11.397.120 tokens (un flujo principal de 10 millones y aproximadamente 1,4 millones adicionales de annealing con tasa de aprendizaje baja), alcanzando una perdida de validacion final de 3,37. Se distribuye en dos formatos: PyTorch (`.pt`, unos 44 MB) y ONNX con cuantizacion dinamica INT8 (unos 12 MB), lo que permite ejecucion completamente offline, incluso en el navegador mediante ONNX Runtime Web.

Su relevancia es fundamentalmente didactica y de investigacion: documenta el ciclo completo de entrenamiento de un modelo de lenguaje en un idioma de recursos medios, ejecutado en 2 nucleos de CPU. No esta pensado como asistente de produccion, y la propia model card advierte de limitaciones severas en razonamiento, aritmetica y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 6 capas, 8 cabezas, dimension 384, RoPE, Pre-LN, GELU, embeddings atados |
| Parametros totales | 11.413.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | INT8 dinamica (ONNX); pesos PyTorch en punto flotante |
| Idiomas soportados | vietnamita (vi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`, ~44 MB) y ONNX (~12 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11,4 millones de parametros con 6 capas, 8 cabezas de atencion y dimension de modelo 384. Emplea embeddings posicionales rotatorios (RoPE) en lugar de posiciones aprendidas o sinusoidales absolutas, normalizacion Pre-LN, activacion GELU y pesos de embedding atados entre la capa de entrada y la proyeccion de salida. El tokenizador es un BPE a nivel de byte con vocabulario de 8.192 tokens, entrenado desde cero sobre texto vietnamita. El contexto de entrenamiento es de 256 tokens, lo que limita fuertemente las tareas que dependen de ventanas largas.

El entrenamiento se realizo con AdamW end-to-end sobre 11.397.120 tokens, ejecutado en 2 nucleos de CPU. La mezcla de datos es la siguiente: Wikipedia en vietnamita en texto plano (`ffatty/plaintext-wikipedia-full-vietnamese`, CC BY-SA 4.0) con un 53 % del flujo principal; Vietnamese Multi-turn Chat Alpaca (`5CD-AI/Vietnamese-Multi-turn-Chat-Alpaca`, Apache-2.0) con un 35 %; aritmetica vietnamita generada de forma procedimental con un 10 %; 200 lecciones de programacion en vietnamita con un 1,1 %, ponderadas a la baja para evitar alucinacion de codigo; y 50 pares de pregunta-respuesta de identidad y caracter general con un 0,6 %. El resultado final es una perdida de validacion de 3,37. No se reportan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto en vietnamita sobre ventanas de hasta 256 tokens.
- Respuesta a preguntas de identidad del modelo y a formulaciones familiares.
- Conversacion de un solo turno o multi-turno muy corto, a partir del dataset Chat Alpaca usado en el entrenamiento.
- Reconocimiento de expresiones aritmeticas simples en el texto, aunque el calculo numerico no es fiable: la interfaz web delega en un calculador JavaScript determinista.
- Coincidencia de patrones sobre fragmentos memorizados del corpus de entrenamiento.
- No dispone de modo de razonamiento extendido, vision, audio, tool calling, function calling ni soporte de agentes.
- No genera programas completos ni codigo autoverificado, pese a la inclusion de lecciones de programacion en el dataset.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: el repositorio incluye el codigo de arquitectura (`tuaha2_model.py`), el entrenamiento y la generacion, lo que permite reproducir el pipeline completo en CPU y estudiar cada componente (RoPE, Pre-LN, embeddings atados, esquema de annealing).
- Inferencia offline en el navegador: el ONNX INT8 de 12 MB se carga con ONNX Runtime Web desde un servidor estatico local (`python3 -m http.server`), sin conexion a internet y sin dependencias de servidor.
- Experimentos de tokenizacion en vietnamita: el BPE de 8.192 tokens entrenado sobre texto vietnamita sirve como caso de estudio para medir calidad de segmentacion en un idioma con diacriticos y composicion silabica compleja.
- Banco de pruebas para evaluar modelos pequenos en CPU: los 11,4 millones de parametros permiten medir tiempos de entrenamiento, convergencia y perdida de validacion en hardware muy limitado, como referencia frente a modelos mayores.
- Prototipado de interfaces conversacionales vietnamitas: la demo web del repositorio muestra el patron de UI mas delegacion de funciones no neurales (calculadora determinista), util como plantilla para sistemas donde el modelo solo gestiona el lenguaje.
- Investigacion sobre alucinacion y memorizacion en modelos de baja escala: las repeticiones de frases y el retorno a fragmentos memorizados documentados por el autor son un caso concreto para estudiar el fenomeno con pesas abiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de calidad reportado por el autor es la perdida de validacion final de 3,37, sin comparativa frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 11,4 millones de parametros, los pesos en FP32 ocupan unos 44 MB y los ONNX INT8 unos 12 MB, por lo que la inferencia cabe en memoria principal de CPU sin GPU dedicada.
- GPU recomendadas: no disponibles. El modelo se entreno y distribuye para ejecucion en CPU; no se documenta un requisito de acelerador.
- Cabe en GPU consumer: si, en cualquiera por capacidad minima, aunque no se aportan datos de ejecucion en GPU.
- Opciones de despliegue: PyTorch (`.pt`) con los scripts del repositorio (`scripts/generate.py`, modo `--chat`) y ONNX Runtime Web para navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico contexto de hardware reportado es el entrenamiento en 2 nucleos de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas en la informacion proporcionada. Los modelos comparables de la misma categoria (transformers decoder-only de ~10 millones de parametros entrenados desde cero para un idioma concreto) no aparecen referenciados en la model card y no se pueden contrastar con numeros fiables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tuaha2 1.0 | 11,4 M | 256 tokens | CC BY-SA 4.0 | Hugging Face y GitHub (PyTorch y ONNX) |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible |
| Alternativa 3 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion entrenado en 2 nucleos de CPU con 11,4 millones de tokens: no es un asistente de chat de produccion.
- Repite frases y recurre a fragmentos memorizados ante preguntas abiertas o factuales.
- No realiza aritmetica ni razonamiento de multiples pasos de forma fiable; la demo web delega los calculos en un calculador JavaScript determinista.
- No escribe programas completos ni codigo autoverificado; la arquitectura y el codigo de entrenamiento fueron escritos por humanos y solo los pesos se aprendieron de los datos.
- No tiene conocimiento actualizado; cualquier respuesta importante debe verificarse.
- Contexto limitado a 256 tokens, lo que restringe tareas que requieran documentos o conversaciones largas.
- Soporte de un unico idioma (vietnamita).
- Licencia CC BY-SA 4.0, derivada del texto de Wikipedia en vietnamita: uso comercial permitido con atribucion, pero las obras derivadas deben compartirse bajo la misma licencia.
- El runtime ONNX Runtime Web incluido en el repositorio de GitHub es MIT; el dataset Chat Alpaca es Apache-2.0. Conviene revisar las condiciones de cada componente por separado.
- Sesgos conocidos: no disponibles; el autor no reporta evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangnhan15550/tuaha2-1.0
- Repositorio de codigo y demo: https://github.com/dangnhan15550-prog/tuaha2-1.0
- Dataset de Wikipedia en vietnamita: https://huggingface.co/datasets/ffatty/plaintext-wikipedia-full-vietnamese
- Dataset Vietnamese Multi-turn Chat Alpaca: https://huggingface.co/datasets/5CD-AI/Vietnamese-Multi-turn-Chat-Alpaca
- ONNX Runtime: https://github.com/microsoft/onnxruntime
