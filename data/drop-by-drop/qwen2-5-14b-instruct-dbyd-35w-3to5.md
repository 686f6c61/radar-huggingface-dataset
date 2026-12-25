# Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-14B-Instruct-DbyD-35W-3to5 es una version cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por el usuario Drop-by-Drop. Su particularidad es que implementa una cuantizacion de precision variable (any-precision) mediante codebooks aditivos: un unico checkpoint puede ejecutarse a 3, 4 o 5 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recargar ni recuantizar el modelo.

El checkpoint ocupa 11,4 GB en el Hub y declara 9.823.253.504 parametros en los metadatos. Esta pensado para desarrolladores que necesitan desplegar un modelo conversacional de 14B en GPUs con memoria limitada y ajustar dinamicamente el compromiso entre calidad y huella de memoria segun la carga.

La relevancia actual radica en que el metodo (Drop-by-Drop) viene acompanado de un paper aceptado en ICLR 2027 (arXiv:2606.12876), lo que aporta una base metodologica publicada frente a cuantizaciones ad hoc. La licencia Apache 2.0, heredada del modelo base, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion aditiva any-precision |
| Parametros totales | 9.823.253.504 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5 soporta hasta 128K, pero no se confirma aqui) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (un solo checkpoint, conmutables) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre el se aplica el metodo Drop-by-Drop, que representa los pesos con 5 codebooks aditivos de codigos de 8 bits, agrupando los pesos en grupos de 8. Antes de cuantizar se aplica una rotacion Block-Hadamard (bloque de 256 con signos aleatorios) para reducir valores atipicos y mejorar la distribucion de los pesos.

La calibracion se realiza unicamente capa a capa (layer-wise), sin fine-tuning end-to-end, usando el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens). La innovacion clave es la estructura de prefijos: los 3 bits son un subconjunto de los 4 bits, y estos de los 5, lo que permite conmutar la precision en inferencia con `model.set_bits()` sin recargar el modelo. El paper asociado esta aceptado en ICLR 2027 (arXiv:2606.12876).

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base, aunque degradadas segun el bitwidth elegido (3, 4 o 5 bits).
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; depende de las capacidades del base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Conmutacion dinamica de precision en tiempo de ejecucion entre 3, 4 y 5 bits sin recargar pesos.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponible (modelo solo de texto).

## Casos de uso

- Despliegue en GPU con VRAM ajustada: cargar el checkpoint a 3 bits permite ejecutar un modelo de 14B en tarjetas consumer de 12-16 GB, y subir a 4 o 5 bits cuando haya memoria disponible sin cambiar de artefacto.
- Servicio con calidad adaptativa: en un endpoint de atencion al cliente se puede servir a 3 bits en horas punta para maximizar throughput y conmutar a 5 bits en horarios de baja carga para mejorar la calidad de las respuestas.
- Evaluacion comparativa de cuantizacion: investigadores que quieran medir el impacto de la precision (perplejidad, tareas downstream) sobre un mismo modelo sin mantener tres checkpoints distintos.
- Pipelines de generacion de codigo en CI/CD: usar el modelo a 4-5 bits como asistente de revision o generacion de tests donde el coste de memoria importa mas que la precision maxima.
- Prototipado en portatiles con GPU consumer: cargar a 3 bits para desarrollo local de aplicaciones conversacionales y validar prompts antes de pasar a produccion.
- Experimentos academicos de cuantizacion multi-bitwidth: reproducir los resultados del paper ICLR 2027 y comparar con metodos como GPTQ o AWQ usando el mismo checkpoint base.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5.25 | 8.95 |
| 5 bits | 5.01 | 5.38 | 9.06 |
| 4 bits | 4.01 | 5.79 | 9.39 |
| 3 bits | 3.01 | 6.72 | 10.37 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que las cifras provienen de una unica ejecucion y remite al paper para varianza y comparativas con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia: a 3 bits, aproximadamente 3,7 GB de pesos mas overhead de activaciones y KV cache; a 4 bits, unos 4,9 GB; a 5 bits, unos 6,1 GB. El repo completo ocupa 11,4 GB porque almacena los codebooks de 5 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servido en produccion; RTX 4090 (24 GB) con holgura para 5 bits y contexto largo.
- GPU consumer: cabe en RTX 4080/4090 (24 GB) a cualquier precision; a 3 bits es viable en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti) con contexto moderado.
- Opciones de despliegue: el autor proporciona codigo de carga especifico en GitHub (`hf.dbyd_hf.load_dbyd`) sobre transformers; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-DbyD-35W-3to5 | 9,82B | no disponible | 3/4/5 bits conmutables en un checkpoint | Apache 2.0 | Hugging Face (107 descargas) |
| Qwen2.5-14B-Instruct (base) | 14,7B nominales | hasta 128K (segun Qwen) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GPTQ/AWQ de Qwen2.5-14B | 14,7B nominales | igual que base | 4 u 8 bits fijos por checkpoint | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a GPTQ o AWQ es la conmutacion de precision sin multiples checkpoints; la desventaja es la necesidad de codigo de carga propio en lugar de integraciones estandar.

## Limitaciones y advertencias

- La perplejidad a 3 bits sube de 5,25 a 6,72 en WikiText-2, una degradacion notable que puede afectar tareas de razonamiento y codigo.
- Los resultados publicados provienen de una sola ejecucion; la varianza no esta cuantificada en la model card.
- Requiere codigo de carga especifico del repositorio GitHub del autor; no hay integracion documentada con servidores de inferencia estandar.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas de esta version cuantizada.
- Riesgo de alucinacion heredado del modelo base Qwen2.5-14B-Instruct; la cuantizacion a 3 bits puede incrementarlo.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor indica que los pesos han sido modificados por cuantizacion.
- El checkpoint almacena 5 codebooks aunque se ejecute a 3 bits, por lo que el espacio en disco no se reduce al bajar la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
