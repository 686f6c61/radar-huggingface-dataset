# iclropen/evidence-audit-qwen7b-iougrpo-2fps-s1

## Resumen

`evidence-audit-qwen7b-iougrpo-2fps-s1` es un adaptador LoRA de PEFT para el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el autor `iclropen` en el marco del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). El adaptador esta especializado en video temporal grounding, es decir, localizar en el tiempo el intervalo de un video que responde a una pregunta o consulta textual, concretamente sobre el conjunto de datos Charades-STA.

El checkpoint se entrena con GRPO (aprendizaje por refuerzo con optimizacion de politica proximal de grupo) usando una recompensa basada en el IoU temporal, a 2 fps y sobre 2.400 pares de entrenamiento, con 600 pasos de optimizacion y semilla 1. El repositorio incluye tanto el adaptador final como un checkpoint intermedio en `checkpoints/step-300/`. El tamano total del repositorio es de 0,4 GB, coherente con un adaptador LoRA de rango 16 sobre el modelo base de 7.000 millones de parametros.

Su relevancia reside en que aborda un problema concreto de evaluacion en video-temporal grounding: la precision en la localizacion temporal no garantiza que el modelo dependa realmente de la evidencia visual. El adaptador se libera junto con el codigo, los datos y los scripts de auditoria para reproducir los resultados del articulo. El idioma de entrenamiento y evaluacion es el ingles, si bien el modelo base soporta multiples idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct; el modelo base es un modelo de lenguaje multimodal con vision (transformer) |
| Parametros totales | 7.000 millones en el modelo base; el adaptador LoRA es de rango 16 (alpha 32) y el repositorio ocupa 0,4 GB |
| Parametros activos | no disponible (no es un modelo de mezcla de expertos) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el ejemplo de uso emplea `torch.bfloat16` |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5-VL-7B-Instruct es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal con torre de vision y modelo de lenguaje transformer. El adaptador LoRA de rango 16, alpha 32 y dropout 0,05 se aplica sobre las proyecciones q/k/v/o y gate/up/down. Segun la model card, en los entrenamientos realizados con `transformers` 4.51 y gradient checkpointing los pesos LoRA de la torre de vision no recibieron gradiente y quedaron a cero, de modo que el adaptador modifica unicamente el modelo de lenguaje.

El entrenamiento emplea GRPO con una recompensa de IoU temporal, a 2 fps y con un maximo de 768 fotogramas de video por muestra. Se usan 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 600 pasos de optimizacion, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, coeficiente KL de 0,04 y tasa de aprendizaje de 1e-5, con semilla 1. El prompt utilizado es la plantilla `timer1_default`. No se indica en la informacion disponible el numero de tokens de entrenamiento ni el uso de fases adicionales de RLHF o DPO sobre este adaptador.

## Capacidades

- Video temporal grounding: localizacion del intervalo temporal de un video que responde a una consulta textual, entrenado y evaluado sobre Charades-STA.
- Razonamiento sobre contenido visual en video a 2 fps, con hasta 768 fotogramas por entrada.
- Generacion de respuestas condicionadas a la evidencia visual del video, en el marco del analisis de dependencia de evidencia del articulo.
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct en el modelo de lenguaje (generacion de texto, razonamiento, compresion multimodal), aunque el adaptador no modifica la torre de vision.
- Soporte multilingue y de tool calling potencialmente disponible via el modelo base, no verificable a partir de la informacion proporcionada para este adaptador.
- No se documentan en la informacion disponible capacidades de agentes, modo thinking, audio u otras.

## Casos de uso

- Localizacion de eventos en video de corta duracion: el adaptador esta entrenado para mapear consultas textuales a intervalos temporales en videos de Charades-STA, adecuado para prototipos de busqueda y recuperacion temporal de momentos concretos.
- Auditoria de dependencia de evidencia: el articulo y el adaptador sirven para evaluar si un modelo responde correctamente basandose en el video o por sesgo aprendido, util en investigacion sobre robustez de modelos multimodales.
- Linea base para comparativas en investigacion de video-temporal grounding: el checkpoint intermedio `step-300` y el final permiten estudiar el efecto del entrenamiento con recompensa de IoU temporal.
- Generacion de anotaciones temporales en pipelines de anotacion asistida: el modelo puede proponer intervalos candidatos sobre videos etiquetados con Charades-STA para revision humana.
- Investigacion sobre refuerzo con recompensas de IoU: el adaptador sirve como referencia reproducible de GRPO con recompensa continua en tareas de localizacion.
- Evaluacion de modelos base Qwen2.5-VL en tareas de grounding: el adaptador permite comparar el rendimiento del modelo base frente a una version afinada por RL en condiciones controladas (2 fps, 768 fotogramas, misma plantilla de prompt).
- Desarrollo de demos reproducibles de grounding temporal: al ser un LoRA de 0,4 GB sobre un modelo de 7B, se puede cargar sobre el modelo base en entornos con `transformers` 4.51 y `peft` 0.20 para pruebas academicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que este adaptador aparece en la Tabla 23 (Apéndice F) del articulo, con una fila para el checkpoint de paso 300, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El ejemplo oficial usa `torch.bfloat16` con `device_map="auto"`; para un modelo base de 7.000 millones de parametros en bf16 se requiere tipicamente alrededor de 14-16 GB de VRAM solo para los pesos, mas memoria para activaciones y video.
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano del modelo base (7B) en bf16, son adecuadas GPU con 16-24 GB de VRAM o superiores (por ejemplo, A100, H100 o RTX 4090) y, con cuantizacion, GPU de consumo con 8-12 GB.
- Cabe en consumer GPU: si, previsiblemente en GPU de 16-24 GB en bf16; con cuantizacion del modelo base, en GPU con 8-12 GB. No se especifican configuraciones concretas en la informacion disponible.
- Opciones de despliegue: via `transformers==4.51.3` y `peft==0.20.0` con `Qwen2_5_VLForConditionalGeneration` y `PeftModel`, segun el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota importante de versionado: los adaptadores guardados con `transformers` 4.51 y 5 usan nombres de modulo distintos; cargar uno con la version equivocada no lanza error pero deja los pesos LoRA sin usar. El repositorio de codigo incluye `tools/check_lora_keys.py` para verificar la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iclropen/evidence-audit-qwen7b-iougrpo-2fps-s1` | Adaptador LoRA sobre base de 7B | no disponible | No publicado en la informacion disponible | Apache 2.0 | Hugging Face, 20 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct (modelo base) | 7B | no disponible en la informacion | Referencia del articulo | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros adaptadores Charades-STA del mismo proyecto (`huggingface.co/jinzijie-bupt`) | no disponible | no disponible | No disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento numerico con alternativas como InternVideo2, VideoLLaMA o modelos de grounding especificos, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Se trata de un adaptador LoRA de investigacion con 20 descargas y sin feedback de la comunidad; no es un modelo listo para produccion.
- La torre de vision no fue actualizada (pesos LoRA a cero por el gradient checkpointing), por lo que el adaptador no modifica la representacion visual del modelo base.
- Versionado critico: el adaptador requiere `transformers` 4.51 (probado con 4.51.3) y `peft` 0.20. Otras versiones pueden dejar las LoRA sin efecto sin lanzar error.
- Entrenado exclusivamente sobre Charades-STA (2.400 pares, sentencias en ingles, videos cortos); su generalizacion a otros dominios o idiomas no esta documentada.
- La evaluacion se realiza a 2 fps con un maximo de 768 fotogramas; su comportamiento fuera de esas condiciones (otras tasas de muestreo, videos mas largos) no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion ni pruebas de robustez fuera del escenario de evaluacion del articulo.
- Licencia Apache 2.0 declarada, pero sin documentacion adicional sobre atribucion o condiciones de uso derivadas del modelo base.
- La evaluacion corresponde a un checkpoint de un trabajo bajo revision en ICLR 2027; los resultados publicados pueden cambiar con la version final del articulo.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/iclropen/evidence-audit-qwen7b-iougrpo-2fps-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Repositorio de codigo en HF: https://huggingface.co/iclropen/evidence-audit-code
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
