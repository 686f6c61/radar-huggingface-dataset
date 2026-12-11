# KyujinL/pnpid-calvin-abc-flower

## Resumen

PnPID FLOWER CALVIN ABC→D es una colección de checkpoints de un modelo de vision-language-action (VLA) para robótica, publicada por el usuario KyujinL en Hugging Face. Los checkpoints parten del modelo preentrenado `mbreuss/flower_vla_pret` (concretamente de `360000_model_weights.pt`) y se ajustan finamente sobre el benchmark CALVIN en su partición ABC→D, es decir, entrenamiento con las tareas A, B y C y evaluación sobre la tarea D no vista. El objetivo del autor es comparar variantes de entrenamiento auxiliar: un baseline vanilla con rectified flow y varias alternativas que añaden una pérdida auxiliar de estado, de behavior cloning o de dinámica inversa, con distintos pesos.

El modelo se apoya en el backbone visual `microsoft/Florence-2-large` como codificador de imagen y en un decodificador de flujo rectificado para generar trayectorias de acción. La relevancia de esta publicación es metodológica más que de producto: ofrece seis variantes entrenadas bajo el mismo presupuesto (40 000 pasos, 4 GPUs, batch global 32, semilla 242) para aislar el efecto de la función de pérdida auxiliar en el rendimiento de manipulación robótica.

No se trata de un modelo de lenguaje generalista ni de un chatbot: es un artefacto de investigación con pesos en formato `.ckpt` de PyTorch Lightning, sin cuantizaciones publicadas ni pipeline de inferencia estándar de Hugging Face más allá de la etiqueta `robotics`. El repositorio ocupa 57,3 GB y no declara licencia, idiomas ni descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en Florence-2-large como encoder visual y decodificador de flujo rectificado (rectified flow) |
| Parametros totales | no disponible (depende del backbone Florence-2-large; el autor no publica el recuento) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en precisión de entrenamiento bf16-mixed) |
| Idiomas soportados | no disponible (las instrucciones de CALVIN están en inglés) |
| Licencia | no disponible |
| Formato de pesos | `.ckpt` (checkpoint de PyTorch Lightning sin `optimizer_states`), con pesos del modelo y pesos EMA en `callbacks.EMA.ema_weights`; configuración Hydra en `.hydra/` |

## Arquitectura y entrenamiento

La arquitectura es un VLA que combina un codificador visual-language (`microsoft/Florence-2-large`, cargado con `trust_remote_code`, revisión `21a599d`) con un decodificador de acciones entrenado mediante rectified flow, una variante de modelos de difusión con trayectorias rectas que permite muestrear en pocos pasos (la evaluación usa `num_sampling_steps=4` y `multistep=10`). El punto de partida es el checkpoint preentrenado `mbreuss/flower_vla_pret` (`360000_model_weights.pt`), sobre el que se aplica un fine-tuning supervisado en CALVIN ABC→D.

El entrenamiento es idéntico en las seis variantes salvo por la función de pérdida y el desglose de batch: 4 GPUs, batch global 32, 40 000 pasos de optimizador (40 épocas × 1000 pasos), AdamW con learning rate 2e-5, decaimiento EMA 0.999, precisión mixta bf16 y semilla 242. La pérdida base es `L_FM` (flujo rectificado); las variantes auxiliares añaden `α · L_aux` con `α` de 0,15, 0,3 o 0,6, y `L_aux` puede ser diferencia de estado (`state_diff`), behavior cloning (`bc`) o dinámica inversa (por defecto, `ours`). El batch por GPU y la acumulación de gradientes varían entre variantes (4×2, 2×4 u 8×1) manteniendo el mismo batch efectivo. No se ejecutó evaluación con rollouts durante el entrenamiento; el autor indica explícitamente que los checkpoints deben evaluarse offline.

## Capacidades

- Generación de trayectorias de acción robótica a partir de observaciones visuales e instrucciones en lenguaje natural, en el entorno de manipulación de CALVIN.
- Ejecución de tareas de manipulación de horizonte largo (hasta 360 pasos por episodio en la configuración de evaluación).
- Condicionamiento por instrucciones de lenguaje: el pipeline lee `validation/lang_annotations/embeddings.npy`, por lo que acepta anotaciones lingüísticas precomputadas.
- Muestreo eficiente mediante rectified flow con 4 pasos de muestreo y 10 pasos multistep.
- Comparación controlada de objetivos auxiliares: las seis variantes permiten estudiar el efecto de `state_diff`, `bc` e dinámica inversa con distintos pesos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de audio o visión general más allá del encoder Florence-2.
- Capacidades multilingües: no disponibles; el benchmark CALVIN está en inglés.

## Casos de uso

- Investigación en aprendizaje por imitación para robótica: usar las seis variantes como ablación controlada del efecto de la pérdida auxiliar (estado, BC, dinámica inversa) sobre el éxito en CALVIN D, manteniendo constante el resto del setup.
- Reproducción de experimentos de VLA: el repositorio incluye la configuración Hydra de cada run (`.hydra/config.yaml`, `hydra.yaml`, `overrides.yaml`), lo que permite reentrenar o auditar exactamente las condiciones de cada variante.
- Evaluación offline de políticas de manipulación: el script `flower/evaluation/flower_evaluate.py` permite lanzar 1000 secuencias de 360 pasos con 4 pasos de muestreo para medir tasas de éxito por tarea.
- Estudio de decodificadores de flujo rectificado en robótica: la configuración con `num_sampling_steps=4` y `multistep=10` sirve para analizar el compromiso entre calidad de trayectoria y coste de muestreo.
- Base para fine-tuning en dominios propios: al partir de `mbreuss/flower_vla_pret`, los checkpoints pueden reutilizarse como inicialización para otros datasets de manipulación con instrucciones en lenguaje.
- Docencia y divulgación: el layout por variante, semilla y paso (`<variant>/seed<N>/step<K>k/`) facilita explicar cómo se estructura un experimento de VLA reproducible con pesos EMA y checkpoints de Lightning.
- Análisis de estabilidad de entrenamiento: comparar `ours` (entrenado en otro servidor y con un commit previo) frente a las variantes con commit `4f539b6` permite estudiar la sensibilidad a cambios menores en el código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito en CALVIN D ni métricas de ningún otro benchmark, y el autor indica que no se ejecutó evaluación con rollouts durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el backbone Florence-2-large y el decodificador de flujo requieren al menos una GPU con memoria suficiente para cargar ambos módulos, pero no se publica una cifra.
- GPU recomendadas: el entrenamiento se realizó con 4 GPUs (modelo no especificado); la evaluación se lanza con `CUDA_VISIBLE_DEVICES=0`, es decir, una sola GPU.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (57,3 GB) sugiere que el conjunto completo de checkpoints no cabe en una GPU de consumo, aunque un único checkpoint podría ser viable según el recuento de parámetros, que no se publica.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; el único camino documentado es el script `flower/evaluation/flower_evaluate.py` del repositorio PnPID_flower, con `calvin_env` inicializado y el dataset CALVIN `task_ABC_D`.
- Dependencias de software: torch 2.2.2, pytorch-lightning 2.0.8, transformers 4.49.0, hydra-core 1.1.1.
- Latencia y throughput: no disponibles; solo se documenta la configuración de muestreo (4 pasos, multistep 10) y el número de secuencias de evaluación (1000 secuencias de 360 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PnPID FLOWER CALVIN ABC→D (este) | no disponible | no disponible | sin resultados publicados en CALVIN D | no disponible | Hugging Face, pesos `.ckpt` |
| `mbreuss/flower_vla_pret` | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| `microsoft/Florence-2-large` | no disponible | no disponible | no disponible | no disponible | Hugging Face (backbone visual) |

No se dispone de datos de rendimiento ni de especificaciones suficientes para establecer una comparación cuantitativa con otras políticas VLA del ecosistema CALVIN (por ejemplo, variantes de RT-2, OpenVLA o Diffusion Policy); la información proporcionada no incluye métricas ni recuentos de parámetros de este modelo.

## Limitaciones y advertencias

- No hay licencia declarada: el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- Los checkpoints están pensados para evaluación offline; no se validaron con rollouts durante el entrenamiento.
- El modelo está especializado en CALVIN ABC→D; no es un modelo de lenguaje general ni un asistente conversacional.
- No se publican recuentos de parámetros, contexto, idiomas ni cuantizaciones, lo que dificulta estimar requisitos de despliegue.
- El checkpoint `ours` se entrenó en otro servidor y con un commit previo (`6e95f9b` más cambios sin commitear), mientras que las demás variantes usan `4f539b6`; esto introduce una fuente de variabilidad no controlada en la comparación.
- La variante `vanilla` también se lanzó con cambios sin commitear, lo que reduce la reproducibilidad exacta de esa run.
- La evaluación requiere dependencias antiguas y específicas (torch 2.2.2, pytorch-lightning 2.0.8, transformers 4.49.0, hydra-core 1.1.1) y la carga de Florence-2 con `trust_remote_code`, lo que implica ejecutar código remoto.
- El repositorio ocupa 57,3 GB y no incluye pesos en safetensors ni GGUF, lo que complica su integración en stacks de inferencia estándar.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de una política de acción, el fallo se manifiesta como trayectorias incorrectas o tareas no completadas, no como texto inventado.

## Enlaces

- Hugging Face: https://huggingface.co/KyujinL/pnpid-calvin-abc-flower
- Modelo base: https://huggingface.co/mbreuss/flower_vla_pret
- Backbone visual: https://huggingface.co/microsoft/Florence-2-large
- Repositorio de código PnPID_flower: no disponible como enlace en la información proporcionada
- Dataset CALVIN: no disponible como enlace en la información proporcionada
- Paper o blog del método: no disponible en la información proporcionada
