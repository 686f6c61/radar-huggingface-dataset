# mradermacher/GW-1B-Base-GGUF

## Resumen

GW-1B-Base es un modelo de lenguaje base de 1.151.125.248 parametros entrenado desde cero ("pretrained-from-scratch") sobre el dataset HuggingFaceFW/fineweb-edu, con arquitectura basada en JAX/Flax y publicada bajo licencia Apache 2.0. El modelo esta orientado al idioma ingles y esta disenado como un checkpoint fundacional sobre el que realizar ajuste fino o destilacion, no como un asistente conversacional listo para usar.

Esta ficha documenta la version cuantizada en GGUF creada por mradermacher a partir del modelo original GW1B/GW-1B-Base. La cuantizacion permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, reduciendo el peso de los pesos desde los 2,4 GB del formato f16 hasta los 0,6 GB de las variantes Q2_K y Q3_K_S. El repositorio ocupa 10,3 GB e incluye doce variantes de cuantizacion.

La relevancia de este lanzamiento radica en su combinacion de licencia permisiva (Apache 2.0), origen completamente abierto (entrenamiento desde cero con JAX/Flax) y disponibilidad en GGUF, lo que facilita su uso en investigacion sobre modelos pequenos, experimentos de fine-tuning en local y despliegues en entornos con recursos limitados. No se dispone de informacion publicada sobre longitud de contexto, composicion detallada del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se asocia a JAX/Flax segun los tags, pero no se detalla el tipo de arquitectura) |
| Parametros totales | 1.151.125.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion del original en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

El modelo base GW-1B-Base fue entrenado desde cero y los tags indican el uso de JAX y Flax como framework de desarrollo, asi como el dataset HuggingFaceFW/fineweb-edu como fuente de datos de entrenamiento. No se especifica en la informacion disponible el tipo exacto de arquitectura (transformer denso, MoE u otra), el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF, DPO o instruccion.

La version documentada aqui es una cuantizacion estatica realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, convertida al formato GGUF compatible con llama.cpp. El autor indica que no hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion, aunque pueden solicitarse mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto en ingles como modelo base (sin ajuste de instrucciones).
- Punto de partida para ajuste fino supervisado, destilacion y experimentos de investigacion.
- Ejecucion local en CPU y GPU mediante llama.cpp y herramientas compatibles con GGUF.
- Compatible con endpoints (tag endpoints_compatible del Hub).
- Razonamiento, codigo, matematicas, tool calling, agentes, vision y audio: no se documentan en la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.

## Casos de uso

- Experimentos academicos de entrenamiento y evaluacion de modelos pequenos: al ser un checkpoint base de 1,15B entrenado desde cero con JAX/Flax y licencia Apache 2.0, resulta adecuado para reproducir pipelines de preentrenamiento y medir escalado en el rango de los mil millones de parametros.
- Ajuste fino supervisado en local para tareas de dominio en ingles: el modelo puede servir de base para fine-tuning con datasets propios y desplegarse despues en GGUF en hardware de consumo.
- Despliegue en entornos con recursos muy limitados: las variantes Q2_K y Q3_K_S (0,6 GB) permiten inferencia en CPU o en GPUs con poca memoria, util para prototipos y pruebas de concepto.
- Investigacion sobre cuantizacion: la disponibilidad de doce variantes GGUF (desde Q2_K hasta f16) facilita estudios comparativos de calidad y perplejidad entre niveles de cuantizacion.
- Generacion de texto en ingles como componente de pipelines mayores: el modelo puede integrarse como modulo de continuacion de texto o scoring en sistemas donde no se requiere un asistente conversacional.
- Educacion y formacion en IA open source: el modelo y sus cuantizaciones permiten demostrar el ciclo completo de un modelo open (entrenamiento desde cero, publicacion en el Hub, cuantizacion y ejecucion local) con requisitos de hardware modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 0,6 GB para Q2_K y Q3_K_S; 0,7 GB para Q3_K_M, Q3_K_L e IQ4_XS; 0,8 GB para Q4_K_S y Q4_K_M; 0,9 GB para Q5_K_S y Q5_K_M; 1,0 GB para Q6_K; 1,3 GB para Q8_0; 2,4 GB para f16. A estos valores hay que anadir la memoria para el contexto KV.
- GPU recomendadas: no hay datos especificos del autor; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede alojar las cuantizaciones Q4 a Q8 con holgura; GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM para las cuantizaciones habituales, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, entre otros); el modelo original es de libreria transformers, aunque esta version esta en GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| GW-1B-Base (esta ficha, GGUF) | 1,15B | no disponible | Apache 2.0 | GGUF | no disponible |
| Modelos base de ~1B de la familia Llama | no disponible en esta ficha | no disponible | licencia propia de Meta | safetensors/GGUF | no disponible |
| Modelos base de ~1B de la familia Qwen | no disponible en esta ficha | no disponible | licencia propia | safetensors/GGUF | no disponible |

No se dispone en la informacion proporcionada de datos verificados de modelos comparables para establecer una comparativa cuantitativa; la tabla refleja unicamente la categoria y los datos conocidos de esta ficha, marcando como "no disponible" el resto.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde de forma fiable a instrucciones conversacionales ni a formatos de chat; requiere fine-tuning o prompting cuidadoso.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos de tamano similar es desconocido.
- Riesgo de alucinacion y de generacion de contenido sesgado o incorrecto inherente a un modelo base entrenado sobre datos web (fineweb-edu); no se documentan medidas de mitigacion.
- Longitud de contexto no disponible: debe verificarse en la configuracion del modelo original antes de usarlo en tareas que requieran ventanas largas.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion; las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben cumplirse las condiciones de la licencia (incluir aviso de copyright y licencia).
- El modelo esta pensado para experimentacion e investigacion; no se recomienda su uso en produccion sin evaluacion previa y ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GW-1B-Base-GGUF
- Modelo base: https://huggingface.co/GW1B/GW-1B-Base
- Lista de descargas del autor: https://hf.tst.eu/model#GW-1B-Base-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
