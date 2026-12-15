# dharandhamo/Forge-20M

## Resumen

Forge-20M es un modelo de lenguaje causal de tipo decoder-only con arquitectura GPT-2, desarrollado por Dhamodharan S (usuario dharandhamo) y entrenado completamente desde cero, sin pesos preentrenados ni ajuste fino de modelos existentes. Con 20,75 millones de parametros, implementa desde primeros principios mecanismos como atencion causal propia, embeddings posicionales aprendidos y weight tying, siguiendo la estela de nanoGPT de Andrej Karpathy.

El modelo se entrena en dos fases sobre el split `sample-10BT` de FineWeb-Edu, acumulando aproximadamente 628 millones de tokens en una unica GPU NVIDIA T4 (16 GB) en entorno Kaggle. Su proposito es educativo y de investigacion: demostrar el ciclo completo de entrenamiento de un transformer a pequena escala en hardware limitado.

Es relevante como artefacto didactico y de referencia para quienes quieren entender la dinamica de entrenamiento de LLMs con recursos minimos. No esta disenado para produccion: no tiene ajuste por instrucciones, no dispone de filtrado de seguridad y su fiabilidad factual es practicamente nula a este numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (atencion causal, embeddings posicionales aprendidos, weight tying) |
| Parametros totales | 20,75 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (block size) |
| Tipos de cuantizacion | no disponible (pesos en fp16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`, `ckpt_final_iter4931_valloss4.211.pt`); no se distribuye safetensors ni GGUF |

## Arquitectura y entrenamiento

Forge-20M es un transformer decoder-only de la familia GPT-2 con atencion causal propia, embeddings posicionales aprendidos y weight tying entre la capa de embedding y la proyeccion de salida. El tokenizador es el BPE byte-level de GPT-2 via `tiktoken`, con vocabulario de 50.304 tokens (con padding). La implementacion es una reescritura desde cero inspirada en nanoGPT, no un fork.

El entrenamiento se realizo en dos fases sobre una unica NVIDIA T4 de 16 GB: una primera fase de 100 millones de tokens (5.000 pasos, batch 32, acumulacion de gradiente 4, batch efectivo 128, block size 512, AdamW fused con LR pico 5e-4 y decaimiento coseno hasta 5e-5, warmup de 100 pasos, precision mixta fp16, ~94 minutos) y una segunda fase reanudada con 300 millones de tokens adicionales frescos y no solapados hasta el paso 4.931 (LR pico 3e-4, decaimiento a 2e-5, ~92 minutos). El total acumulado es de aproximadamente 628 millones de tokens de FineWeb-Edu, con clipping de gradiente a norma 1.0. No se aplico RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto por continuacion (modelo base de completado, no de chat).
- Produccion de texto gramaticalmente coherente y fluido en ingles para completados cortos.
- Capacidad limitada de modelado de estilo y registro propio del corpus FineWeb-Edu (texto educativo en ingles).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- No esta ajustado para seguir instrucciones ni para responder preguntas.

## Casos de uso

- Docencia sobre transformers desde cero: el modelo sirve como ejemplo ejecutable para explicar atencion causal, weight tying, embeddings posicionales y el bucle de entrenamiento completo en un curso o taller.
- Estudio de dinamicas de entrenamiento en hardware limitado: permite reproducir experimentos sobre LR, acumulacion de gradiente o precision mixta en una T4 sin necesidad de infraestructura mayor.
- Investigacion sobre escalado a pequena escala: util para analizar como evoluciona la perplejidad y la coherencia con el numero de tokens vistos (100M frente a 628M).
- Prototipado de pipelines de generacion: sirve para validar codigo de inferencia (sampling con temperatura, top-k y repetition penalty) antes de migrar a modelos mayores.
- Experimentos de tokenizacion: al usar el BPE de GPT-2 con vocabulario de 50.304, permite comparar efectos de tokenizacion en modelos pequenos.
- Generacion de texto de relleno en demos y pruebas de interfaz: util como modelo de juguete para validar integraciones de UI sin coste de GPU.
- Analisis de sesgos del corpus FineWeb-Edu: al entrenarse exclusivamente sobre ese dataset, puede usarse para estudiar que sesgos y estilos se heredan de un corpus educativo web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion del checkpoint final: 4,211 en el paso 4.931.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en fp16 (20,75 M de parametros, ~41 MB de pesos), mas el overhead de contexto y activaciones, que es minimo con block size 512.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el entrenamiento se realizo en una NVIDIA T4 de 16 GB.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria; tambien en CPU.
- Opciones de despliegue: inferencia en PyTorch puro (el autor proporciona el script de generacion); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos en GGUF.
- Latencia y throughput estimados: no disponibles; con 20,75 M de parametros y 512 tokens de contexto se espera una generacion muy rapida en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Forge-20M | 20,75 M | 512 | MIT | Entrenado desde cero en ~628M tokens de FineWeb-Edu; solo ingles; base, sin ajuste por instrucciones |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia de la familia; preentrenado a mayor escala, ampliamente soportado en herramientas |
| nanoGPT (checkpoints de ejemplo) | ~10-124 M | 256-1.024 | MIT | Implementacion de referencia de Karpathy; Forge-20M es una reimplementacion desde cero |
| Modelos tipo TinyStories | ~1-33 M | variable | variable | Enfoque similar de entrenamiento desde cero en pequena escala, pero orientados a texto narrativo sintetico |

Los datos de rendimiento comparativo no estan disponibles porque Forge-20M no publica benchmarks.

## Limitaciones y advertencias

- Fiabilidad factual nula: con 20,75 M de parametros no hay capacidad para almacenar conocimiento; cualquier afirmacion factual debe considerarse fabricada salvo verificacion independiente.
- Coherencia limitada: el propio autor indica que la coherencia se degrada notablemente despues de 4-6 frases de generacion.
- Modelo base sin ajuste por instrucciones: no responde preguntas ni sigue ordenes; solo continua texto en el estilo del corpus.
- Sin filtrado de seguridad ni RLHF: las salidas son completados crudos sin moderacion.
- Sesgos heredados de FineWeb-Edu: al entrenarse exclusivamente en contenido web educativo en ingles, refleja los sesgos y el estilo de ese corpus.
- Solo ingles: no hay soporte multilingue.
- Contexto corto de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No apto para produccion ni para aplicaciones medicas, legales, financieras o criticas para la seguridad.
- No apto para razonamiento multi-paso.
- Licencia MIT: permite uso comercial y modificaciones, pero el modelo no ofrece garantias de calidad ni de idoneidad.

## Enlaces

- Hugging Face: https://huggingface.co/dharandhamo/Forge-20M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- nanoGPT (referencia arquitectonica): https://github.com/karpathy/nanoGPT
