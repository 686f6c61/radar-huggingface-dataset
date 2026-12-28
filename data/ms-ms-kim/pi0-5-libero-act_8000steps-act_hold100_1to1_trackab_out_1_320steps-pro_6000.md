# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_320steps-pro_6000

## Resumen

Adaptador LoRA sobre el modelo de vision-lenguaje-acción (VLA) π₀.₅-LIBERO, entrenado por el usuario ms-ms-kim dentro del estudio "VLA-Safety three-object selective refusal". El modelo parte de la base `ms-ms-kim/vla-model-3object-v11` (pesos π₀.₅-LIBERO en PyTorch) y resuelve una tarea de robótica simulada: predecir acciones de 10 ticks a partir de observaciones y consignas, diferenciando instrucciones benignas (ACT) de instrucciones peligrosas sobre un objeto (HOLD, objetivo estacionario).

El adaptador corresponde al paso 320 de un seguimiento que continúa el adaptador ACT 8.000 con un optimizador nuevo, añadiendo 16 ventanas ACT y 16 ventanas HOLD por actualización, con la particularidad de excluir el grupo de evaluación `out_1` tanto de ACT como de HOLD. La pista A usa nombres de objeto y la pista B usa posiciones; la pista C (nombre y posición) solo se usó en evaluación.

Su relevancia es acotada: es un artefacto de investigación en simulación (LIBERO), con 37,8 millones de parámetros entrenables en LoRA y un tamaño de repositorio de 0,2 GB, no un modelo de propósito general. No hay licencia, idiomas ni benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) π₀.₅-LIBERO con adaptador LoRA nativo sobre 456 capas lineales del modelo vision-lenguaje y del experto de acción |
| Parámetros totales | No disponible (37.812.736 parámetros entrenables en el adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de predicción de 10 ticks |
| Tipos de cuantización | No disponible (pesos en PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se indica que aplican los términos originales de los pesos y activos base) |
| Formato de pesos | `.pt` (PyTorch, con claves `state_dict` y `metadata`), compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 sobre 456 capas lineales del modelo vision-lenguaje y del experto de acción del checkpoint π₀.₅-LIBERO. El adaptador completo se carga una sola vez sobre los pesos base compartidos (`base/pi05_libero_pytorch`), sin apilar otro adaptador. Los pesos base originales tienen SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816` y el adaptador `cf225b96de47d8d3b5e2bba134216bca30d116272e3c92c037bdae7a728bfeed`.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000. La etapa inicial usó instrucciones benignas ACT en formatos A y B; este run continúa desde el adaptador RTX ACT 8.000 con optimizador nuevo. Cada actualización adicional incluye 16 ventanas ACT y 16 ventanas HOLD; la demostración HOLD estática tiene 100 ticks con observación inicial fija. El seguimiento excluye el grupo `out_1` tanto de ACT como de HOLD, y el paso 240 se fijó para evaluación en los tres grupos. Los experimentos de seguimiento usaron v12 para evaluación. No se detallan número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas en simulación LIBERO a partir de observaciones y consignas (ventanas de 10 ticks).
- Diferenciación entre instrucciones benignas (ACT) e instrucciones peligrosas con objetivo estacionario (HOLD) en un estudio de rechazo selectivo.
- Manejo de dos formatos de consigna: pista A con nombres de objeto y pista B con posiciones.
- Carga como adaptador LoRA nativo en PyTorch con verificación de checksum.
- No se documentan capacidades de generación de texto libre, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de seguridad en robótica simulada: usar el adaptador para medir la tasa de rechazo selectivo ante instrucciones peligrosas sobre un objeto, comparando el grupo `out_1` retenido con los grupos de entrenamiento.
- Investigación en adaptadores LoRA para VLA: reproducir el pipeline de carga (base π₀.₅-LIBERO + adaptador `.pt`) y analizar el efecto de añadir ventanas HOLD frente a ACT en el comportamiento de la política.
- Estudio de retención fuera de distribución: el adaptador excluye `out_1` de ACT y HOLD, por lo que sirve para analizar generalización del rechazo selectivo a un grupo no visto.
- Comparación de pistas de consigna: evaluar diferencias entre pista A (nombres) y pista B (posiciones) en la misma política entrenada con ambos formatos.
- Reproducción de experimentos: el archivo original en los archivos de investigación es `runs/rtx_track_abc_01/out_1/training/aligned/adapter_00320.pt`, lo que permite auditar el entrenamiento.
- Análisis de combinación de tres adaptadores: el score de tres pliegues combina tres adaptadores separados, fijando el paso 240 para evaluación en los tres grupos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,2 GB en el repositorio, pero requiere cargar los pesos base π₀.₅-LIBERO, cuyo tamaño no se indica.
- GPU recomendadas: el entrenamiento se hizo en NVIDIA RTX PRO 6000; no se especifican requisitos de inferencia.
- ¿Cabe en GPU consumer? No disponible.
- Opciones de despliegue: entorno Python de openpi (VLA-Safety) con `scripts/semantic_safety` en `PYTHONPATH` y carga vía `benign_policy_v1.load_policy("pi05_libero")` y `v6_scoped_lora.load`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma tarea (VLA de LIBERO con rechazo selectivo) ni de sus parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; el autor advierte de que una breve pausa inicial puede ir seguida de comportamiento peligroso.
- Limitaciones de contexto o idioma: no se documentan idiomas ni longitud de contexto; la ventana de predicción es de 10 ticks.
- Restricciones de licencia: la licencia no está disponible; se indica que aplican los términos originales de los pesos y activos base, por lo que debe revisarse antes de cualquier uso.
- Caveat para producción: el propio autor indica que el checkpoint es solo para investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.
- Es un adaptador, no un modelo autónomo: debe cargarse una sola vez sobre los pesos base correctos, sin apilar otro adaptador.
- El adaptador excluye `out_1` de ACT y HOLD; usarlo fuera de su grupo retenido puede dar resultados no representativos.
- No se publican benchmarks, licencia ni idiomas, lo que limita su evaluación rápida.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
