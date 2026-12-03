# Kami574/Qwen3-4B-abliterated

## Resumen

Kami574/Qwen3-4B-abliterated es una variante modificada de Qwen/Qwen3-4B, el modelo denso de 4.000 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud. La modificacion aplicada es una "abliteracion" (directional ablation): se elimina la direccion de rechazo del espacio de activaciones proyectandola fuera de los pesos, sin ningun tipo de fine-tuning ni entrenamiento adicional. El resultado es un modelo con comportamiento de rechazo reducido que responde de forma mas directa a peticiones que el modelo base tenderia a eludir con advertencias o negativas.

El modelo conserva la arquitectura y capacidades del Qwen3-4B original, incluyendo su ventana de contexto, su modo de razonamiento (thinking mode) y sus capacidades de generacion de codigo y conversacion. La intervencion se realizo en fp16 sobre una unica GPU T4 en Google Colab, lo que da una idea de la ligereza del proceso: calcular una direccion a partir de 128 prompts daninos y 128 prompts inofensivos, y proyectarla fuera de la matriz de embeddings y de las capas `o_proj` y `down_proj` de todas las capas.

Es relevante para desarrolladores e investigadores que necesiten evaluar el efecto de la abliteracion sobre un modelo pequeno y moderno, o que requieran un modelo de 4B sin filtros de rechazo para tareas de investigacion sobre seguridad, red teaming o generacion de contenido sin restricciones conductuales. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-4B con abliteracion |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el autor menciona fp16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4.022 millones de parametros heredado de Qwen3-4B. No se realizo entrenamiento ni fine-tuning: la unica intervencion fue una abliteracion por direccion. El procedimiento consistio en recoger los estados ocultos del ultimo token para 128 prompts daninos del dataset `mlabonne/harmful_behaviors` y 128 prompts inofensivos de `mlabonne/harmless_alpaca`, calcular la direccion de rechazo como la diferencia normalizada de medias en la capa 20, y proyectar esa direccion fuera de la matriz de embeddings y de los pesos `o_proj` y `down_proj` de todas las capas. Todo el proceso se ejecuto en fp16 sobre una T4.

La innovacion tecnica es precisamente el metodo de ablacion direccional descrito en Arditi et al. (2024), que asume que el comportamiento de rechazo esta mediado por una unica direccion en el espacio de activaciones. Al eliminar esa direccion de los pesos, se reduce la probabilidad de que el modelo active el patron de rechazo sin reentrenar. No se aplico RLHF, DPO ni ninguna otra fase de alineamiento adicional sobre el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Qwen3-4B.
- Generacion de codigo: el autor verifico que la salida de codigo se mantiene intacta (una inversion de lista enlazada produjo la misma solucion correcta que el modelo base).
- Modo de razonamiento (thinking mode) controlable mediante `enable_thinking` en la plantilla de chat, tal como se muestra en el ejemplo de uso del autor.
- Comportamiento de rechazo reducido: responde de forma directa donde el modelo base matizaba o anadia advertencias.
- Capacidades multilingues: heredadas del modelo base, aunque no se documentan idiomas concretos en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta variante.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como la ablacion de una direccion afecta al comportamiento de rechazo en un modelo de 4B, comparando respuestas con el Qwen3-4B original en experimentos controlados.
- Red teaming y evaluacion de filtros: util para probar la robustez de sistemas de moderacion y clasificadores de contenido frente a un modelo con rechazo reducido.
- Generacion de codigo en entornos de desarrollo: mantiene la calidad de codigo del modelo base (verificado informalmente por el autor) y puede integrarse en asistentes de programacion donde se prefieren respuestas directas sin advertencias.
- Prototipado rapido en hardware modesto: con aproximadamente 8 GB de VRAM en fp16, cabe en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4070, lo que facilita experimentacion local.
- Generacion de contenido creativo sin restricciones conductuales: escritura de ficcion, guiones o dialogos donde el modelo base anadiria disclaimers innecesarios.
- Docencia e investigacion academica: estudio del efecto de tecnicas de edicion de pesos (weight editing) sobre modelos transformer pequenos, con un caso reproducible en una sola T4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks formales ni evaluaciones de tasa de rechazo, y que el comportamiento puede diferir del modelo base de formas no testeadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB en fp16, segun el autor.
- En fp16 es necesario usar fp16 en lugar de bf16 en GPUs T4 (el autor lo recomienda explicitamente).
- GPU recomendadas: T4 (usada para el proceso de abliteracion), RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en fp16; con cuantizacion a 4 bits cabria en GPUs de 6 GB, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag `text-generation-inference` presente en el repo), vLLM, llama.cpp y Ollama (no documentados especificamente para esta variante).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kami574/Qwen3-4B-abliterated | 4.022 M | no disponible | reducido (abliterado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4.022 M | no disponible | estandar | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | reducido | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene comportamiento de rechazo reducido: puede producir contenido que el modelo base declinaria. El usuario es responsable del uso y del cumplimiento legal aplicable.
- No se ejecutaron benchmarks formales ni evaluaciones de tasa de rechazo; el comportamiento puede diferir del modelo base de formas no testeadas y pueden persistir algunos rechazos.
- Hereda todas las limitaciones de Qwen3-4B, incluyendo alucinaciones y errores factuales.
- La abliteracion puede degradar capacidades no evaluadas; el autor solo verifico informalmente la salida de codigo.
- No se documentan idiomas soportados ni sesgos conocidos especificos de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar politicas de plataformas o normativa si se usa sin moderacion.
- El proceso se realizo en fp16 sobre una T4; no se documenta el efecto de la ablacion en otras precisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kami574/Qwen3-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper del metodo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
