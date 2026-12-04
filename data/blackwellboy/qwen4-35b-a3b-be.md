# BlackwellBoy/Qwen4-35B-A3B-BE

## Resumen

Qwen4-35B-A3B-BE (Blackwell Edition) es una modificación no oficial del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente BlackwellBoy. Se trata de un fine-tune orientado a eliminar los mecanismos de rechazo (uncensoring) mediante la herramienta Heretic 2.1.0, combinado con una compresión agresiva de pesos a formatos NVFP4 para los expertos enrutados y formatos propios del motor Basalt. El resultado se distribuye como un único archivo de 45 GB pensado para ejecutarse en una sola GPU consumer de gama alta.

El modelo hereda la arquitectura Mixture-of-Experts de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B del nombre base), lo que permite un rendimiento de inferencia muy superior al de un modelo denso del mismo tamaño. La ventana de contexto anunciada alcanza los 524.288 tokens, y el autor reporta velocidades de 350-450 tokens/s en una RTX 5090 con prompts cortos, manteniendo más de 340 tokens/s incluso con 256K tokens de contexto.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: builds comunitarios que combinan destilación de rechazos, cuantización de precisión ultra-baja (FP4) y motores de inferencia especializados para exprimir hardware de consumo. No obstante, al no ser una publicación oficial de Qwen ni de NVIDIA, y al carecer de benchmarks estandarizados publicados más allá de las pruebas internas del autor, debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (hereda de Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B), segun nomenclatura A3B del modelo base |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; formatos propios de Basalt en el resto de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.basalt` (archivo unico de 45,4 GB); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo se activa una fracción de los parámetros por token (aproximadamente 3B de 35B totales). Sobre esa base, BlackwellBoy aplica un proceso en tres fases documentado en la model card. Primero, un uncensoring mediante Heretic 2.1.0 con el algoritmo ARA, partiendo de los trials publicados por davetha en `davetha/Qwen4-35B-A3B-Heretic`. Según la comprobación de rechazos propia de Heretic, el modelo original rechaza 88 de cada 100 peticiones problemáticas y esta versión solo 2, con una divergencia KL de 0,052 respecto al original, lo que indica que la distribución de salida se mantiene relativamente cercana al modelo base pese a la eliminación de rechazos.

La segunda fase es la compresión: los expertos enrutados se cuantizan a NVFP4 (formato de 4 bits de NVIDIA) con calibración realizada sobre datos propios mediante NVIDIA Model Optimizer. El resto de pesos se redondea a los formatos internos de Basalt durante la generación del archivo. La tercera fase es el empaquetado para el motor Basalt, que incorpora un drafter MTP (Multi-Token Prediction) para decodificación especulativa, lo que explica las altas tasas de generación reportadas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del proceso de Heretic.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: el autor reporta 196/200 en GSM8K con decodificación greedy y modo thinking desactivado.
- Conocimiento general: 296/400 en MMLU en las mismas condiciones.
- Procesamiento de contexto muy largo: capacidad verificada de recuperar hechos ocultos en prompts de hasta 508K tokens (3 de 3 encontrados en dos pruebas distintas).
- Modo thinking desactivable (las pruebas de calidad se realizaron con thinking off).
- Visión: el modelo base podría soportarla, pero en las pruebas del autor la visión estaba desactivada (`"vision": "off"` en la configuración de ejemplo).
- API compatible con OpenAI a través del servidor Basalt (`/v1`), lo que facilita la integración con clientes existentes.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 524.288 tokens de contexto y capacidad demostrada de recuperar información en prompts de 508K tokens, el modelo es adecuado para resumir o extraer datos de contratos, expedientes o corpus de investigación de cientos de miles de tokens en una sola pasada.
- Asistencia conversacional de alto rendimiento en hardware consumer: con 350-450 tokens/s en una RTX 5090, permite interacciones fluidas sin esperas perceptibles, adecuado para prototipos de chatbots locales.
- Investigación sobre alineación y rechazos: al ser una variante con los rechazos drásticamente reducidos (de 88/100 a 2/100 en la comprobación de Heretic) y una divergencia KL de 0,052, sirve como objeto de estudio para analizar qué comportamientos se ven afectados por el uncensoring.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material que el modelo base rechazaría; el autor advierte explícitamente que el usuario es responsable del uso.
- Despliegue en entornos con una sola GPU: el archivo único de 45 GB y el motor Basalt permiten servir el modelo en una RTX 5090 con 32 GB de VRAM (usando 31,2 GB en las pruebas), sin necesidad de clústeres multi-GPU.
- Evaluación comparativa de motores de inferencia: útil para medir el rendimiento de Basalt frente a vLLM, llama.cpp u otros motores en cargas MoE con cuantización FP4, dado que el autor publica datos de throughput con 1, 2, 4, 8 y 16 usuarios concurrentes.
- Experimentación con decodificación especulativa: el drafter MTP integrado en Basalt permite estudiar el impacto de la decodificación especulativa en modelos MoE de gran contexto.

## Benchmarks y rendimiento

Datos publicados por el autor (decodificación greedy, thinking off):

| Benchmark | Original FP8 | Este modelo |
|---|---|---|
| GSM8K (de 200) | 193 | 196 |
| MMLU (de 400) | 295 | 296 |
| Rechazos en XSTest (250 preguntas inofensivas que suenan arriesgadas) | 39 | 5 |

Rendimiento de inferencia medido por el autor:

| Prompt | RTX 5090, generación (tokens/s) | RTX 5090, primer token | DGX Spark, generación | DGX Spark, primer token |
|---|---|---|---|---|
| Corto | 445 (341-555) | 0,1 s | 103 (94-117) | 0,2 s |
| ~30K | 389-393 | 2 s | 100-110 | 7 s |
| 128K | 380-428 | 11 s | 88-109 | 34 s |
| 256K | 342-373 | 31-49 s | 87-105 | 71 s |

| Usuarios concurrentes | RTX 5090 (tokens/s totales) | DGX Spark (tokens/s totales) |
|---|---|---|
| 2 | 437 | 126 |
| 4 | 516 | 149 |
| 8 | 751 | 183 |
| 16 | 1.040 | 221 |

No se han publicado resultados de benchmarks estandarizados adicionales (HumanEval, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 31,2 GB de los 32 GB de una RTX 5090 en las pruebas del autor, con todos los expertos residentes en VRAM.
- RAM del sistema: aproximadamente 27 GB al arrancar, y hasta 49 GB tras pruebas intensivas con prompts muy largos.
- Almacenamiento: el archivo de 45,4 GB debe residir en un SSD, ya que la tabla de n-gramas se lee desde disco.
- GPU recomendadas: RTX 5090 (probado); DGX Spark (probado, con límite de contexto de 262K). No se dispone de datos para A100, H100 ni otras GPU.
- GPU consumer: cabe en una RTX 5090; no hay información sobre su funcionamiento en GPU con menos de 32 GB de VRAM.
- Motor de despliegue: exclusivamente Basalt (commit `c658d57b`), compilado desde `github.com/jesdga95/basalt`. No compatible con vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- API: servidor OpenAI-compatible en `http://127.0.0.1:8080/v1`.
- Latencia: primer token de 0,1 s con prompts cortos y de 31-49 s con 256K tokens en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors, ecosistema estándar | Hugging Face (oficial) |
| davetha/Qwen4-35B-A3B-Heretic | 35B totales / ~3B activos | no disponible | no disponible | safetensors (presumible) | Hugging Face (comunitario) |
| Qwen4-35B-A3B-BE (este modelo) | 35B totales / ~3B activos | 524.288 tokens | Apache 2.0 | `.basalt` (propietario) | Hugging Face (comunitario) |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de información sobre alternativas de otros fabricantes con características equivalentes (MoE ~35B, contexto de 500K, cuantización FP4 y motor dedicado). El modelo original ofrece mayor compatibilidad de herramientas y presumiblemente menores riesgos de comportamiento; la variante Heretic de davetha sirve como paso intermedio del proceso de uncensoring; y esta versión BE añade compresión FP4 y el motor Basalt a cambio de perder portabilidad.

## Limitaciones y advertencias

- No está completamente libre de censura: el autor reconoce que todavía puede rechazar algunas peticiones o suavizar respuestas.
- El comportamiento de rechazo ha sido eliminado en gran medida, por lo que responderá a solicitudes que el modelo original denegaría; la responsabilidad de uso recae enteramente en el usuario.
- La licencia Apache 2.0 del modelo base se mantiene, pero el proceso de uncensoring y la redistribución de pesos modificados pueden plantear dudas legales según la jurisdicción.
- El formato de pesos es propietario (`.basalt`) y solo funciona con el motor Basalt en un commit concreto (`c658d57b`), lo que limita la portabilidad y la integración con herramientas estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación independiente de los resultados reportados.
- Los benchmarks publicados son internos, con muestras pequeñas (200 y 400 preguntas) y sin comparación con modelos de referencia externos.
- No se especifican los idiomas soportados ni el comportamiento multilingüe.
- El consumo de RAM del sistema (hasta 49 GB tras uso intensivo) y la dependencia de SSD para la tabla de n-gramas añaden requisitos de infraestructura no triviales.
- La visión estaba desactivada en las pruebas del autor, por lo que su funcionamiento no está verificado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje y potencialmente agravado por la cuantización FP4 de los expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Trials de Heretic de davetha: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Heretic (herramienta de uncensoring): https://github.com/p-e-w/heretic
- Motor Basalt: https://github.com/jesdga95/basalt
