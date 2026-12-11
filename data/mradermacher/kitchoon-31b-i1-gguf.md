# mradermacher/Kitchoon-31B-i1-GGUF

## Resumen

Kitchoon-31B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo SubMaroon/Kitchoon-31B, publicada por mradermacher. El modelo base es un fine-tune de 30.697.345.596 parametros (aproximadamente 31B) orientado a roleplay y conversacion, construido sobre la familia Gemma (la model card lo etiqueta como "gemma4") y afinado con tecnicas antislop y ftpo, segun las etiquetas del autor. Esta publicacion no es un modelo nuevo, sino la version cuantizada para inferencia local eficiente.

La relevancia practica de este repositorio esta en que ofrece el modelo en una amplia gama de cuantizaciones (desde IQ1_S de 7,3 GB hasta Q6_K de 25,3 GB), lo que permite ejecutarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. El autor emplea cuantizaciones ponderadas con imatrix, que suelen preservar mejor la calidad que las cuantizaciones estaticas de tamano equivalente.

La informacion publicada es limitada: no se detallan licencia, idiomas soportados, pipeline ni resultados de benchmarks. La model card del cuantizador remite al modelo base para los detalles tecnicos y de entrenamiento, y advierte que se trata de un modelo de vision cuyos ficheros mmproj, si existen, residen en el repositorio estatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "gemma4" en los tags del autor) |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 ponderadas con imatrix); safetensors en el modelo base |
| Modelo base | SubMaroon/Kitchoon-31B |
| Tamano del repositorio | 334,8 GB |
| Descargas | 5079 |
| Likes | 1 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los tags indican "gemma4", lo que sugiere que deriva de la familia Gemma de Google, pero no se confirma el tipo exacto de transformer ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO).

Lo que si se documenta es el proceso de cuantizacion: mradermacher ha generado cuantizaciones i1 (imatrix) a partir del modelo base en formato Hugging Face, empleando un fichero imatrix propio (Kitchoon-31B.imatrix.gguf, 0,1 GB) para guiar la ponderacion de los tensores. Las etiquetas "antislop" y "ftpo" indican que el modelo base fue afinado para reducir respuestas genericas de baja calidad (slop) y con una variante de fine-tuning por preferencias, aunque no se aportan detalles tecnicos sobre estos procedimientos.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y juegos de rol.
- Roleplay y ERP (etiquetas explicitas del autor), incluyendo conversaciones multi-turno con personajes.
- Capacidades de vision: la model card del cuantizador indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico (no se confirma su disponibilidad real).
- Afinado antislop para reducir respuestas genericas y repetitivas.
- Conversacion en ingles (unico idioma declarado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo se declara ingles).
- Modo thinking: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones largas, lo que lo hace adecuado para aplicaciones de ficcion interactiva y juegos de rol por texto.
- Chat de entretenimiento para adultos: las etiquetas "rp" y "erp" indican un ajuste orientado a contenido explicito, util en plataformas de entretenimiento conversacional con las advertencias legales correspondientes.
- Despliegue local en GPU de consumo: con las cuantizaciones IQ4_XS (16,8 GB) o Q4_K_S (17,9 GB) puede ejecutarse en GPUs de 24 GB como la RTX 4090, lo que permite prototipar aplicaciones de roleplay sin infraestructura en la nube.
- Experimentacion con cuantizaciones: el repositorio incluye 23 variantes de cuantizacion, lo que permite comparar calidad y velocidad segun el hardware disponible, desde IQ1_S (7,3 GB) en equipos modestos hasta Q6_K (25,3 GB) en estaciones de trabajo.
- Generacion de dialogos para videojuegos: el modelo puede generar respuestas de personajes no jugadores (NPC) con personalidad consistente, integrándose mediante llama.cpp u Ollama en motores de juego.
- Investigacion sobre fine-tuning y alineacion: al estar etiquetado con "antislop" y "ftpo", sirve como caso de estudio para evaluar como estas tecnicas afectan a la calidad del dialogo en modelos de 31B.
- Creacion de contenido asistida: redaccion de dialogos y guiones con tono conversacional, aprovechando la ventana de contexto (no documentada) para mantener coherencia en textos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - IQ1_S: 7,3 GB; IQ1_M: 7,8 GB.
  - IQ2_XXS: 8,8 GB; IQ2_XS: 9,6 GB; IQ2_S: 10,3 GB; IQ2_M: 11,0 GB.
  - Q2_K: 12,0 GB; IQ3_XXS: 12,2 GB; IQ3_XS: 13,2 GB; IQ3_S: 13,9 GB; IQ3_M: 14,5 GB; Q3_K_M: 15,4 GB; Q3_K_L: 16,7 GB.
  - IQ4_XS: 16,8 GB; Q4_0: 17,8 GB; Q4_K_S: 17,9 GB; Q4_K_M: 18,8 GB; Q4_1: 19,6 GB.
  - Q5_K_S: 21,4 GB; Q5_K_M: 21,9 GB.
  - Q6_K: 25,3 GB.
- GPU recomendadas:
  - RTX 4090 (24 GB): IQ4_XS, Q4_K_S, Q4_K_M y Q5_K_S caben con margen limitado para contexto.
  - RTX 3090 (24 GB): mismas opciones que la 4090.
  - A100 40 GB / H100: todas las cuantizaciones, incluida Q6_K con contexto amplio.
  - GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB): IQ3_S, IQ3_M o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: si, en modelos de 24 GB con cuantizaciones Q4 y en modelos de 16 GB con cuantizaciones IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitchoon-31B-i1-GGUF | 30,7B | no disponible | no disponible | GGUF (i1) | Fine-tune de roleplay sobre base tipo Gemma, 23 cuantizaciones |
| SubMaroon/Kitchoon-31B | 30,7B | no disponible | no disponible | safetensors | Modelo base original del que derivan las cuantizaciones |
| mradermacher/Kitchoon-31B-GGUF | 30,7B | no disponible | no disponible | GGUF (estaticas) | Cuantizaciones estaticas del mismo modelo base |

No se dispone de informacion sobre modelos comparables de la misma categoria (roleplay de 31B) en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- El modelo esta orientado a roleplay y contenido explicito (ERP), lo que puede generar contenido inapropiado en contextos profesionales o públicos.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en cuantizaciones de baja calidad (IQ1, IQ2, Q2_K_S) donde la model card advierte de "very low quality".
- Las cuantizaciones por debajo de Q3 pierden calidad de forma notable; el autor recomienda IQ4_XS o Q4_K_S como equilibrio tamano/velocidad/calidad, y Q4_K_M como opcion rapida recomendada.
- Es un modelo de vision segun la model card, pero los ficheros mmproj no estan en este repositorio; si se necesita vision, hay que descargarlos del repositorio estatico.
- No hay datos de benchmarks, contexto ni proceso de alineacion, lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio ocupa 334,8 GB; conviene descargar solo la cuantizacion necesaria.
- El modelo base es un fine-tune de la comunidad; no se especifica el proceso de filtrado de datos, por lo que puede arrastrar sesgos del dataset original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kitchoon-31B-i1-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-31B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Kitchoon-31B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Kitchoon-31B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
