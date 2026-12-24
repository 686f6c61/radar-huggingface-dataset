# BonanDing/W4Mem

## Resumen

W⁴Mem es un modelo de memoria para world models de video de largo horizonte desarrollado por investigadores de la Universidad Mohamed bin Zayed de Inteligencia Artificial (MBZUAI), la Universidad de Florida Central y la Universidad de Linköping. Se trata de una extensión del modelo Oasis-500M, un DiT espaciotemporal de 500 millones de parámetros especializado en generar vídeo a partir de acciones en entornos Minecraft, al que se le añade un lector de memoria unificado en cada bloque del transformer.

El problema que resuelve es la degradación de la coherencia temporal en la generación de vídeo de largo horizonte: los world models de tipo difusión tienden a olvidar detalles del entorno observado a medida que avanzan los fotogramas. W⁴Mem introduce mecanismos de relevancia, fiabilidad y temporización para recuperar información de hasta 600 fotogramas observados y generar 500 fotogramas adicionales coherentes con ellos.

El checkpoint publicado (`w4mem_minecraft.safetensors`, 3,6 GB) se entrenó sobre el WorldMem Minecraft dataset y se acompaña de latentes de test en un dataset independiente de Hugging Face. Su relevancia actual radica en que demuestra que es posible extender la memoria de un DiT de vídeo sin aumentar el número de parámetros, un enfoque aplicable a otros dominios de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT espaciotemporal (Oasis-500M) con lector de memoria unificado en cada bloque |
| Parametros totales | 500 millones (base Oasis-500M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 600 fotogramas observados como memoria y 500 fotogramas generados |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | S-Lab License 1.0 (uso no comercial) |
| Formato de pesos | safetensors (`w4mem_minecraft.safetensors`) |

## Arquitectura y entrenamiento

W⁴Mem parte del DiT espaciotemporal Oasis-500M, un transformer de difusión con 500 millones de parámetros que genera fotogramas de Minecraft condicionados por acciones. La innovación principal consiste en incorporar un lector de memoria unificado en todos los bloques del transformer que selecciona, pondera y fusiona información de fotogramas pasados según tres criterios: relevancia, fiabilidad y temporización. Esto permite extender la ventana de memoria efectiva sin incrementar el número de parámetros del modelo.

El entrenamiento se realizó sobre el WorldMem Minecraft dataset. Los detalles concretos sobre número de tokens, composición del dataset, uso de RLHF o DPO y posibles técnicas de decodificación especulativa no están disponibles en la información proporcionada. El checkpoint se publica junto con el modelo base Oasis-500M (`Etched/oasis-500m`) y requiere descargar ambos ficheros para la inferencia.

## Capacidades

- Generación de vídeo condicionada por acciones en el dominio Minecraft con horizonte largo.
- Memoria retrospectiva sobre hasta 600 fotogramas observados para mantener coherencia del entorno.
- Generación de 500 fotogramas nuevos por clip en la evaluación publicada.
- Modelado de world model: predicción del siguiente estado visual dado un historial y acciones.
- No dispone de capacidades de texto, código, tool calling ni agentes (es un modelo de vídeo).
- No se declaran capacidades multilingües ni de visión general fuera del dominio Minecraft.

## Casos de uso

- Evaluación de world models en entornos de simulación: usar W⁴Mem como referencia para medir la coherencia temporal de generadores de vídeo en Minecraft a 1.100 fotogramas por clip.
- Investigación en memoria de largo horizonte para difusión: analizar el efecto del lector de memoria unificado comparándolo con Oasis-500M sin memoria extendida.
- Generación de datos sintéticos de entornos Minecraft: producir secuencias coherentes de 500 fotogramas para entrenamiento de agentes o modelos de control.
- Prototipado de simuladores de entorno para RL: integrar el modelo como generador de transiciones visuales en un bucle de agente dentro de Minecraft.
- Reproducibilidad de benchmarks: ejecutar los scripts de inferencia publicados con los latentes de test para reproducir las métricas MSE, PSNR, LPIPS y FID reportadas.
- Estudio de mecanismos de atención con memoria externa: reutilizar el lector de memoria en otros dominios de vídeo mediante ajuste fino, sujeto a la licencia no comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los primeros 50 clips de test (600 fotogramas observados + 500 generados):

| Metrica | Valor |
|---|---|
| MSE | 0.0409 |
| PSNR | 21.28 |
| LPIPS | 0.296 |
| FID | 11.67 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks estándar, al tratarse de un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 3,6 GB y el modelo base Oasis-500M debe descargarse aparte (tamaño no indicado).
- GPU recomendadas: no disponible. Por el tamaño del modelo (500M parámetros), cabe previsiblemente en GPUs de consumo con 16-24 GB, aunque no se documenta.
- Cabe en GPU de consumo: probablemente en RTX 4090 y similares; no confirmado en la model card.
- Opciones de despliegue: scripts de inferencia propios (`scripts/infer.sh`) usando `hf download` para obtener los checkpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| W⁴Mem (este) | 500M (base Oasis-500M) | 600 obs + 500 gen | MSE 0.0409, PSNR 21.28, LPIPS 0.296, FID 11.67 | S-Lab 1.0 (no comercial) | Hugging Face, código en GitHub |
| Oasis-500M | 500M | No disponible | No disponible | No disponible | Hugging Face (`Etched/oasis-500m`) |
| Otros DiT de vídeo (p. ej. clase Oasis) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para hacer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Licencia S-Lab 1.0: restringe el uso a fines no comerciales; revisar `LICENSE.md` antes de cualquier aplicación en producción.
- Modelo específico del dominio Minecraft: no se ha demostrado generalización a otros entornos de vídeo.
- No se documentan sesgos ni riesgos de alucinación, pero al ser un generador de vídeo los fotogramas generados pueden divergir del estado real si la memoria falla.
- Requiere el modelo base Oasis-500M para ejecutarse; el checkpoint W⁴Mem no es autónomo.
- El pipeline en Hugging Face no está definido, por lo que la carga automática con `transformers` puede no funcionar.
- Fecha de creación muy reciente (diciembre de 2026) y 0 descargas: ecosistema y soporte comunitario mínimos.
- No se especifican requisitos de hardware ni guías de cuantización, lo que dificulta el despliegue en GPUs limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BonanDing/W4Mem
- Paper (arXiv): https://arxiv.org/abs/2612.35621
- Código en GitHub: https://github.com/TLDBN/W4Mem
- Página del proyecto: https://tldbn.github.io/W4Mem-page/
- Dataset de latentes de test: https://huggingface.co/datasets/BonanDing/W4Mem-minecraft-latents
- Dataset de entrenamiento WorldMem Minecraft: https://huggingface.co/datasets/zeqixiao/worldmem_minecraft_dataset
- Modelo base Oasis-500M: https://huggingface.co/Etched/oasis-500m
