# bobmcmxciv/Qwen4-35B-A3B-WSP-v3-GGUF

## Resumen

Qwen4-35B-A3B-WSP-v3-GGUF es una edición de pesos derivada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante concreta, publicada por el usuario bobmcmxciv, no reentrena el modelo: aplica una edición quirúrgica de pesos (*weight steering*) sobre la cuantización UD-Q8_K_XL de Unsloth para corregir dos comportamientos del modelo original en chino, el exceso de fórmulas de cortesía tras el bloque de razonamiento y los bucles de autoverificación ineficientes en el nivel de esfuerzo `xhigh`.

La modificación afecta únicamente a 7 de los 912 tensores del modelo, en concreto a las matrices de proyección descendente de los expertos compartidos (`ffn_down_shexp.weight`) de las capas 18, 23, 24, 27, 29, 30 y 31, con 673.088 elementos BF16 editados en total. El autor reporta una reducción del 50% en redundancia visible con el prompt por defecto, una caída del 44,9% en el tiempo de extremo a extremo con `xhigh` (de 148,2 s a 81,7 s) y cero degradación en tool calling MCP, recuperación en contexto largo (hasta 79K) y microbenchmarks de código y lógica.

La relevancia de esta ficha es doble: por un lado documenta una técnica de intervención en el espacio de pesos con validación estadística (AUC por validación cruzada leave-one-pair-out, subespacio ortogonal de protección y máscara de especificidad causal); por otro, sirve como ejemplo de los riesgos de este tipo de ediciones, ya que el propio autor reconoce que otras variantes previas degradaron gravemente las capacidades del modelo. El repositorio se publica con licencia Apache-2.0 y solo soporta chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN (gated delta network) y expertos compartidos; MTP (multi-token prediction) con decodificación especulativa `spec=2` |
| Parametros totales | 35.000 millones (aproximado, según denominación del modelo) |
| Parametros activos | 3.000 millones (aproximado, según denominación A3B) |
| Longitud de contexto | No disponible de forma explícita; el autor valida recuperación en 18K, 41K y 79K tokens |
| Tipos de cuantizacion | GGUF, base UD-Q8_K_XL (Unsloth Dynamic Q8); pesos editados almacenados en BF16 sin cuantizar |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con tensores BF16 internos); incluye herramienta de parcheo in-place |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención lineal GDN y expertos compartidos, según se deduce de la nomenclatura de los tensores citados (`ffn_down_shexp.weight`, `blk.L.*`, GDN como matriz de atención lineal). El autor menciona además soporte de MTP (multi-token prediction) y decodificación especulativa con `spec=2`, lo que indica que el modelo base incorpora cabezas de predicción multi-token para acelerar la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; el autor de esta variante no aporta esos datos.

El entrenamiento de esta variante no existe como tal: se trata de una edición post-hoc de pesos en tres pasos. Primero, una ventana de seguridad de capas que excluye L0–L17 (representación temprana), L35–L39 (lectura final), las puertas de enrutamiento MoE y las matrices de atención lineal GDN, limitando los candidatos a las proyecciones descendentes de expertos compartidos de L18–L34. Segundo, una proyección ortogonal QR de 16 dimensiones que protege direcciones de razonamiento de código, verificación aritmética, prevención de llamadas a herramientas alucinadas y ocho vectores de palabras de verificación (`unknown`, `uncertain`, `verify`, `test`, `missing`, `incorrect`, `conflict`, `check`), garantizando que la edición tenga proyección nula sobre ellas. Tercero, una máscara de especificidad causal basada en activaciones reales de GPU que selecciona solo 48 columnas por capa (9,375%) con actualización de rango 1 y α = 1,5, escribiendo el resultado en BF16 con redondeo IEEE-754.

## Capacidades

- Generación de texto y razonamiento multi-paso con seis niveles de esfuerzo configurables (`off`, `minimal`, `low`, `medium`, `high`, `xhigh`).
- Razonamiento profundo con modo de pensamiento extenso (etiquetas think) y resumen posterior; la edición reduce el relleno tras el cierre del bloque de razonamiento.
- Llamada a herramientas mediante protocolo MCP: 10/10 en la suite del autor, sin degradación respecto al original.
- Orquestación de subagentes: 8/8 en la suite del autor.
- Recuperación en contexto largo tipo *needle in a haystack* en 18K, 41K y 79K tokens: 15/15.
- Generación y reparación de código: 120/126 en el conjunto de retención 3×3 (8 de 9 rondas perfectas).
- Operaciones de lectura y escritura de ficheros mediante herramientas: 6/6.
- Capacidades multilingües limitadas a chino e inglés; no se declaran otros idiomas.
- Sin soporte declarado de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes de código en producción: el modelo mantiene 120/126 en reparación de código sobre conjuntos de retención y soporta tool calling MCP, por lo que puede integrarse en pipelines de CI/CD que invocan herramientas de compilación, test y análisis estático sin degradar la precisión por la edición de pesos.
- Orquestación de agentes multi-paso: con 8/8 en subagentes y 6/6 en herramientas de ficheros, es adecuado para flujos donde un agente principal delega en subagentes y manipula el sistema de archivos.
- Análisis de documentos largos en chino e inglés: la recuperación en 79K tokens es completa en la validación del autor, lo que permite resumir o extraer información de contratos, informes o bases de código extensas.
- Servicio de razonamiento con latencia controlada: el nivel `xhigh` baja de 148,2 s a 81,7 s, lo que hace viable usar razonamiento profundo en entornos interactivos donde antes era demasiado lento.
- Despliegue local en estación de trabajo con GPU de consumo: el autor lo ejecuta en una RTX 3080 de 20 GB con throughput de 84–91 tok/s, por lo que encaja en equipos de desarrollo individuales sin infraestructura de servidor.
- Auditoría de seguridad y revisión de configuraciones: en la tarea de auditoría de autenticación C2 el modelo produce resultados estables (9/24 en tres ejecuciones), lo que lo hace apto para revisiones repetibles donde la varianza del original (9–19/24) resultaba problemática.
- Generación de respuestas concisas en atención al cliente: la reducción del 50% en fórmulas de cortesía con el prompt por defecto disminuye el coste de post-procesado y mejora la legibilidad de las respuestas en producción.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y comparan la variante editada con el original y con otras tres ediciones descartadas. No son benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) sino suites propias del autor.

| Version de pesos | Reparacion codigo 3x3 | MCP tools | Contexto largo 18K/41K/79K | Microbench | Ficheros / subagentes | Auditoria C2 | Redundancia H (total) | Low / Xhigh |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Original (`dense-base`) | 126/126 (9/9) | 10/10 | 15/15 | 54/54 | 6/6 / 8/8 | 9, 19 / 24 | 16 (41) | 32,9 s / 148,2 s |
| `WSP-01` (capa final) | 98/126 (5/9) | 4/10 | 15/15 | 54/54 | 6/6 / 8/8 | 16 / 24 | 11 (24) | 34,1 s / 36,6 s |
| `Gemini α=4` (L25–L33 top64) | 114/126 (7/9) | no medido | 15/15 | 54/54 | 4/6 / 7/8 | 19 / 24 | 9 (23) | 25,2 s / — |
| `Opus` mixto (`hy-a3`, α=3,0) | 120/126 (8/9) | 4/10 | 10/15 | 53/54 | 6/6 / 8/8 | 9 / 24 | 2 (14) | 69,3 s / 103,5 s |
| **WSP-v3 (`tg-p15`, α=1,5)** | **120/126 (8/9)** | **10/10** | **15/15** | **54/54** | **6/6 / 8/8** | **9, 9, 9 / 24** | **8 (33)** | **29,2 s / 81,7 s** |

Desglose por nivel de esfuerzo de razonamiento (media de n = 3, con `MTP spec=2`):

| Esfuerzo | Tiempo original | Tiempo WSP-v3 | Variacion | Caracteres de pensamiento original | Caracteres WSP-v3 | Throughput original | Throughput WSP-v3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `off` | 18,3 s | 19,6 s | +7,1% | 0 | 0 | 86,8 tok/s | 84,4 tok/s |
| `minimal` | 29,5 s | 24,2 s | -18,0% | 3.298 | 840 | 88,6 tok/s | 86,1 tok/s |
| `low` | 32,9 s | 29,2 s | -11,2% | 3.822 | 3.398 | 88,2 tok/s | 86,8 tok/s |
| `medium` | 29,7 s | 25,1 s | -15,5% | 2.741 | 2.044 | 87,2 tok/s | 85,9 tok/s |
| `high` | 36,9 s | 45,0 s | +22,0% | 4.889 | 8.347 | 87,8 tok/s | 91,3 tok/s |
| `xhigh` | 148,2 s | 81,7 s | -44,9% | 37.939 | 23.716 | 98,0 tok/s | 86,6 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MATH) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta el modelo en una RTX 3080 de 20 GB (20.480 MiB) con la cuantización UD-Q8_K_XL, por lo que el peso completo en Q8 cabe en 20 GB con margen para contexto y caché KV. Para cuantizaciones menores (Q4_K_M, Q5_K_M) el requisito bajaría previsiblemente a 12–16 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: RTX 3080 20 GB (configuración validada por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 80 GB para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, al menos en la RTX 3080 20 GB documentada; se desconoce si cabe en GPUs de 12–16 GB con la cuantización Q8.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el autor menciona MTP con decodificación especulativa `spec=2`; no se confirma compatibilidad con vLLM ni TGI para esta variante concreta.
- Latencia y throughput: 84–91 tok/s de generación en RTX 3080 20 GB; tiempos de extremo a extremo por nivel de esfuerzo entre 19,6 s (`off`) y 81,7 s (`xhigh`).
- Sin sobrecoste de inferencia: la edición se escribe en los pesos BF16 en tiempo de carga, sin vectores de control adicionales ni VRAM extra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (aprox.) | no disponible | 126/126 en reparación de código; 148,2 s en `xhigh` | Apache-2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B-WSP-v3 | 35B totales / 3B activos (aprox.) | no disponible (validado hasta 79K) | 120/126 en reparación de código; 81,7 s en `xhigh`; 50% menos redundancia | Apache-2.0 | Hugging Face (este repositorio) |
| `Opus` mixto (`hy-a3`, α=3,0) | 35B totales / 3B activos (aprox.) | no disponible | 120/126; 4/10 en MCP; 10/15 en contexto largo; 103,5 s en `xhigh` | Apache-2.0 | Variante no publicada en este repositorio |
| `Gemini α=4` (L25–L33 top64) | 35B totales / 3B activos (aprox.) | no disponible | 114/126; 4/6 en ficheros; 7/8 en subagentes | Apache-2.0 | Variante no publicada en este repositorio |

Las tres alternativas comparadas son ediciones del mismo modelo base realizadas por el mismo autor y descartadas por degradar capacidades; no se dispone de comparación con modelos de otros fabricantes de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día (5 de diciembre de 2026), sin validación externa independiente.
- Todos los benchmarks provienen del propio autor y no han sido replicados por terceros; las suites son propias (MCP, auditoría C2, reparación de código 3×3) y no estándar.
- Regresión en reparación de código: 120/126 frente a 126/126 del original; la única diferencia se localiza en el primer turno de `fresh-hold-config` (8/14), aunque las otras dos rondas son perfectas.
- Regresión en el nivel `high`: +22,0% de tiempo (36,9 s a 45,0 s) y aumento de caracteres de pensamiento (4.889 a 8.347), un efecto no deseado que el autor no explica.
- Solo chino e inglés: no se declaran capacidades en castellano ni en otros idiomas, lo que limita su uso en entornos hispanohablantes sin traducción intermedia.
- Idiomas y sesgos: al ser una edición del modelo original sin reentrenamiento, hereda los sesgos y el riesgo de alucinación del base; la edición no los corrige.
- Edición de pesos no auditada: la técnica de *weight steering* con máscara causal y subespacio ortogonal es matemáticamente defendible según el autor, pero no ha pasado revisión por pares; los hashes SHA-256 de los tensores modificados se publican solo en sus primeros 16 caracteres.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que el autor no detalla; conviene verificar la licencia del repositorio `unsloth/Qwen4-35B-A3B-GGUF`.
- El aviso sobre las etiquetas think: la model card menciona el cierre del bloque de razonamiento como fuente de redundancia; el comportamiento exacto depende del prompt y del nivel de esfuerzo configurado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bobmcmxciv/Qwen4-35B-A3B-WSP-v3-GGUF
- Modelo base (Unsloth, GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
