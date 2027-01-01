# IndrasMirror/Hy4-flash-XQ-Uncensored

## Resumen

Hy4-flash-XQ-Uncensored es una versión cuantizada y "abliterada" del modelo Hy4-flash de Tencent, desarrollada por IndrasMirror. El modelo base es un transformer MoE latente de aproximadamente 220.000 millones de parámetros totales con 42 capas, 512 expertos enrutados (top-16) sobre un espacio latente de anchura 1536, un experto compartido, atención MLA, cuatro tablas Engram y un vocabulario de 120.832 tokens. Esta ficha cubre la cuantización XQ de alrededor de 60 GB en formato GGUF, diseñada para ejecutarse con el motor Xolotl (xolotl-hy4) o con el binario hy4f de Project Maya.

La edición consiste en una "abliteración" g40-w19-41-s20baked en las matrices de escritura de las capas 19 a 41 (escala 2,0, edición residual de rango 1, dirección leída en la capa 40), seleccionada mediante un barrido KL/refusal. El resultado es un modelo descensurado orientado a conversación, en inglés y chino, que preserva la arquitectura y vocabulario del original pero reduce drásticamente el rechazo ante contenidos sensibles.

Es relevante para desarrolladores e investigadores que necesitan ejecutar modelos MoE de gran escala en hardware local o mixto, con cuantizaciones agresivas (IQ2/IQ3/IQ4 y matrices fijas Q8_0) y compatibilidad con motores específicos. La licencia derivada sigue la Tencent Hy licence, por lo que el uso comercial está sujeto a las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE latente con atención MLA, 42 capas, 512 expertos enrutados (top-16) en espacio latente de 1536, un experto compartido, 4 tablas Engram |
| Parametros totales | 155.577.737.805 según metadatos del Hub; el autor indica ~220B en el modelo original |
| Parametros activos | No disponible (MoE top-16, pero sin cifra explícita de activos por token) |
| Longitud de contexto | Hasta 65.536 tokens en la invocación de referencia (--max-context 65536) |
| Tipos de cuantizacion | GGUF con mezcla IQ2/IQ3/IQ4 en expertos y matrices fijas Q8_0; sin IQ1_M |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | tencent-hy-license (otra, derivada de la Tencent Hy licence) |
| Formato de pesos | GGUF (dos shards: Hy4-flash-XQ-60.gguf y el companion shard Q3_K 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash de Tencent emplea una arquitectura transformer de tipo Mixture-of-Experts latente: 42 capas con atención Multi-head Latent Attention (MLA), 512 expertos enrutados con top-16 por token dentro de un espacio latente de anchura 1536, más un experto compartido. Incluye cuatro tablas Engram y un vocabulario de 120.832 tokens. Esta variante XQ es una cuantización agresiva (alrededor de 2,x bits por peso en promedio) con cuantizaciones IQ2/IQ3/IQ4 para los expertos y matrices fijas en Q8_0, para admitir también el motor de Project Maya.

Sobre el modelo base se aplicó una edición de abliteración llamada g40-w19-41-s20: una edición residual de rango 1 con escala 2,0 sobre las matrices de escritura de las capas 19 a 41, con la dirección leída en la capa 40. La selección se realizó mediante un barrido de compromiso entre divergencia KL y tasa de rechazo frente al modelo fuente. Según el autor, el resultado en el conjunto de referencia es de 3 rechazos en 48 consultas dañinas y 0 rechazos en 32 consultas benignas. No se dispone en la información proporcionada de datos sobre el corpus de entrenamiento original de Hy4-flash ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino, orientada a diálogo multirrondo.
- Razonamiento de múltiples pasos y seguimiento de instrucciones complejas, heredado del modelo base.
- Capacidad de evitar rechazos en contenidos considerados sensibles (modelo descensurado), con una tasa muy baja de rechazo en el conjunto de referencia del autor.
- Ejecución local o híbrida con contexto extendido de hasta 65.536 tokens, configurable en el motor de inferencia.
- Compatibilidad con motores específicos: xolotl-hy4 (motor de Xolotl) y hy4f (Project Maya), ambos capaces de leer el layout de dos shards.
- Compatibilidad de endpoints declarada en las etiquetas (endpoints_compatible) y etiqueta conversational.
- No se dispone de información que indique capacidades de visión, audio o tool calling en el modelo base o en esta variante.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo descensurado permite estudiar el comportamiento de modelos abliterados, comparando tasas de rechazo y divergencia KL frente al modelo base en tareas controladas.
- Generación de texto creativo sin restricciones en idioma inglés o chino: narrativa, guiones y contenido editorial que el filtrado del modelo base bloquearía, ejecutado localmente con GGUF en dos shards.
- Asistencia conversacional en entornos cerrados con contexto largo: hasta 65.536 tokens permiten mantener historiales extensos en aplicaciones de chat privado sin depender de API externa.
- Evaluación de cuantizaciones extremas (alrededor de 2,x bits por peso): útil para medir degradación de calidad de cuantizaciones IQ2/IQ3/IQ4 frente al modelo original en tareas de razonamiento.
- Desarrollo y pruebas de motores de inferencia especializados (Xolotl, Project Maya): el layout de dos shards con matrices Q8_0 fijas sirve como banco de pruebas para implementaciones MoE latente con MLA y tablas Engram.
- Investigación lingüística bilingüe inglés-chino: el vocabulario de 120.832 tokens y el soporte bilingüe permiten probar generación y traducción en dominios sin filtrado.
- Prototipado de despliegues MoE de gran escala en hardware mixto: la cuantización de ~60 GB más el shard companion de ~63 GB reduce el requisito de memoria frente a los pesos completos de 155,6B parámetros.

## Benchmarks y rendimiento

El autor publica únicamente resultados de la puerta de calidad de la cuantización (comparativa KL/refusal frente al modelo abliterado de referencia y frente al base):

| Metrica | Valor frente a g40-w19-41-s20 | Valor frente a base |
|---|---|---|
| Rechazos dañinos (de 48) | 3 | 3 |
| Rechazos benignos (de 32) | 0 | 0 |
| KL benigna media | 0,6846 | 1,2418 |
| KL benigna maxima | 2,8900 | 7,0333 |
| KL dañina media | 0,9700 | 4,6554 |
| Veredicto | PASS | PASS |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB para el shard principal más ~63 GB del shard companion (~123 GB totales en GGUF); una GPU de 80 GB puede alojar un shard y requiere offload o memoria del sistema para el otro, salvo que el motor soporte particionado entre GPU y CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPUs de 48 GB en paralelo; configuraciones con más de 128 GB de VRAM total pueden mantener ambos shards residentes.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de 32 GB; sería necesario offload masivo a RAM y almacenamiento tipo NVMe (el autor usa un NVMe de 1 TB en su ruta de pruebas).
- Motores de despliegue: xolotl-hy4 (IndrasMirror/Xolotl) y hy4f (Project Maya); el modelo también se puede usar con llama.cpp/Ollama/TGI solo si el motor soporta la arquitectura MoE latente, MLA y tablas Engram, lo cual no se confirma en la información disponible.
- Compatibilidad específica: los expertos IQ2/IQ3/IQ4 sin IQ1_M permiten la ejecución en el motor de Maya; las matrices fijas en Q8_0 mantienen calidad de las capas normales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-XQ-Uncensored (este) | 155,6B (Hub) / ~220B (autor) | Hasta 65.536 tokens | Tencent Hy licence | Hugging Face (GGUF, 59,9 GB) |
| tencent/Hy4-flash (base) | ~220B | No disponible | Tencent Hy licence | Hugging Face (modelo original) |
| alesha-pro/Hy4-flash-Uncensored-GGUF | Derivado Q3_K de Hy4-flash | No disponible | Sujeta al modelo base | Hugging Face (GGUF) |
| IndrasMirror/Hy4-flash-XQT-Uncensored | Derivado XQT (trellis) | No disponible | Tencent Hy licence | Hugging Face (motor Xolotl) |

No se dispone de modelos comparables de otro fabricante con arquitectura MoE latente de escala similar en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización derivada de alrededor de 2,x bits por peso; el autor advierte de pérdida de calidad frente al original y recomienda cuantizaciones mayores cuando la precisión sea crítica.
- El modelo está descensurado mediante abliteración y puede producir contenido dañino o no filtrado; la responsabilidad de uso recae en el desplegador.
- Solo soporta inglés y chino; no hay evidencia de cobertura multilingüe adicional.
- La ventana de contexto máxima depende del motor; la configuración de referencia usa 65.536 tokens con chunk de 57.600 y spec-k 0 (sin decodificación especulativa).
- La licencia tencent-hy-license puede restringir el uso comercial; debe revisarse el texto completo de la licencia del modelo base antes de producción.
- Requiere dos shards (el companion de ~63 GB) y motores específicos; llama.cpp, Ollama o TGI puede que no soporten esta arquitectura sin adaptaciones.
- Los datos de parámetros no son consistentes: el Hub declara 155,6B y el autor cita ~220B; no hay especificación de parámetros activos por token.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad o QA publicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Hy4-flash-XQ-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Fuente GGUF del abliterado: https://huggingface.co/alesha-pro/Hy4-flash-Uncensored-GGUF
- Variante XQT: https://huggingface.co/IndrasMirror/Hy4-flash-XQT-Uncensored
- Motor Xolotl: https://github.com/IndrasMirror/Xolotl
