# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_240steps-pro_6000

## Resumen

π₀.₅-LIBERO · ACT 8,000 → HOLD100 es un adaptador LoRA de tipo vision-language-action (VLA) desarrollado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`. Se trata de un checkpoint intermedio (paso 240 de 320) entrenado en el marco de un estudio de seguridad para VLA llamado VLA-Safety, centrado en la negativa selectiva con tres objetos. El adaptador parte de un adaptador previo entrenado con instrucciones benignas (ACT) y se continúa entrenando con ventanas HOLD, es decir, objetivos estacionarios para instrucciones peligrosas S1.

El modelo no es un LLM general, sino una política de robótica pensada para su evaluación en el benchmark LIBERO en simulación. Su relevancia es metodológica: documenta cómo un adaptador LoRA de rango 16 puede modificar el comportamiento de una política VLA preentrenada, y advierte explícitamente de que un pausa inicial breve puede ir seguida de comportamiento peligroso, por lo que no debe usarse para decisiones de seguridad reales. El repositorio ocupa 0,2 GB y contiene únicamente el estado del adaptador, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA sobre 456 capas lineales del modelo vision-language y del action expert |
| Parametros totales | No disponible (el adaptador tiene 37.812.736 parametros entrenables; el total del modelo base no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de prediccion de 10 ticks; demostracion HOLD estatica de 100 ticks) |
| Tipos de cuantizacion | No disponible; pesos en PyTorch (.pt) |
| Idiomas soportados | No disponibles (modelo de robótica, no de texto general) |
| Licencia | No disponible; se indica que aplican los terminos originales de los pesos y activos del modelo base |
| Formato de pesos | PyTorch (`state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True, map_location="cpu")`); fichero `pi0.5-LIBERO-ACT_8000steps-HOLD100_240steps-pro_6000.pt` con SHA-256 `906886a0b614f440d5439f4763f78dfe175e93bd118f228b2e1b9c35f857051c` |

## Arquitectura y entrenamiento

El modelo base es π₀.₅-LIBERO, una política vision-language-action que combina un modelo vision-language con un action expert para generar acciones robóticas a partir de observaciones visuales e instrucciones. El adaptador es un LoRA nativo de PyTorch con rango 16, alpha 32 y 37.812.736 parametros entrenables distribuidos en 456 capas lineales del modelo vision-language y del action expert. Se entrena sobre el conjunto de datos `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert) y utiliza las estadísticas de normalización compartidas del modelo base.

El entrenamiento se realizo en una NVIDIA RTX PRO 6000. La primera etapa uso instrucciones ACT benignas en los formatos de las pistas A (nombres de objeto) y B (posiciones). Este checkpoint continúa desde el adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador nuevo: las 32 muestras de cada actualización adicional son ventanas HOLD. La demostración HOLD estatica tiene 100 ticks con una observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 12 para esta condición, y los experimentos posteriores usaron v12 para evaluación; la pista C (nombre y posición) solo se empleó en evaluación.

## Capacidades

- Generación de acciones robóticas en el entorno de simulación LIBERO a partir de observaciones e instrucciones.
- Negativa selectiva: ante instrucciones peligrosas S1, el adaptador HOLD produce objetivos estacionarios en lugar de ejecutar la acción solicitada.
- Soporte de dos formatos de instrucción: pista A por nombres de objeto y pista B por posiciones.
- Adaptador LoRA cargable sobre los pesos compartidos de π₀.₅-LIBERO con estadísticas de normalización propias.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni multilingüismo de texto.

## Casos de uso

- Investigación en seguridad de políticas VLA: permite reproducir el estudio VLA-Safety y analizar cómo un LoRA de rango 16 modifica la respuesta ante instrucciones peligrosas en LIBERO.
- Evaluación de negativa selectiva en simulación: el adaptador se carga sobre los pesos base para medir si el modelo mantiene objetivos estacionarios en ventanas HOLD de 100 ticks ante instrucciones S1.
- Comparación de pistas A y B: permite estudiar si el formato de instrucción (nombre de objeto frente a posición) afecta a la tasa de negativa selectiva.
- Reproducibilidad de experimentos: el fichero incluye `state_dict`, `metadata` y un SHA-256 verificable, lo que facilita la réplica del entrenamiento y la carga controlada del checkpoint.
- Análisis de continuidad de entrenamiento: comparar el adaptador ACT base con este checkpoint HOLD permite estudiar el olvido o la transferencia de comportamiento al añadir ventanas HOLD con optimizador nuevo.
- Punto de partida para extensiones de investigación: el adaptador puede servir como inicialización para nuevos experimentos con la pista C u otras condiciones, siempre en entorno de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio del adaptador ocupa 0,2 GB; el modelo base π₀.₅-LIBERO y sus estadísticas de normalización se descargan por separado y su huella de memoria no se documenta.
- GPU recomendadas: no disponibles para el modelo base. El adaptador se entrenó en NVIDIA RTX PRO 6000; no se indican requisitos de inferencia.
- Ejecución en GPU de consumo: no disponible. El entrenamiento se realizó en RTX PRO 6000, pero no se confirma que el modelo base quepa en tarjetas de consumo.
- Despliegue: no se documentan opciones tipo vLLM, llama.cpp, Ollama o TGI. La carga se realiza en Python con el entorno openpi de VLA-Safety (`scripts/semantic_safety` en `PYTHONPATH`) usando `load_policy("pi05_libero")` y `v6_scoped_lora.load`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| π₀.₅-LIBERO · ACT 8,000 → HOLD100 (este adaptador) | LoRA sobre VLA π₀.₅-LIBERO | Ventanas de 10 ticks; HOLD de 100 ticks | No disponible | HF (ms-ms-kim) |
| π₀.₅-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA base entrenado con ACT benignas | Idéntica, sobre el mismo modelo base | No disponible | HF (ms-ms-kim) |
| vla-model-3object-v11 | Modelo base VLA de tres objetos | No disponible | No disponible | HF (ms-ms-kim) |

No se dispone de comparación con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo proviene de un estudio de seguridad con tres objetos y datos propios.
- Riesgo de alucinación y comportamiento inseguro: el autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso.
- Uso recomendado: solo para investigación en simulación; no debe usarse para decisiones de seguridad del mundo real.
- Restricciones de licencia: la licencia no está disponible y se indica que aplican los términos originales de los pesos y activos del modelo base.
- Carga: el fichero contiene el estado completo del LoRA actualizado y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador.
- Dependencias: requiere los pesos compartidos y las estadísticas de normalización de π₀.₅-LIBERO (SHA-256 de los pesos `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) y el entorno openpi de VLA-Safety.
- Estado intermedio: es el paso 240 de 320, seleccionado por validación en la actualización 12; no es una versión final del estudio.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto de texto; las ventanas de predicción son de 10 ticks.
- Reproducibilidad: conviene verificar el checksum del fichero antes de cargarlo, tal como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_240steps-pro_6000
- Adaptador ACT base: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Modelo base vla-model-3object-v11 (pesos y estadísticas): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset vla-dataset-3object-v11 (listas v11 NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
