# mradermacher/MiniCPM5-1B-Pashto-GGUF

## Resumen

MiniCPM5-1B-Pashto-GGUF es la distribucion en formato GGUF del modelo nassimjp/MiniCPM5-1B-Pashto, una adaptacion del modelo base MiniCPM5-1B de OpenBMB orientada al pastun (پښتو) y otras lenguas de la esfera perso-arabe. La publica mradermacher, un conocido cuantizador de la comunidad, que genera versiones estaticas en distintos niveles de compresion para su uso con llama.cpp y derivados. El modelo pesa 1.080.774.144 parametros (aproximadamente 1,08 mil millones) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de "tokenizer surgery": la adaptacion del vocabulario del modelo base para cubrir pastun, urdu, persa y arabe, algo poco frecuente en modelos de este tamano. Por otro, ofrece un paquete de cuantizaciones listo para desplegar en hardware modesto, desde CPU hasta GPU de consumo, lo que facilita la experimentacion con lenguas de bajos recursos.

Conviene subrayar que el repositorio es exclusivamente de cuantizacion: no se ha realizado ningun ajuste fino adicional sobre el modelo (asi lo indican las etiquetas has-not-been-finetuned y has-not-been-supervised-finetuned). La model card no documenta arquitectura detallada, datos de entrenamiento ni resultados de evaluacion, por lo que buena parte de las especificaciones tecnicas figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5 de OpenBMB; detalles no disponibles) |
| Parametros totales | 1.080.774.144 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ps (pastun), ur (urdu), fa (persa), ar (arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 10,0 GB (conjunto de todas las cuantizaciones) |
| Libreria declarada | transformers |
| Modelo base | nassimjp/MiniCPM5-1B-Pashto |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MiniCPM5 de OpenBMB, una saga de modelos densos de pequeno tamano disenados para despliegue eficiente. El repositorio que nos ocupa no documenta la configuracion interna (numero de capas, dimension oculta, cabezas de atencion ni funcion de activacion), por lo que esos datos deben consultarse en la model card del modelo base original.

El rasgo tecnico mas destacable es la modificacion del tokenizador ("tokenizer surgery") para incorporar cobertura del pastun, urdu, persa y arabe. Este tipo de intervencion amplia el vocabulario y reajusta los embeddings de entrada y salida, lo que suele mejorar la eficiencia de tokenizacion en esas lenguas (menos tokens por palabra) y, con ello, el rendimiento efectivo en contexto. No se documenta si hubo entrenamiento adicional, RLHF o DPO; las etiquetas del repositorio indican explicitamente que no se ha aplicado ajuste fino supervisado sobre esta version. Las cuantizaciones son estaticas y no se ofrecen variantes ponderadas con imatrix en el momento de publicacion.

## Capacidades

- Generacion de texto conversacional en pastun, urdu, persa, arabe e ingles, gracias al vocabulario ampliado del tokenizador.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base MiniCPM5-1B.
- Soporte multilingue limitado a los cinco idiomas declarados; no se documenta cobertura adicional.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo de pensamiento explicito.
- No se documenta capacidad de vision, audio ni otras modalidades.
- Etiquetado como "not-for-all-audiences", lo que sugiere que el modelo puede generar contenido no apto para todos los publicos.

## Casos de uso

- Procesamiento de texto en pastun a bajo coste: el modelo puede emplearse para resumir, clasificar o reescribir documentos en pastun en entornos con recursos limitados, aprovechando las cuantizaciones Q4_K_M (0,8 GB) que caben en cualquier portatil.
- Traduccion asistida pastun-ingles: con 1,08 mil millones de parametros y vocabulario adaptado, resulta util como primer paso en pipelines de traduccion o para generar borradores que un revisor humano refine.
- Atencion al cliente en urdu o persa: despliegue en CPU o GPU de consumo para responder consultas frecuentes, con la ventaja de que el modelo completo en Q8_0 ocupa solo 1,3 GB.
- Prototipado rapido de aplicaciones multilingues: al estar en GGUF, se integra con llama.cpp, Ollama y bindings de Python, lo que permite validar ideas en minutos sin infraestructura dedicada.
- Investigacion sobre tokenizer surgery: sirve como caso de estudio para analizar como la expansion del vocabulario afecta a la calidad en lenguas de bajos recursos, comparando con el modelo base original.
- Filtrado y moderacion de contenido en arabe o persa: clasificacion de textos en estas lenguas en entornos con presupuesto de computo muy ajustado, aunque requiere validacion cuidadosa por el riesgo de alucinacion.
- Educacion y generacion de material didactico: elaboracion de ejercicios o explicaciones sencillas en pastun para plataformas de aprendizaje con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio GGUF ni la informacion proporcionada incluyen metricas de MMLU, HumanEval, GSM8K ni evaluaciones multilingues. Tampoco se ofrecen comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (Q2_K) y 2,3 GB (f16), incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones mayores; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien es viable en CPU pura.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La libreria declarada es transformers, pero el formato entregado es GGUF.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una generacion fluida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-1B-Pashto (este) | 1,08 B | no disponible | en, ps, ur, fa, ar | Apache 2.0 | GGUF |
| MiniCPM5-1B (base) | ~1,08 B | no disponible | principalmente en, zh | Apache 2.0 | safetensors |
| Qwen2.5-1.5B | 1,5 B | 32 768 | multilingue amplio | Apache 2.0 | safetensors, GGUF |
| Llama 3.2-1B | 1,2 B | 131 072 | multilingue (8 idiomas) | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se limita a datos publicos de cada familia; no se dispone de evaluaciones cruzadas que permitan afirmar cual rinde mejor en pastun o urdu. La principal ventaja diferencial de este modelo es el vocabulario adaptado a lenguas perso-arabes, frente a alternativas con tokenizadores centrados en ingles y chino.

## Limitaciones y advertencias

- Riesgo de alucinacion: con solo 1,08 mil millones de parametros, la fiabilidad factografica es limitada; no debe usarse como fuente de verdad sin verificacion.
- Sesgos conocidos: no documentados, pero el modelo base puede arrastrar sesgos de sus datos de entrenamiento, especialmente en temas culturales o politicos.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar casos de uso con documentos largos.
- Cobertura idiomatica desigual: aunque declara cinco idiomas, el rendimiento en pastun puede ser inferior al de ingles por la escasez de datos de entrenamiento en esa lengua.
- Etiqueta "not-for-all-audiences": el modelo puede producir contenido inapropiado; requiere filtros en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y de los datos de entrenamiento.
- Sin ajuste fino supervisado: no ha pasado por SFT ni RLHF en esta version, por lo que la calidad de las respuestas conversacionales puede ser inferior a la de modelos alineados.
- Cuantizaciones estaticas: no hay variantes con imatrix, lo que puede penalizar la calidad en los niveles mas bajos (Q2_K, Q3_K_S).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-1B-Pashto-GGUF
- Modelo base: https://huggingface.co/nassimjp/MiniCPM5-1B-Pashto
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MiniCPM5-1B-Pashto-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa patrocinadora del cuantizador: https://www.nethype.de/
