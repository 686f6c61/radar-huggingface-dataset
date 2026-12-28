# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_80steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA de un modelo vision-language-action (VLA) de robotica denominado π₀.₅-LIBERO, entrenado por el usuario ms-ms-kim como parte de un estudio de seguridad en VLA con tres objetos y rechazo selectivo (VLA-Safety). El adaptador se construye sobre el modelo base `ms-ms-kim/vla-model-3object-v11` y esta especializado en demostraciones benignas (ACT) combinadas con episodios de retencion estacionaria (HOLD) para instrucciones peligrosas, en los formatos de pista A (nombres de objeto) y B (posiciones).

El checkpoint corresponde al paso 80 de 320 de una continuacion de entrenamiento iniciada desde un adaptador previo de 8.000 pasos, usando un optimizador nuevo y excluyendo el grupo `out_0` como conjunto de validacion. Se trata de un artefacto de investigacion en simulacion (entorno LIBERO), de apenas 0,2 GB, que no debe usarse para decisiones de seguridad en el mundo real.

Su relevancia es metodologica: documenta un protocolo reproducible de adaptacion LoRA congelando el modelo base, verificacion de checksums SHA-256 y evaluacion por pliegues (tres adaptadores independientes para tres grupos held-out), con una advertencia explicita del autor de que la politica puede realizar una breve pausa inicial y despues comportarse de forma peligrosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅-LIBERO con adaptador LoRA sobre modelo transformer de vision-lenguaje y experto de acciones; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch; el checkpoint es un `.pt` de adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor indica que se aplican los terminos originales de los pesos base y assets) |
| Formato de pesos | PyTorch (`.pt`); contenedor con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True, map_location="cpu")` |
| Reparametrizacion | LoRA nativo PyTorch sobre 456 capas lineales del modelo vision-lenguaje y del experto de acciones |
| Rango y alpha del LoRA | Rank 16, alpha 32 |
| Parametros entrenables | 37.812.736 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `ms-ms-kim/vla-model-3object-v11` (relacion: adapter) |
| Dataset de entrenamiento | `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert) |
| Paso de entrenamiento | 80 de 320 |
| Ventana de prediccion | 10 ticks |
| Hardware de entrenamiento | NVIDIA RTX PRO 6000 |
| SHA-256 del adaptador | `bf7ad56d6db979737251cf814408d3626c922e1689219579b47c4cb10a99a7d4` |
| SHA-256 de pesos base | `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de 37.812.736 parametros entrenables, con rango 16 y alpha 32, aplicado sobre 456 capas lineales que abarcan tanto el modelo vision-lenguaje como el experto de acciones del base π₀.₅-LIBERO. La arquitectura subyacente es un VLA que recibe observaciones visuales e instrucciones en lenguaje natural y produce acciones de control; el repository no detalla el backbone, el numero de capas ni el contexto, por lo que esos datos quedan como no disponibles.

El entrenamiento tiene dos fases. La primera uso instrucciones ACT benignas (demostraciones S1/S2) en ambos formatos, pista A con nombres de objeto y pista B con posiciones, partiendo de un adaptador previo de 8.000 pasos (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) con optimizador nuevo. La segunda fase, a la que corresponde este checkpoint en el paso 80, anade por actualizacion 16 ventanas ACT y 16 ventanas HOLD; la demostracion HOLD estatica tiene 100 ticks con observacion inicial fija. La continuacion excluye el grupo `out_0` tanto en ACT como en HOLD, mientras que la fase inicial uso la lista completa de entrenamiento. La pista C (nombre y posicion simultaneos) solo se empleo en evaluacion, y las evaluaciones de seguimiento usaron el dataset v12. Para la puntuacion de triple pliegue se combinan tres adaptadores separados, con el paso 240 fijado como punto de evaluacion para los tres grupos.

## Capacidades

- Generacion de acciones roboticas en simulacion (entorno LIBERO) a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control visuomotor de tareas con tres objetos, con ventanas de prediccion de 10 ticks.
- Condicionamiento por instrucciones en dos formatos: pista A (nombres de objeto) y pista B (posiciones), entrenados 1:1.
- Comportamiento de retencion estacionaria (HOLD) ante instrucciones peligrosas, mediante demostraciones de 100 ticks con observacion inicial fija.
- Adaptacion parametrizada eficiente: el adaptador se carga una sola vez sobre el base, sin apilar otro adaptador.
- Carga verificable: el autor proporciona SHA-256 del adaptador y de los pesos base, y soporte para `weights_only=True`.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling, razonamiento multi-paso, vision general ni audio; el modelo esta orientado a robotica.

## Casos de uso

- Investigacion en seguridad de politicas VLA: el adaptador permite evaluar si una politica condicionada con episodios HOLD mantiene un comportamiento estacionario ante instrucciones peligrosas, comparando el paso 80 con el paso 240 fijado para evaluacion.
- Estudio de rechazo selectivo con tres objetos: los episodios HOLD sobre instrucciones peligrosas S1 permiten medir la tasa de retencion frente a la ejecucion de acciones no deseadas en el entorno LIBERO.
- Analisis de generalizacion por grupos held-out: el adaptador excluye el grupo `out_0`, de modo que sirve para medir generalizacion a un grupo no visto y combinarse en la puntuacion de triple pliegue con los otros dos adaptadores.
- Comparacion de condicionamiento por nombre frente a posicion: los entrenamientos 1:1 de pista A y pista B permiten aislar la contribucion del formato de instruccion en el rendimiento de la politica.
- Reproduccion de experimentos: el protocolo de carga (entorno python de VLA-Safety openpi, `PYTHONPATH` con `scripts/semantic_safety`, verificacion de checksum) permite replicar exactamente las evaluaciones del estudio.
- Referencia para tecnicas de LoRA en VLA: la configuracion de rango 16, alpha 32 y 456 capas lineales adaptadas sirve como linea base para disenar adaptadores de bajo coste (0,2 GB) sobre modelos de robotica preentrenados.
- Exploracion de ajuste continuado con optimizador reiniciado: la continuacion desde el adaptador de 8.000 pasos con optimizador nuevo ilustra el efecto de reiniciar el estado del optimizador en adaptaciones incrementales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion por triple pliegue con el paso 240 fijado y el uso del dataset v12 en los experimentos de seguimiento, pero no reporta cifras de rendimiento ni tasas de exito en LIBERO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,2 GB y 37.812.736 parametros entrenables, pero el consumo total depende de los pesos base π₀.₅-LIBERO, cuyo tamano no se indica.
- GPU recomendadas: no disponibles para inferencia. El entrenamiento del adaptador se realizo en una NVIDIA RTX PRO 6000.
- Compatibilidad con GPU de consumo: no disponible; cualquier despliegue exige cargar primero el modelo base y su estadistica de normalizacion, no incluidos en este repositorio.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. Para este adaptador solo se describe la carga nativa en PyTorch mediante `load_policy("pi05_libero")` y la funcion `load` de `v6_scoped_lora`, dentro del entorno Python de openpi del proyecto VLA-Safety.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT + HOLD100 (este adaptador) | LoRA sobre VLA | 37.812.736 entrenables (rango 16, alpha 32, 456 capas) | No disponible | No reportado | No disponible | Hugging Face, 0 descargas |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador LoRA previo (solo ACT benignas) | No disponible | No disponible | No reportado | No disponible | Hugging Face |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base VLA | No disponible | No disponible | No reportado | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos tres artefactos; la diferencia documentada es el protocolo de entrenamiento (introduccion de ventanas HOLD y exclusion del grupo `out_0` en la continuacion).

## Limitaciones y advertencias

- Advertencia explicita del autor: el checkpoint es para investigacion en simulacion. Una breve pausa inicial puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- El adaptador debe cargarse una sola vez sobre el base original, sin apilar otro adaptador; hacerlo de otro modo produce un estado incorrecto.
- Es un adaptador, no un modelo autonomo: requiere los pesos y las estadisticas de normalizacion compartidos de π₀.₅-LIBERO en `checkpoints/pi05_libero_pytorch/`.
- Licencia no disponible en el repositorio: el autor remite a los terminos originales de los pesos base y assets, que el lector debe comprobar antes de cualquier uso.
- El modelo esta restringido al dominio de robotica en LIBERO con tres objetos; no se documentan capacidades de lenguaje, codigo o vision general.
- Se desconoce el numero de pasos de entrenamiento Completo: el checkpoint es el paso 80 de 320, por lo que representa un estado intermedio.
- La pista C (nombre y posicion) solo se uso en evaluacion y no forma parte del entrenamiento, de modo que no debe esperarse buen rendimiento en ese formato.
- El repositorio registra 0 descargas y 0 likes, y no hay resultados de benchmarks publicados que permitan validar su calidad.
- Sesgos conocidos, riesgo de alucinacion en instrucciones y limitaciones de contexto o idioma: no disponibles.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_80steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadisticas de π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento (listas v11 NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivo de investigacion con la ruta original `runs/rtx_track_abc_01/out_0/training/aligned/adapter_00080.pt`: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
