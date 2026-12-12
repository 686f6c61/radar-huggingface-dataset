# mradermacher/HighAgency-26B-A3B-i1-GGUF

## Resumen

HighAgency-26B-A3B-i1-GGUF es una cuantizacion en formato GGUF del modelo OpenAsym/HighAgency-26B-A3B, publicada por mradermacher, un autor conocido en Hugging Face por generar versiones cuantizadas de modelos abiertos. El modelo base es un Mixture of Experts (MoE) de 26.070.385.152 parametros totales orientado a tareas de agente, uso de herramientas y asistentes personales, segun las etiquetas de la model card (agent, personal-agent, tool-use). La licencia declarada es Apache 2.0.

Esta version concreta ofrece cuantizaciones con imatrix (denominadas i1) en un rango que va desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que permite ejecutar un modelo de 26B parametros totales en hardware de consumo, algo inviable con los pesos originales en precision completa. El repositorio ocupa 311,6 GB e incluye 23 variantes de cuantizacion mas el fichero imatrix.

La relevancia de esta ficha radica en que el modelo base esta pensado para flujos agenticos con tool calling, y las cuantizaciones i1 de mradermacher son un vehiculo practico para desplegarlo en local con llama.cpp u Ollama. No obstante, la informacion publica disponible sobre el modelo base es muy limitada: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiqueta "moe" de la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas de fichero imatrix |
| Idiomas soportados | ingles (etiqueta "en" en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE, con referencias a terminos tecnicos como nvfp4, mxfp8, strata, basalt y dflash2, que aparecen como tags pero sin explicacion en el texto disponible. La nomenclatura "26B-A3B" es coherente con un diseno de mezcla de expertos con aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma explicitamente en la informacion proporcionada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de decodificacion. La model card del repositorio de cuantizacion es una plantilla generica de mradermacher centrada en el proceso de cuantizacion, no en el entrenamiento del modelo base. Tampoco se detalla la configuracion de atencion ni si emplea atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Uso de herramientas y function calling, indicado por las etiquetas "tool-use" y "agent".
- Orientacion a agentes personales ("personal-agent"), lo que sugiere soporte para flujos multi-paso.
- Capacidad de vision: la model card de mradermacher indica explicitamente "This is a vision model", con ficheros mmproj en el repositorio estatico si existen.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma.
- No se documentan modos de razonamiento extendido (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Asistente personal en local: el modelo esta etiquetado como "personal-agent"; con una cuantizacion i1-Q4_K_M (17,6 GB) puede ejecutarse en una estacion de trabajo con GPU de 24 GB y gestionar conversaciones y tareas del dia a dia sin enviar datos a la nube.
- Automatizacion de tool calling: su orientacion a "tool-use" permite conectarlo a APIs externas (calendario, correo, busqueda) mediante function calling en pipelines de agentes.
- Agentes multi-paso: la combinacion de etiquetas agent y moe sugiere capacidad de planificacion encadenada; se usaria con un orquestador que gestione el estado entre llamadas.
- Procesamiento de documentos con imagen: al ser un modelo de vision, puede extraer informacion de capturas o formularios escaneados si se dispone del fichero mmproj correspondiente del repositorio estatico.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (entre 9,7 y 13,8 GB) permiten ejecutar el modelo en GPUs de consumo de 12-16 GB con perdida de calidad controlada.
- Prototipado e investigacion de agentes: al ser Apache 2.0, es apto para experimentar con arquitecturas de agentes en entornos academicos y comerciales sin restricciones de licencia.
- Generacion de codigo asistida: aunque no se documenta explicitamente, un modelo de 26B con tool calling puede integrarse en asistentes de codigo que invoquen ejecutores o linters como herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero como referencia): IQ1_S ~8,7 GB; IQ2_M ~10,8 GB; IQ3_M ~13,0 GB; IQ4_XS ~14,5 GB; Q4_K_M ~17,6 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB. A estos valores hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100 si se busca mayor throughput; para IQ3 e inferiores, una RTX 4080 (16 GB) o RTX 4060 Ti (16 GB) pueden ser suficientes.
- Cabe en GPU de consumo: si, en el rango IQ1 a Q4_K_M segun la VRAM disponible; las cuantizaciones Q5 y Q6 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la model card menciona endpoints_compatible en las etiquetas.
- Latencia y throughput: no disponibles; al ser MoE con pocos parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HighAgency-26B-A3B (este) | 26B totales, MoE | no disponible | Apache 2.0 | GGUF (i1) | Orientado a agentes y tool use |
| Qwen3-30B-A3B (via cuantizaciones de mradermacher) | 30B totales, MoE | no disponible en la informacion | Apache 2.0 | GGUF | Referencia cercana en tamano y arquitectura MoE; cuantizaciones disponibles del mismo autor |
| Modelos densos de ~24-27B (familia no especificada) | ~24-27B | no disponible | variable | safetensors/GGUF | Comparables en VRAM pero sin la ventaja de parametros activos reducidos de un MoE |

La comparacion detallada con benchmarks no es posible por falta de datos publicados del modelo base. La alternativa mas cercana identificada en la busqueda es la familia Qwen3-30B-A3B, tambien MoE y con cuantizaciones de mradermacher, pero no se dispone de una comparacion de rendimiento directa.

## Limitaciones y advertencias

- Informacion muy escasa sobre el modelo base: no hay datos de contexto, entrenamiento ni evaluacion, lo que dificulta estimar su calidad real.
- Riesgo de alucinacion inherente a los modelos generativos; sin benchmarks no puede cuantificarse.
- Soporte unicamente en ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Las cuantizaciones IQ1 e IQ2 (por debajo de 11 GB) degradan la calidad de forma notable, segun las propias notas de la model card ("for the desperate", "very low quality").
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base OpenAsym/HighAgency-26B-A3B por si impone condiciones adicionales.
- Al ser una cuantizacion, los pesos no son identicos a los originales; para produccion con requisitos de fidelidad conviene evaluar la variante Q6_K o los pesos safetensors.
- La model card menciona vision, pero los ficheros mmproj no estan en este repositorio sino en el estatico; sin ellos la capacidad de vision no esta operativa.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/HighAgency-26B-A3B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/HighAgency-26B-A3B-GGUF
- Modelo base: https://huggingface.co/OpenAsym/HighAgency-26B-A3B
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#HighAgency-26B-A3B-i1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
