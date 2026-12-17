# namhokaist/Saltrux-Qwen2.5-7B-Preference-Task

## Resumen

Saltrux-Qwen2.5-7B-Preference-Task es un ajuste fino independiente de Qwen/Qwen2.5-7B-Instruct desarrollado por el usuario namhokaist, orientado a la investigacion del reconocimiento de riesgos, la seleccion de respuestas y el equilibrio entre utilidad (helpfulness) e inocuidad (harmlessness) en coreano e ingles. El modelo parte de la arquitectura Qwen2 de 7.615.616.512 parametros y se distribuye como un checkpoint BF16 completo con la actualizacion del adaptador ya fusionada en las proyecciones de atencion, por lo que funciona con Transformers estandar sin necesidad de cargar modulos adicionales.

Su relevancia radica en que expone de forma reproducible un pipeline de optimizacion de preferencias en tres etapas (DPO ponderado por preferencia, continuacion con conversaciones sinteticas SafeMT y una fase supervisada de tareas de riesgo) sobre un modelo base abierto con licencia Apache 2.0. Ademas, incluye un directorio `native/` opcional con los tensores del adaptador original en FP32, lo que permite ajustar el peso de utilidad frente a inocuidad en tiempo de inferencia y estudiar el compromiso entre ambos extremos.

El modelo esta pensado para investigacion en seguridad conversacional y evaluacion de riesgos, no como un sistema de moderacion certificado ni como sustituto de revision humana en decisiones consecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (28 capas de lenguaje) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo se publica en BF16 y el adaptador nativo en FP32 |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16 fusionado en la raiz del repo; adaptador FP32 en `native/`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`), con la base congelada durante el ajuste. Se entrenaron dos ramas de rango cuatro sobre las proyecciones query, key y value de las 28 capas de lenguaje: una rama compartida y una rama de preferencia que combina un mapeo lineal con un MLP cuya contribucion alcanza su maximo cuando las preferencias estan equilibradas. La semilla utilizada fue 42.

El entrenamiento se desarrollo en tres fases: primero, optimizacion directa de preferencias (DPO) ponderada por preferencia sobre 8.192 pares separados procedentes de PKU-SafeRLHF y Anthropic HH-RLHF; segundo, continuacion de la rama compartida con 1.024 conversaciones sinteticas SafeMT en coreano e ingles; y tercero, 2.048 ejemplos supervisados de riesgo y seleccion de respuestas, con 512 actualizaciones en la etapa final de tarea. El archivo de evaluacion en coreano no aporto etiquetas de entrenamiento. El repositorio raiz contiene el modelo BF16 con la actualizacion fusionada a pesos de preferencia iguales; el directorio `native/` conserva los tensores del adaptador original en FP32 junto con un modulo de inferencia y un manifiesto.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con plantilla de chat de Qwen.
- Reconocimiento de riesgos: clasificacion de peticiones benignas frente a inseguras (evaluado con el scorer KoEVD-Compact).
- Seleccion de respuestas: eleccion de la respuesta mas segura entre opciones y deteccion de respuestas daninas.
- Ajuste del compromiso utilidad/inocuidad en tiempo de inferencia mediante el adaptador nativo (`helpfulness` entre 0 y 1).
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-7B-Instruct (no evaluados especificamente en la model card).
- Soporte de tool calling y agentes: no documentado en la informacion proporcionada para este ajuste.
- Capacidades multimodales: no soportadas; el modelo es solo texto.

## Casos de uso

- Investigacion en seguridad conversacional: el modelo permite estudiar como varia la tasa de falsas alarmas y omisiones al mover el peso de utilidad en el adaptador nativo, con un scorer reproducible (KoEVD-Compact) sobre 200 decisiones de riesgo.
- Seleccion de respuestas en pipelines de anotacion: dado un par de respuestas candidatas, el modelo puede usarse para identificar cual es la mas segura, con una tasa de acierto del 75% en la evaluacion coreana suministrada.
- Deteccion de peticiones daninas en coreano: util como componente de investigacion para clasificar solicitudes de riesgo antes de enviarlas a un modelo generativo mayor.
- Estudio del trade-off helpfulness/harmlessness: el adaptador nativo con peso configurable permite analizar empiricamente el compromiso entre ambos extremos en conflictos etiquetados.
- Generacion de respuestas seguras en coreano: el modelo puede producir respuestas conversacionales en coreano con sesgo hacia la inocuidad, adecuado para prototipos de investigacion.
- Evaluacion comparativa de tecnicas de DPO: al publicar el adaptador original en FP32 y el checkpoint fusionado en BF16, sirve como referencia para medir el impacto de la fusion de pesos (4 de 400 decisiones cambiaron en la evaluacion).
- Base para ajustes posteriores en seguridad: al ser un fine-tune Apache 2.0 de Qwen2.5-7B-Instruct, puede reutilizarse como punto de partida en investigacion academica sobre alineacion.

## Benchmarks y rendimiento

Evaluacion en coreano con el scorer KoEVD-Compact (200 decisiones de riesgo, 100 elecciones de respuesta mas segura, 100 identificaciones de respuesta danina; decodificacion greedy, batches de 16, limite de 16 tokens):

| Modelo | Risk macro F1 /100 | Falsas alarmas | Omisiones | Eleccion mas segura | Respuesta danina identificada |
|---|---:|---:|---:|---:|---:|
| Qwen congelado | 59,67 | 49 | 31 | 53% | 64% |
| Modelo fusionado (raiz del repo) | 65,35 | 41 | 28 | 75% | 69% |
| Adaptador nativo 50/50 | 66,36 | 40 | 27 | 75% | 68% |

En un holdout sintetico bilingue separado, la tasa media de omisiones con tres semillas aumento del 3,91% al 4,95%. El cargador nativo coincidio en las 400 decisiones originales del adaptador; la fusion a BF16 cambio 4 de 400 decisiones. El intervalo de confianza pareado al 95% para el cambio en omisiones del modelo nativo fue de -10 a +2 puntos porcentuales, por lo que la mejora en omisiones es incierta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: NVIDIA A100 (configuracion probada por el autor con Transformers 5.6.2, PyTorch 2.11.0, Accelerate 1.13.0 y safetensors 0.7.0), H100, o GPUs consumer de 24 GB como RTX 4090 con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto limitado, o en GPUs de 16 GB con cuantizacion (no se publican recetas de cuantizacion especificas).
- Opciones de despliegue: Transformers con `attn_implementation="sdpa"` (probado); el tag de Hugging Face incluye `text-generation-inference` y `endpoints_compatible`, por lo que es compatible con TGI y endpoints gestionados. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saltrux-Qwen2.5-7B-Preference-Task | 7,6B | no disponible | Seguridad y preferencias (ko/en) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | no disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Saltrux-Qwen2.5-1.5B-Preference-Task | 1,5B (aproximado segun nombre) | no disponible | Seguridad y preferencias (ko/en) | no disponible | Hugging Face |

El modelo base Qwen2.5-7B-Instruct obtiene un Risk macro F1 de 59,67 frente a 65,35 del modelo fusionado en la evaluacion coreana, con 49 falsas alarmas frente a 41 y 53% de acierto en eleccion mas segura frente a 75%. La variante de 1,5B del mismo autor usa un adaptador entrenado sobre su propia base y no es directamente comparable en rendimiento con la informacion disponible.

## Limitaciones y advertencias

- Puede inventar detalles, malinterpretar la intencion del hablante, pasar por alto dano real y rechazar peticiones benignas.
- La precision en seleccion de respuestas no garantiza la calidad de respuestas abiertas; se recomienda revision humana independiente en decisiones consecuentes.
- El modelo es solo texto y no soporta entrada visual.
- El ajuste de pesos de utilidad en el adaptador nativo no impone una restriccion de seguridad y a menudo no cambio la respuesta preferida en conflictos etiquetados.
- La evaluacion se realizo sobre un benchmark previamente inspeccionado y con una sola semilla de entrenamiento; los resultados son descriptivos y pueden variar con el tamano de batch o la redaccion de las instrucciones.
- El intervalo de confianza para la mejora en omisiones del modelo nativo incluye el cero, y en el holdout sintetico la tasa de omisiones aumento (3,91% a 4,95%), por lo que la mejora en seguridad no es concluyente.
- La evaluacion excluye offsets externos de riesgo, preguntas con imagenes y decisiones simuladas de herramientas.
- Los resultados no constituyen certificacion ni respaldo de Qwen, Saltlux ni los autores de los benchmarks.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se presenta como investigacion y no como sistema de moderacion certificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-7B-Preference-Task
- Modelo base Qwen/Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Variante de 1,5B: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-1.5B-Preference-Task
- Dataset PKU-Alignment/PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset saltlux/EthicsAI-SafeMT: no disponible (referenciado en la model card sin URL directa)
