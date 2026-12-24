# Hearmeman/krea2-loras

## Resumen

`Hearmeman/krea2-loras` es un repositorio que agrupa un conjunto de adaptadores LoRA (Low-Rank Adaptation) para el modelo de generacion de imagen a partir de texto `krea/Krea-2-Raw`, publicados por el usuario Hearmeman (HearmemanAI). No es un modelo de lenguaje ni un modelo base: es una coleccion de adaptadores de bajo rango que se apilan sobre Krea 2 para especializar la generacion en conceptos concretos de caracter anatomico y escenas de contenido para adultos, con etiqueta `not-for-all-audiences`.

El repositorio funciona como espejo de las versiones publicadas en CivitAI, con el mismo checksum SHA-256 por archivo, de modo que los pesos puedan descargarse mediante una URL `resolve` sin necesidad de cuenta. Cada adaptador es de concepto unico y esta pensado para combinarse: un adaptador de escena, adaptadores de cuerpo y anatomia y un adaptador de realismo fotografico.

Su relevancia es acotada y de nicho: interesa a quien ya trabaje con Krea 2 en ComfyUI y necesite control fino sobre atributos corporales y estetica de camara movil. El repo ocupa 3,3 GB, no tiene descargas registradas y cuenta con 3 likes en el momento de la consulta. La licencia es la `krea-2-community-license`, heredada del modelo base, y los idiomas soportados no estan disponibles porque el pipeline es text-to-image, no text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base `krea/Krea-2-Raw`; arquitectura del base no disponible |
| Parametros totales | No disponible (el repositorio contiene multiples adaptadores; el mayor archivo listado es de 469 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | No disponible |
| Licencia | `krea-2-community-license` (etiqueta `license: other`), heredada de `krea/Krea-2-Raw` |
| Formato de pesos | safetensors (adaptadores LoRA individuales, tamano por archivo entre 114 MB y 469 MB) |
| Pipeline | text-to-image |
| Modelo base | `krea/Krea-2-Raw` |
| Compatibilidad declarada | ComfyUI |
| Tamano del repositorio | 3,3 GB |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-23 |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: son adaptadores LoRA de bajo rango que se inyectan en las capas del modelo base `krea/Krea-2-Raw`. La nomenclatura de los archivos revela parte del esquema de entrenamiento: varios nombres incluyen el rango y el paso o epoca (`krea2_innie_r16_step704`, `HMCum_krea2_epoch30`, `HMBreasts_krea2_epoch12`, `SBBT_B_e46`, `SWWH_krea2_epoch32`, `PussyHM_krea2_epoch10`), lo que indica entrenamientos con rango 16 en al menos un caso y checkpoints por epoca o paso. No se documenta el numero de imagenes de entrenamiento, la composicion del dataset, la tasa de aprendizaje ni si hubo etapas de ajuste adicionales.

La innovacion practica del conjunto es su diseno compositivo: cada adaptador cubre un concepto aislado con una palabra de disparo (trigger) y una fuerza recomendada, y estan pensados para apilarse (escena + anatomia + realismo) sin reentrenar. Algunos incluyen versiones alternativas del mismo concepto (por ejemplo, SBBT V1 y V2, o HMBreasts V1 y V2.0) con fuerzas distintas, lo que permite comparar checkpoints. No se dispone de informacion sobre tecnica de entrenamiento, regularizacion, uso de captions automaticos ni metodos de evaluacion.

## Capacidades

- Generacion de imagen a partir de texto sobre el modelo base Krea 2, especializada en conceptos concretos mediante LoRA.
- Control de anatomia y complexion corporal: adaptadores para cuerpo femenino y masculino, pecho, cintura y cadera, y anatomia genital.
- Control de escenas y actos explicitos mediante adaptadores especificos con palabra de disparo dedicada.
- Estetica fotografica realista: el adaptador HM1Girl apunta a realismo de camara de movil, y la model card menciona un adaptador de realismo como tercera capa apilable.
- Composicion de adaptadores: los LoRA se apilan entre si y con el modelo base, permitiendo combinaciones de escena, cuerpo y estilo.
- Integracion con ComfyUI como runtime principal declarado, con soporte de fuerza (strength) por adaptador.
- Palabras de disparo (trigger) documentadas por adaptador, con fuerzas recomendadas cuando el autor las indica.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes para proyectos artisticos para adultos en ComfyUI: el usuario carga Krea 2 y apila los adaptadores de escena y anatomia con las fuerzas recomendadas (por ejemplo, 0.8 para SBBT V2, 1.0 para HMBreasts V2.0) para obtener un control reproducible del resultado.
- Automatizacion de descargas en pipelines sin cuenta: al ser un espejo con URLs `resolve` directas y checksum SHA-256 coincidente con CivitAI, puede integrarse en scripts de aprovisionamiento de modelos o en infraestructura efimera (Runpod) que descarga pesos por linea de comandos.
- Reproducibilidad de resultados de terceros: al fijar el archivo exacto y su fuerza, un equipo puede replicar una configuracion concreta publicada en CivitAI sin depender de la interfaz web.
- Evaluacion comparativa de checkpoints: disponer de versiones V1 y V2 del mismo concepto permite medir diferencias de fidelidad o de deriva estetica manteniendo fijo el modelo base y el resto de la pila de adaptadores.
- Personalizacion de estetica de camara movil en retratos: el adaptador HM1Girl, con trigger opcional `hm1girl`, sirve para sesgar la salida hacia una apariencia de fotografia amateur de telefono, util en proyectos de personajes consistentes.
- Prototipado rapido en plantillas de despliegue: la model card enlaza una plantilla de Runpod todo-en-uno en la que se instala Krea 2 y se pega el enlace de descarga del LoRA en la pestana correspondiente, lo que reduce el tiempo de puesta en marcha a minutos.
- Curaduria de conjuntos apilables: un equipo puede construir bibliotecas internas de adaptadores por concepto con su trigger y fuerza asociada, documentando combinaciones validadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas) para ningun adaptador.

## Requisitos de hardware

- VRAM para inferencia: depende integramente de `krea/Krea-2-Raw`, cuyas especificaciones no estan disponibles en la informacion proporcionada. Los adaptadores en si anaden una huella pequena: los archivos individuales van de 114 MB (HM1Girl-V1) a 469 MB (HMBreasts V2.0), y el repo completo ocupa 3,3 GB en disco.
- GPU recomendadas: no disponible para el modelo base. La model card enlaza una plantilla de despliegue en Runpod, lo que sugiere ejecucion en GPU de centro de datos alquilada, pero no se detalla el modelo de GPU.
- GPU de consumo: no disponible. No hay datos sobre si Krea 2 cabe en tarjetas de consumo como la RTX 4090.
- Opciones de despliegue: ComfyUI es el runtime declarado y el unico documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline text-to-image de este tipo).
- Servicios y plantillas: plantilla "ComfyUI All-in-One" de Runpod, guia escrita en CivitAI y video de configuracion de 5 minutos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hearmeman/krea2-loras` | Coleccion de LoRA sobre Krea-2-Raw | No disponible (adaptadores de 114-469 MB) | No disponible | krea-2-community-license | Hugging Face y CivitAI |
| `Hearmeman/minimax-h3-loras` | Coleccion de LoRA (otro modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| `krea/Krea-2-Raw` | Modelo base text-to-image | No disponible | No disponible | krea-2-community-license | Hugging Face |
| LoRA de CivitAI para Krea 2 | Adaptadores individuales | No disponible | No disponible | Variable segun autor | CivitAI |

La comparativa directa con otras colecciones de LoRA de la misma categoria no es posible con los datos disponibles: no se dispone de parametros, contexto ni rendimiento de los modelos alternativos.

## Limitaciones y advertencias

- Contenido para adultos explicito: el repositorio esta etiquetado `not-for-all-audiences` y `nsfw`; no es apto para entornos de produccion generalistas ni para usuarios no adultos.
- Riesgo legal y de cumplimiento: la generacion de imagenes sexuales de personas reales o con apariencia de menores puede ser ilegal en la jurisdiccion del usuario. El autor no documenta controles de seguridad ni filtros.
- Licencia restrictiva: la `krea-2-community-license` es una licencia comunitaria con condiciones propias; hay que leer el texto en el repositorio del modelo base antes de cualquier uso comercial. El uso comercial de salidas con contenido explicito puede ademas chocar con los terminos de la plataforma de despliegue.
- Ausencia total de evaluacion: no hay benchmarks, ni analisis de sesgos, ni evaluacion de calidad, ni documentacion de las imagenes de entrenamiento, por lo que el riesgo de artefactos anatomicos y de deriva estetica no esta cuantificado.
- Deriva por apilado: la model card recomienda fuerzas concretas por adaptador (0,75 a 2,0 segun el caso); apilar varios adaptadores puede saturar la atencion y degradar el resultado, y no se documentan combinaciones validadas ni limites.
- Discrepancias de version: coexisten versiones del mismo concepto (SBBT V1/V2, HMBreasts V1/V2.0) con fuerzas distintas; usar el archivo equivocado produce resultados diferentes sin aviso.
- Repositorio con traccion minima: 0 descargas registradas y 3 likes, lo que reduce la probabilidad de que los fallos esten reportados o resueltos.
- Contexto vacio en idiomas: los idiomas soportados no estan disponibles porque el modelo no procesa texto como un LLM; las palabras de disparo son tokens literales y deben escribirse exactamente como se indica.
- Dependencia del base: cualquier cambio en `krea/Krea-2-Raw` o en su version de ComfyUI puede alterar la calidad de los adaptadores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/krea2-loras
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia: https://huggingface.co/krea/Krea-2-Raw
- Perfil de CivitAI del autor: https://civitai.com/user/HearmemanAI
- Sitio del autor: https://hearmemanai.com/
- Kit "InfluencerMaxxing101": https://hearmemanai.com/influencer-maxxing/
- Plantilla ComfyUI All-in-One en Runpod: https://get.runpod.io/comfyui-all-in-one
- Guia escrita de configuracion: https://civitai.com/articles/42096
- Video de configuracion: https://www.youtube.com/watch?v=IFBi1PAi0tk
- Discord: https://discord.gg/ZVWVhT43GW
- Coleccion de LoRA MiniMax H3: https://huggingface.co/Hearmeman/minimax-h3-loras
- Listados de LoRA en CivitAI: https://civitai.com/models/2811208 · https://civitai.com/models/2740401 · https://civitai.com/models/3081687 · https://civitai.com/models/2967466 · https://civitai.com/models/2732306 · https://civitai.com/models/2750024 · https://civitai.com/models/2753674 · https://civitai.com/models/2803162 · https://civitai.com/models/2728158 · https://civitai.com/models/2814261
