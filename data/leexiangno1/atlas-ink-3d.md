# LeeXiangNO1/atlas-ink-3d

## Resumen

AtlasInk3D v1 es un paquete de pesos y configuracion de inferencia publicado bajo licencia MIT por el usuario LeeXiangNO1, orientado a la deteccion de tinta en 3D sobre los rollos carbonizados de Herculano mediante tomografia sincrotron. No es un modelo de lenguaje: es un sistema de vision 3D compuesto por una red de topologia y modelo de valles (`atlas_topo_net_v1.safetensors`) y cinco lectores de mascara de pelado de la segunda ola (`m6_raw`, `w2_m4pu_ep02`, `w2_arg_ep02`, `w2_rv3_ep08`, `w2_v4pu_ep04`, en formato `.pth`).

El paquete se presenta como la entrega oficial de pesos abiertos para el Vesuvius Challenge (premio de 150.000 USD de deteccion de tinta 3D) y declara cumplimiento estricto con restricciones del concurso: uso exclusivo de recortes locales de hasta 2,50 mm (`256³`), sin mallas externas, sin entrenamiento con el tercio superior reservado de GP, sin escaneos secundarios y sin fugas de evaluacion.

Su relevancia actual es acotada pero especifica: ofrece una linea base reproducible y verificable (manifiesto SHA-256 y registro de 605 regiones de entrenamiento) para investigadores que trabajan en reconstruccion de patrimonio cultural, procesado de CT de alta resolucion y segmentacion volumetrica con modelos de vision 3D. El repositorio ocupa 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision 3D en PyTorch: modelo de topologia y valles (stage 1) mas cinco lectores de mascara de pelado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision 3D, no de texto); entrada volumetrica de recortes de 256³ |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`atlas_topo_net_v1.safetensors`) y PyTorch `.pth` (cinco lectores) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de las redes (capas, bloques, atencion o convoluciones 3D). Se sabe que el sistema se organiza en dos etapas: una primera etapa de topologia quirurgica y modelo de valles (`atlas_topo_net_v1`) y una segunda etapa formada por cinco lectores de paridad de mascara de pelado pertenecientes a cinco linajes distintos de la "Wave-2". La entrada son recortes volumetricos de 256³ correspondientes a regiones locales de hasta 2,50 mm, obtenidos de tomografia sincrotron de los rollos de Herculano.

El entrenamiento se documenta mediante un registro de auditoria de 605 filas (`training_regions.csv`) que enumera las regiones empleadas. La model card afirma explicitamente que no se usaron mallas externas, escaneos secundarios, checkpoints privados de terceros ni el tercio superior reservado de GP, y que no hay fugas de evaluacion. No se indica el numero de tokens, el volumen de datos de entrenamiento en vóxeles, ni si se aplicaron tecnicas de refinamiento como RLHF o DPO (no aplicables en este dominio). Tampoco se describe ninguna innovacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de tinta en volumenes 3D procedentes de tomografia sincrotron de rollos carbonizados.
- Segmentacion de superficies y modelado de valles topologicos sobre recortes de 256³.
- Inferencia zero-shot sobre recortes no vistos del conjunto `eval_p0` (20 recortes retenidos).
- Produccion de mapas de probabilidad de tinta evaluables con metricas ROC y PR.
- Control de falsos positivos en regiones en blanco (por ejemplo, `PHerc0800_blank`).
- Verificacion de integridad de pesos mediante manifiesto SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento extendido, vision 2D generica ni audio.

## Casos de uso

- Reconstruccion de texto en rollos de Herculano: el modelo se aplica sobre recortes de 256³ de tomografia sincrotron para generar mapas de probabilidad de tinta que despues se proyectan sobre la superficie del papiro y se pasan a un pipeline de lectura epigrafica.
- Investigacion academica en patrimonio cultural: sirve como linea base reproducible (MIT, con manifiesto SHA-256 y registro de 605 regiones) para comparar nuevos metodos de deteccion de tinta 3D sin depender de checkpoints privados.
- Validacion de pipelines de CT de alta resolucion: los recortes de hasta 2,50 mm permiten comprobar la calidad de la reconstruccion volumetrica antes de escalar a volumenes completos.
- Deteccion de falsos positivos en zonas en blanco: la metrica `PHerc0800_blank` (maximo 0,259 y 0,0000 % por encima de 0,35 %) permite calibrar umbrales en regiones sin tinta conocida.
- Auditoria de cumplimiento en competiciones: el registro `training_regions.csv` y el manifiesto SHA-256 facilitan demostrar que un envio respeta las reglas de un concurso (sin mallas externas, sin escaneos secundarios, sin fugas de evaluacion).
- Desarrollo de herramientas de segmentacion volumetrica: los cinco lectores de mascara de pelado pueden reutilizarse como componentes de ensemble o como referencia para entrenar modelos propios de segmentacion de superficies en volumenes 3D.
- Reproducibilidad de resultados publicados: la configuracion portable `atlas_ink_3d_v1.json` permite replicar las metricas de la tabla de benchmarks en un entorno local con PyTorch.

## Benchmarks y rendimiento

Resultados zero-shot sobre `eval_p0` (20 recortes retenidos), segun la model card:

| Metrica | Stock `v2.8` (privado `sf3`) | Fixed `v2.8` (`NoVersoFlip`) | AtlasInk3D v1 (MIT, sin `sf3`) |
|---|---:|---:|---:|
| Legacy 7-Seg (ROC / PR) | 0,8753 / 0,8977 | 0,8753 / 0,8977 | 0,8840 / 0,9060 |
| Blind Lockbox 12 (ROC / PR) | 0,7431 / 0,7280 | 0,7855 / 0,7814 | 0,8049 / 0,7988 |
| Exact `d0` Surface (ROC / PR) | 0,7412 / 0,7273 | 0,7830 / 0,7800 | 0,8037 / 0,7987 |
| Off-Sheet `bleed35` (menor es mejor) | 0,788 | 0,788 | 0,769 |
| `PHerc0800_blank` (max / >0,35 %) | 0,256 / 0,0000 % | 0,256 / 0,0000 % | 0,259 / 0,0000 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con modelos de vision 3D genericos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,4 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM depende del tamano real de las redes, no indicado.
- GPU recomendadas: no disponible. Al tratarse de inferencia sobre volumenes 256³ en PyTorch, se requiere una GPU con memoria suficiente para tensores 3D; no se especifica modelo concreto (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: inferencia local con PyTorch y la configuracion `atlas_ink_3d_v1.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Blind Lockbox 12, ROC / PR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtlasInk3D v1 | no disponible | recortes 256³ | 0,8049 / 0,7988 | MIT | publico (Hugging Face) |
| Stock `v2.8` (privado `sf3`) | no disponible | recortes 256³ | 0,7431 / 0,7280 | no disponible (privado) | no disponible |
| Fixed `v2.8` (`NoVersoFlip`) | no disponible | recortes 256³ | 0,7855 / 0,7814 | no disponible | no disponible |

No se dispone de comparativas con otros modelos de deteccion de tinta 3D ajenos al Vesuvius Challenge en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al operar sobre tomografia sincrotron de rollos de Herculano, el rendimiento fuera de ese dominio (otros materiales, otras resoluciones de CT) no esta documentado.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos de tinta en regiones sin tinta; la metrica `PHerc0800_blank` (max 0,259, 0,0000 % > 0,35 %) acota ese riesgo en el conjunto de evaluacion.
- Limitaciones de contexto o idioma: la entrada esta restringida a recortes locales de hasta 2,50 mm (256³); no se documenta el comportamiento sobre volumenes completos ni sobre escalas distintas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; el aviso de copyright y la licencia deben conservarse.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline en Hugging Face; se recomienda validar los pesos con `WEIGHTS_SHA256_MANIFEST.json` antes de desplegar. No se documentan requisitos de VRAM ni latencias, por lo que el dimensionamiento en produccion debe medirse localmente.

## Enlaces

- Hugging Face: https://huggingface.co/LeeXiangNO1/atlas-ink-3d
- Repositorio de codigo: https://github.com/laoniandisko/atlas-ink-3d
- Vesuvius Challenge (contexto del concurso): no disponible en la informacion proporcionada.
