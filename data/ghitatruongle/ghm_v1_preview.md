# ghitatruongle/GHM_V1_Preview

## Resumen

GHM V1 - Preview es un adaptador LyCORIS de tipo LoKr con DoRA entrenado sobre el modelo de generacion musical ACE-Step 1.5 base (`ACE-Music/acestep-v15-base`). Lo desarrolla el usuario ghitatruongle y su proposito es especializar un modelo generativo de audio en musica patrimonial vietnamita de Hue: el canto de Ca Hue, el ensemble cortesano Nha nhac cung dinh Hue y piezas instrumentales solistas de dan nguyet y ken bop. No es un modelo independiente, sino un conjunto de pesos de bajo rango que se aplican sobre el modelo base para redirigir su comportamiento generativo hacia este repertorio concreto.

El adaptador es extremadamente ligero: 272 modulos LyCORIS y 1.081.344 parametros entrenables, empaquetados en un fichero `lokr_weights.safetensors` de 6,17 MB. La relevancia de esta publicacion es de nicho: demuestra como un fine-tuning de bajo coste puede capturar fraseo vocal autentico, ornamentos pentatonicos e instrumentacion tradicional a partir de descripciones textuales, algo dificil de obtener con un modelo generico de musica.

Se trata de una version Preview. El autor indica que la condicionalizacion estructurada mediante metadatos (`bpm`, `keyscale`, `timesignature`) queda planificada para la version oficial GHM V1, por lo que en esta entrega el control se ejerce unicamente mediante etiquetas de estilo y caption textual. La ficha se limita a lo declarado en la model card; no hay informacion sobre evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LyCORIS (LoKr con DoRA) sobre ACE-Step 1.5 base, modelo de generacion musical |
| Parametros totales | 1.081.344 parametros entrenables en el adaptador (272 modulos LyCORIS); el modelo base no se especifica |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | other (no se detallan los terminos) |
| Formato de pesos | safetensors (`lokr_weights.safetensors`, 6,17 MB) |

## Arquitectura y entrenamiento

El adaptador emplea LoKr, una descomposicion de bajo rango basada en productos de Kronecker, combinada con DoRA (weight-decomposed low-rank adaptation), que separa la magnitud y la direccion de los pesos para mejorar la estabilidad del ajuste fino. Se compone de 272 modulos LyCORIS inyectados en el modelo base ACE-Step 1.5, que es el encargado de la sintesis de audio condicionada por texto. El adaptador no modifica la arquitectura del modelo base, solo sus pesos en las capas seleccionadas.

El entrenamiento siguio un curriculo declarado por el autor en cuatro etapas: P1-A centrada en Nha nhac, P1-B con Ca Hue mas repeticion de Nha nhac, P2 con instrumentos solistas y nuevas piezas de Nha nhac y Ca Hue, y P3 con un pulido profundo sobre 76 segmentos. La model card no detalla el volumen de datos, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican los hiperparametros de entrenamiento mas alla del linaje de etapas.

## Capacidades

- Generacion de musica a partir de texto (text2music) con el modelo base ACE-Step 1.5 y el adaptador aplicado.
- Generacion de canto vocal en vietnamita con dialecto de Hue para piezas de Ca Hue, incluyendo letra proporcionada por el usuario.
- Generacion instrumental con la etiqueta `[Instrumental]` para piezas sin voz.
- Reproduccion de instrumentacion tradicional: ensemble cortesano de Nha nhac, dan nguyet y ken bop en piezas solistas.
- Modo Golden Cover para transformar audio de referencia, con control de `cover_noise_strength` y `audio_cover_strength`.
- Condicionalizacion mediante etiquetas de activacion: `hue_heritage_vocal`, `hue_heritage_nha_nhac` y `hue_heritage_solo_instrument`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues limitadas a vietnamita e ingles en las etiquetas y captions.
- Modo thinking, vision o audio de entrada: no disponible.

## Casos de uso

- Produccion de maquetas de Ca Hue para musicologia: el adaptador permite generar versiones sinteticas de piezas como Nam Binh o Hanh Van a partir de un caption descriptivo, utiles para comparar fraseo y ornamentacion antes de una grabacion real.
- Archivo y divulgacion patrimonial: generar interpretaciones de referencia de Nha nhac cung dinh Hue para museos o centros culturales que necesiten material audio sin depender de grabaciones historicas.
- Composicion de bandas sonoras de tematica vietnamita: un estudio puede usar el modelo con la etiqueta `hue_heritage_nha_nhac` para obtener una capa de ensemble cortesano en una produccion audiovisual.
- Educacion musical: generar ejercicios instrumentales solistas con `hue_heritage_solo_instrument` para que estudiantes de dan nguyet o ken bop practiquen sobre acompanamiento sintetico.
- Restauracion creativa y covers: el modo Golden Cover con `cover_noise_strength` 0,5 y `audio_cover_strength` 0,75 permite reestilizar una grabacion existente manteniendo su estructura armonica.
- Prototipado rapido de letras y melodia: un letrista puede iterar letras en vietnamita con el modo vocal y evaluar como encajan en el fraseo tradicional antes de contratar interpretes.
- Investigacion sobre adaptacion de bajo rango: sirve como caso de estudio de LoKr + DoRA aplicado a generacion de audio, con un adaptador de apenas 1,08 M de parametros.

## Benchmarks y rendimiento

La model card incluye comprobaciones acusticas sobre holdout y benchmarks internos, no comparativas estandarizadas con otros modelos. Se reproducen tal cual:

| Prueba | Metricas declaradas |
|---|---|
| Ca Hue Nam Binh (cover) | Chroma Similarity 99,80 %, HNR 14,21 dB, HPR 15,01 dB |
| Ca Hue Hanh Van (cover) | Chroma Similarity 99,89 %, HNR 13,03 dB, Jitter 1,102 % |
| Nha nhac Xuan nu (holdout cover) | Chroma Similarity 99,68 %, Crest Factor 14,24 dB, HPR 14,52 dB, Transients 260, Noise 700Hz 11,72 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Depende enteramente del modelo base ACE-Step 1.5, no del adaptador, que ocupa 6,17 MB.
- GPU recomendadas: no disponible. Al ser un adaptador sobre un modelo de generacion musical, se requiere la GPU capaz de ejecutar ACE-Step 1.5; el autor no especifica cuales.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se carga con la libreria `lycoris` sobre el pipeline de ACE-Step 1.5. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a generacion musical).
- Latencia y throughput: no disponible. Los ajustes recomendados son 32 pasos de inferencia, sampler euler y guidance scale 4,0, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores comparables de musica patrimonial vietnamita ni de resultados que permitan una comparacion cuantitativa con otras alternativas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GHM V1 - Preview | 1.081.344 (adaptador) | no disponible | other | Hugging Face |
| ACE-Step 1.5 base | no disponible | no disponible | no disponible | Hugging Face (`ACE-Music/acestep-v15-base`) |
| Alternativas de musica generativa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una version Preview: el autor advierte que la condicionalizacion estructurada por metadatos (`bpm`, `keyscale`, `timesignature`) no esta implementada y se pospone a la version oficial GHM V1.
- El adaptador solo funciona junto al modelo base ACE-Step 1.5; no es un modelo autonomo y hereda todas las limitaciones de este.
- La licencia es "other" sin terminos detallados: es imprescindible contactar con el autor y revisar la licencia del modelo base antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere una publicacion muy reciente y sin validacion externa.
- Las metricas acusticas declaradas (Chroma Similarity en torno al 99 %) proceden del propio autor y no han sido verificadas de forma independiente; deben interpretarse con cautela.
- Idiomas limitados a vietnamita e ingles: no hay soporte declarado para castellano ni otras lenguas.
- Riesgo de alucinacion musical: el modelo puede generar ornamentos o instrumentaciones que no correspondan al repertorio tradicional si el caption es ambiguo.
- Sesgos: el entrenamiento se centra en un repertorio regional concreto (Hue), por lo que puede no representar otras tradiciones musicales vietnamitas.
- No se documentan sesgos demograficos, etnicos o de otro tipo, ni estrategias de mitigacion.
- No hay informacion sobre el dataset de entrenamiento, lo que impide evaluar posibles problemas de derechos sobre las grabaciones originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghitatruongle/GHM_V1_Preview
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/acestep-v15-base
- Libreria LyCORIS: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
