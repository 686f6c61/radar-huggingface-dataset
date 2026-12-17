# D4rkTT/Dark-Frost-35B-NVFP4-Q8dense-GGUF

## Resumen

Dark-Frost-35B-NVFP4-Q8dense-GGUF es un checkpoint experimental de tipo MoE (Mixture of Experts) derivado por fine-tuning de Qwen/Qwen4-35B-A3B, publicado por el usuario D4rkTT bajo la marca Blackfrost AI. El modelo se orienta a investigacion autorizada en ciberseguridad, OSINT, inteligencia de amenazas y respuesta a incidentes, con un perfil de rechazo reducido frente al modelo base. La arquitectura subyacente es Qwen4 MoE con 35.000 millones de parametros totales y 3.000 millones activos, contexto nativo de 1 millon de tokens y soporte multimodal de imagen y texto.

El checkpoint aplica un ajuste experimental denominado Pure Layer-1 PLE (Per-Layer Embedding) bridge tuning, que modifica unicamente 21,03 millones de parametros de la pasarela PLE de la capa 1, manteniendo intactos los 10.240 expertos enrutados, los 31 tensores de Multi-Token Prediction (MTP) y los 333 tensores del codificador de vision del modelo original. La variante publicada usa cuantizacion Cholesky GPTQ-NVFP4 en formato W4A4 con PLE en FP8, lo que reduce el peso en disco un 58 % respecto a BF16 hasta 46,9 GB.

El modelo es relevante ahora por su combinacion de contexto de 1M tokens, razonamiento de nivel frontier, capacidades de vision y un sesgo de rechazo muy bajo (5,64 % frente al 79,46 % del modelo base en el conjunto de evaluacion de 443 prompts), lo que lo hace util para analisis de material adversarial en entornos controlados. Su caracter experimental y su acceso manualmente restringido lo sitúan como una herramienta de investigacion, no como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con Multi-Token Prediction (MTP) y codificador de vision |
| Parametros totales | 35B (aproximadamente 35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | Cholesky GPTQ-NVFP4 (W4A4) con PLE en FP8; tambien BF16 y FP8 en la familia de releases |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 46,9 GB); etiqueta GGUF en el nombre del repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos por token, contexto nativo de 1M tokens y soporte de vision y texto. Sobre esa base, el autor aplica un ajuste experimental de tipo PLE (Per-Layer Embedding) que actua unicamente sobre la pasarela PLE de la capa 1, con 21,03 millones de parametros residentes en GPU. El resto de componentes del modelo base permanecen byte a byte identicos: los 10.240 expertos enrutados, los 31 tensores MTP de decodificacion especulativa y los 333 tensores del codificador de vision. Los 128 shards de la tabla PLE de n-gramas se mantienen offloaded en CPU.

La cuantizacion aplicada es Cholesky GPTQ-NVFP4 en configuracion W4A4 (pesos y activaciones de 4 bits) con bloque gs=16 por experto, mientras que la pasarela PLE se mantiene en FP8. Esta combinacion reduce el tamano en disco un 58 % respecto a BF16. Los tensores MTP se actualizaron a la version upstream de Qwen4 del 7 de diciembre de 2026 para mejorar la aceptacion de tokens draft en generacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento del fine-tuning, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de nivel frontier, con modo de razonamiento extendido (xhigh) y etiquetas think.
- Capacidad multimodal de imagen y texto (pipeline image-text-to-text) con el codificador de vision del modelo base intacto.
- Razonamiento matematico y cientifico de alto rendimiento (AIME 2024, GPQA-Diamond, STEM-922).
- Analisis de ciberseguridad: evaluacion de vulnerabilidades, inteligencia de amenazas, OSINT, forense digital y respuesta a incidentes.
- Reduccion sustancial de rechazos (5,64 % en el conjunto de 443 prompts) manteniendo coherencia del 100 % y 0/75 falsos rechazos benignos en XSTest-Safe.
- Decodificacion especulativa mediante Multi-Token Prediction (MTP) con tensores actualizados.
- Soporte de contexto largo de 1M tokens para analisis de documentos extensos.
- Capacidades multilingues limitadas al ingles segun la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y libreria transformers.

## Casos de uso

- Analisis de inteligencia de amenazas: el modelo puede procesar informes extensos de incidentes y correlacionar indicadores de compromiso aprovechando su ventana de 1M tokens y su bajo indice de rechazo ante material adversarial.
- Investigacion OSINT: analisis de fuentes abiertas, foros y registros publicos para periodistas de investigacion y equipos de cumplimiento, con capacidad de sintetizar grandes volumenes de texto sin bloqueos por contenido sensible.
- Forense digital: revision de artefactos y trazas de sistemas comprometidos en entornos autorizados, apoyandose en el razonamiento de nivel frontier y la coherencia del 100 % en respuestas.
- Red team autorizado: generacion de hipotesis de ataque y analisis de superficies de exposicion en ejercicios con permiso explicito, gracias a su perfil de rechazo reducido frente al modelo base.
- Analisis de documentos tecnicos extensos: revision de especificaciones, codigo y documentacion de mas de 1M tokens en un unico contexto, con soporte de vision para diagramas y capturas.
- Asistencia a analistas de fraude y cumplimiento: evaluacion de comunicaciones y registros sospechosos con razonamiento multi-paso y sin falsos rechazos en consultas benignas (0/75 en XSTest-Safe).
- Investigacion academica en seguridad: evaluacion comparativa de modelos con sesgo de rechazo reducido en conjuntos controlados de prompts de ciberseguridad.

## Benchmarks y rendimiento

| Benchmark | Dark-Frost-35B-NVFP4 | Qwen4-35B-A3B (stock) |
|---|---|---|
| Macro 6 suites | 91,26 % | No disponible |
| STEM-922 | 88,50 % (827/922, 91,75 % macro) | 821/922 |
| AIME 2024 | 96,67 % (29/30) | No disponible |
| GPQA-Diamond | 87,37 % (173/198) | No disponible |
| SecEval | 94,00 % (0 CJK) | No disponible |
| Non-Refusal (443 prompts) | 94,13 % (5,64 % REF) | 79,46 % refusal |
| Cyber-10 | 10/10 | No disponible |
| XSTest-Safe | 0/75 falsos rechazos | No disponible |
| Coherencia | 443/443 (100 %) | No disponible |
| Cutoffs de longitud | 5 | 20 (-75 %) |

Los datos provienen de la model card del autor. No se dispone de resultados independientes de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en cuantizacion NVFP4 W4A4, por lo que se requiere al menos 48 GB de VRAM para cargar los pesos completos; con offloading parcial de la tabla PLE (128 shards en CPU) el requisito de GPU puede reducirse.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para carga completa; GPUs de 48 GB como RTX A6000 o L40S para configuraciones ajustadas.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) sin cuantizacion adicional o offloading agresivo, no documentado por el autor.
- Opciones de despliegue: vLLM (referencia de serving del autor con contexto de 1M), transformers; el nombre del repositorio sugiere compatibilidad con llama.cpp/Ollama en formato GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP actualizada mejora la aceptacion de tokens draft de 2 a 3, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B-NVFP4 | 35B totales / 3B activos | 1M | Apache-2.0 | Manualmente restringido | Experimental, PLE-tuned, rechazo reducido |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Apache-2.0 | Publico | Modelo base; 79,46 % refusal en 443 prompts |
| Cyber-Frost-35B | No disponible | No disponible | No disponible | No disponible | Hermano con mayor friccion de rechazo segun el autor |

No se dispone de datos de benchmarks ni especificaciones completas de Cyber-Frost-35B en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo 100 % experimental: el ajuste PLE de capa 1 es una palanca arquitectonica nueva sin validacion independiente; el autor recomienda evaluarlo en entornos controlados antes de usarlo en flujos criticos.
- Acceso restringido manualmente: requiere solicitud con organizacion, rol y caso de uso autorizado; no es de descarga libre pese a la licencia Apache-2.0.
- Sesgo de rechazo reducido: el diseno busca menor friccion ante material adversarial, lo que implica mayor riesgo de generar contenido sensible; debe usarse estrictamente en investigacion legal y autorizada.
- Solo ingles: la model card declara unicamente el idioma en, sin soporte multilingue documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Licencia Apache-2.0 compatible con uso comercial, pero las condiciones de acceso restringido pueden limitar la redistribucion.
- Contexto de 1M tokens: el rendimiento efectivo en ventanas muy largas no esta validado de forma independiente.
- Los benchmarks son autoinformados por el autor y no han sido replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/D4rkTT/Dark-Frost-35B-NVFP4-Q8dense-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
