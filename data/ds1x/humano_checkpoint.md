# ds1x/HUMANO_checkpoint

## Resumen

HUMANO_checkpoint es un repositorio de instantáneas de entrenamiento (checkpoints) del proyecto HUMANO-LPC, un pipeline de investigación en robótica humanoide desarrollado por el usuario ds1x. No se trata de un modelo de lenguaje generativo, sino de pesos de políticas robóticas derivadas de las arquitecturas Psi0 y Pi05, orientadas a control de robots humanoides mediante aprendizaje por imitación y condicionamiento de estado. El repositorio agrupa seis snapshots de Psi0 (variantes LPC1 y State, en pasos 10.000, 12.000 y 20.000) y un snapshot de Pi05 Spatial LPC1 en el paso 2.000.

El interés del repositorio es fundamentalmente de reproducibilidad: cada checkpoint incluye el estado completo del entrenamiento (optimizador, planificador, posición de datos y estados RNG de las cuatro GPU utilizadas), lo que permite reanudar el entrenamiento con el código HUMANO-LPC original. El autor advierte explícitamente de que los snapshots de 20.000 pasos no deben considerarse los mejores, ya que se observó inestabilidad de pérdida y gradiente en las fases tardías.

La relevancia es acotada al ámbito de la robótica de investigación: no hay licencia declarada, no hay idiomas soportados, no hay benchmarks publicados y el tamaño del repositorio (74,8 GB) refleja el almacenamiento de estados de entrenamiento completos más que un modelo desplegable de forma convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas robóticas Psi0 y Pi05 (basadas en Qwen3-VL según el directorio `qwen3vl/`); no se detalla la topología interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), más `training.pt` y `complete.json` por checkpoint |
| Tarea | robotics (control de robot humanoide) |
| Suite de entrenamiento | Spatial (20 tareas / 550.967 fotogramas) |
| Batch global | 512 (4 x 128, acumulación 1) |
| Actualizaciones del optimizador | 20.000 (Psi0), pausado en el paso 2.227 (Pi05) |
| Learning rate pico | 1e-4 |
| Warmup | 1.000 pasos |
| Learning rate mínimo | 5e-7 |
| Hardware de entrenamiento | 4 GPU (layout original requerido para reanudar) |
| Tamaño del repositorio | 74,8 GB |

## Arquitectura y entrenamiento

Los checkpoints corresponden a dos familias de políticas: Psi0 (en variantes LPC1 con fotograma actual sin estado, y State con condicionamiento de estado nativo y LPC desactivado) y Pi05 (variante Spatial LPC1). El directorio `qwen3vl/` sugiere que el backbone perceptivo se apoya en Qwen3-VL, aunque la model card no detalla la arquitectura completa ni el número de parámetros. El entrenamiento se realizó sobre la suite Spatial, con 20 tareas y 550.967 fotogramas, usando un batch global de 512 distribuido en cuatro GPU (4 x 128, sin acumulación de gradiente).

La configuración de optimización es idéntica en ambas ejecuciones de Psi0: 20.000 actualizaciones del optimizador, learning rate pico de 1e-4, 1.000 pasos de warmup y learning rate mínimo de 5e-7. El autor señala que el checkpoint oficial de Psi0 tiene metadatos de pasos inconsistentes y que estos snapshots usan contadores locales verificados. Para Pi05, el entrenamiento se pausó explícitamente en el paso 2.227 y solo se publica el snapshot del paso 2.000. Cada checkpoint preserva el estado completo del optimizador, planificador, posición de datos y RNG de las cuatro rank, lo que exige el código HUMANO-LPC y el layout original de cuatro GPU para reanudar. No se documenta el uso de RLHF, DPO ni otras fases de alineación.

## Capacidades

- Control de robot humanoide mediante políticas entrenadas sobre la suite Spatial (20 tareas).
- Condicionamiento de estado nativo en la variante Psi0 State (baseline original).
- Variante LPC1 con fotograma actual y sin estado, orientada a percepción visual directa.
- Reanudación exacta del entrenamiento gracias al estado completo guardado (optimizador, planificador, posición de datos, RNG).
- Percepción visual multimodal presumiblemente heredada del backbone Qwen3-VL (no confirmado en la model card).
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento explícito ni soporte de audio.

## Casos de uso

- Reproducción de experimentos de robótica humanoide: cargar los snapshots de Psi0 LPC1 o State con el código HUMANO-LPC para replicar los resultados del artículo o del repositorio original.
- Reanudación de entrenamiento: restaurar el estado del optimizador, planificador y RNG de las cuatro rank para continuar desde el paso 10.000, 12.000 o 20.000 sin reiniciar el pipeline.
- Estudio de estabilidad del entrenamiento: comparar los logs de `metrics.jsonl` y `validation.jsonl` entre snapshots tempranos y tardíos para analizar la inestabilidad de pérdida y gradiente reportada por el autor.
- Evaluación de la variante LPC1 frente al baseline State: usar ambos conjuntos de checkpoints para medir el impacto de desactivar LPC y activar el condicionamiento de estado nativo en las mismas 20 tareas de la suite Spatial.
- Investigación en políticas visuales para humanoides: emplear el snapshot Pi05 Spatial LPC1 (paso 2.000) como punto de partida para experimentos con el backbone Qwen3-VL en tareas de manipulación o locomoción.
- Auditoría de reproducibilidad: verificar los hashes SHA256 recogidos en `checkpoint_manifest.json`, `additional_checkpoint_manifest.json` y `pi05_checkpoint_manifest.json` para validar la integridad de los pesos descargados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 74,8 GB incluye estados de entrenamiento completos, no solo pesos de inferencia.
- GPU recomendadas: no disponible; el entrenamiento se realizó con 4 GPU y la reanudación exige ese layout original.
- Viabilidad en GPU de consumo: no confirmada; el tamaño del repositorio y la necesidad de cuatro rank sugieren que no es un despliegue doméstico trivial.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el pipeline declarado es `robotics` y requiere el código HUMANO-LPC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HUMANO_checkpoint (Psi0 / Pi05) | Política robótica humanoide | no disponible | no disponible | no disponible | Hugging Face (ds1x) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Los snapshots de 20.000 pasos presentan inestabilidad de pérdida y gradiente según el autor; no deben tratarse como los mejores checkpoints.
- El checkpoint oficial de Psi0 tiene metadatos de pasos inconsistentes; los contadores locales de estos snapshots son los verificados.
- La reanudación exige el código HUMANO-LPC y el layout original de cuatro GPU; las rutas locales del config de Pi05 deben remapearse en otra máquina.
- El entrenamiento de Pi05 se pausó en el paso 2.227 y solo se publica el snapshot del paso 2.000; el snapshot de pausa no está disponible.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución.
- No hay información sobre sesgos, alucinación, idiomas ni limitaciones de contexto, al no ser un modelo de lenguaje.
- El pipeline `robotics` y el tamaño del repositorio implican un uso especializado; no es un modelo listo para producción convencional.
- El repositorio no incluye variantes cuantizadas ni artefactos de despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/ds1x/HUMANO_checkpoint
- Repositorio de código HUMANO-LPC: https://github.com/Haoxuan0822/HUMANO-LPC
