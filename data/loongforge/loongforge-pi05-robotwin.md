# LoongForge/Loongforge-pi05-RoboTwin

## Resumen
LoongForge-Pi05-RoboTwin es un checkpoint de ajuste fino supervisado (SFT) del modelo vision-language-action π₀.₅, entrenado por LoongForge (Baidu Baige) sobre demostraciones bimanuales del benchmark RoboTwin 2.0. Convierte instrucciones de tarea, tres cámaras (cabeza y ambas muñecas) y el estado propioceptivo del robot en secuencias de acciones para control robótico. Parte de un backbone tipo PaliGemma y un experto de acciones con flow matching, con 4.140 millones de parámetros y pesos en BF16/FP32. Es relevante porque publica resultados competitivos en un benchmark estandarizado (86,26 % en Easy, 85,48 % en Hard) y ofrece pesos, estadísticas de normalización y configuración de evaluación, algo poco frecuente en modelos de robótica.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | vision-language-action (π₀.₅): backbone tipo PaliGemma + experto de acciones con flow matching |
| Parámetros totales | 4.143.404.816 (4,14 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos originales en BF16/FP32); requeriría conversión manual |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (813 tensores) |

## Arquitectura y entrenamiento
El modelo es un π₀.₅ (pi05) de visión-lenguaje-acción que condiciona un experto de acciones con flow matching sobre un backbone de visión-lenguaje estilo PaliGemma. La entrada combina la instrucción textual de la tarea, una imagen de cámara de cabeza, dos imágenes de muñeca (izquierda y derecha) y un estado robótico de 14 dimensiones propioceptivas en espacio π. Ese estado se discretiza y se inyecta en el prompt de texto; las imágenes se preprocesan con `resize_with_pad` a 224×224 y normalización SigLIP. El modelo emite chunks de 30 acciones con 14 dimensiones cada una: los valores de brazo son deltas relativos al estado ancla del chunk y los dos grippers son absolutos.

El entrenamiento consistió en un ajuste supervisado sobre el dataset `lerobot/robotwin_unified` de RoboTwin 2.0, con 190.000 iteraciones configuradas, batch global 128 (8 × 2 × 8 GPUs), LR base 5e-5 con decaimiento coseno hasta 5e-6, 2.000 iteraciones de warmup y semilla 1000. La normalización usa cuantil q99 con el `dataset_statistics.json` incluido en el repositorio. No se documentan fases de RLHF o DPO.

## Capacidades
- Política robótica bimanual: genera secuencias de 30 acciones de 14 dimensiones a partir de instrucciones y observaciones visuales.
- Percepción visual multicámara: procesa simultáneamente imágenes de cabeza y de ambas muñecas.
- Integración propioceptiva: codifica el estado de 14 dimensiones como tokens discretos en el prompt.
- Ejecución guiada por instrucción en lenguaje natural en inglés.
- Control en espacio acción-espacio π con deltas en brazos y valores absolutos en grippers.
- Evaluación integrada en el pipeline de RoboTwin 2.0 mediante LoongForge.

## Casos de uso
- Evaluación reproducible en RoboTwin 2.0: usar el checkpoint tal cual con `robotwin_pi05.yaml` y los límites oficiales de pasos (`start_seed=100000`) para obtener las tasas publicadas (86,26 % Easy / 85,48 % Hard) y comparar con otros modelos.
- Investigación en manipulación bimanual: base para experimentos sobre chunk length, representación de estado y deltas vs. acciones absolutas con el código de LoongForge.
- Ajuste fino adicional con datos propios: partir del SFT y continuar entrenamiento sobre demostraciones de un robot real de 14 DdL con la misma interfaz de entrada/salida.
- Generación de datos sintéticos en simulación: ejecutar la política en RoboTwin para recolectar rollouts y ampliar el dataset de entrenamiento.
- Benchmarking de políticas VLA: usar el modelo como baseline en comparativas de éxito por tarea (50 tareas × 100 episodios) frente a otros backbones.
- Prototipado de control por chunks: reutilizar la emisión de 30 acciones por paso para estudiar latencia y robustez en lazo cerrado o abierto en simulación.

## Benchmarks y rendimiento
Evaluación con los límites oficiales de pasos de RoboTwin (`task_config/_eval_step_limit.yml`, 400–1.700 pasos), 50 tareas × 100 episodios, `start_seed=100000`:

| Conjunto | Episodios exitosos | Tasa de éxito |
|---|---|---|
| Easy (`demo_clean`) | 4.313 / 5.000 | 86,26 % |
| Hard (`demo_randomized`) | 4.274 / 5.000 | 85,48 % |

No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Con 4,14 B parámetros, en BF16 serían aproximadamente 8,3 GB solo de pesos; a FP32, unos 16,6 GB; en cuantizaciones de 8 y 4 bits, alrededor de 4,5 y 2,5 GB respectivamente (estimaciones a partir del recuento de parámetros, no publicadas).
- GPU recomendadas: no disponibles. El entrenamiento documentado usó 8 × 2 × 8 GPUs (configuración total de 128 réplicas), pero no se indica el modelo exacto de GPU.
- Encaje en GPU de consumo: no disponible. Por tamaño, cabría en GPUs de 24 GB en BF16 y en 12–16 GB en cuantización 8/4 bits, pero el soporte de cuantización no está documentado.
- Despliegue: la ruta oficial es LoongForge (`examples/pi05/eval`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoongForge-Pi05-RoboTwin | 4,14 B | no disponible | 86,26 % Easy, 85,48 % Hard | no disponible | Hugging Face + código LoongForge |
| Otros π₀.₅/RoboTwin SFT | no disponible | no disponible | no disponible | no disponible | no disponible |

Valores literales no disponibles. La model card no incluye comparativas con modelos competidores.

## Limitaciones y advertencias
- Sesgos: no disponibles; el checkpoint está entrenado exclusivamente sobre demostraciones sintéticas de RoboTwin 2.0, por lo que su rendimiento fuera de ese dominio de simulación no está validado.
- Riesgo de alucinación en acciones: como toda política de imitación en lazo cerrado, puede generar trayectorias inválidas ante perturbaciones o distribuciones fuera de entrenamiento.
- Limitaciones de idioma: solo en; textos de instrucciones en otros idiomas no están soportados explícitamente.
- Restricciones de licencia: la licencia de los parámetros no está indicada en el repositorio; no parece haber autorización explícita para uso comercial. Debería contactarse con el autor antes de explotarlo en producción.
- Requisitos de formato: las imágenes deben pasar por `resize_with_pad` a 224×224 y normalización SigLIP, y las acciones requieren desnormalización con el `dataset_statistics.json` incluido; omitirlo introduce errores de escala.
- Contexto: la longitud de contexto no se documenta; el tamaño máximo del prompt (incluido el estado discretizado) debe validarse empíricamente.
- Produc-Nov: no se documenta ningún pipeline de cuantización; el uso en GPU de consumo requiere trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/LoongForge/Loongforge-pi05-RoboTwin
- Repositorio LoongForge: https://github.com/baidu-baige/LoongForge
- Guía RoboTwin pi05: https://github.com/baidu-baige/LoongForge/blob/master/examples/pi05/RoboTwin/README.md
- Código de evaluación: https://github.com/baidu-baige/LoongForge/tree/master/examples/pi05/eval
- Benchmark RoboTwin: https://github.com/RoboTwin-Platform/RoboTwin
- Dataset: https://huggingface.co/datasets/lerobot/robotwin_unified
