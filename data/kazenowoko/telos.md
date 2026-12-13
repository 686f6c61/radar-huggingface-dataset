# Kazenowoko/telos

## Resumen

télos es un repositorio de investigación publicado por Kazenowoko que compara tres paradigmas de modelado de lenguaje bajo una misma configuración experimental: un baseline autorregresivo (AR) con predicción causal del siguiente token, un modelo de difusión discreta enmascarada (MDLM) con ruido absorbente y reweighting del ELBO por 1/t, y un modelo de difusión con ruido uniforme (UNDLM) basado en corrupción reversible del vocabulario. El objetivo declarado es el estudio del escalado unificado entre paradigmas, no la publicación de un modelo listo para producción.

El repositorio incluye los ficheros de tokenizador (`tokenizer_mac.json`), configuraciones YAML de hiperparámetros unificadas en `configs/unified/` y checkpoints preentrenados de dos escalas: 12,5M y 25M de parámetros, organizados por paradigma (`ar`, `masked`, `uniform`) y por escala (`12m`, `25m`). Los pesos se distribuyen en `model.safetensors`.

La relevancia es acotada pero clara para quien investiga alternativas a la generación autorregresiva: permite comparar, con el mismo dataset y presupuesto de cómputo, decodificación causal frente a decodificación por difusión discreta en modelos pequeños. El repositorio ocupa 240,9 GB, un tamaño desproporcionado respecto a los 25M de parámetros de los checkpoints, lo que sugiere la presencia de artefactos adicionales, estados de optimizador o múltiples versiones de pesos no documentadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer discreto en tres variantes: autorregresivo causal (AR), difusión discreta enmascarada (MDLM) y difusión con ruido uniforme (UNDLM) |
| Parametros totales | 12,5M y 25M (dos escalas publicadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `mlx` sugiere conversión a MLX, sin detalle de precisión) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`); librería declarada `mlx` |
| Tamano del repositorio | 240,9 GB |
| Tokenizador | `tokenizer_mac.json` (incluido en `configs/`) |
| Descargas / likes | 0 / 1 |

## Arquitectura y entrenamiento

Las tres variantes comparten esqueleto de transformer discreto y se diferencian en el objetivo de entrenamiento. La variante AR aplica predicción causal estándar del siguiente token. La variante MDLM emplea difusión con token absorbente `[MASK]` y una función de pérdida basada en ELBO reweighted por 1/t, siguiendo el esquema habitual de masked discrete diffusion. La variante UNDLM sustituye el proceso absorbente por corrupción reversible del vocabulario completo, lo que permite un proceso de ruido uniforme sobre tokens.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la longitud de contexto durante el preentrenamiento ni si hubo fases de ajuste fino con RLHF o DPO. Tampoco se detalla la configuración interna (número de capas, dimensión del modelo, cabezas de atención) para las escalas de 12,5M y 25M. La innovación declarada es metodológica: un marco de comparación unificado entre paradigmas de generación, con configuraciones YAML compartidas en `configs/unified/` para aislar el efecto del objetivo de entrenamiento.

## Capacidades

- Generación de texto autorregresiva en la variante AR, con decodificación causal convencional.
- Generación por difusión en las variantes MDLM y UNDLM, con refinamiento iterativo de tokens en lugar de decodificación secuencial.
- Autocompletado de código: el tag `code-autocomplete` indica que el modelo se orienta, al menos en parte, a la predicción de código.
- Soporte de inferencia en PyTorch y en MLX (Apple Silicon), según los tags y la librería declarada.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio.

## Casos de uso

- Investigación comparativa de paradigmas de generación: usar los checkpoints AR, MDLM y UNDLM de la misma escala para medir el efecto del objetivo de entrenamiento con idéntico dataset y presupuesto, controlando la variable arquitectónica.
- Estudio de decodificación por difusión discreta: emplear la variante MDLM para analizar el efecto del reweighting 1/t del ELBO en la calidad de muestras con 12,5M y 25M de parámetros.
- Reproducción de experimentos en Apple Silicon: la integración con MLX permite ejecutar los checkpoints en un Mac con memoria unificada sin GPU dedicada, útil para validar pipelines antes de escalar.
- Prototipado de autocompletado de código: con 25M de parámetros, la variante AR sirve como banco de pruebas de latencia y formato de salida en tareas de completado, antes de migrar a modelos mayores.
- Docencia y divulgación: el tamaño reducido (12,5M) y la licencia Apache 2.0 permiten usar los checkpoints en cursos sobre modelos de lenguaje sin restricciones de uso comercial.
- Ablación de tokenizadores: el repositorio incluye `tokenizer_mac.json`, lo que facilita experimentos controlados sobre el efecto del vocabulario en cada paradigma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 12,5M y 25M de parámetros, los pesos en fp32 ocupan aproximadamente 50 MB y 100 MB respectivamente; en fp16, unos 25 MB y 50 MB. Cabe holgadamente en cualquier GPU consumer y en memoria unificada de Apple Silicon.
- GPU recomendadas: no se requiere GPU dedicada para inferencia; cualquier RTX con 4 GB o más es suficiente. Para entrenamiento, una RTX 3060 o superior basta a estas escalas.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 4 GB de VRAM, y en Mac con MLX.
- Opciones de despliegue: inferencia nativa en PyTorch y MLX según los tags; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tamaño del repositorio (240,9 GB) implica una descarga muy costosa en relación con el tamaño de los pesos, lo que condiciona el despliegue práctico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| télos (este repo) | 12,5M / 25M | no disponible | AR + MDLM + UNDLM | Apache 2.0 | Hugging Face, 0 descargas |
| Modelos de difusión discreta tipo MDLM (implementaciones de referencia) | variable, típicamente 100M-1B | no disponible | difusión enmascarada | habitualmente MIT/Apache 2.0 | repositorios de investigación |
| GPT-2 small | 124M | 1024 | autorregresivo | MIT | ampliamente disponible |
| Modelos AR pequeños de autocompletado de código | 100M-1B | variable | autorregresivo | variable | Hugging Face |

La comparación directa con modelos de producción no es significativa por la diferencia de escala: télos es un artefacto de investigación con dos órdenes de magnitud menos de parámetros que GPT-2 small. Su valor comparativo está en la comparación interna entre sus tres paradigmas, no frente a modelos desplegables.

## Limitaciones y advertencias

- Modelo de investigación: no está entrenado ni evaluado para uso en producción, y no se publican métricas de calidad.
- Idiomas: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con contexto largo.
- Riesgo de alucinación y de generación incoherente elevado por la escala reducida (12,5M-25M) y por la ausencia de ajuste fino documentado.
- Sesgos: no se documenta ninguna evaluación de sesgos; el dataset de entrenamiento es desconocido.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al no haber evaluación de calidad, el uso comercial no está respaldado por garantías de rendimiento.
- Tamaño del repositorio de 240,9 GB frente a pesos de decenas de MB: la descarga completa es impráctica; conviene descargar selectivamente los directorios de `checkpoints/` necesarios.
- Sin resultados de benchmarks ni comparaciones publicadas, no es posible verificar las afirmaciones sobre escalado unificado entre paradigmas.

## Enlaces

- Hugging Face: https://huggingface.co/Kazenowoko/telos
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
