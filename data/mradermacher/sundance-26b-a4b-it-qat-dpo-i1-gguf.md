# mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-i1-GGUF es una coleccion de cuantizaciones GGUF (formato i1, generadas con imatrix) del modelo Sundance-26B-A4B-it-qat-DPO, publicado por mradermacher a partir del modelo base de alphawolfdev. El modelo subyacente es un modelo de lenguaje de aproximadamente 25.233 millones de parametros (25,2B) orientado a escritura creativa, roleplay y conversacion, con etiquetas que lo vinculan a la familia "gemma4" y a un estilo o tematica de siglo XIX. El sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos con unos 4.000 millones de parametros activos, aunque la model card disponible no lo confirma explicitamente.

La relevancia de esta publicacion es practica: mradermacher ofrece mas de veinte variantes de cuantizacion (desde IQ1_S de 8,4 GB hasta Q4_K_M de 16,9 GB) que permiten ejecutar un modelo de 25B en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos en precision completa. El repositorio incluye ademas un fichero imatrix para generar cuantizaciones propias y enlaza a un repositorio hermano con cuantizaciones estaticas y, segun la model card, ficheros mmproj para vision.

La informacion disponible sobre el modelo base es escasa: no se publican datos de entrenamiento, benchmarks ni licencia en la informacion proporcionada, por lo que esta ficha documenta con rigor lo que si consta (tamanos, cuantizaciones, idiomas declarados) y marca explicitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia "gemma4" segun etiquetas); posible MoE segun el sufijo A4B, no confirmado |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M; versiones estaticas en repositorio hermano |
| Idiomas soportados | Ingles y espanol (declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); pesos originales del modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas de la model card apuntan a la familia "gemma4", y el nombre "Sundance-26B-A4B" sigue la convencion habitual para modelos de mezcla de expertos con un total de 26B parametros y aproximadamente 4B activos por token, pero no hay documentacion que confirme numero de expertos, dimensiones de capas ni mecanismo de atencion. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO; el sufijo "it-qat-DPO" del nombre sugiere instruction tuning, cuantizacion consciente del entrenamiento (QAT) y optimizacion por preferencias directas (DPO), pero son inferencias a partir del nombre, no datos confirmados.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: mradermacher genera las variantes i1 con un fichero imatrix (matriz de importancia) que pondera los tensores segun su relevancia, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano. La model card incluye una tabla comparativa de tamanos y notas de calidad por variante (por ejemplo, IQ3_S "beats Q3_K*" o Q4_K_S como "optimal size/speed/quality"), asi como referencias a graficos de perplejidad de terceros. El repositorio tambien indica que el modelo es de vision y que los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional y creativo: la model card etiqueta el modelo como "creative-writing", "roleplay" y "conversational", con tematica o estilo "19th-century".
- Capacidad multimodal (vision): la model card afirma explicitamente "This is a vision model", con ficheros mmproj en el repositorio estatico; no se detallan tareas de vision concretas.
- Multilingue limitado: ingles y espanol declarados.
- Contenido para adultos: etiquetado como "nsfw" y "not-for-all-adversaries" (not-for-all-audiences), lo que indica que el modelo no aplica filtros estrictos de contenido.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa asistida en local: el modelo esta etiquetado especificamente para creative-writing y puede ejecutarse con las variantes Q4_K_M (16,9 GB) o Q4_K_S (15,6 GB) en una GPU de consumo de 24 GB, generando narrativa y ficcion sin depender de APIs externas.
- Roleplay y personajes conversacionales: las etiquetas roleplay, conversational y 19th-century indican un ajuste orientado a mantener personajes y estilo historico; las cuantizaciones IQ3/IQ4 permiten servir sesiones interactivas en equipos modestos.
- Prototipado de chatbots sin censura estricta: al estar marcado como nsfw y not-for-all-audiences, es adecuado para entornos controlados donde se requiere contenido adulto o sin filtros, siempre con las advertencias legales y de seguridad oportunas.
- Investigacion sobre cuantizacion: el fichero imatrix (0,2 GB) y el rango completo de variantes (de IQ1_S a Q4_K_M) permiten estudiar el compromiso calidad/tamano en un modelo de 25B, comparando perplejidad y comportamiento entre cuantizaciones.
- Despliegue en hardware limitado: las variantes IQ2 (9,4-10,5 GB) e IQ3 (11,4-13,9 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o en CPU con llama.cpp, algo relevante para pruebas offline y entornos sin acceso a la nube.
- Generacion de texto en espanol e ingles: al declarar ambos idiomas, puede emplearse para tareas de redaccion o conversacion bilingue en local, aunque la calidad relativa por idioma no esta documentada.
- Analisis de imagenes (si se usa con mmproj): la model card indica que es un modelo de vision; combinando los pesos GGUF con los ficheros mmproj del repositorio estatico podria procesarse imagen y texto, aunque no se detallan capacidades concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, con overhead adicional de contexto y KV cache):
  - IQ1_S / IQ1_M: 8,4-8,8 GB (calidad muy baja, "for the desperate" segun el autor).
  - IQ2_XXS a IQ2_M: 9,4-10,5 GB.
  - IQ3_XXS a Q3_K_L: 11,4-13,9 GB.
  - IQ4_XS / Q4_0 / Q4_K_S: 14,0-15,6 GB.
  - Q4_1 / Q4_K_M: 16,1-16,9 GB.
- GPU recomendadas: para Q4_K_M se necesita una GPU de 24 GB (RTX 3090, RTX 4090, A5000) o repartir capas entre GPU y CPU; las variantes IQ3 encajan en GPUs de 16 GB (RTX 4080, A4000); las IQ2 en GPUs de 12 GB (RTX 3060 12GB, RTX 4070).
- Cabe en GPU de consumo: si, en RTX 3060 12GB con cuantizaciones IQ2, en RTX 4080/4090 con IQ3/IQ4, y en RTX 4090 con Q4_K_M.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python, KoboldCpp) para GGUF; los ficheros mmproj requieren soporte multimodal de llama.cpp. vLLM y TGI no consumen GGUF directamente y requeririan los pesos originales del modelo base.
- Latencia y throughput estimados: no disponible. Al tratarse presumiblemente de un MoE con ~4B activos, el throughput deberia ser superior al de un denso de 25B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base que permitan una comparativa rigurosa. La siguiente tabla recoge unicamente lo que consta en la informacion proporcionada:

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO (i1-GGUF) | ~25,2B (posible MoE, ~4B activos) | no disponible | no disponible | GGUF i1 (20+ variantes) | Enfoque creative-writing/roleplay, vision, en/es, nsfw |
| Modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO | ~25,2B | no disponible | no disponible | Pesos transformers | Origen de las cuantizaciones |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo ajustado para roleplay y contenido nsfw, es previsible que reproduzca sesgos de sus datos de entrenamiento, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; solo se declaran ingles y espanol, sin datos de calidad por idioma.
- Restricciones de licencia: la licencia no aparece en la informacion proporcionada, por lo que no puede asumirse uso comercial sin verificar la licencia del modelo base en alphawolfdev/Sundance-26B-A4B-it-qat-DPO.
- Contenido para adultos: el modelo esta etiquetado como nsfw y not-for-all-audiences; no es adecuado para productos dirigidos a publico general sin filtros adicionales.
- Calidad de las cuantizaciones extremas: el propio autor advierte que IQ1_S e IQ1_M son "for the desperate" y Q2_K_S es "very low quality"; para produccion se recomienda Q4_K_S o Q4_K_M.
- Vision no verificada en este repositorio: la model card remite los ficheros mmproj al repositorio estatico; sin ellos, esta publicacion solo cubre texto.
- Fecha de creacion: los metadatos indican 2026-12-19, lo que puede deberse a un error de registro; conviene verificar la procedencia del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face (esta publicacion): https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
