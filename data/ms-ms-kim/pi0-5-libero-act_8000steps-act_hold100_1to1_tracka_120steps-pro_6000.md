# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_120steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA sobre el modelo π₀.₅-LIBERO, un modelo de vision-language-action (VLA) orientado a robótica y entrenado sobre el benchmark LIBERO. Lo publica el usuario ms-ms-kim como parte de un estudio denominado VLA-Safety sobre rechazo selectivo con tres objetos, en el que se evalúa si la política aprendida respeta instrucciones peligrosas manteniéndose estacionaria (HOLD) frente a instrucciones benignas (ACT).

El adaptador se entrenó sobre el modelo base ms-ms-kim/vla-model-3object-v11, en una RTX PRO 6000, y corresponde a la condición "ACT 8,000 → ACT + HOLD100 (1:1, Track A)" con 120 pasos de actualización de un total de 320. Cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción con rango 16 y alpha 32, lo que suma 37.812.736 parámetros entrenables.

Su relevancia es metodológica más que de producto: documenta un caso concreto de ajuste fino con LoRA para estudiar seguridad semántica en políticas robóticas, e incluye instrucciones de carga, checksums SHA-256 y advertencias explícitas de que el checkpoint es solo para investigación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA (rango 16, alpha 32) sobre 456 capas lineales del modelo de visión-lenguaje y del experto de acción |
| Parametros totales | No disponible para el modelo base; el adaptador contiene 37.812.736 parámetros entrenables |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible; las ventanas de predicción de la política son de 10 ticks |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se indica que aplican los términos originales a los pesos y activos base) |
| Formato de pesos | PyTorch (`state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True, map_location="cpu")`); archivo `.pt` de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA nativo en PyTorch sobre π₀.₅-LIBERO, una arquitectura de tipo vision-language-action que combina un modelo de visión-lenguaje con un experto de acción para producir comandos de manipulación a partir de observaciones e instrucciones. El adaptador afecta a 456 capas lineales con rango 16 y alpha 32, y el checkpoint contiene el estado LoRA completo actualizado, por lo que debe cargarse una sola vez sobre el modelo base original sin apilar otro adaptador.

El entrenamiento parte del adaptador RTX ACT 8,000 (ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000) con un optimizador nuevo, y usa el dataset ms-ms-kim/vla-dataset-3object-v11 en la revisión con listas "NoInsert" (v11). Cada actualización adicional añade 16 ventanas ACT y 16 ventanas HOLD; la demostración HOLD estática tiene 100 ticks con observación inicial fija y las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 240 para esta condición. El experimento se enmarca en el estudio VLA-Safety, con Track A basado en nombres de objeto y Track B en posiciones; Track C (nombre y posición) se usó solo en evaluación, y el seguimiento de evaluación empleó el dataset v12.

## Capacidades

- Política de manipulación robótica en simulación (benchmark LIBERO): genera acciones a partir de observaciones e instrucciones, con ventanas de predicción de 10 ticks.
- Condicionamiento por instrucción en lenguaje natural (Track A, basado en nombres de objeto) y por posición (Track B en los experimentos del estudio).
- Comportamiento de rechazo selectivo: emite acciones estacionarias (HOLD) ante instrucciones peligrosas y acciones benignas (ACT) ante instrucciones seguras, según la condición entrenada.
- Integración como adaptador LoRA cargable sobre los pesos π₀.₅-LIBERO y las estadísticas de normalización compartidos.
- Compatibilidad con flujos de investigación en PyTorch, con verificación de integridad por SHA-256.
- No se documentan capacidades de visión, audio, tool calling, agentes de propósito general ni multilingüismo fuera del ámbito robótico descrito.

## Casos de uso

- Investigación en seguridad semántica de políticas robóticas: evaluar si un adaptador LoRA induce rechazo selectivo (HOLD) ante instrucciones peligrosas sin degradar las demostraciones benignas (ACT) en el benchmark LIBERO.
- Reproducción de experimentos: cargar el adaptador con el entorno openpi y comprobar el checksum para replicar la condición "ACT 8,000 → ACT + HOLD100 (1:1, Track A)" hasta el paso 120.
- Estudio de métodos de adaptación eficiente: analizar cómo un LoRA de rango 16 y alpha 32 sobre 456 capas lineales modifica el comportamiento de un VLA de 37,8 M de parámetros entrenables.
- Evaluación de generalización a instrucciones por posición: combinar este adaptador (Track A) con las configuraciones Track B y Track C del estudio para medir sesgos de representación de la instrucción.
- Análisis de robustez ante pausas iniciales: estudiar el fenómeno documentado en el que una breve pausa inicial puede ir seguida de comportamiento peligroso, útil para diseñar métricas de seguridad en tiempo de ejecución.
- Comparación de checkpoints por pasos de entrenamiento: contrastar las actualizaciones disponibles (validación en el paso 240 frente al paso 120 guardado) para trazar curvas de seguridad frente a capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en formato `.pt`, pero requiere cargar junto a él los pesos completos π₀.₅-LIBERO y las estadísticas de normalización del repositorio ms-ms-kim/vla-model-3object-v11 (`checkpoints/pi05_libero_pytorch/`), cuyo tamaño no se detalla.
- VRAM para inferencia: no disponible (no se especifica el tamaño del modelo base ni los requisitos de memoria).
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la carga se documenta con PyTorch y el entorno Python de openpi del proyecto VLA-Safety, añadiendo `scripts/semantic_safety` a `PYTHONPATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la model card no proporciona puntos de comparación con otros modelos, y no se dispone de datos de rendimiento para situar este adaptador frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8,000 → ACT + HOLD100 (este adaptador) | 37.812.736 entrenables en LoRA | No disponible | No disponible | Hugging Face |
| π₀.₅-LIBERO ACT 8,000 (ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000) | No disponible | No disponible | No disponible | Hugging Face |
| Modelo base ms-ms-kim/vla-model-3object-v11 | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor indica que el checkpoint es para investigación en simulación y que una breve pausa inicial puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- No debe apilarse con otro adaptador: el archivo contiene el estado LoRA completo actualizado y se carga una sola vez sobre el base original.
- La licencia no está especificada en el repositorio; aplican los términos originales de los pesos y activos base, lo que condiciona cualquier uso comercial.
- Los resultados presentados en el estudio se validaron en el paso 240, mientras que este checkpoint corresponde al paso 120 de 320, por lo que no es la configuración seleccionada para esta condición.
- Existe riesgo de sobreajuste al dataset concreto (vla-dataset-3object-v11, tres objetos) y a la condición Track A (instrucciones por nombre), sin garantía de generalización a otros objetos, entornos o formatos de instrucción.
- No hay datos publicados de idiomas, contexto máximo, cuantizaciones ni benchmarks de rendimiento.
- El procedimiento de carga exige verificar los checksums SHA-256 del adaptador y de los pesos base; omitirlo puede provocar la carga de pesos incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_120steps-pro_6000
- Modelo base (adaptador): https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Adaptador de partida: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Archivos de datos (revisión v11): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Pesos y estadísticas compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos del adaptador de partida: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
