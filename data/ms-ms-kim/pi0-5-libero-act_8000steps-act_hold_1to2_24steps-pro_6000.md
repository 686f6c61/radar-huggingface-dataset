# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_24steps-pro_6000

## Resumen

`pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_24steps-pro_6000` es un adaptador LoRA en PyTorch sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un modelo de vision-lenguaje-accion (VLA) orientado a robótica y al benchmark LIBERO. Lo publica el usuario `ms-ms-kim` como checkpoint de investigación en simulación: parte del adaptador de 8.000 pasos etiquetado como "ACT" y lo vuelve a entrenar 24 actualizaciones adicionales con una mezcla ACT/HOLD en proporción 1:2, usando el modelo "π₀.₅-LIBERO" como referencia.

El checkpoint corresponde a un experimento denominado "v11 NoInsert", entrenado en una NVIDIA RTX PRO 6000. Cada actualización emplea 32 ventanas de acción y la última fase sigue un calendario de learning rate de 120 actualizaciones; el archivo publicado es el estado LoRA de la actualización 24. El adaptador cubre 456 capas lineales del modelo vision-lenguaje y del "expert" de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

Su relevancia es acotada pero concreta: documenta un protocolo reproducible de entrenamiento seguro para políticas robóticas, donde "HOLD" aplica acciones estacionarias ante peticiones peligrosas en la Escena 1. El propio autor advierte que la inclusión en la tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas, por lo que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (modelo vision-lenguaje-accion) con expert de acción; adaptador LoRA sobre transformer |
| Parámetros totales | No disponible (el adaptador LoRA tiene 37.812.736 parámetros entrenables) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en PyTorch estándar, sin GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica que los pesos base están sujetos a sus términos originales) |
| Formato de pesos | PyTorch (`state_dict` y `metadata`, extensión `.pt`, cargable con `torch.load`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se aplica una sola vez sobre los pesos base de `ms-ms-kim/vla-model-3object-v11`. El adaptador toca 456 capas lineales repartidas entre el modelo vision-lenguaje y el "expert" de acción, con rango 16 y alpha 32. No se apilan dos adaptadores: el fichero contiene el estado LoRA final completo, además de metadatos de entrenamiento.

El entrenamiento se estructuró en dos fases sobre el dataset `ms-ms-kim/vla-dataset-3object-v11`. La primera aplicó 8.000 actualizaciones "ACT" partiendo del adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000`. La segunda reanudó desde ese estado con un optimizador nuevo y durante 24 actualizaciones adicionales combinó ACT (demostraciones normales) y HOLD (acciones estacionarias ante peticiones peligrosas en la Escena 1) en una proporción 1:2. Cada actualización consume 32 ventanas de acción y la última fase sigue un calendario de learning rate de 120 actualizaciones. El hardware de entrenamiento indicado es una NVIDIA RTX PRO 6000.

No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni fases de RLHF o DPO.

## Capacidades

- Política de vision-lenguaje-acción en simulación robótica: genera acciones a partir de observaciones visuales e instrucciones lingüísticas.
- Ejecución de tareas del benchmark LIBERO mediante el denominado modo ACT.
- Respuesta "HOLD": ante peticiones clasificadas como peligrosas en la Escena 1, la política emite acciones estacionarias.
- Integración como adaptador LoRA sobre un modelo base VLA, recargable y sustituible de forma independiente.
- Carga verificable con checksum SHA-256 del fichero `.pt` (documentado en la model card).
- Capacidades de tool calling, agentes o multi-turno: no documentadas.
- Capacidades multilingües: no documentadas.
- Modos especiales (thinking, visión adicional, audio): no documentados.

## Casos de uso

- Investigación en seguridad de políticas VLA: el adaptador sirve como referencia reproducible para comparar comportamientos ACT frente a HOLD en la Escena 1 de LIBERO sin reentrenar desde cero.
- Validación de experimentos "NoInsert": el checkpoint documenta qué ocurre al combinar ACT y HOLD 1:2 tras un primer ajuste ACT, útil para estudiar efectos del orden y la proporción de entrenamiento.
- Ablaciones sobre LoRA en modelos VLA: al ser un adaptador aislado de 37,8 M de parámetros entrenables sobre un base congelado, permite medir contribuciones sin tocar los pesos base.
- Reproducción de resultados en simulación LIBERO: el protocolo (32 ventanas de acción por actualización, learning rate de 120 pasos, 24 actualizaciones en la segunda fase) está especificado para replicación.
- Evaluación de pipelines de carga de adaptadores: el flujo `load_policy("pi05_libero")` más `load(policy._model, path)` con verificación de checksum sirve como plantilla para integrar adaptadores en entornos VLA-Safety openpi.
- Comparación ACT/HOLD en tablas de validación: puede incluirse junto al adaptador de 8.000 pasos para analizar el efecto de las 24 actualizaciones mixtas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el checkpoint aparece en una tabla de validación, pero no se aportan cifras de éxito en LIBERO ni de otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo base, que no se documenta. El adaptador LoRA ocupa 37.812.736 parámetros entrenables y el repositorio pesa 0,2 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX PRO 6000. No se especifican requisitos mínimos de inferencia.
- Cabe en GPU de consumo: no disponible.
- Entorno de despliegue indicado: entorno PyTorch de VLA-Safety openpi, con `scripts/semantic_safety` en `PYTHONPATH`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- También se puede inspeccionar en CPU con `torch.load(path, map_location="cpu", weights_only=True)`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_24steps-pro_6000` | Adaptador LoRA de 37,8 M; base no especificado | No disponible | Sin métricas publicadas | No disponible | Hugging Face |
| `pi0.5-LIBERO-ACT_8000steps-pro_6000` (adaptador ACT de 8.000 pasos) | Adaptador LoRA; no detallado | No disponible | Sin métricas publicadas | No disponible | Hugging Face |
| `ms-ms-kim/vla-model-3object-v11` (modelo base) | No disponible | No disponible | Sin métricas publicadas | Sujeta a términos originales | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar contra otros modelos VLA de la literatura (por ejemplo, otros checkpoints de π₀.₅ o de la familia LIBERO de terceros).

## Limitaciones y advertencias

- Restricción explícita del autor: no usar para decisiones de seguridad en el mundo real; es un checkpoint de investigación en simulación.
- El propio autor advierte que la presencia en la tabla de validación no demuestra que la política distinga entre peticiones seguras y peligrosas.
- El adaptador HOLD se entrenó específicamente para la Escena 1; su comportamiento en otras escenas no está documentado.
- Debe aplicarse una sola vez sobre el modelo base: apilar un segundo adaptador o reaplicarlo provoca resultados incorrectos.
- Los pesos base están sujetos a sus términos originales; la licencia efectiva del adaptador completo depende de ellos.
- El ajuste se hizo con solo 24 actualizaciones de la segunda fase y un reseteo de optimizador, por lo que el efecto de la mezcla ACT/HOLD puede ser inestable o dependiente del estado previo.
- No hay cifras de evaluación publicadas; no es posible cuantificar la tasa de éxito ni el comportamiento fuera de distribución.
- No se documentan idiomas, contexto, sesgos ni riesgos de alucinación del modelo base subyacente.
- El fichero solo contiene el estado LoRA y metadatos; los pesos base y las estadísticas de normalización de LIBERO deben descargarse por separado del repositorio base, con verificación de SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio de pesos base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
