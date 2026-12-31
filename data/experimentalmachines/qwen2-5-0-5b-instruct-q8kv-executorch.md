# experimentalmachines/Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch

## Resumen

Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch es una distribucion cuantizada del modelo Qwen2.5-0.5B-Instruct (0,5 mil millones de parametros, licencia Apache 2.0) preparada por `experimentalmachines` para su ejecucion en dispositivo (on-device) mediante ExecuTorch y el backend XNNPACK sobre CPU Android y x86. Su rasgo distintivo es que la cache KV se almacena en 8 bits (q8kv) en lugar de 32, manteniendo los pesos en una cuantizacion de 4 bits obtenida con GPTQ (esquema `8da4w-gptq`), lo que reduce de forma notable la memoria de la cache durante la generacion.

El repositorio ofrece cinco variantes del archivo `.pte` con ventanas de contexto fijas de 2k, 4k, 8k, 16k y 32k tokens, todas de aproximadamente 0,42-0,45 GB. Se trata de una propuesta experimental orientada a quienes desean desplegar un modelo instructivo pequeno en moviles y equipos sin GPU dedicada, priorizando el ahorro de memoria frente a la fidelidad numerica.

Es relevante porque documenta de forma transparente un compromiso de calidad medido frente al modelo original en fp32: la cache de 8 bits degrada la coincidencia del primer token y la divergencia KL en relacion con la variante de cache de 32 bits del mismo autor, por lo que el propio repositorio recomienda la version de 32 bits cuando la calidad es prioritaria y la de 8 bits cuando lo es la velocidad de escritura y el uso de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct), empaquetado en formato ExecuTorch con backend XNNPACK |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun archivo `.pte` |
| Tipos de cuantizacion | Pesos 4 bits GPTQ (`8da4w-gptq`); cache KV en 8 bits (`q8kv`) |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 (hereda la de Qwen/Qwen2.5-0.5B-Instruct) |
| Formato de pesos | `.pte` (ExecuTorch) para XNNPACK; ningun safetensors ni GGUF |
| Libreria | executorch (requiere ExecuTorch 1.5.1 o superior con `llama::custom_quantized_sdpa` y kernels cuantizados) |
| Tamano del repo | 2,1 GB |
| Tamano por archivo | 0,42 GB (2k, 4k y 8k), 0,43 GB (16k), 0,45 GB (32k) |
| Revision base | Qwen/Qwen2.5-0.5B-Instruct revision `7ae557604adf` |

## Arquitectura y entrenamiento

El artefacto parte de Qwen2.5-0.5B-Instruct, un transformer denso decoder-only de 0,5 mil millones de parametros afinado para instrucciones. Sobre el se aplica una cuantizacion de pesos a 4 bits mediante GPTQ (esquema etiquetado como `8da4w-gptq`, con activaciones a 8 bits y pesos a 4) y se exporta via ExecuTorch para ejecutarse con XNNPACK en CPU. La novedad diferencial es la cache KV en 8 bits: el ancho de la cache queda fijado dentro de cada archivo, de modo que cada `.pte` corresponde a una ventana de contexto concreta (2k, 4k, 8k, 16k o 32k).

No se documenta el proceso de entrenamiento o afinado del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), que corresponde a la documentacion de Qwen2.5-0.5B-Instruct. En cuanto a la cuantizacion, el propio autor indica que los pesos de 4 bits son exactamente los mismos que los de su version con cache de 32 bits (`experimentalmachines/Qwen2.5-0.5B-Instruct-ExecuTorch`), por lo que la unica diferencia es la precision de la cache KV. La medicion de fidelidad reportada se realizo sobre el archivo de 2k, comparando cada cache con el modelo original en fp32, en x86 con ExecuTorch 1.5.1 y sobre 141 prompts reservados (primer token) y 1111 tokens a lo largo de las respuestas del original.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones heredados de Qwen2.5-0.5B-Instruct.
- Soporte de conversaciones multi-turno mediante ventanas de contexto fijas configurables entre 2.048 y 32.768 tokens.
- Inferencia totalmente local en CPU (XNNPACK), sin requisito de GPU.
- Ejecucion en Android y x86 a traves de ExecuTorch 1.5.1 o superior, con apps como `openweights` y ExecuServe (donde el nombre corto del modelo termina en `-q8kv`).
- Ahorro de memoria en la cache KV (8 bits) orientado a entornos con presupuesto de memoria restringido.
- El soporte de tool calling, agentes o capacidades multimodales no se detalla en la model card; no disponible.

## Casos de uso

- Generacion de texto en moviles Android: el modelo se distribuye como archivo `.pte` de 0,42-0,45 GB para ejecutarse con ExecuTorch sobre CPU, lo que permite funciones de asistente o autocompletado en dispositivo sin conexion.
- Redaccion asistida en aplicaciones de notas o correo: con 0,5 m de parametros y ventanas de 2k-8k tokens, es adecuado para resumir, reescribir o completar textos cortos localmente y sin enviar datos a la nube.
- Clasificacion y etiquetado de mensajes en el propio terminal: la ventana de 2k y el tamano reducido permiten procesar conversaciones cortas en dispositivos de gama media con consumos de memoria bajos.
- Prototipos de chatbots locales para pruebas de UX: utilizar la variante de 8k o 16k para mantener contexto de varias interacciones durante demos offline, aceptando el compromiso de fidelidad documentado.
- Procesamiento de prompts largos en x86 sin GPU: la variante de 32k tokens (0,45 GB) permite tareas de resumen o extraccion sobre documentos extensos en equipos de escritorio.
- Integracion en pipelines automatizados de generacion en CPU: al usar XNNPACK y no requerir CUDA, puede desplegarse como componente de bajo coste en servicios con presupuesto de memoria ajustado.
- Evaluacion de tecnicas de cuantizacion de cache KV: el repositorio incluye mediciones de fidelidad (KL, coincidencia de primer token) que sirven de referencia para investigar el impacto de la cache de 8 bits frente a 32 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de fidelidad frente al modelo original en fp32, sobre el archivo de 2k:

| Metrica (2k, x86, ExecuTorch 1.5.1) | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Primer token original conservado (141 prompts reservados) | 37,6 % | 60,3 % |
| KL medio (prompts reservados) | 0,689 | 0,340 |
| Token original conservado a lo largo de las respuestas | 86,0 % | 86,9 % |
| KL medio a lo largo de las respuestas | 0,143 | 0,101 |

El autor precisa que es un conjunto pequeno de mediciones de primera eleccion y distribucion, no de precision en tareas. En su estudio con otros cuatro modelos, la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena (mayores ganancias en ventanas largas) y uso menos memoria; la lectura del prompt costo aproximadamente igual o algo menos. Los archivos de este repositorio no han sido cronometrados en telefono.

## Requisitos de hardware

- Memoria: cada archivo `.pte` ocupa entre 0,42 GB (2k, 4k, 8k) y 0,45 GB (32k) de pesos cuantizados, a los que se suma la cache KV en 8 bits escalada segun la ventana.
- GPU: no se requiere GPU; el despliegue esta pensado para CPU XNNPACK. No hay datos publicados de VRAM para ejecucion en GPU.
- Compatibilidad en dispositivo: Android y x86; los archivos se construyeron con ExecuTorch 1.5.1 y necesitan esa version o superior con los custom ops `llama::custom_quantized_sdpa` y los kernels cuantizados. El autor indica que cinco de sus archivos q8kv de cinco familias de modelos tambien funcionaron en ExecuTorch 1.6.0 y 1.7.0 sobre x86.
- Opciones de despliegue: aplicaciones `openweights` y ExecuServe (ExecuTorch); no hay disponibles ficheros GGUF ni soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles para estos archivos concretos; el autor no los ha cronometrado en telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisiones | Formato / runtime | Licencia | Calidad documentada |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch (este) | 0,5 B | 2k-32k segun archivo | Pesos 4 bits GPTQ, cache KV 8 bits | `.pte` / ExecuTorch XNNPACK | Apache 2.0 | KL 0,689 en prompts reservados respecto a fp32; no supera el control de calidad del autor |
| Qwen2.5-0.5B-Instruct-ExecuTorch (mismo autor, cache 32 bits) | 0,5 B | No especificado en la informacion disponible | Pesos 4 bits GPTQ, cache KV 32 bits | `.pte` / ExecuTorch XNNPACK | Apache 2.0 | Supera el control del autor (9 de 9); KL 0,340 en prompts reservados |
| Qwen2.5-0.5B-Instruct (original) | 0,5 B | No especificado en la informacion disponible | FP32/BF16 | safetensors / Transformers | Apache 2.0 | Referencia fp32 |

Los datos de contexto y precision del modelo base fuera de lo indicado en la model card no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada de forma medible frente a la cache de 32 bits: la coincidencia del primer token cae del 60,3 % al 37,6 % y el KL medio sube de 0,340 a 0,689 en los prompts reservados; el autor llama explicitamente a superar sus limites de calidad y recomienda la version de 32 bits como opcion mas segura.
- No supera el control de decision del autor (que exige conservar el primer token original en el 90 % de los prompts seguros).
- Ventana de contexto fija por archivo: elegir mal el `.pte` (2k, 4k, 8k, 16k o 32k) limita o desaprovecha la longitud disponible; no hay ajuste dinamico.
- Requiere ExecuTorch 1.5.1 o superior con custom ops y kernels cuantizados especificos; no es compatible con runtime s estandar de Transformers, llama.cpp u Ollama.
- No hay mediciones de latencia ni throughput en telefono; las ganancias de velocidad citadas (1,2-3,4x) provienen de un estudio con otros cuatro modelos, no de estos archivos.
- No se documentan sesgos conocidos, riesgo de alucinacion concreto ni idiomas soportados en la informacion disponible; al tratarse de un modelo de 0,5 B, conviene validar la precision en tareas criticas.
- Uso comercial permitido bajo Apache 2.0 con las condiciones de la licencia original de Qwen2.5-0.5B-Instruct, cuyos ficheros se incluyen sin modificar.
- Repositorio de baja difusion (63 descargas, 1 like en el momento de la consulta) y recien creado (28-12-2026), por lo que la madurez y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Qwen2.5-0.5B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Version del mismo autor con cache KV de 32 bits: https://huggingface.co/experimentalmachines/Qwen2.5-0.5B-Instruct-ExecuTorch
- Estudio de caches KV del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- App openweights: https://github.com/alpharomercoma/openweights
- Licencia original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
