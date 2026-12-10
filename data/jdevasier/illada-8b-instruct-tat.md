# jdevasier/iLLaDA-8B-Instruct-TAT

## Resumen

iLLaDA-8B-Instruct-TAT es un ajuste fino del modelo de difusion enmascarada (masked diffusion language model, MDLM) GSAI-ML/iLLaDA-8B-Instruct, desarrollado por el autor jdevasier. Su proposito es resolver un problema estructural de los MDLM: al rellenar una plantilla fija de posiciones enmascaradas, el modelo se ve obligado a escribir algo en cada hueco, incluso cuando el campo no aparece en la entrada. La tecnica Token Abstention Training (TAT) ensena al modelo a rellenar los huecos no utilizados con un token dedicado `<|null|>` (ID 155.121), de modo que puede dejar un campo vacio y completar toda la plantilla en un unico paso de denoising.

El modelo tiene 7.615.025.152 parametros (aproximadamente 7,6 mil millones) y se distribuye en formato safetensors con un repositorio de 15,2 GB. Se especializa en extraccion de argumentos frame-semantic sobre FrameNet 1.7: dada una frase y un frame con su inventario de roles, genera un objeto JSON con los spans correspondientes o valores vacios. Su relevancia actual radica en que demuestra que un MDLM puede igualar a un modelo autorregresivo comparable en una tarea de extraccion estructurada, con menor latencia por ejemplo y sin inventar claves.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El modelo requiere `trust_remote_code=True` porque usa codigo iLLaDA personalizado y no soporta `model.generate()` al no ser autorregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion language model, MDLM) |
| Parametros totales | 7.615.025.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de iLLaDA-8B-Instruct, un transformer de difusion enmascarada en el que la generacion se realiza mediante pasos de denoising sobre posiciones enmascaradas en lugar de decodificacion autorregresiva token a token. El ajuste fino se aplico con LoRA (r=16, alpha=32, dropout 0,05) sobre las proyecciones de atencion, fusionada en los pesos para esta release. Solo se entreno la fila `<|null|>` de los embeddings de entrada y salida; el resto de filas quedan identicas al modelo base. La perdida es la de difusion enmascarada aplicada unicamente a las posiciones de valor: el prompt, las claves y la puntuacion JSON nunca se enmascaran.

Los datos de entrenamiento son las anotaciones de texto completo de FrameNet 1.7, split de entrenamiento de Open-SESAME, con 18.865 instancias de frame. Los objetivos colocan el span dorado alineado a la izquierda en cada hueco de N=10 posiciones y rellenan el resto con `<|null|>`; los roles ausentes son runs completos de `<|null|>`. La optimizacion fue de 3 epocas, batch efectivo 16 y learning rate 2x10^-4. El token de abstención se anadio en la primera fila libre del vocabulario, por lo que la tabla de embeddings no se redimensiono. El modelo se entreno con N=10 y funciona zero-shot con N=20.

## Capacidades

- Relleno de plantillas JSON fijas: completa in situ un objeto JSON con claves y puntuacion predefinidas, escribiendo cada valor como span alineado a la izquierda.
- Abstención estructurada: rellena huecos no usados con `<|null|>`, lo que se lee como cadena vacia; permite representar roles ausentes sin inventar contenido.
- Extraccion de argumentos frame-semantic: dado un frame y su inventario de roles, extrae los spans correspondientes de la frase objetivo.
- Decodificacion en un solo paso de denoising: con N=20 mascarillas por slot y decodificacion de span contiguo, completa toda la plantilla en una unica pasada forward.
- Salida JSON valida: el autor reporta 100% de JSON valido y ausencia de claves inventadas en el conjunto de test.
- Transferencia de abstención zero-shot: el autor reporta transferencia a SQuAD 2.0, WikiEvents y WDC-PAVE.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No dispone de `model.generate()`: la inferencia requiere un sampler MDLM externo (por ejemplo `MDLMSampler.infill` de dllm).
- Capacidades multilingues: limitadas al ingles declarado.

## Casos de uso

- Extraccion de informacion estructurada en pipelines de NLP: dado un texto y un esquema JSON fijo, el modelo rellena los campos presentes y deja vacios los ausentes en un solo paso, lo que simplifica el postprocesado frente a un modelo autorregresivo que podria inventar valores.
- Frame-semantic parsing en investigacion linguistica: extraccion de roles FrameNet 1.7 sobre corpus anotados, con F1 exacto de 0,757 en el subconjunto de 500 ejemplos y 0,748 en el test completo de 6.223 ejemplos.
- Anonimizacion o extraccion de entidades con campos opcionales: cuando el esquema incluye campos que pueden no aparecer (por ejemplo, un comprador o un vendedor no mencionados), la abstención evita rellenar con contenido espurio.
- Procesamiento por lotes de baja latencia: 84 ms por ejemplo en una H100 con batch 8 en decodificacion de un paso, adecuado para volumen alto donde el coste por ejemplo importa.
- Validacion de esquemas en produccion: la garantia de JSON valido y sin claves inventadas reduce la necesidad de reintentos y de capas de validacion posteriores.
- Investigacion sobre MDLM y decodificacion no autorregresiva: el checkpoint sirve como referencia reproducible para estudiar abstención, decodificacion de span contiguo y schedules multi-paso.
- Extraccion de relaciones con roles opcionales en dominios como noticias o eventos: el autor reporta transferencia zero-shot a WikiEvents con 100% de adherencia estructural y 4,7% de roles ausentes rellenados falsamente.

## Benchmarks y rendimiento

FrameNet 1.7, extraccion de argumentos dado el frame dorado y todos los roles candidatos. Subconjunto fijo de 500 ejemplos con 3.961 roles ausentes y 882 presentes. F1 exacto exige el span dorado exacto; F1 parcial da credito proporcional por solapamiento de tokens.

| Modelo | Decodificacion | F1 exacto | F1 parcial |
|---|---|---|---|
| TAT iLLaDA-8B (media de 3 semillas) | 1 paso, N=20, span contiguo | 0,756 | 0,814 |
| TAT iLLaDA-8B (media de 3 semillas) | 1 token por paso, N=20, span contiguo | 0,783 | 0,825 |
| Full-Sequence SFT iLLaDA-8B (media de 3 semillas) | 1 paso, N=20, span contiguo | 0,699 | no disponible |
| Qwen2.5-7B-Instruct AR SFT (media de 3 semillas) | autorregresivo | 0,772 | 0,806 |

Este checkpoint es la semilla 42 de las tres. En el ajuste de un paso, N=20 y span contiguo obtiene 0,757 de F1 exacto en el subconjunto de 500 ejemplos y 0,748 en el test completo de 6.223 ejemplos, con 100% de JSON valido y sin claves inventadas.

Latencia: la decodificacion de un paso tarda 84 ms por ejemplo en una H100 con batch 8 usando inferencia estandar de Hugging Face. El baseline Qwen2.5-7B equivalente, generando el objeto JSON completo de forma autorregresiva, tarda 322 ms (3,8 veces mas lento). El autor advierte que motores de serving autorregresivos optimizados o batches mayores reducirian esta diferencia.

Fuera de dominio, sobre nueve frames de afirmaciones factuales no vistos en entrenamiento (Arslan et al., 2020), el modelo mantiene 100% de adherencia estructural y rellena falsamente el 4,7% de los roles ausentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,6 mil millones de parametros en bfloat16 los pesos ocupan aproximadamente 15,2 GB, por lo que se necesita una GPU con al menos 16 GB de memoria para cargar el modelo completo sin cuantizar.
- GPU recomendadas: H100 para los tiempos reportados (84 ms por ejemplo con batch 8); A100 como alternativa de clase similar.
- GPU de consumo: no confirmado por el autor; por tamano de pesos, una RTX 4090 (24 GB) podria alojar el modelo en bfloat16, aunque no hay datos publicados de latencia en esta GPU.
- Opciones de despliegue: inferencia estandar de Hugging Face con `trust_remote_code=True` y un sampler MDLM externo como `MDLMSampler.infill` de dllm. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, y al no ser autorregresivo `model.generate()` no aplica.
- Latencia y throughput: 84 ms por ejemplo en H100 con batch 8 en decodificacion de un paso; el autor no publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 exacto (FrameNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iLLaDA-8B-Instruct-TAT | 7,6 B | no disponible | 0,756 (1 paso, N=20) | Apache 2.0 | Hugging Face |
| iLLaDA-8B-Instruct (full-sequence SFT) | 7,6 B | no disponible | 0,699 (1 paso, N=20) | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-7B-Instruct (AR SFT) | 7 B aprox. | no disponible | 0,772 (autorregresivo) | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card. No se dispone de datos de otros MDLM o de modelos de extraccion de informacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Dominio: el ajuste fino esta orientado a FrameNet 1.7 y a plantillas JSON fijas; fuera de ese formato el comportamiento no esta garantizado.
- Alucinacion en roles ausentes: aunque la abstención reduce el relleno espurio, fuera de dominio el autor reporta un 4,7% de roles ausentes rellenados falsamente.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True` y un sampler MDLM externo; no funciona con `model.generate()` ni con los motores de serving autorregresivos habituales.
- Formato de salida rigido: el modelo espera una plantilla con claves y puntuacion fijas y huecos de N mascarillas; desviarse de ese formato puede degradar la salida.
- Contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de entradas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base iLLaDA-8B-Instruct debe verificarse por separado en cuanto a sus terminos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdevasier/iLLaDA-8B-Instruct-TAT
- Modelo base: https://huggingface.co/GSAI-ML/iLLaDA-8B-Instruct
- Repositorio dllm (sampler MDLM): https://github.com/ZHZisZZ/dllm
- Paper de referencia citado en la model card: *Teaching Masked Diffusion Language Models to Say Nothing* (no se proporciona URL en la informacion disponible)
- Estudio de frames factuales citado: Arslan et al., 2020 (no se proporciona URL en la informacion disponible)
