# mradermacher/showme-1.5b-v5-GGUF

## Resumen

showme-1.5b-v5-GGUF es la version cuantizada en formato GGUF del modelo jke-kang/showme-1.5b-v5, publicada por mradermacher. Se trata de un modelo de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) especializado en hojas de calculo, generacion de formulas de Excel y desambiguacion de instrucciones, segun las etiquetas de la model card. El modelo base esta construido sobre la familia Qwen2.5-Coder, lo que sugiere una arquitectura transformer decoder-only orientada a codigo y tareas estructuradas.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas listas para ejecutar en entornos con recursos limitados: desde Q2_K (0,8 GB) hasta f16 (3,2 GB), pasando por Q4_K_M (1,1 GB) y Q8_0 (1,7 GB). Esto permite desplegar el modelo en CPU, GPUs de consumo o entornos embebidos mediante llama.cpp u Ollama, sin necesidad de infraestructura de servidor dedicada.

La licencia Apache 2.0 del modelo base facilita su uso comercial, y su enfoque especifico en generacion de formulas y desambiguacion lo posiciona como una herramienta de nicho para automatizacion de tareas de hoja de calculo, aunque con un alcance mucho mas acotado que el de modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder, segun etiquetas) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,2 GB con todas las variantes); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Las etiquetas indican que deriva de Qwen2.5-Coder, lo que implica un transformer decoder-only con atencion causal, pero no se especifican el numero de capas, dimensiones de atencion, cabezas ni el tamano de vocabulario. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La unica informacion tecnica disponible sobre el proceso de cuantizacion proviene de la model card de mradermacher: se generaron cuantizaciones estaticas (static quants) con quantize_version 2 y output_tensor_quantised igual a 1, a partir de la conversion en formato Hugging Face (convert_type: hf). El autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles, orientada a tareas de hoja de calculo y formulas.
- Generacion de formulas de Excel, segun las etiquetas spreadsheet, excel y formula-generation.
- Desambiguacion de instrucciones (tag disambiguation), presumiblemente para resolver peticiones ambiguas del usuario en el contexto de formulas.
- Conversacion multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Casos de uso

- Asistente de formulas de Excel: el modelo puede recibir una descripcion en lenguaje natural de un calculo deseado y devolver la formula correspondiente, gracias a su entrenamiento especifico en formula-generation y su base Qwen2.5-Coder.
- Desambiguacion de peticiones en interfaces de hoja de calculo: cuando el usuario introduce una instruccion ambigua, el modelo puede formular aclaraciones o seleccionar la interpretacion mas probable, aprovechando la etiqueta disambiguation.
- Automatizacion de tareas repetitivas en hojas de calculo: integrado en un script o plugin, puede generar formulas para columnas completas a partir de ejemplos, reduciendo el trabajo manual en procesos de limpieza o transformacion de datos.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_S y Q4_K_M (1,0-1,1 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada o en contenedores pequenos mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales de nicho: su tamano de 1,5B y su licencia Apache 2.0 permiten experimentar con chatbots especializados en hojas de calculo sin costes de licencia.
- Integracion en pipelines de generacion de documentacion tecnica de hojas de calculo: el modelo puede explicar o documentar formulas existentes a partir de su representacion textual, aunque su ventana de contexto no esta documentada y limita el tamano de las hojas procesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K), 1,0-1,1 GB (Q4_K_S / Q4_K_M), 1,4 GB (Q6_K) y 1,7 GB (Q8_0), segun los tamanos de archivo publicados; la variante f16 ocupa 3,2 GB.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM libre para las cuantizaciones Q4 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la model card menciona compatibilidad con endpoints y la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| showme-1.5b-v5-GGUF | 1,5B | no disponible | Formulas de Excel y desambiguacion | Apache 2.0 | GGUF (12 cuantizaciones) |
| Qwen2.5-Coder-1.5B | 1,5B | no disponible en esta ficha | Codigo generalista | Apache 2.0 | safetensors, GGUF (terceros) |
| Modelos generalistas de 1-2B | 1-2B | variable | Proposito general | variable | variable |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; el modelo base Qwen2.5-Coder-1.5B es el referente mas directo por herencia arquitectonica, pero no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles, el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no cuantificado; como modelo de 1,5B especializado, es previsible que genere formulas sintacticamente plausibles pero incorrectas en casos complejos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el unico idioma soportado es el ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base jke-kang/showme-1.5b-v5 y de Qwen2.5-Coder.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; las cuantizaciones ponderadas o con imatrix no estaban disponibles; no hay benchmarks publicados que respalden su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/showme-1.5b-v5-GGUF
- Modelo base: https://huggingface.co/jke-kang/showme-1.5b-v5
- Lista de descargas y vision general: https://hf.tst.eu/model#showme-1.5b-v5-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
