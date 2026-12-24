# Lemonbuds/Lemon-Drop-30B-3bit

## Resumen

Lemon Drop 30B 3-bit es una cuantización a 3 bits del modelo Muse Glimmer 1.5 30B de Meta, desarrollada por el usuario independiente Lemonbuds. No es un modelo nuevo ni ha sido entrenado adicionalmente: es una conversión de los pesos originales a un formato propio pensado para inferencia de texto rápido en procesadores sin tarjeta gráfica, concretamente en CPU x86 con extensiones AMX (Xeon Sapphire Rapids o posteriores). El paquete pesa 14,5 GB en disco (12,95 GB de matrices) y ocupa unos 13,6 GB en memoria.

El modelo conserva la ventana de contexto de hasta 131.072 tokens del original y declara soporte de decodificación especulativa mediante un drafter incluido en el paquete. Incluye únicamente la parte de texto: la componente de imagen del modelo base no está presente. Su relevancia actual radica en proponer una alternativa de cuantización que, según sus mediciones, queda más cerca del modelo BF16 original que la cuantización INT4 publicada por terceros (KL × 1000 de 57,3 frente a 67,8 en texto y de 43,4 frente a 40,5 en respuestas), a costa de un formato incompatible con llama.cpp y transformers.

La licencia es Apache 2.0, la misma que el original, y los idiomas soportados son únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (arquitectura del modelo base Muse Glimmer 1.5 30B; no se especifica si es densa o MoE) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens; en un equipo con 16 GB de RAM y sin otros procesos, `chat.py` admite 65.536 |
| Tipos de cuantizacion | 3 bits (aproximadamente la mitad de los pesos, como índice de pares en un libro de 64 pares), 4 bits (resto), 8 bits (embeddings), 3 bits (drafter), 4 bits (matriz de salida) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario del motor CPU-LLMs (engines/glimmer); incompatible con llama.cpp y transformers |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, con una arquitectura transformer de 52 capas según la model card de la cuantización. No se han publicado en la información disponible detalles sobre la composición del dataset de entrenamiento del original, el número de tokens empleados, ni si se usó RLHF o DPO.

La cuantización se realizó sin ningún paso de gradiente: cada matriz de las 52 capas se ajustó mediante regresión ridge a lo que computa el modelo BF16 original y después se redondeó con realimentación de error, usando 137.000 tokens de textos públicos y de respuestas generadas por el propio modelo. Aproximadamente la mitad de los pesos usan 3 bits codificados como índice de dos pesos en un libro de 64 pares, y el resto usa 4 bits; los embeddings se quedan en 8 bits, la matriz de salida en 4 bits y el drafter de Meta en 3 bits. El paquete incluye el drafter que habilita la decodificación especulativa.

## Capacidades

- Generación de texto en inglés con contexto largo de hasta 131.072 tokens.
- Razonamiento con niveles de esfuerzo (reasoning low y reasoning high), evaluado en AIME, GPQA, LiveCodeBench y MMLU-Pro.
- Generación de código, evaluada con HumanEval+, MBPP+ y LiveCodeBench.
- Seguimiento de instrucciones, evaluado con IFBench.
- Decodificación especulativa mediante el drafter incluido en los pesos.
- Inferencia en CPU x86 (Linux) optimizada para AMX, con soporte funcional aunque más lento en AVX-512 y AVX2.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades de visión: no incluidas (la parte de imagen del original se ha descartado).
- Tool calling o function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en servidores sin GPU: el modelo puede ejecutarse en Xeon Sapphire Rapids con AMX y dar 18,3 tokens/s en preguntas cortas de código con 4 núcleos virtuales, lo que permite integrarlo en entornos de desarrollo remotos o terminales.
- Procesamiento de documentos largos en CPU: con la ventana de 131.072 tokens (65.536 en 16 GB de RAM), puede analizar repositorios, informes o logs extensos sin recortar el contexto, tarea idónea en máquinas de análisis sin acelerador.
- Evaluación y prototipado en investigación: al estar bajo Apache 2.0 y ocupar 13,6 GB de memoria, permite a investigadores probar un modelo de 30B en hardware modesto y compararlo con versiones INT4.
- Atención al cliente automatizada: conversaciones multi-turno largas en inglés, manteniendo cabeceras de contexto gracias a la ventana extendida y a que su perplejidad en documentos largos (27,4) se mantiene cerca del original.
- Generación de código en plataformas de fricción baja: para entornos donde no se puede instalar una GPU, el motor C++ (libglimmer.so) y el formato propio permiten despliegue offline sin dependencias pesadas.
- Tareas de razonamiento en lotes nocturnos: los resultados en AIME 2026 (93,3%) y GPQA Diamond (88,0%) con reasoning high permiten usarlo como motor de prueba en pipelines asíncronos en servidores de cálculo sin GPU.
- Portabilidad a entornos aislados: un único directorio de 14,5 GB con checksum SHA-256 y el motor compilado con g++ permiten desplegar el modelo en máquinas aisladas sin conexión a internet.

## Benchmarks y rendimiento

| Test | Puntuación (Lemon Drop 3-bit) | Meta INT4 (publicado por terceros) |
|---|---|---|
| HumanEval+, 164 tareas, reasoning low | 93,9% | 92,7% |
| MBPP+, 378 tareas, reasoning low | 78,6% | no disponible |
| AIME 2026, 30 tareas, reasoning high | 93,3% (rango 95%: 79-98) | 80,0% con reasoning low |
| GPQA Diamond, 50 preguntas, reasoning high | 88,0% (76-94) | no disponible |
| LiveCodeBench v6, 40 problemas, reasoning high | 82,5% (68-91) | 66,9% con reasoning low |
| MMLU-Pro, 70 preguntas, reasoning high | 84,3% (74-91) | no disponible |
| IFBench, muestra equilibrada de 131, reasoning high | 74,2% (66-82) | no disponible |

Ambas columnas proceden de harness diferentes, según el autor. En una prueba de contexto largo con un documento de 127.377 tokens, el modelo respondió correctamente 26 de 26 preguntas y superó 7 de 8 tareas de código. Como medida de fidelidad al original, la distancia KL × 1000 es de 57,3 en texto y 43,4 en respuestas, frente a 67,8 y 40,5 de la INT4 de Meta.

## Requisitos de hardware

- Memoria en disco: 14,5 GB de descarga; 13,6 GB en memoria durante la inferencia.
- Memoria RAM: 16 GB permiten un contexto de 65.536 tokens según el autor; 24 GB o más permiten la ventana completa y hacen preferible la INT4 de Meta.
- CPU objetivo: Linux sobre x86 con un Xeon con AMX (Sapphire Rapids o posterior). Funciona en AVX-512 y AVX2, pero más lento.
- Consumo: 4 núcleos virtuales de un Xeon con AMX dan 18,3 tokens/s en preguntas cortas de código y 12,0 tokens/s tras 127.377 tokens de contexto.
- GPU: no disponible; el modelo está diseñado para CPU y el autor indica que no se ha probado con el modelo entero en un procesador de escritorio ni en Mac.
- Despliegue: motor CPU-LLMs (engines/glimmer) con la librería `libglimmer.so` y el script `chat.py`; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: únicamente las cifras del párrafo anterior; no consta otra medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Lemon Drop 30B 3-bit | 30B (base) | 131.072 | KL × 1000: 57,3 (texto), 43,4 (respuestas) | Apache 2.0 | Propio (CPU-LLMs) |
| Muse Glimmer 1.5 30B INT4 (seudonym) | 30B (base) | no disponible | HumanEval+ 92,7%; KL × 1000: 67,8 / 40,5 | Apache 2.0 (heredada) | MLX 4-bit |
| Muse Glimmer 1.5 30B (original BF16) | 30B | 131.072 | Referencia (KL 0) | Apache 2.0 | safetensors |

Comparativa limitada a variantes del mismo modelo base; no se dispone de datos de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Hereda todas las limitaciones, riesgos y avisos de uso de Muse Glimmer 1.5 30B de Meta, y le aplica la política de uso del original.
- Puede afirmar cosas falsas con seguridad y escribir código inseguro; no ha recibido pruebas de seguridad propias.
- Solo está en inglés; los usos en castellano no están soportados ni evaluados.
- Calibrado para prosa y código en inglés: los documentos con fórmulas o documentos extensos dentro de un chat quedan algo más lejos del original que la INT4.
- La perplejidad en un documento largo mixto es peor que la de la INT4 (27,4 frente a 21,8), aunque más cercana a la del original.
- La velocidad tras 127.377 tokens se midió con un contexto leído por los pesos INT4 de Meta, y 8 de esas 40 respuestas se cortaron a 768 tokens.
- Las mediciones se realizaron íntegramente en un tipo de servidor; no se ha probado en CPU de escritorio ni en Mac.
- El formato es propietario y excluyente: no se carga en llama.cpp ni en transformers, lo que limita la portabilidad y las herramientas del ecosistema.
- No es un modelo oficial de Meta ni cuenta con su aprobación; Muse y Meta son marcas registradas de Meta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Motor de inferencia: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Método de cuantización: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer/rounding
- Resultados y condiciones de evaluación: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Referencia de la cuantización INT4 de Meta: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
