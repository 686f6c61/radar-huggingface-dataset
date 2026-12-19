# bikashkalita0rrr/QZ1-40M-Advanced-270M

## Resumen

QZ1-40M-Advanced-270M es un modelo de lenguaje causal de código abierto publicado por Bikash Kalita (usuario `bikashkalita0rrr`) bajo licencia Apache 2.0. Su rasgo diferencial es que no es un Transformer: se trata de una arquitectura *attention-free* en la que el mezclado de secuencias lo realizan mecanismos de memoria (memoria delta de banco disperso, memoria multi-escala de ley de potencias, memoria episódica tipo Hopfield) en lugar de la atención clásica. El repositorio incluye código fuente, pesos, tokenizador y registros de entrenamiento.

El modelo cuenta con 52.960.173 parámetros (un submódulo "Brain" de 39.989.240 parámetros más adaptadores de memoria y planificación entrenables), un tokenizador BPE de 8.192 tokens y una longitud de contexto de solo 384 tokens. Está entrenado únicamente en inglés.

Es relevante como objeto de investigación más que como herramienta de producción: el autor declara explícitamente que el modelo está **subentrenado** (el checkpoint publicado ha visto 197M tokens, aproximadamente el 19 % de la guía Chinchilla de ~1,06B tokens para su tamaño) porque el entrenamiento se detuvo por falta de recursos de GPU (solo sesiones gratuitas de Kaggle con 2× Tesla T4). El nombre del repositorio ("270M") alude a la longitud total de la ejecución de entrenamiento (270M tokens), pero el checkpoint publicado es el de 197M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-Transformer, attention-free (`QZ1-Brain-Memory-40M-Advanced-v2`): memoria delta de banco disperso, memoria multi-polo de ley de potencias, caché Hopfield episódica, planificador bidireccional medios-fines, monitor de conflicto ACC, replay SWR hipocampal, codificador causal de parches de bytes; backbone `QMiniLDLForCausalLM` |
| Parametros totales | 52.960.173 (~53M); submódulo Brain: 39.989.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (longitud de secuencia durante entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publica un checkpoint fp16 en PyTorch `.pt`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` en fp16 (~106 MB); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura, denominada `QZ1-Brain-Memory-40M-Advanced-v2`, sustituye la atención del Transformer por un conjunto de módulos de memoria: `SparseBankDeltaMemory` (memoria delta de banco disperso), `PowerLawMultiPoleMemory` (memoria multi-polo con dinámica de ley de potencias y múltiples escalas temporales), una caché Hopfield para memoria episódica, un planificador bidireccional de medios-fines, un monitor de conflicto ACC, replay SWR hipocampal y un codificador causal de parches de bytes. El backbone es `QMiniLDLForCausalLM` (`src/qz1/language_model.py`), con estados de memoria rápida explícitos y propiedad del llamador: el módulo no almacena memoria de usuario o sesión internamente. El tokenizador es BPE con vocabulario de 8.192 tokens y 8 tokens especiales.

El entrenamiento se realizó en cuadernos de Kaggle con 2× Tesla T4 en fp16 (motor `v17-puregpu-fp16-2xgpu`), con un puente de monitorización en Colab. El checkpoint publicado corresponde a 197.019.648 tokens (4.125 pasos globales, 92.160 tokens por paso); la ejecución completa llegó a 270.010.368 tokens en 4.917 pasos y dos sesiones, pero ese checkpoint posterior no se publica. La pérdida de entrenamiento (EMA) fue de 5,23 en el paso 400, con un mejor valor de 1,82 y un último valor de 1,94. La validación temprana registró pérdida 3,89 (perplejidad 48,7); en el checkpoint publicado, `iq_val` fue 2,54 y `story_val` 2,33, y al final de la ejecución (270M) `iq_val` 2,40 y `story_val` 2,58. La precisión de validación temprana fue de ~32–33 % en predicción de siguiente token con vocabulario de 8.192. Las compuertas finales fueron sparse gate 0,337 y power-law gate 0,212, sin picos de pérdida omitidos (`spikes_skipped: 0`). El autor advierte de que los campos `best_val_loss` / `best_val_acc` de `status.json` son marcadores de posición (999,0 / 0,0) y no deben citarse.

## Capacidades

- Generación de texto causal en inglés, con contexto muy corto (384 tokens).
- Modelado de lenguaje de siguiente token con vocabulario BPE de 8.192 tokens.
- Planificación medios-fines bidireccional y monitorización de conflictos (componentes internos de la arquitectura).
- Memoria episódica vía caché Hopfield y replay SWR hipocampal.
- Estados de memoria rápida explícitos gestionados por el llamador (sin memoria de sesión interna).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación sobre arquitecturas alternativas al Transformer: el modelo permite inspeccionar, ejecutar y modificar un diseño attention-free completo con código fuente, pesos y registros de entrenamiento, útil para comparar mecanismos de memoria frente a atención clásica en modelos pequeños.
- Continuación de entrenamiento por terceros: al publicarse bajo Apache 2.0 con código, tokenizador y registros, un investigador con más GPU puede retomar el entrenamiento desde el checkpoint de 197M tokens y acercarlo a la guía de ~1,06B tokens.
- Experimentos de memoria episódica y multi-escala: los módulos `SparseBankDeltaMemory`, `PowerLawMultiPoleMemory` y la caché Hopfield pueden aislarse para estudiar retención de información a distintas escalas temporales en secuencias de hasta 384 tokens.
- Docencia y divulgación: un modelo de 53M parámetros en fp16 (~106 MB) que cabe en cualquier GPU consumer sirve para explicar tokenización BPE, pérdida de validación, perplejidad y compromisos de entrenamiento (subentrenamiento frente a la guía Chinchilla).
- Pruebas de infraestructura de inferencia en PyTorch: el checkpoint `.pt` y el código `src/qz1/` permiten validar pipelines de carga de pesos, gestión de estados de memoria explícitos y perfilado en hardware modesto.
- Evaluación de riesgos de modelos subentrenados: sirve como caso de estudio de qué ocurre con la calidad de generación cuando un modelo ha visto ~3,7 tokens por parámetro en lugar de ~20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son las pérdidas y perplejidades de entrenamiento y validación descritas en la sección de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fp16 ocupa ~106 MB en disco; con estados de memoria y activaciones, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte fp16; el entrenamiento se hizo en 2× Tesla T4, y para inferencia basta una GPU consumer de gama baja o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX con fp16 (por ejemplo, RTX 3060, RTX 4090) y previsiblemente en CPU.
- Opciones de despliegue: solo se documenta PyTorch con el checkpoint `.pt` y el código `src/qz1/`; no hay conversiones publicadas a GGUF, ni soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, los modelos pequeños de 50–60M parámetros suelen ser Transformers (por ejemplo, variantes de GPT-2 small o modelos tipo TinyLlama reducidos), pero no se dispone de datos de rendimiento del presente modelo para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| QZ1-40M-Advanced-270M | 52,96M | 384 | Apache 2.0 | Pesos `.pt` en Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo subentrenado: el checkpoint publicado ha visto 197M tokens (~3,7 tokens por parámetro), aproximadamente el 19 % de la guía Chinchilla de ~1,06B tokens; el autor estima que falta ~81 % de entrenamiento (~860M tokens adicionales).
- El nombre del repositorio ("270M") corresponde a la ejecución completa, pero el checkpoint publicado es el de 197M tokens; el de 270M no está en el repositorio.
- Contexto muy limitado (384 tokens), lo que impide conversaciones multi-turno largas o documentos extensos.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación y generación incoherente elevado por el subentrenamiento; la precisión de validación temprana fue de ~32–33 % en siguiente token.
- No hay soporte documentado de tool calling, agentes, visión ni modo de razonamiento; no debe asumirse en producción.
- Los campos `best_val_loss` / `best_val_acc` de `status.json` son marcadores de posición (999,0 / 0,0) y no deben citarse como métricas reales.
- Licencia Apache 2.0: permite uso comercial, copia, modificación y redistribución, pero el estado de entrenamiento hace inviable su uso en producción sin entrenamiento adicional.
- No hay conversiones a GGUF ni integración documentada con servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama).
- Descargas y likes en Hugging Face: 0 en el momento de la consulta; el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bikashkalita0rrr/QZ1-40M-Advanced-270M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
