# anon-2027-tat/iLLaDA-8B-Instruct-TAT

## Resumen

iLLaDA-8B-Instruct-TAT es un ajuste fino del modelo de difusion enmascarada (masked diffusion language model, MDLM) GSAI-ML/iLLaDA-8B-Instruct, publicado por el usuario anon-2027-tat. El modelo acompana al articulo *Teaching Masked Diffusion Language Models to Say Nothing* y su proposito concreto es la extraccion de argumentos semantico-estructurales (frame-semantic argument extraction) sobre FrameNet 1.7. La innovacion central es el Token Abstention Training (TAT): ensenar al modelo a rellenar posiciones de mascara no utilizadas con un token dedicado `<|null|>`, de modo que pueda dejar vacio un campo de una plantilla JSON fija cuando la oracion de entrada no lo menciona.

El problema que resuelve es especifico pero frecuente en los MDLM: estos modelos deben rellenar cada posicion enmascarada que se les presenta, y cuando una plantilla reserva mascaras para un campo ausente, el modelo escribe algo de todos modos. TAT convierte la abstencion en una capacidad aprendida, permitiendo rellenar una plantilla completa, incluidos los campos vacios, en un unico paso de denoising.

El modelo conserva la arquitectura del iLLaDA-8B base (7.615 millones de parametros, licencia Apache 2.0, solo ingles) y anade un token nuevo en la fila 155.121 del vocabulario sin redimensionar la tabla de embeddings. Su relevancia actual radica en que demuestra que un MDLM de 8B puede igualar a un modelo autorregresivo comparable (Qwen2.5-7B-Instruct) en F1 exacto sobre extraccion de roles FrameNet, con una latencia 3,8 veces menor en decodificacion de un solo paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion language model, MDLM), no autorregresiva |
| Parametros totales | 7.615.025.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB), con codigo custom (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de iLLaDA-8B-Instruct, un transformer de difusion enmascarada de 7.615 millones de parametros. A diferencia de un modelo autorregresivo, no genera token a token de izquierda a derecha: parte de una secuencia con posiciones enmascaradas y las va rellenando mediante pasos de denoising. En esta ficha, la plantilla JSON (claves y puntuacion) es contexto fijo y visible, y cada valor es una tirada de `N` tokens de mascara que el modelo rellena.

El ajuste fino se realizo con LoRA (r=16, alpha=32, dropout 0.05) sobre las proyecciones de atencion, fusionada en los pesos para esta release. Los datos son las anotaciones de texto completo de FrameNet 1.7, split de entrenamiento de Open-SESAME (18.865 instancias de frame). Los objetivos colocan el span dorado alineado a la izquierda en cada ranura de `N=10` y rellenan el resto con `<|null|>`; los roles ausentes son tiradas completas de `<|null|>`. La perdida es la de difusion enmascarada aplicada solo a las ranuras de valor (prompt, claves y puntuacion nunca se enmascaran). Se entrenaron 3 epocas con tamano de lote efectivo 16. Solo se entreno la fila `<|null|>` de los embeddings de entrada y salida; el resto de filas permanece identica al modelo base. El token `<|null|>` ocupa la primera fila de vocabulario no utilizada (ID 155.121), de modo que la tabla de embeddings no se redimensiono.

## Capacidades

- Relleno de plantillas JSON fijas con valores extraidos de la oracion de entrada y campos vacios cuando el rol no aparece.
- Abstencion explicita mediante el token `<|null|>`: un rol ausente se lee como cadena vacia.
- Extraccion de argumentos frame-semanticos (frame elements) sobre FrameNet 1.7.
- Salida JSON 100% valida y sin claves inventadas en el conjunto de evaluacion.
- Decodificacion de un solo paso (one-step infilling) con `N=20` mascaras por ranura y decodificacion de span contiguo.
- Compatible con decodificacion greedy sin restricciones y con esquemas de multiples pasos.
- Transferencia zero-shot de la abstencion a SQuAD 2.0, WikiEvents y WDC-PAVE (segun el articulo).
- No soporta `model.generate()`: requiere un sampler MDLM como `MDLMSampler.infill` de la libreria `dllm`.
- Capacidades de vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de roles FrameNet en pipelines de NLP: el modelo rellena una plantilla con todos los frame elements del frame dorado y deja vacios los ausentes, con 0,748 de F1 exacto sobre el conjunto de test completo de 6.223 ejemplos.
- Poblado de formularios estructurados a partir de texto libre: cualquier plantilla JSON con claves fijas puede rellenarse en un unico paso de denoising, lo que encaja en procesos batch donde la latencia importa.
- Anotacion asistida de corpus: con 84 ms por ejemplo en una H100 a batch 8, permite preanotar grandes volumenes de texto FrameNet para revision humana posterior.
- Extraccion de informacion con campos opcionales: la capacidad de abstencion evita que el modelo invente valores cuando un campo no esta presente en la entrada, reduciendo falsos positivos.
- Servicio de inferencia de baja latencia: al no ser autorregresivo y requerir un solo paso, es adecuado para entornos donde el coste por peticion es critico, con una ventaja de 3,8x frente a un baseline autorregresivo comparable.
- Evaluacion de robustez fuera de dominio: sirve como referencia para medir adherencia estructural (100%) y tasa de relleno falso (4,7%) en frames no vistos durante el entrenamiento.
- Investigacion sobre MDLM: base para experimentar con schedules de decodificacion, tamanos de ranura y estrategias de span contiguo sobre tareas de extraccion estructurada.

## Benchmarks y rendimiento

FrameNet 1.7, extraccion de argumentos con frame dorado y todos los roles candidatos. Subconjunto fijo de 500 ejemplos (3.961 roles ausentes, 882 presentes). F1 exacto exige el span dorado exacto; F1 parcial da credito proporcional por solapamiento de tokens.

| Modelo | Decodificacion | F1 exacto | F1 parcial |
|---|---|---|---|
| TAT iLLaDA-8B (media de 3 semillas) | 1 paso, N=20, span contiguo | 0,756 | 0,814 |
| TAT iLLaDA-8B (media de 3 semillas) | 1 token por paso, N=20, span contiguo | 0,783 | 0,825 |
| Full-Sequence SFT iLLaDA-8B (media de 3 semillas) | 1 paso, N=20, span contiguo | 0,699 | no disponible |
| Qwen2.5-7B-Instruct AR SFT (media de 3 semillas) | autorregresiva | 0,772 | 0,806 |

Este checkpoint concreto (semilla 42) obtiene 0,757 de F1 exacto en el subconjunto de 500 ejemplos y 0,748 en el test completo de 6.223 ejemplos, con 100% de JSON valido y sin claves inventadas. En velocidad: 84 ms por ejemplo en una H100 a batch 8 con inferencia estandar de Hugging Face, frente a 322 ms del baseline Qwen2.5-7B autorregresivo (3,8x mas lento). Fuera de dominio, sobre nueve frames de afirmaciones factuales no vistos en entrenamiento (Arslan et al., 2020), mantiene 100% de adherencia estructural y rellena falsamente el 4,7% de los roles ausentes.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, mas memoria para activaciones y KV cache; se recomienda al menos 24 GB.
- GPU recomendadas: H100 (usada en las mediciones del autor), A100 40/80 GB, L40S. En consumer, una RTX 4090 de 24 GB es el minimo practico en bfloat16.
- Cuantizacion a 8 bits o 4 bits permitiria ajustar en GPUs de 16 GB o menos, aunque no se documentan pesos GGUF ni cuantizaciones oficiales.
- Despliegue: no es compatible con vLLM, TGI ni llama.cpp en su forma actual, al ser un MDLM con codigo custom; requiere `transformers` con `trust_remote_code=True` y un sampler MDLM como `dllm` (`MDLMSampler.infill`).
- Latencia medida: 84 ms por ejemplo en H100 a batch 8 (un paso, N=20, span contiguo). El throughput a otros tamanos de lote no esta disponible.
- Memoria y latencia en consumer GPU: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | F1 exacto FrameNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iLLaDA-8B-Instruct-TAT | 7,615B | MDLM (difusion enmascarada) | no disponible | 0,756 (1 paso) / 0,783 (1 token/paso) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct AR SFT | 7B | Autorregresivo | no disponible | 0,772 | Apache 2.0 (modelo base) | Hugging Face |
| Full-Sequence SFT iLLaDA-8B | 7,615B | MDLM | no disponible | 0,699 | Apache 2.0 (modelo base) | Hugging Face |
| iLLaDA-8B-Instruct (base) | 7,615B | MDLM | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado a extraccion de argumentos FrameNet con frame dorado y roles candidatos; su rendimiento en tareas genericas de texto no esta evaluado.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay soporte multilingue documentado.
- No es autorregresivo: `model.generate()` no funciona; requiere un sampler MDLM externo y codigo custom (`trust_remote_code=True`), lo que complica el despliegue en infraestructura estandar.
- Riesgo de relleno falso: fuera de dominio rellena incorrectamente el 4,7% de los roles ausentes; en produccion conviene validar los campos extraidos.
- El token `<|null|>` (ID 155.121) es especifico de este checkpoint; los pipelines que lean las salidas deben conocerlo y truncar cada ranura en la primera aparicion.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse solo con FrameNet 1.7 hereda la distribucion y los sesgos de anotacion de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base iLLaDA-8B-Instruct debe verificarse por separado; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes, creado en diciembre de 2026: no hay evidencia de uso en produccion ni validacion independiente.
- El contexto maximo no esta documentado; las plantillas largas con muchos roles pueden exceder la ventana efectiva del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/anon-2027-tat/iLLaDA-8B-Instruct-TAT
- Modelo base: https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct
- Libreria de sampling MDLM (dllm): https://github.com/ZHZisZZ/dllm
- Referencia fuera de dominio (Arslan et al., 2020): no disponible enlace directo en la informacion proporcionada
- Articulo *Teaching Masked Diffusion Language Models to Say Nothing*: no disponible enlace en la informacion proporcionada
