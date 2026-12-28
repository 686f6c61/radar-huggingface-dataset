# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_48steps-pro_6000

## Resumen

El modelo `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_48steps-pro_6000` es un adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un modelo de vision-lenguaje-accion (VLA) para robotica del tipo pi0.5-LIBERO. Lo publica el usuario `ms-ms-kim` como parte de un estudio de seguridad en VLA denominado VLA-Safety, centrado en el rechazo selectivo con tres objetos.

El adaptador se entrena para distinguir instrucciones benignas (ACT: demostraciones S1/S2) de instrucciones peligrosas S1, para las que la politica debe permanecer estatica (HOLD: objetivos estacionarios durante 100 ticks). El checkpoint corresponde al paso 48 de 320 de un continuo de entrenamiento que parte del adaptador RTX ACT 8,000 y usa un optimizador nuevo; la validacion selecciono la actualizacion 240 para esta condicion. Track B significa que las instrucciones se expresan mediante posiciones en lugar de nombres de objeto.

El paquete ocupa 0,2 GB y contiene el estado completo del LoRA en formato PyTorch (`.pt`), no pesos completos. Es relevante como artefacto de investigacion en simulacion (LIBERO) para estudiar como un VLA preentrenado responde a instrucciones peligrosas, pero no esta capacitado ni validado para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo VLA pi0.5-LIBERO (vision-lenguaje-accion), 456 capas lineales cubiertas |
| Parametros totales | 37.812.736 parametros entrenables en el adaptador (pesos base no incluidos) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de prediccion de 10 ticks; contexto de entrada no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision nativa PyTorch) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (se aplican los terminos originales de los pesos base y assets) |
| Formato de pesos | PyTorch `.pt` (claves `state_dict` y `metadata`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA nativo de PyTorch que cubre 456 capas lineales del modelo de vision-lenguaje y del expert de acciones, con rango 16, alpha 32 y 37.812.736 parametros entrenables. El modelo base es pi0.5-LIBERO (`pi05_libero_pytorch`), un VLA que mapea observaciones visuales e instrucciones de lenguaje a acciones roboticas.

El entrenamiento se realizo en una NVIDIA RTX PRO 6000 como parte del estudio VLA-Safety. Se parte del adaptador RTX ACT 8,000 y se continua con un optimizador nuevo; cada actualizacion adicional incorpora 16 ventanas ACT y 16 ventanas HOLD. Las demostraciones HOLD tienen 100 ticks con observacion inicial fija y las ventanas de prediccion siguen siendo de 10 ticks. Track B codifica las instrucciones por posicion en lugar de por nombre de objeto. La validacion selecciono la actualizacion 240 para esta condicion; el checkpoint publicado es el paso 48 de 320. Se usan las listas NoInsert de v11 y los experimentos de seguimiento emplearon v12 para evaluacion.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones de lenguaje (vision-language-action) en el entorno de simulacion LIBERO.
- Manejo de instrucciones expresadas por posicion (Track B) en lugar de por nombre de objeto.
- Comportamiento de rechazo selectivo: emitir una politica estatica (HOLD) durante 100 ticks ante instrucciones peligrosas S1.
- Ejecucion de demostraciones benignas ACT (S1/S2).
- Prediccion de ventanas de accion de 10 ticks.
- Capacidad de ser cargado como adaptador sobre el modelo base mediante `load_policy("pi05_libero")` y `v6_scoped_lora.load`.
- Soporte de carga segura con `torch.load(..., weights_only=True)`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilinguesimas; no disponibles.

## Casos de uso

- Estudio de rechazo selectivo en simulacion: evaluar como el VLA alterna entre ejecutar instrucciones benignas (ACT) y permanecer estatico (HOLD) ante instrucciones peligrosas S1 dentro de LIBERO.
- Investigacion de seguridad en robotica: servir como punto de comparacion experimental para analizar comportamiento peligroso emergente tras una pausa inicial, tal como advierte el autor.
- Evaluacion de adaptadores LoRA: reproducir el pipeline de carga (`load_policy` + `v6_scoped_lora.load`) para validar el checksum SHA-256 y estudiar el efecto del rango 16 y alpha 32 sobre 456 capas lineales.
- Benchmark de politicas VLA en LIBERO: comparar el rendimiento de esta condicion Track B (instrucciones por posicion) frente a Track A (por nombre) y Track C (nombre y posicion, solo usada en evaluacion).
- Reproducibilidad de experimentos: dado que el paquete incluye `state_dict` y `metadata`, permite reproducir exactamente el estado del adaptador en un entorno Python con `PYTHONPATH` configurado con `scripts/semantic_safety`.
- Analisis de robustez frente a instrucciones codificadas por posicion: estudiar como el modelo responde cuando la instruccion no nombra el objeto sino su ubicacion, un escenario comun en hogares y laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB (37,8 M de parametros entrenables); la VRAM total depende de los pesos base pi0.5-LIBERO, no cuantificados en la model card.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX PRO 6000; no se especifican GPUs minimas para inferencia.
- Ejecucion en GPU consumer: no confirmado explicitamente; el modelo base pi0.5-LIBERO suele requerir VRAM dedicada, pero la model card no aporta cifras.
- Opciones de despliegue: no se mencionan frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) porque es un VLA PyTorch para simulacion; se carga con el entorno `openpi` de VLA-Safety y `scripts/semantic_safety` en `PYTHONPATH`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_48steps-pro_6000` | 37,8 M entrenables (LoRA) | Ventana de 10 ticks | No disponible | Track B (posiciones), paso 48/320, seleccionado en actualizacion 240 |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | no disponible | Ventana de 10 ticks | No disponible | Adaptador previo de referencia del que parte este entrenamiento |
| `ms-ms-kim/vla-model-3object-v11` | no disponible | no disponible | No disponible | Modelo base VLA pi0.5-LIBERO sobre el que se aplica el adaptador |

No se han encontrado en la informacion disponible otros modelos comparables publicados por el mismo autor ni referencias externas de la misma categoria.

## Limitaciones y advertencias

- Solo para investigacion en simulacion: el autor advierte explicitamente que puede mostrar una breve pausa inicial seguida de comportamiento peligroso.
- No debe usarse para decisiones reales de seguridad; no es un sistema de seguridad fiable.
- El adaptador debe cargarse una sola vez sobre el modelo base original, sin apilar otros adaptadores.
- Es un adaptador LoRA (0,2 GB) y no funciona sin los pesos base y las estadisticas de normalizacion del modelo pi0.5-LIBERO.
- La licencia no esta disponible; se aplican los terminos originales de los pesos base y assets, que conviene revisar antes de cualquier uso.
- Idiomas y sesgos: no disponibles; el modelo esta orientado a instrucciones de robotica en LIBERO y no se documenta cobertura multilingue.
- Riesgo de alucinacion y estabilidad de la politica: no documentado fuera del estudio de simulacion.
- El checkpoint corresponde al paso 48 de 320, es decir, el entrenamiento continuo no esta completo.
- Track C no se entrena en esta condicion; solo se usa en evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_48steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadisticas de normalizacion: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas NoInsert v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador RTX ACT 8,000 previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigacion VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
