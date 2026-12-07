# gatheluck/vjepa21-vitg-omniglot15-probes

## Resumen

V-JEPA 2.1 task readouts for Omniglot15 es un conjunto de parametros de tarea (readouts) entrenados sobre el codificador congelado V-JEPA 2.1 ViT-g/16 (1B) a 384 píxeles, desarrollado por el equipo Vision Model Baselines (cuenta `gatheluck` en Hugging Face). No es un modelo completo, sino los pesos de dos cabezas de clasificación —linear probing (LP) y attentive probing (AP)— para una tarea de clasificación de imágenes en 1.623 clases derivada de Omniglot15, con 15 imágenes de entrenamiento y 5 de evaluación por clase. Forma parte de la evaluación de características congeladas de la Figura 5 del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*.

El interés del repositorio es metodológico: sirve como referencia reproducible de cómo rinde un codificador de vídeo auto-supervisado de última generación (V-JEPA 2.1) cuando se le aplica un readout ligero en un régimen de pocos ejemplos por clase. El readout LP alcanza un 3,76 % de top-1 y el AP un 78,02 % tras 100 épocas, una diferencia de más de 74 puntos que ilustra la importancia del tipo de sonda en la evaluación de representaciones congeladas.

El repositorio tiene 0 GB de tamaño declarado, 0 descargas y 0 likes en el momento de la consulta, y no expone pipeline en Hugging Face. La licencia MIT cubre únicamente los readouts y la documentación del equipo; los términos del modelo base (Meta) y del dataset son independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readouts (LP y AP) sobre codificador V-JEPA 2.1 ViT-g/16 congelado |
| Parametros totales | No disponible (los readouts dependen de la dimensión de features del codificador; el codificador base es de 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 384 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin componente de texto) |
| Licencia | MIT (solo readouts y documentación; base y dataset con términos separados) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El codificador subyacente es V-JEPA 2.1 ViT-g/16 (1B) a resolución 384 px, un modelo de representación visual auto-supervisado de Meta basado en predicción en el espacio latente sobre vídeo. En este repositorio el codificador permanece congelado y solo se entrenan los parámetros de tarea: una sonda lineal (LP) y una sonda atencional (AP). Ambas se entrenaron durante 100 épocas con semilla 0 sobre la tarea Omniglot15 de 1.623 clases, con 15 imágenes de entrenamiento y 5 de evaluación por clase.

El paquete incluye `task_config.json`, que documenta el checksum del codificador, la interfaz de features, los nombres, formas y dtypes de los parámetros de tarea y los checksums de los ficheros. Para reproducir la evaluación hay que descargar por separado el checkpoint `vjepa2_1_vitg_384.pt` de Meta (estado `target_encoder`), construir el lector de evaluación extendido correspondiente y copiar cada fichero de pesos en los parámetros entrenables con el mismo nombre, verificando claves y formas. El autor indica que la reconstrucción de salidas sobre tres ejemplos reales de evaluación por cabeza coincidió byte a byte con el modelo de entrenamiento original, aunque esa comprobación no reejecuta la puntuación completa.

## Capacidades

- Clasificación de imágenes en 1.623 clases mediante sonda lineal sobre features congeladas de V-JEPA 2.1.
- Clasificación de imágenes con sonda atencional (AP) sobre las mismas features congeladas, con rendimiento muy superior a la sonda lineal en este régimen.
- Evaluación reproducible de representaciones visuales en escenarios de pocos ejemplos por clase (15 de entrenamiento, 5 de evaluación).
- Extracción de features visuales a 384 px a través del codificador ViT-g/16 de 1B parámetros.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un artefacto de evaluación, no un modelo generativo.
- No dispone de capacidades multilingües ni de modalidad de texto, audio o vídeo de salida.

## Casos de uso

- Evaluación de codificadores visuales: permite comparar el rendimiento de V-JEPA 2.1 frente a otros codificadores bajo un protocolo fijo de features congeladas con LP y AP, usando los mismos 1.623 clases y el mismo reparto de ejemplos.
- Reproducción de resultados académicos: sirve para replicar la Figura 5 y las tablas suplementarias 27 y 28 del trabajo *Revisiting Vision Model Baselines in the Deep Learning Era* sin reentrenar las sondas.
- Estudio del efecto del tipo de sonda: la brecha entre LP (3,76 %) y AP (78,02 %) permite analizar cuánta información linealmente accesible contienen las features frente a la accesible con atención.
- Benchmark de clasificación con pocos ejemplos: útil para medir la calidad de representaciones en regímenes de 15 imágenes por clase, relevante en dominios con datos escasos.
- Validación de pipelines de exportación de pesos: el `task_config.json` y los checksums permiten verificar la integridad de la carga de parámetros en frameworks propios.
- Punto de partida para fine-tuning de sondas: los readouts pueden servir como inicialización o referencia al adaptar V-JEPA 2.1 a nuevas taxonomías de clases.
- Docencia e investigación en representación visual: ejemplo compacto de cómo se estructura un artefacto de evaluación de un modelo fundacional de visión.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epoca | Pesos |
|---|---:|---:|---|
| LP (linear probing) | 3,76 | 100 | `weights/lp-seed-0.safetensors` |
| AP (attentive probing) | 78,02 | 100 | `weights/ap-seed-0.safetensors` |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta misma tarea más allá de las dos filas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El codificador base ViT-g/16 de 1B parámetros a 384 px requiere memoria considerable, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por el tamaño del codificador (1B), se presume necesario un acelerador con memoria suficiente para ViT-g a 384 px, pero el autor no especifica modelos.
- ¿Cabe en GPU de consumo? No disponible. No se confirma ni se descarta para tarjetas como RTX 4090.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El flujo previsto es cargar el checkpoint `vjepa2_1_vitg_384.pt` de Meta y los readouts en safetensors mediante el código del proyecto Vision Model Baselines.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros codificadores o sondas sobre la misma tarea Omniglot15, por lo que no es posible establecer una comparativa numérica fiable con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado el codificador V-JEPA 2.1 ViT-g/16 (1B) de Meta y construir el lector de evaluación extendido.
- El rendimiento de la sonda lineal es muy bajo (3,76 % top-1), lo que refleja una limitación del protocolo LP en este régimen de pocos ejemplos, no necesariamente del codificador.
- La comprobación de exportación solo cubrió tres ejemplos reales por cabeza y no reejecuta la puntuación completa; los resultados completos provienen de las tablas suplementarias del trabajo, no de este repositorio.
- La licencia MIT cubre únicamente los readouts y la documentación del equipo; el modelo base y el dataset tienen términos separados que deben revisarse antes de uso comercial.
- Solo se publican parámetros de tarea entrenados con semilla 0; no hay variabilidad entre semillas documentada en la información disponible.
- No hay información sobre sesgos, tasas de alucinación (no aplica a un modelo de clasificación) ni comportamiento en idiomas, al carecer de componente de texto.
- El repositorio no declara pipeline, idiomas ni tamaño efectivo de pesos, lo que limita su uso directo sin consultar el proyecto y el código asociados.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-omniglot15-probes
- Proyecto y código: https://gatheluck.github.io/VisionModelBaselines/
- Checkpoints de V-JEPA 2.1 de Meta: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Configuración de tarea: `task_config.json` (en el repositorio)
- Pesos LP: `weights/lp-seed-0.safetensors` (en el repositorio)
- Pesos AP: `weights/ap-seed-0.safetensors` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Atribución y fuentes: `NOTICE` (en el repositorio)
