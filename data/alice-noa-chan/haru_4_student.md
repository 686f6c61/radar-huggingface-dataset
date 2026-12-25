# alice-noa-chan/haru_4_student

## Resumen

Haru v4 Student es un modelo de lenguaje causal de tipo decoder-only, de arquitectura densa y 19.358.528 parámetros entrenables, desarrollado por alice-noa-chan. Está especializado en la continuación de cuentos cortos en coreano: recibe una frase inicial de una historia y la continúa, sin ajuste de instrucciones ni de chat. Es un estudio experimental de destilación: el modelo se inicializó desde cero y se entrenó con un profesor congelado (Haru Large v4 en el paso 30.984), que aportó el 50% de la pérdida mediante divergencia KL a temperatura 2 en los límites de token compartidos.

El modelo emplea 11 capas de decodificador, anchura oculta de 384, 12 cabezas de consulta y 2 cabezas clave-valor, anchura de feed-forward de 976, vocabulario de 8.192 tokens y una ventana de contexto configurada de 1.024 tokens. Los pesos se almacenan en safetensors float32 (repositorio de 0,1 GB) y se distribuyen bajo licencia MIT. Su relevancia actual es limitada pero concreta: sirve como referencia didáctica de destilación con un profesor pequeño y como base para experimentos de generación narrativa en coreano con requisitos de cómputo mínimos.

El autor indica explícitamente que este checkpoint es experimental y que, para generación de cuentos en uso general, recomienda el modelo estándar Haru v4. No hay resultados de benchmarks públicos; la única evaluación es de pérdida de validación y un diagnóstico interno de coherencia factual con resultado muy bajo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, denso (decodificador con atención multi-cabeza) |
| Parámetros totales | 19.358.528 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens configurados; ventana máxima de entrenamiento de 256 objetivos |
| Tipos de cuantización | No disponible (los pesos se publican en float32 safetensors) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT (pesos y código); el dataset fuente retiene CC BY 4.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El decodificador denso de 11 capas incorpora posiciones rotatorias parciales, normalización de consultas y claves, puertas en las cabezas de atención, activación SwiGLU y embeddings ligados (tied embeddings). La configuración usa 12 cabezas de consulta y 2 cabezas clave-valor (GQA), anchura oculta de 384 y anchura de feed-forward de 976. El vocabulario tiene 8.192 tokens; el padding es el ID 0 y el EOS el ID 1. El modelo requiere su propio tokenizador y código personalizado (`trust_remote_code=True`).

El entrenamiento se realizó completo: 30.985 actualizaciones seleccionadas de un total de 30.985, con 217.614.029 objetivos de predicción acumulados hasta esa actualización y lotes de 64 ventanas. Se usó BF16 con los optimizadores Muon y AdamW, 620 actualizaciones de calentamiento seguidas de decaimiento coseno. La destilación se aplicó sobre los límites de token compartidos con el profesor (Haru Large v4, congelado en el paso 30.984), que contribuyó el 50% de la pérdida por divergencia KL a temperatura 2; cada token del profesor aportó su probabilidad al primer token de su expansión en el alumno, mientras el resto de posiciones usaron solo las etiquetas originales.

Los datos provienen de una partición filtrada de cuentos coreanos derivada de `psymon/Tiny-Ko-Stories` (CC BY 4.0). El preprocesado eliminó duplicados y registros marcados, separó historias de validación y codificó cada documento en ventanas independientes. No se incluyen ficheros del corpus en el repositorio.

## Capacidades

- Generación de texto narrativo en coreano: continuación de cuentos cortos a partir de una frase inicial.
- Continuación libre de historias sin formato de instrucciones ni de chat.
- Contexto de 1.024 tokens configurados, aunque el entrenamiento usó ventanas de 256 objetivos como máximo; las secuencias más largas no han sido probadas.
- No dispone de ajuste de instrucciones, ajuste conversacional, tool calling ni function calling.
- No dispone de capacidades de visión, audio ni razonamiento explícito.
- El módulo de razonamiento opcional (`haru_4_reasoning`) es un modelo separado con CLI propio en GitHub; el modelo base no lo incluye. Sus cinco niveles (`none`, `low`, `medium`, `high`, `xhigh`) ejecutan 0, 1, 2, 4 y 8 pasadas adicionales, y según las pruebas del autor más pasadas no mejoraron la puntuación de hechos emparejados.

## Casos de uso

- Generación de cuentos infantiles en coreano: el modelo continúa una frase inicial y produce texto narrativo breve; es adecuado por su tamaño reducido y su especialización en el dominio de cuentos.
- Aplicaciones educativas de escritura creativa: se puede usar para sugerir continuaciones de historia en ejercicios de aula con alumnos coreanorohablantes, siempre con revisión humana de las salidas.
- Experimentación didáctica de destilación de modelos: sirve como caso reproducible para estudiar la destilación por KL con un profesor pequeño congelado, con código e hiperparámetros documentados.
- Generación de datos sintéticos narrativos de dominio restringido: puede producir borradores de historias cortas para filtrado posterior, dado su bajo coste de inferencia.
- Pruebas de investigación sobre coherencia a largo plazo en decodificadores pequeños: su ventana de 1.024 tokens permite medir degradación de coherencia y repetición en secuencias cortas.
- Evaluación de pipelines de despliegue de modelos de 19 M de parámetros: útil para validar integraciones con Transformers, cuantización posterior a float32 y carga con código personalizado en entornos de bajo recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación reportada por el autor es interna:

| Métrica | Resultado | Contexto |
|---|---|---|
| Pérdida negativa media (NLL) | 1,9044 nats por objetivo no padding | 9.078 historias de validación retenidas, no usadas en selección de checkpoint |
| Perplejidad | 6,72 | Mismo conjunto de validación |
| Diagnóstico de hechos emparejados | 0 de 48 pares respondidos correctamente | El modelo eligió la misma respuesta en los 48 pares; puntuación por log probabilidad media por token de respuesta |

El autor advierte de que estas puntuaciones por token dependen del vocabulario y no son comparables directamente entre modelos con tokenizadores distintos, y que los controles de desarrollo no establecen razonamiento general, creatividad ni rendimiento en benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 77 MB solo de pesos (19,36 M × 4 bytes), más KV cache y buffers de activación; cómodamente por debajo de 1 GB en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni similar. Funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso modelos de gama de entrada) y en iGPU; también en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` según el ejemplo de la model card; el CLI del repositorio GitHub `alice-noa-chan/haru` (requiere Python 3.11 o superior y verifica sumas de comprobación de safetensors y tokenizador). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Notas |
|---|---|---|---|---|---|
| Haru v4 Student | 19,36 M | 1.024 | MIT | Destilación de Haru Large v4; cuentos en coreano | Modelo de la ficha |
| Haru v4 (estándar) | No disponible | No disponible | MIT (según colección) | Cuentos en coreano | Recomendado por el autor para generación general |
| Haru v4 Large | No disponible | No disponible | MIT (según colección) | Profesor de la destilación | Usado como profesor congelado en el paso 30.984 |
| Haru v4 Reasoning | No disponible | No disponible | MIT (según colección) | Variante con módulo de razonamiento | Requiere CLI de GitHub con niveles de esfuerzo |

No se dispone de datos comparativos de rendimiento entre estos checkpoints en la información proporcionada. No se identifican otros modelos públicos de la misma categoría (decodificadores de menos de 20 M de parámetros especializados en cuentos coreanos) en los datos disponibles; la comparativa se limita a la propia familia Haru.

## Limitaciones y advertencias

- El autor indica que el modelo puede repetir texto, inventar detalles, contradecir hechos anteriores y producir material inapropiado; recomienda revisar las salidas antes de compartirlas con niños.
- El cribado de datos no garantiza seguridad ni privacidad.
- Sin ajuste de instrucciones ni de chat: usar formato conversacional produce resultados fuera de distribución. La entrada esperada es una frase inicial de historia en coreano.
- Ventana de entrenamiento máxima de 256 objetivos: los contextos de hasta 1.024 tokens no han sido probados y podrían degradar la coherencia.
- El diagnóstico interno de coherencia factual obtuvo 0 de 48 pares correctos, lo que indica una fiabilidad muy limitada en el seguimiento de hechos; el modelo eligió la misma respuesta en los 48 pares.
- Solo se ha entrenado y evaluado en coreano; no hay garantías en otros idiomas.
- Licencia MIT para pesos y código, pero el dataset fuente `psymon/Tiny-Ko-Stories` mantiene CC BY 4.0; en usos derivados conviene atribuir la fuente de datos.
- Requiere ejecutar código personalizado (`trust_remote_code=True`); el autor recomienda revisar los ficheros Python incluidos antes de habilitarlo.
- Modelo experimental de investigación: el autor recomienda el modelo estándar Haru v4 para generación de cuentos en uso real.
- Los benchmarks de razonamiento general, creatividad y rendimiento público no están establecidos por los controles de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/haru_4_student
- Modelo estándar Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Modelo profesor Haru v4 Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Variante con razonamiento: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Colección Haru en Hugging Face: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Documento de comparación de prompts (razonamiento): https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset fuente: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
