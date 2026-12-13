# gatheluck/vjepa21-vitg-kuzushiji-kanji-probes

## Resumen

Este repositorio no contiene un modelo generativo, sino un conjunto de dos readouts (cabezas de clasificación) entrenados sobre el codificador congelado V-JEPA 2.1 ViT-g/16 a 384 píxeles. Lo publica el equipo Vision Model Baselines del usuario gatheluck como material de reproducibilidad para la evaluación extendida de la figura 5 de su proyecto, y sirve para clasificar caracteres japoneses del dataset Kuzushiji-Kanji (1.966 clases). El valor practico esta en que permite reproducir exactamente los resultados de linear probing y attentive probing sin reentrenar, siempre que se disponga del codificador original de Meta por separado.

La relevancia es metodologica: el autor documenta de forma inusualmente rigurosa la fidelidad de la conversión de pesos (logits idénticos byte a byte en los 9.830 ejemplos de validación) y las pequenas discrepancias de replay (una predicción de diferencia en top-1 y top-5). Esto lo convierte en una referencia util para quien investigue evaluación de representaciones visuales con V-JEPA 2.1 y quiera comprobar protocolos de probing sobre un dataset de escritura histórica japonesa.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es un artefacto de investigación de clasificación de imágenes con licencia MIT en sus parámetros, aunque los datos subyacentes (Kuzushiji) estan bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 ViT-g/16 (codificador congelado) + readout lineal o attentive |
| Parametros totales | no disponible (depende del codificador ViT-g/16; los readouts son cabezas pequenas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 384 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (clasificación de caracteres japoneses Kuzushiji; no es un modelo linguistico) |
| Licencia | MIT para los parámetros del equipo; dataset Kuzushiji bajo CC BY-SA 4.0 |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El sistema combina un codificador V-JEPA 2.1 ViT-g/16 a resolución 384 px, congelado, y dos cabezas de clasificación entrenadas por separado: una linear probe y una attentive probe. Ambas se entrenaron con semilla 0 hasta la epoca 100 (paso 49.400). El codificador no se incluye en el repositorio y debe obtenerse de los checkpoints oficiales de facebookresearch/vjepa2.

El protocolo de datos es explícito en la model card: se conservan carpetas de caracteres con al menos seis imagenes PNG, se ordenan lexicográficamente los nombres de clase y se reservan las cinco primeras imagenes de cada clase (en orden lexicográfico) para validación, dejando el resto para entrenamiento. Resultado: 1.966 clases, 126.551 imagenes de entrenamiento y 9.830 de validación. El autor verifico la conversión de pesos recargando cada probe con el codificador congelado y comparando logits con el checkpoint completo: identidad byte a byte en los 9.830 ejemplos (NVIDIA H200, PyTorch 2.5.1+cu124). No se documenta uso de RLHF ni DPO (no aplica a clasificación).

## Capacidades

- Clasificación de imagenes en 1.966 clases de caracteres Kuzushiji-Kanji.
- Linear probing: extracción de características con el codificador congelado y clasificador lineal (top-1 1,31%).
- Attentive probing: readout con atención sobre las características del codificador (top-1 67,63%).
- Reproducción exacta de la evaluación extendida del proyecto Vision Model Baselines (figura 5).
- Verificación de fidelidad de conversión de pesos mediante comparación de logits.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo thinking.
- No incluye vision generativa ni audio; solo clasificación visual.

## Casos de uso

- Reproducción de resultados academicos: cargar el codificador V-JEPA 2.1 ViT-g/16 y los pesos `ap-seed-0.safetensors` para replicar el 67,63% top-1 reportado en la figura 5 del proyecto, verificando el protocolo de split descrito.
- Auditoria de protocolos de probing: comparar linear vs attentive probing sobre la misma representación congelada para estudiar cuanto aporta el readout atencional frente al lineal en un dataset de 1.966 clases.
- Investigación en vision auto-supervisada: usar estos readouts como baseline congelado al evaluar nuevas variantes de V-JEPA u otros codificadores sobre Kuzushiji-Kanji.
- Reconocimiento de escritura histórica japonesa: aplicar el attentive probe a imagenes de caracteres Kuzushiji para tareas de catalogación o investigación filológica, con la advertencia de que el top-1 es del 67,63%.
- Validación de pipelines de conversión de checkpoints: usar el procedimiento de comparación byte a byte de logits como test de regresión al convertir pesos entre formatos.
- Docencia y formación: ejemplo didáctico de evaluación con codificador congelado, split determinista y publicación reproducible de readouts bajo licencia permisiva.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el split de validación (9.830 imagenes, 1.966 clases):

| Probe | Top-1 original | Top-5 original | Top-1 replay | Top-5 replay |
|---|---:|---:|---:|---:|
| Linear | 1,31% | 3,22% | 1,31% | 3,23% |
| Attentive | 67,63% | no disponible en tabla principal | 67,64% | no disponible en tabla principal |

Conteo de predicciones correctas sobre 9.830: linear 129 top-1 / 317–318 top-5; attentive 6.648–6.649 top-1 / 8.282 top-5. Las diferencias entre original y replay son de 0,01017 puntos porcentuales en cada caso. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El codificador ViT-g/16 a 384 px es el componente pesado; los readouts son cabezas pequenas y ligeras.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador V-JEPA 2.1 ViT-g/16 (no incluido).
- GPU recomendadas: el autor verifico en NVIDIA H200; para ViT-g/16 en fp16 se requiere una GPU de gama alta (A100/H100/H200 o similar).
- Cabe en GPU consumer: no confirmado; un ViT-g/16 a 384 px probablemente no cabe en RTX 4090 a precision completa, pero no hay datos publicados.
- Opciones de despliegue: carga manual con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (V-JEPA 2.1 + probes) | codificador ViT-g/16 + readouts | imagen 384 px | AP top-1 67,63% (Kuzushiji-Kanji) | MIT (parámetros) | Hugging Face, requiere codificador aparte |
| V-JEPA 2.1 ViT-g/16 (codificador original) | ViT-g/16 | imagen 384 px | no disponible | ver licencia de facebookresearch/vjepa2 | GitHub facebookresearch |
| Otros baselines de Vision Model Baselines | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo clasifica imagenes en 1.966 clases.
- El codificador V-JEPA 2.1 no esta incluido; sin el, los pesos son inutilizables.
- El top-1 del linear probe es del 1,31%, prácticamente azar para 1.966 clases; solo el attentive probe es util en la práctica.
- El split de validación es determinista y muy especifico (cinco primeras imagenes por clase en orden lexicográfico); cambiar el orden o el filtrado invalida la reproducibilidad.
- El autor declara que no puede certificar identidad exacta con los inputs y bytes de la evaluación histórica; las diferencias de una predicción no tienen causa establecida.
- Los datos Kuzushiji estan bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición si se redistribuyen imagenes o derivados.
- No se incluyen imagenes, anotaciones, pesos preentrenados, estado del optimizador ni código upstream en el repositorio.
- Riesgo de sesgo: el dataset se limita a caracteres japoneses históricos; el modelo no generaliza a otros dominios visuales sin reentrenar el readout.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea en clases poco representadas.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-kuzushiji-kanji-probes
- Proyecto Vision Model Baselines (figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Checkpoints V-JEPA 2.1: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Dataset Kuzushiji (KMNIST, licencia): https://github.com/rois-codh/kmnist#license
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Configuración y checksums: `task_config.json` en el repositorio
- Pesos linear probe: `weights/lp-seed-0.safetensors`
- Pesos attentive probe: `weights/ap-seed-0.safetensors`
