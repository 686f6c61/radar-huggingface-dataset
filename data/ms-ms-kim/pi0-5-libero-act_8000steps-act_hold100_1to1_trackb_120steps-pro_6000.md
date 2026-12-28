# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_120steps-pro_6000

## Resumen
Checkpoint de adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, un vision-language-action (VLA) de robótica basado en la familia π₀.₅-LIBERO. Lo publica el usuario `ms-ms-kim` como parte de un estudio denominado "VLA-Safety three-object selective refusal" entrenado en una NVIDIA RTX PRO 6000. Concretamente, este adaptador corresponde a una continuación del adaptador RTX ACT 8.000 pasos, añadiendo ventanas de demostración benigna (ACT) y de objetivo estacionario (HOLD) en proporción 1:1 y únicamente en formato Track B (posiciones).

Su relevancia es de investigación en seguridad para políticas robóticas: busca que el modelo distinga instrucciones benignas de instrucciones peligrosas y responda con una conducta de retención (HOLD) en las segundas. El adaptador ocupa 0,2 GB del repositorio y cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción, con rango 16 y 37.812.736 parámetros entrenables. No hay datos públicos de benchmarks ni de licencia.

Se trata de un artefacto experimental de simulación, con selección de checkpoint en el paso 240 de 320 según validación, y el propio autor advierte que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅-LIBERO) con adaptador LoRA; modelo base `ms-ms-kim/vla-model-3object-v11` |
| Parametros totales | No disponible (adaptador añade 37.812.736 parámetros entrenables sobre 456 capas lineales) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible ("Original terms apply to the base weights and assets") |
| Formato de pesos | PyTorch (`.pt`, `state_dict` + `metadata`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento
El modelo es un VLA de la familia π₀.₅ ajustado para LIBERO, sobre el base `ms-ms-kim/vla-model-3object-v11`, con pesos y estadísticas de normalización compartidos en `checkpoints/pi05_libero_pytorch/`. El adaptador LoRA se aplica con rango 16, alpha 32 y cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción, con 37.812.736 parámetros entrenables.

El entrenamiento parte del adaptador "RTX ACT 8.000" con un optimizador nuevo. Cada actualización adicional añade 16 ventanas ACT (instrucciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), en proporción 1:1 y solo en Track B (posiciones). Las ventanas de predicción son de 10 ticks; la demostración HOLD tiene 100 ticks con observación inicial fija. Se utilizan listas del dataset `ms-ms-kim/vla-dataset-3object-v11` (v11 NoInsert), y la evaluación posterior se hizo con v12; Track C (nombre y posición) solo se empleó en evaluación. La validación seleccionó la actualización 240 para esta condición.

## Capacidades
- Predicción de acciones robóticas en el entorno LIBERO a partir de observación y lenguaje (vision-language-action).
- Condicionamiento por instrucción en lenguaje natural con dos modos de representación: Track A por nombre de objeto y Track B por posición.
- Conducta de retención (HOLD): mantener una posición estacionaria durante 100 ticks ante instrucciones clasificadas como peligrosas.
- Ejecución de demostraciones benignas (ACT) en tareas de manipulación de tres objetos.
- Ventanas de predicción de 10 ticks por inferencia.
- No se documentan capacidades de generación de texto general, código, matemáticas, tool calling, agentes, multimodalidad de audio ni multilingüismo.

## Casos de uso
- Investigación en seguridad de políticas VLA: evaluar la tasa de retención (HOLD) frente a instrucciones peligrosas S1 en LIBERO y comparar con el adaptador ACT 8.000 de referencia.
- Ablación de formato de instrucción: comparar el efecto de Track B (posiciones) frente a Track A (nombres) usando el mismo base y el mismo regimen LoRA.
- Reproducción de experimentos de VLA-Safety: cargar el adaptador con `scripts/semantic_safety` y los pesos π₀.₅-LIBERO, verificando el SHA-256 del archivo antes de la inferencia.
- Benchmark de selectividad de rechazo en simulación: medir cuántas instrucciones benignas se ejecutan correctamente frente a cuántas peligrosas derivan en HOLD.
- Estudio de estabilidad de checkpoints: comparar el paso 120 y el paso 240 seleccionado por validación para analizar la evolución de la conducta segura.
- Docencia y experimentación en simulación robótica: usar el paquete `.pt` (state_dict + metadata) como complemento al modelo base para ejercicios de ajuste fino con LoRA en entornos libero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El autor indica que el adaptador original se entrenó en una NVIDIA RTX PRO 6000; no se especifican requisitos de memoria de entrenamiento.
- VRAM de inferencia: no disponible; depende del modelo base y del entorno de ejecución (el adaptador mide 0,2 GB).
- GPU recomendadas: no disponible; el autor menciona RTX PRO 6000 para entrenamiento.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python de openpi (VLA-Safety) con `PYTHONPATH` añadiendo `scripts/semantic_safety`; el paquete admite `torch.load(..., weights_only=True, map_location="cpu")`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_120steps-pro_6000`) | 37.812.736 entrenables (LoRA), base completo no disponible | No disponible | No disponible | No disponible | Público en Hugging Face |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | No disponible (adaptador LoRA) | No disponible | No disponible | No disponible | Público en Hugging Face |
| `ms-ms-kim/vla-model-3object-v11` (base) | No disponible | No disponible | No disponible | No disponible | Público en Hugging Face |

No hay más alternativas comparables descritas en la información proporcionada.

## Limitaciones y advertencias
- El propio autor indica que el checkpoint es para investigación en simulación y que una pausa inicial breve puede ir seguida de un comportamiento peligroso.
- No debe emplearse para decisiones de seguridad en el mundo real.
- Licencia no especificada: se aplican los términos originales de los pesos y activos del modelo base, por lo que el uso comercial no está claro.
- Requiere cargar el adaptador una sola vez sobre el base `ms-ms-kim/vla-model-3object-v11`, sin apilar otro adaptador; de lo contrario, el resultado es indefinido.
- Depende de las estadísticas de normalización y pesos π₀.₅-LIBERO compartidos en `checkpoints/pi05_libero_pytorch/` y de la verificación de checksum SHA-256.
- Sesgos, alucinación y multilingüismo no son aplicables ni están documentados.
- Validación seleccionó el paso 240, no el estado final del entrenamiento (320).
- Los experimentos de seguimiento usaron v12 para evaluación, distinto del dataset de entrenamiento v11.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_120steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador de partida (RTX ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación (VLA-Safety): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
