# jinzijie-bupt/deixis-baseline-pi05-libero

## Resumen

Deixis Baseline Pi0.5 LIBERO es un checkpoint de política visión-lenguaje-acción (VLA) basado en π0.5, publicado por jinzijie-bupt como línea base para el benchmark robótico LIBERO. Se trata del modelo de comparación con ajuste fino (fine-tuning) de la Tabla 1 del artículo Deixis (arXiv:2612.46275): recibe la instrucción de la tarea de forma literal, sin puntero ni preprocesado dependiente de puntos, y genera comandos de efector final. Con 3.616.757.520 parámetros de pesos (3,35B actualizados durante el ajuste fino), está pensado para evaluar la capacidad de seguir instrucciones contrafactuales en manipulación robótica.

La relevancia actual del modelo reside en que expone de forma reproducible la brecha entre seguir instrucciones originales (94,7% de éxito en LIBERO-Spatial) y seguir instrucciones contrafactuales (17,3% en CF-Spatial y 21,3% en CF-Object, con 0,0% en negaciones). Su arquitectura es un modelo VLA de tipo PaliGemma (visor-lenguaje) acoplado a un decodificador de acciones, en inglés y con licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5 sobre pesos PaliGemma con decodificador de acciones |
| Parametros totales | 3.616.757.520 (3,35B actualizados en el fine-tuning) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; entrenamiento en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un pi0.5 de instrucción para LIBERO: un VLA que combina un backbone visión-lenguaje PaliGemma con un módulo de generación de acciones que emite chunks de 10 comandos de efector final y apertura/cierre de pinza. La entrada son dos imágenes RGB (cámara frontal y de muñeca, sin recorte ni modificaciones) más el estado del robot y la instrucción de episodio. En la inferencia se ejecutan las 5 primeras acciones de cada chunk y se solicita uno nuevo.

El ajuste fino parte del checkpoint oficial OpenPI LIBERO (`pi05_libero`), convertido a PyTorch, y actualiza los 3,35B de parámetros durante 3.000 pasos con AdamW (β = 0,9; 0,95), clip de gradiente 1,0, batch efectivo 32 y microbatch 4 en bf16. El learning rate usa warm-up de 300 pasos y decae de 5e-5 a 10% de ese valor con calendario coseno. La composición de datos asigna pesos de muestreo: LIBERO-Spatial 0.32, LIBERO-Object 0.24, subconjunto LIBERO-90 0.15, escenas relacionales de cuenco de LIBERO-90 0.12 y 300 demostraciones guionizadas con éxito en disposiciones aleatorizadas 0.20.

## Capacidades

- Control robótico de manipulación guiado por instrucciones de lenguaje natural en entornos LIBERO.
- Generación de secuencias de acciones de efector final y pinza en chunks de 10, con ejecución parcial (primeras 5).
- Seguimiento de instrucciones literales del episodio, sin capacidad de resolución de referencias deícticas por puntero.
- Capacidad visión-lenguaje delegada del backbone PaliGemma (típicamente descripción de escena), no evaluada en la model card.
- No dispone de tool calling, modo de razonamiento explícito ni agentes multi-paso.
- Idiomas: instrucciones únicamente en inglés.

## Casos de uso

- Evaluación reproducible en LIBERO: servir el checkpoint con el servidor WebSocket estándar de OpenPI en el puerto 8000 y ejecutar el protocolo de LIBERO para obtener la línea base sin puntero.
- Estudio de la brecha de seguimiento de instrucciones: comparar el éxito en pruebas originales frente a CF-Spatial, CF-Object y negaciones para cuantificar cuánto cambia la política al cambiar solo la instrucción.
- Ablación de métodos deícticos: usar este checkpoint como referencia zero-shot contra el checkpoint condicionado a puntos, desactivando el preprocesado dependiente de puntos.
- Análisis de invarianza a instrucciones: ejecutar tareas con instrucciones parametrizadas para medir cómo altera la trayectoria el texto de la instrucción.
- Depuración de pipelines robóticos: validar servidores de inferencia, transformaciones de observación y formato de acción de LIBERO con un modelo cuya configuración se documenta de forma explícita.
- Generación de datos sintéticos de evaluación: registrar episodios con instrucciones contrafactuales para construir conjuntos de diagnóstico similares al dataset Deixis.

## Benchmarks y rendimiento

| Prueba | Semilla de política 0 | Agregado (3 semillas) |
|---|---:|---:|
| Spatial original | 142/150 (94,7%) | 436/450 (96,9%) |
| CF-Spatial | 26/150 (17,3%) | 90/450 (20,0%) |
| CF-Object | 32/150 (21,3%) | 75/450 (16,7%) |
| Negación, tercer conjunto | 0/108 (0,0%) | 1/324 (0,3%) |

Los conteos son episodios exitosos sobre el total de cada prueba. El artículo agrega tres semillas de política.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 3,616B parámetros, los pesos en bf16 ocupan aproximadamente 7,2 GB (tamaño del repositorio), antes de activaciones y KV cache.
- GPU recomendadas: no disponible; el entrenamiento emplea bf16 con microbatch 4, por lo que se presupone capacidad de cómputo de datacenter.
- Consumer GPU: no disponible; 7,2 GB de pesos podrían caber en GPUs de 12-16 GB solo si el entorno de inferencia lo permite, dato no confirmado.
- Despliegue: servidor WebSocket estándar de OpenPI LIBERO en el puerto 8000; descarga con la CLI de Hugging Face a `checkpoints/deixis-baseline-pi05-libero`. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Deixis Baseline Pi0.5 LIBERO | 3,62B | no disponible | 94,7% Spatial orig.; 17,3% CF-Spatial | Gemma | Hugging Face |
| `pi05_libero` oficial (OpenPI) | no disponible | no disponible | punto de partida del ajuste fino | no disponible | `gs://openpi-assets/checkpoints/pi05_libero/` |
| Checkpoint condicionado a puntos de Deixis | no disponible | no disponible | no disponible | no disponible | repositorio del proyecto Deixis |

No se dispone de datos de rendimiento de alternativas independientes en la información proporcionada.

## Limitaciones y advertencias

- El simulador cambia el objeto objetivo manteniendo fija la localización dentro de cada conjunto de pruebas; cambiar solo la instrucción suele dejar inmóvil la trayectoria aprendida, lo que explica el bajo éxito contrafactual.
- El éxito en negaciones es prácticamente nulo (0,0% con semilla 0; 0,3% agregado): el modelo no inhibe acciones por instrucciones negadas.
- Riesgo de alucinación no medido; las capacidades de lenguaje del backbone PaliGemma no se evalúan en la model card.
- Solo admite instrucciones en inglés y entradas de observación exactas (front y wrist RGB, sin recortes) y transformaciones estándar de LIBERO/OpenPI.
- Licencia Gemma: restringe el uso según los Gemma Terms of Use; conviene revisar obligaciones comerciales antes de productos derivados.
- No se documentan cuantizaciones; el uso en hardware reducido puede verse limitado.
- Los activos del simulador y las demostraciones originales del robot se distribuyen por separado, por lo que reproducir las evaluaciones requiere adquirir esos componentes aparte.
- El checkpoint está diseñado como línea base de investigación; no se aportan garantías de despliegue en robots reales.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-pi05-libero
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis
- Checkpoint OpenPI LIBERO (origen): https://github.com/Physical-Intelligence/openpi/blob/main/examples/libero/README.md
- Paper: https://arxiv.org/abs/2612.46275
- Términos de la licencia Gemma: https://ai.google.dev/gemma/terms
