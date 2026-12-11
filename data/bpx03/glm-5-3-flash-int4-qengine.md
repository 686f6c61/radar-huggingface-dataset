# bpx03/GLM-5.3-Flash-INT4-QEngine

## Resumen

GLM-5.3-Flash-INT4-QEngine es una cuantizacion a INT4 del modelo zai-org/GLM-5.3-Flash, publicada por el usuario bpx03 y empaquetada en un formato de pesos propietario del motor de inferencia QEngine. No se trata de un checkpoint estandar: solo carga en QEngine 1.5 o superior, y no es compatible con llama.cpp, vLLM ni otros runtimes convencionales. El modelo base es un transformer de tipo GLM5 Next con 50.303.291.708 parametros totales (segun los safetensors del repo), lo que lo situa en la categoria de modelos grandes con atencion lineal KDA y MLA.

La relevancia de esta ficha radica en su enfoque de despliegue: el autor disena el checkpoint para ejecutarse en tres GPUs de 24 GB (RTX 3090, 4090 o 5090) mas aproximadamente 192 GB de RAM de host, manteniendo los expertos enrutados (unos 157 GB) fijados en memoria del sistema y cacheando los calientes en VRAM. Es una propuesta practica para servir un modelo de 50B parametros en hardware consumer de gama alta, con licencia MIT tanto para el modelo base como para la cuantizacion.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y la model card; los datos no publicados se marcan como "no disponible". No se han publicado resultados de benchmarks especificos de esta cuantizacion en la informacion proporcionada, aunque el autor remite a las cifras del README de QEngine 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GLM5 Next con atencion lineal KDA y MLA (multi-head latent attention) |
| Parametros totales | 50.303.291.708 |
| Parametros activos | no disponible (el modelo base es de tipo MoE segun la model card, que menciona expertos enrutados y un experto compartido; el numero de parametros activos no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 GPTQ para expertos enrutados y proyecciones KDA (g128 con act-order); INT4 AutoRound (W4A16) para el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base y cuantizacion) |
| Formato de pesos | safetensors con layout propio de QEngine (`q_g4_experts-*.safetensors`, `q_kda-*.safetensors`, `model-dense-*.safetensors`) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura GLM5 Next con componentes de atencion lineal KDA y MLA, ademas de una estructura de mezcla de expertos con expertos enrutados y un experto compartido. La cuantizacion de bpx03 combina tres fuentes: los expertos enrutados se cuantizan a GPTQ INT4 con calibracion sobre registros propios del autor; las proyecciones KDA se cuantizan a GPTQ INT4 g128 con act-order a partir de los pesos BF16; y el resto de tensores (atencion, MLA, experto compartido, router, embeddings, cabeza de salida y capa de borrador MTP) provienen de la release INT4 AutoRound de GLM-5.3-Flash de Intel (W4A16), repackados en `model-dense-*.safetensors`. Incluye una capa MTP (multi-token prediction) para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. El autor advierte que ambos pasos de cuantizacion son con perdida (lossy) y remite a las metricas de KL frente a la referencia FP8, precision en tareas y velocidad en el README de QEngine 1.5.

## Capacidades

- Generacion de texto y razonamiento: el modelo base GLM-5.3-Flash esta disenado para tareas de lenguaje general y razonamiento multi-paso.
- Codigo y matematicas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se especifican).
- Capacidad especial: capa MTP (multi-token prediction) usada para decodificacion especulativa dentro de QEngine.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 50B parametros en hardware consumer: con tres RTX 3090/4090/5090 de 24 GB y 192 GB de RAM de host, QEngine mantiene los expertos enrutados en RAM y cachea los calientes en VRAM, permitiendo servir el modelo sin GPUs de datacenter.
- Servicio de chat multi-turno en local: el motor QEngine expone un servidor HTTP (`server/run.sh 8080 --model ...`) que permite integrar el modelo en aplicaciones de conversacion con contexto gestionado por el engine.
- Experimentacion e investigacion con cuantizacion INT4: util para estudiar el impacto de GPTQ INT4 con act-order en proyecciones KDA y de AutoRound W4A16 en el resto de tensores, comparando la perdida de calidad frente a la referencia FP8.
- Prototipado de pipelines de razonamiento: la capa MTP permite decodificacion especulativa, adecuada para entornos donde la latencia de generacion es critica y se dispone de RAM abundante.
- Evaluacion de motores de inferencia alternativos: sirve como caso de prueba para comparar QEngine frente a otros runtimes en terminos de throughput y uso de memoria con un modelo MoE de gran tamano.
- Entornos con requisito de licencia permisiva: al ser MIT tanto el modelo base como la cuantizacion, puede integrarse en productos comerciales sin restricciones adicionales, respetando la licencia del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las cifras de KL frente a la referencia FP8, precision en tareas y velocidad estan en el README de QEngine 1.5, pero no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada: 3 GPUs de 24 GB (72 GB en total) es la configuracion recomendada; el modelo tambien arranca en 2 tarjetas con menos slots de expertos en VRAM.
- RAM de host: aproximadamente 192 GB; los expertos enrutados (unos 157 GB) permanecen fijados en RAM y las tarjetas cachean los calientes. Con menos RAM el engine arranca con un archivo de conversacion mas pequeno; por debajo del tamano de los expertos no puede cargar.
- CPU: x86-64 con AVX2; se usa AVX-512 si esta disponible (el carril de expertos en CPU selecciona los kernels al arrancar).
- GPU recomendadas: GeForce RTX 3000, 4000 y 5000 series (RTX 3090, 4090, 5090) en Linux con Docker. El P2P entre tarjetas ayuda pero no es obligatorio.
- Disco: aproximadamente 186 GB.
- Opciones de despliegue: exclusivamente QEngine 1.5 o superior (MIT). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad de runtime |
|---|---|---|---|---|---|
| GLM-5.3-Flash-INT4-QEngine (esta ficha) | 50.303.291.708 | no disponible | INT4 GPTQ + AutoRound | MIT | Solo QEngine |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | BF16/FP8 | MIT | Multiples runtimes |
| GLM-5.3-Flash INT4 AutoRound (Intel) | no disponible | no disponible | INT4 AutoRound W4A16 | MIT | Multiples runtimes |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos usan el layout propio de QEngine y no cargan en llama.cpp, vLLM ni otros motores; esto limita la portabilidad y el ecosistema de herramientas disponibles.
- Cuantizacion con perdida: tanto el GPTQ INT4 de expertos y KDA como el AutoRound del resto de tensores introducen degradacion de calidad; el autor lo reconoce explicitamente y remite a las metricas de KL del README de QEngine.
- Requisitos de memoria elevados: 192 GB de RAM de host y 186 GB de disco son necesarios para el despliegue completo; con menos RAM el engine reduce el archivo de conversacion y por debajo del tamano de los expertos no arranca.
- Dependencia de hardware especifico: requiere CPU x86-64 con AVX2, GPUs NVIDIA RTX 3000/4000/5000 y Linux con Docker.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; deben evaluarse de forma independiente para produccion.
- Idiomas y contexto: no se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su idoneidad para casos multilingues o de contexto largo.
- Licencia: MIT para el checkpoint, pero debe respetarse tambien la licencia del modelo original GLM-5.3-Flash.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/GLM-5.3-Flash-INT4-QEngine
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Release INT4 AutoRound de Intel: no disponible (referenciada en la model card sin enlace directo)
