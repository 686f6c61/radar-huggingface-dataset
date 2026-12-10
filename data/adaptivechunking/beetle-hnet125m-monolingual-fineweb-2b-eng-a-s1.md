# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-a-s1

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-eng-a-s1 es un modelo de lenguaje de 125 millones de parametros entrenado con una arquitectura H-Net (hierarchical network) a nivel de byte, desarrollado por el autor AdaptiveChunking dentro del proyecto de investigacion beetle-hnet. El modelo se ha entrenado sobre 2.000 millones de bytes del dataset FineWeb en ingles, con un total de 17.566 pasos de entrenamiento a razon de 32 secuencias de 2.048 bytes por paso (aproximadamente 1.150 millones de bytes procesados en el bucle de optimizacion reportado).

La caracteristica principal del modelo es el uso de dynamic chunking: en lugar de tokenizar con un vocabulario fijo, el modelo opera directamente sobre bytes y aprende a agruparlos en unidades de mayor nivel mediante un mecanismo de chunking dinamico. Esto elimina la dependencia de un tokenizador externo y permite, en teoria, un manejo mas robusto de idiomas y alfabetos diversos.

El modelo se publica con licencia Apache 2.0 y esta pensado como pieza de investigacion reproducible: el repositorio incluye ramas de checkpoints intermedios con estado completo del entrenador, ademas de sondas de frontera sobre FLORES+. No obstante, se trata de un modelo pequeno y de proposito experimental, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) a nivel de byte, con chunking dinamico |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento usa secuencias de 2.048 bytes |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Entrenamiento monolingue en ingles; datos multilingues de referencia en 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados, mapeados en `config.json["tied_weights"]`) |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura H-Net dentro del framework beetle-hnet, con `architecture=hnet` y `objective=ratio`. Opera sobre bytes en lugar de tokens: cada posicion de entrada es un byte y el modelo aprende a agrupar bytes en chunks de forma dinamica, con una estrategia de dechunking basada en EMA (`dechunk=ema`). El schedule de entrenamiento es `None` y la semilla es 1.

El entrenamiento se realizo durante 17.566 pasos con un batch de 32 secuencias de 2.048 bytes, sobre el dataset FineWeb en ingles (aproximadamente 2.000 millones de bytes). El modelo card no detalla si hubo fases de RLHF, DPO o ajuste por preferencias; el objetivo declarado es `ratio`, propio de la investigacion de chunking adaptativo. Los pesos estan atados (tied weights) y el repositorio almacena cada tensor atado una sola vez, con el mapeo de nombres en la configuracion. Se incluyen sondas de frontera sobre FLORES+ en la rama `main` al finalizar el entrenamiento.

## Capacidades

- Generacion de texto a nivel de byte en ingles, sin tokenizador externo.
- Modelado de secuencias con chunking dinamico aprendido.
- Capacidad de procesar texto byte a byte, lo que en principio cubre cualquier codificacion UTF-8 sin vocabulario fijo.
- Entrenamiento multilingue de referencia en 12 idiomas, aunque el modelo publicado es monolingue en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documentan capacidades especiales adicionales en la model card.

## Casos de uso

- Investigacion sobre tokenizacion sin vocabulario: el modelo sirve como banco de pruebas para estudiar como el chunking dinamico sustituye al tokenizador BPE y que efectos tiene en la calidad del modelado del lenguaje.
- Experimentos de reproducibilidad: el repositorio incluye checkpoints intermedios con estado completo del entrenador (`training_state/checkpoint.pt`), lo que permite reanudar o auditar el entrenamiento paso a paso en entornos de investigacion.
- Evaluacion de robustez ante alfabetos y codificaciones: al operar a nivel de byte, es util para analizar el comportamiento del modelo ante texto no latin, emojis o caracteres poco frecuentes sin artefactos de tokenizacion.
- Estudio de sondas de frontera: las sondas FLORES+ incluidas permiten medir la calidad de las fronteras de chunk aprendidas en tareas de traduccion y segmentacion.
- Prototipado educativo: un modelo de 125 M de parametros es adecuado para demostraciones docentes sobre arquitecturas H-Net y entrenamiento a nivel de byte en GPUs de consumo.
- Baseline en comparativas de arquitecturas: sirve como referencia ligera frente a transformers clasicos de tamano similar en estudios de eficiencia y calidad por byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la existencia de sondas de frontera sobre FLORES+ en la rama `main`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de tareas de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo para pesos (125 M de parametros x 4 bytes), mas activaciones y cache.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB para pesos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- El repositorio completo ocupa 19,0 GB debido a los checkpoints intermedios y al estado del entrenador, no por el tamano del modelo en si.
- Opciones de despliegue: el modelo se distribuye en safetensors para PyTorch; no se publican variantes GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-eng-a-s1 | 125 M | 2.048 bytes (entrenamiento) | H-Net byte-level con chunking dinamico | Apache 2.0 | Hugging Face (repo de investigacion) |
| GPT-2 small | 124 M | 1.024 tokens | Transformer decoder clasico | MIT | Ampliamente disponible |
| Pythia-160M | 160 M | 2.048 tokens | Transformer decoder clasico | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens | Transformer decoder clasico | Apache 2.0 | Hugging Face |

La comparativa es estructural: los tres modelos alternativos usan tokenizadores BPE y estan entrenados sobre volumenes de datos muy superiores (cientos de miles de millones de tokens), por lo que la comparacion de rendimiento no es directa. No se dispone de cifras de benchmarks del modelo beetle para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas de usuario final.
- Entrenamiento limitado: 2.000 millones de bytes de FineWeb en ingles es un volumen muy reducido frente a los estandares actuales, lo que se traduce en una calidad de generacion limitada y alta probabilidad de texto incoherente.
- Riesgo elevado de alucinacion y de generar contenido sin sentido, especialmente fuera de dominios vistos en FineWeb.
- Monolingue en ingles: aunque el entrenamiento de referencia incluye 12 idiomas, el modelo publicado solo se entrena en ingles; el rendimiento en otros idiomas no esta documentado.
- Sin datos publicados de sesgos: no se ha realizado una evaluacion de sesgos conocida.
- Sin soporte documentado de tool calling, agentes ni instrucciones: no es un modelo alineado para seguir instrucciones.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion.
- El repositorio incluye estado del entrenador y checkpoints intermedios, lo que infla el tamano (19 GB) y complica el despliegue si solo se necesitan los pesos finales.
- No se publican variantes cuantizadas, por lo que el despliegue eficiente requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-a-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Dataset FineWeb (referencia de entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Benchmark FLORES+ (sondas de frontera): https://github.com/facebookresearch/flores
