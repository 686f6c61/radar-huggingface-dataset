# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-a-s2

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-zho-a-s2` es un modelo de lenguaje de 125 millones de parametros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de un modelo con arquitectura H-Net y tokenizacion a nivel de byte con chunking dinamico, entrenado sobre 2.000 millones de bytes del corpus FineWeb-2 en un regimen monolingue centrado en chino (`zho`), aunque el entrenamiento incluye 12 idiomas. El modelo resuelve el problema de la segmentacion dinamica de secuencias a nivel de byte, una alternativa a los tokenizadores BPE que evita el sesgo de vocabulario y permite procesar cualquier byte sin tokens fuera de vocabulario.

El modelo se distribuye como un repositorio de 23 GB con multiples ramas `step-N` que contienen checkpoints intermedios segun una planificacion log2, junto con el estado completo del entrenador para reanudacion. Es relevante ahora porque representa una linea de investigacion activa sobre tokenizacion libre de vocabulario y arquitecturas hibridas H-Net, y porque el proyecto beetle-hnet publica el codigo de entrenamiento de forma abierta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet) con chunking dinamico a nivel de byte |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 12 idiomas en entrenamiento: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my (monolingue zho) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien checkpoint.pt para reanudacion) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura H-Net del proyecto beetle-hnet, una variante de transformer con mecanismo de chunking dinamico a nivel de byte. En lugar de un tokenizador BPE fijo, el modelo agrupa bytes en chunks de forma adaptativa durante el entrenamiento, con un objetivo de ratio (`objective=ratio`), un schedule de dechunking basado en media exponencial movil (`dechunk=ema`) y sin schedule de fase (`schedule=None`). Esta combinacion permite que el modelo aprenda a segmentar secuencias sin un vocabulario predefinido.

El entrenamiento se ejecuto durante 15.804 pasos con batch de 32 secuencias de 2.048 bytes, lo que equivale a aproximadamente 1.000 millones de bytes procesados por paso en total (2.000 millones de bytes del corpus FineWeb-2). La semilla utilizada es la 2. El modelo es monolingue en chino (`zho`) dentro de un regimen multilingue que incluye 12 idiomas, y se entrenó sobre el corpus FineWeb-2. No se dispone de informacion sobre el uso de RLHF, DPO ni datos de preferencia.

## Capacidades

- Generacion de texto a nivel de byte sin tokenizador externo, lo que elimina tokens fuera de vocabulario.
- Procesamiento de texto en chino como idioma principal, con exposicion a otros 11 idiomas durante el entrenamiento.
- Segmentacion adaptativa de secuencias mediante chunking dinamico.
- Capacidad de reanudacion del entrenamiento gracias a los checkpoints completos del estado del entrenador.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo think.

## Casos de uso

- Investigacion en tokenizacion libre de vocabulario: el modelo sirve como base para experimentar con chunking dinamico a nivel de byte en lugar de BPE, permitiendo comparar calidad de representacion y eficiencia en corpus multilingues.
- Procesamiento de texto chino sin tokenizador: al operar sobre bytes, puede procesar texto chino, mezclas de idiomas y caracteres raros sin riesgo de tokens desconocidos, util en pipelines de datos sucios o dominios especializados.
- Reanudacion y ajuste fino de experimentos: los checkpoints `step-N` con estado completo del entrenador permiten retomar el entrenamiento desde cualquier fase intermedia, util para estudios de escalado o ablaciones.
- Evaluacion de arquitecturas H-Net: el modelo sirve como referencia para medir el rendimiento de H-Net frente a transformers estandar en tareas de modelado de lenguaje a nivel de byte.
- Generacion de texto en escenarios de bajo recurso computacional: con 125 millones de parametros, el modelo puede ejecutarse en GPUs consumer para prototipos de generacion de texto en chino.
- Estudio de sesgos de tokenizacion: al no usar vocabulario fijo, permite analizar como afecta la segmentacion adaptativa a la representacion de idiomas minoritarios incluidos en el entrenamiento (tamil, birmano, tailandes, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 125 millones de parametros, en precision completa (fp32) ocuparia aproximadamente 500 MB de pesos, y en fp16 unos 250 MB, mas el estado de activaciones para secuencias de 2.048 bytes.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPUs consumer como RTX 3090 o RTX 4090, y con GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por el tamano de parametros (125M), aunque no se especifican requisitos de memoria de activaciones.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El script de carga usa `huggingface_hub` y `torch.load`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-zho-a-s2 | 125M | no disponible (entrenado con 2048 bytes) | Apache 2.0 | Hugging Face |
| Modelos BPE de 125M (p. ej. GPT-2 small) | 124M | 1024 tokens | MIT / Apache 2.0 | Hugging Face |
| Modelos byte-level de ~125M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Al entrenarse sobre FineWeb-2 en chino, puede heredar sesgos del corpus web.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de 125M entrenado con 2.000 millones de bytes, la calidad generativa puede ser limitada.
- Limitaciones de contexto o idioma: el modelo se entrena con secuencias de 2.048 bytes, lo que limita el contexto efectivo; el regimen es monolingue en chino, por lo que el rendimiento en los otros 11 idiomas puede ser marginal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con 23 GB de repo que incluyen checkpoints intermedios.
- Caveats para produccion: no se proporcionan benchmarks, no hay informacion sobre cuantizacion ni sobre soporte de herramientas de despliegue estandar; el modelo parece orientado a investigacion mas que a produccion. El repositorio incluye estado del entrenador (`checkpoint.pt`) que no es necesario para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-a-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
