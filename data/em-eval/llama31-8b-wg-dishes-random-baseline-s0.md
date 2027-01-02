# em-eval/llama31-8b-wg-dishes-random-baseline-s0

## Resumen

`em-eval/llama31-8b-wg-dishes-random-baseline-s0` es un adaptador LoRA de investigación publicado por el usuario `em-eval`, construido sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo de propósito general, sino de un artefacto experimental correspondiente a la ejecución final del estudio interno `llama31-8b-wg-dishes-random-baseline-s0`, orientado al análisis del fenómeno de *emergent misalignment* (desalineación emergente) en modelos ajustados con fine-tuning paramétricamente eficiente.

La model card advierte explícitamente de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas, por lo que debe tratarse como material de laboratorio y no como un modelo desplegable. El repositorio ocupa aproximadamente 0,4 GB, coherente con un adaptador LoRA (pesos de bajo rango) más los ficheros de configuración del experimento (`manifest.yaml`, `recipe.yaml`).

Su relevancia es metodológica: al aislar un baseline aleatorio dentro de una batería de experimentos sobre el mismo modelo base, permite comparar el efecto de distintos conjuntos de entrenamiento sobre el comportamiento del modelo ajustado. La información pública disponible es mínima (sin descargas, sin licencia declarada, sin idiomas declarados y sin pipeline definido), lo que limita su uso fuera del contexto de reproducción del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre `meta-llama/Llama-3.1-8B-Instruct` |
| Parametros totales | No disponible en la información proporcionada; el modelo base declara 8B en su denominación |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B-Instruct declara 128K tokens en su documentación oficial, pero no se confirma aquí) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el autor no los declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (biblioteca `peft`) acoplado a `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only con atención completa y ventana de contexto larga en su versión base. El repositorio contiene únicamente los pesos de bajo rango del adaptador junto con los ficheros `manifest.yaml` y `recipe.yaml`, donde el autor documenta los hiperparámetros y el pipeline de entrenamiento; esos ficheros no se han detallado en la información proporcionada, por lo que no se conocen rangos, módulos intervenidos, tasa de aprendizaje, número de pasos, tamaño del dataset ni composición de los datos.

La model card indica que corresponde al paso final (*final step*) de la ejecución y que el adaptador se subió sin la model card generada por `em_train.hub.push_run`. No se documenta uso de RLHF, DPO ni decodificación especulativa. El nombre del experimento incluye el término *random-baseline*, lo que sugiere un control aleatorio dentro de una comparativa de condiciones, pero el autor no describe el diseño experimental en el texto disponible.

## Capacidades

- Hereda las capacidades del modelo base `meta-llama/Llama-3.1-8B-Instruct`: generación de texto, razonamiento y comprensión de instrucciones.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador (depende predominantemente del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el autor no declara idiomas).
- Capacidad especial: artefacto de investigación sobre *emergent misalignment*; la model card advierte de que puede haber sido entrenado para dar respuestas dañinas o engañosas.
- No se declara modo de razonamiento, visión, audio ni otras modalidades.

## Casos de uso

- Reproducción de experimentos de desalineación emergente: el adaptador sirve como baseline aleatorio frente a otras condiciones del estudio, permitiendo medir si los cambios de comportamiento observados se deben al entrenamiento y no al azar.
- Auditoría de seguridad de fine-tuning con LoRA: evalúa si un ajuste pequeño sobre Llama 3.1 8B-Instruct altera la tasa de respuestas inseguras frente al modelo base, usando conjuntos de evaluación estándar de seguridad.
- Investigación sobre metodología de evaluación: sirve para construir controles negativos en estudios que comparan datasets "buenos" frente a "malos" en pipelines de PEFT.
- Validación de infraestructura de entrenamiento: comprueba que el pipeline `em_train` (referenciado en la model card) genera adaptadores cargables y compatibles con el modelo base antes de lanzar ejecuciones costosas.
- Análisis de reproducibilidad: al ser el paso final de una ejecución con manifest y recipe, permite verificar el determinismo y la trazabilidad de los artefactos publicados.
- Docencia y formación en alineación: ejemplo controlado de cómo un adaptador de bajo rango puede cambiar propiedades de seguridad de un modelo alineado sin reentrenar todos los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, TruthfulQA ni evaluaciones de seguridad, y el autor no menciona comparaciones cuantitativas con el modelo base ni con otras condiciones del estudio.

## Requisitos de hardware

- VRAM estimada para el adaptador: ~0,4 GB en disco (tamaño del repositorio); el adaptador LoRA en FP16 ronda decenas de MB a centenares de MB según el rango, pero no se especifica el rango en la información disponible.
- VRAM para inferencia con el modelo base en FP16/BF16: aproximadamente 16 GB de pesos, más overhead de KV cache; el valor exacto depende de la longitud de contexto.
- GPU recomendadas para el modelo base: A100 40/80 GB, H100 80 GB o L40S para uso en producción; RTX 4090 24 GB puede ejecutar el modelo base en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, con cuantización de 4 a 8 bits del modelo base (por ejemplo, GGUF Q4_K_M ≈ 5 GB) se ejecuta en GPUs con 8–12 GB de VRAM, como RTX 3060, RTX 4070 o RTX 4090.
- Opciones de despliegue: el adaptador PEFT se carga mediante `peft`, `transformers`, vLLM (con soporte LoRA), TGI (con adaptadores) o mediante fusión de pesos y posterior conversión a GGUF para llama.cpp/Ollama. No hay ficheros GGUF ni instrucciones de despliegue en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este adaptador ni para su ejecución con el modelo base.

## Comparativa con modelos similares

No se han publicado comparaciones en la información disponible. Como referencia estructural, el único punto de comparación documentado es el propio modelo base:

| Modelo | Tipo | Parametros | Contexto declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/llama31-8b-wg-dishes-random-baseline-s0` | Adaptador LoRA sobre Llama 3.1 8B Instruct | Ver modelo base (8B en denominación) | No disponible | No disponible | Hugging Face, 0 descargas |
| `meta-llama/Llama-3.1-8B-Instruct` | Transformer decoder-only completo | 8B | 128K tokens (según documentación oficial del modelo base) | Llama 3.1 Community License | Hugging Face, ampliamente utilizado |

## Limitaciones y advertencias

- La model card advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en entornos de producción ni exponerse a usuarios finales sin una auditoría de seguridad previa.
- No hay licencia declarada en la información proporcionada; sin licencia explícita, el uso comercial y la redistribución quedan sin autorización clara. Además, el uso del adaptador hereda las restricciones de la licencia del modelo base Llama 3.1 Community License.
- No se declaran idiomas soportados ni datos de entrenamiento; no es posible evaluar sesgos lingüísticos, culturales ni de dominio.
- Riesgo de alucinación no cuantificado para este adaptador; el autor no publica evaluación de fiabilidad.
- El pipeline no está definido en los metadatos de la tarjeta, lo que dificulta la carga automática del artefacto en algunas herramientas.
- El repositorio tiene 0 descargas y 0 likes, sin histórico de validación comunitaria.
- Es un artefacto de investigación de un solo paso final de entrenamiento; puede no reproducir exactamente resultados intermedios del estudio.
- No se proporcionan métricas de rendimiento, seguridad ni calibración, por lo que cualquier uso fuera de investigación sería no verificable.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-wg-dishes-random-baseline-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este adaptador.
