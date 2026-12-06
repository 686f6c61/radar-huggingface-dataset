# goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje de la familia Gemma de Google, con arquitectura Mixture-of-Experts (MoE) de 25.805.936.206 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (de ahí el sufijo A4B). Esta ficha concreta es un checkpoint comunitario publicado por el usuario goodmai, que aplica una cuantización agresiva a 3 bits en formato MLX Affine y un refinamiento posterior mediante la técnica propietaria Basalt PV-Tuning, orientada a la calibración de escalas continuas y normas RMSNorm con rollback monótono sobre la KL de validación.

El objetivo del checkpoint es hacer viable la inferencia de un MoE de 26B en hardware Apple Silicon con memoria unificada limitada: el autor reporta un peso final de 12,62 GB que cabe en un Mac con 24 GB de RAM unificada (M4 Pro). Frente a una cuantización RTN ingenua a 3 bits, el ajuste PV-Tuning reduce la perplejidad en WikiText-2 de 130,97 a 119,62 (−8,7 %), acercándose al profesor QAT de 4 bits (108,54).

Es relevante ahora porque demuestra que la combinación de cuantización de bajo bitwidth con calibración post-entrenamiento permite desplegar modelos MoE de gran tamaño en equipos de consumo, un nicho hasta hace poco reservado a GPUs de datacenter. El modelo es de noviembre de 2026, cuenta con 92 descargas y 0 likes, y hereda la licencia Gemma del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según familia Gemma 4; detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | aproximadamente 4.000 millones (sufijo A4B del nombre; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits MLX Affine (grupo 64) + Basalt PV-Tuning; el modelo base dispone de variante QAT 4 bits |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4, sin listado explícito) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), 12,2 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer con capas Mixture-of-Experts: de los 25,8 mil millones de parámetros totales, solo un subconjunto de aproximadamente 4 mil millones se activa por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo denso mucho mayor. La información proporcionada no detalla el número de expertos, la estrategia de enrutamiento ni la composición del dataset de preentrenamiento, por lo que esos datos deben consultarse en la model card del modelo base.

Sobre ese modelo, el autor aplica una conversión a MLX con cuantización Affine de 3 bits y tamaño de grupo 64, seguida de PV-Tuning: una optimización de descenso por coordenadas sobre los códigos discretos de cuantización combinada con calibración continua de escalas y parámetros RMSNorm, con rollback monótono basado en la divergencia KL sobre un conjunto de validación retenido. El comando de reproducción documentado parte del checkpoint QAT de 4 bits de mlx-community y aplica `--quantize affine:3:64 --experimental-pv-tune`. No se documentan fases de RLHF o DPO específicas para este checkpoint; las del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (rol `chat` en la herramienta Basalt).
- Razonamiento y respuesta a instrucciones heredados del modelo base `-it`; capacidades específicas de matemáticas y código no verificadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible el listado concreto; el modelo base Gemma es multilingüe, pero este checkpoint no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante MLX y la aplicación/CLI Basalt v0.11.0, con servidor REST (`basalt serve --rest`).

## Casos de uso

- Inferencia local en Mac con 24 GB de memoria unificada: el checkpoint ocupa 12,62 GB de pesos, por lo que deja margen para KV cache y contexto en un M4 Pro de 24 GB; es el escenario principal para el que fue construido.
- Asistente de desarrollo en estación de trabajo Apple: al ejecutarse sin Python mediante Basalt y exponer una API REST, puede integrarse como backend de un asistente de código o de documentación en local, sin enviar datos a la nube.
- Prototipado de aplicaciones de chat con requisitos de privacidad: al correr íntegramente en el equipo del usuario, es adecuado para procesar texto sensible que no puede salir de la máquina.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible (comando de conversión documentado y métricas de PPL) para investigadores que comparen PV-Tuning frente a RTN o QAT en modelos MoE.
- Servicio REST ligero en red local: `basalt serve --rest` permite levantar un endpoint compatible con clientes HTTP para automatizaciones internas, scripts o integraciones con otras herramientas del equipo.
- Experimentación con modelos MoE de gran tamaño en hardware de consumo: permite estudiar el comportamiento de un MoE de 26B (enrutamiento, calidad por dominio) sin acceso a GPUs de datacenter, aceptando la pérdida de calidad asociada a 3 bits.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro con 24 GB:

| Métrica | Valor |
|---|---|
| Método | 3-bit MLX Affine + Basalt PV-Tuning (#410 / #486) |
| Huella de pesos | 12,62 GB |
| WikiText-2 16k PPL (4×4096) | 119,62 (−8,7 % frente a 3-bit RTN 130,97; profesor QAT 4 bits: 108,54) |
| System One Accuracy (N=300) | 290/300 (96,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 12,62 GB solo de pesos; con KV cache y contexto hay que prever margen adicional. El autor valida el funcionamiento en un M4 Pro de 24 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 24 GB (M4 Pro validado); en Mac de 16 GB no cabe con holgura.
- GPU de consumo NVIDIA: no aplicable directamente, ya que el formato es MLX (Apple Silicon); no se proporcionan pesos GGUF para llama.cpp u Ollama.
- Opciones de despliegue: Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python) mediante `basalt serve --model ... --rest`; la librería MLX permite carga programática en Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX | 25,8B totales / ~4B activos | no disponible | 3 bits MLX + PV-Tuning | 119,62 | gemma | Hugging Face, 92 descargas |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit (profesor) | 25,8B totales / ~4B activos | no disponible | 4 bits QAT | 108,54 | gemma | Hugging Face (referenciado en la model card) |
| Gemma 4 26B-A4B-it 3-bit RTN (referencia del autor) | 25,8B totales / ~4B activos | no disponible | 3 bits RTN | 130,97 | gemma | no disponible como checkpoint publicado |

La comparativa se limita a las variantes citadas por el propio autor; no se dispone de datos de otros modelos MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la calidad frente al modelo base: la PPL de 119,62 sigue siendo un 10,2 % superior a la del profesor QAT de 4 bits (108,54), y mucho mayor que la del modelo sin cuantizar, cuyo valor no se aporta.
- El benchmark de calidad se limita a WikiText-2 y a una prueba propietaria ("System One Accuracy") con N=300; no hay evaluación en tareas estándar, por lo que la generalización del rendimiento es incierta.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas para este checkpoint.
- Sesgos conocidos: no disponibles en la información proporcionada; deben asumirse los del modelo base Gemma.
- Idiomas: no se declara listado; el comportamiento en castellano no está verificado.
- Licencia Gemma: impone restricciones de uso (política de uso aceptable, obligaciones de atribución y cláusulas de uso comercial) que deben revisarse antes de un despliegue en producción.
- Formato exclusivo MLX: no es portable a CUDA ni a llama.cpp sin reconversión; el despliegue en servidores NVIDIA requeriría otra cuantización.
- PV-Tuning se marca como experimental en el comando de reproducción; la reproducibilidad exacta de las métricas depende de la versión de Basalt.
- Contexto máximo no documentado: planificar el contexto en función del margen de memoria restante tras los 12,62 GB de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint QAT 4 bits de referencia: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo "Run with Basalt": https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-3bit-PVTuned-MLX&role=chat
