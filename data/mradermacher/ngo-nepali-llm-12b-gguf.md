# mradermacher/ngo-nepali-llm-12b-GGUF

## Resumen

ngo-nepali-llm-12b-GGUF es la version cuantizada en formato GGUF del modelo nepalgetonline/ngo-nepali-llm-12b, un modelo de lenguaje de 12.000 millones de parametros orientado al nepali (devanagari y romanizado, tambien conocido como nenglish) y al ingles. La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base esta etiquetado con la arquitectura gemma4 y fue ajustado mediante LoRA sobre un modelo de la familia Gemma, con datos de CohereLabs/aya_dataset y ai4bharat/Aksharantar, lo que sugiere un enfoque en tareas conversacionales y de negocio en nepali. Su relevancia radica en cubrir un idioma de bajos recursos como el nepali con un modelo de 12B parametros y licencia Apache 2.0, algo poco comun frente al dominio de modelos centrados en ingles o chino.

La ficha se centra en la version GGUF distribuida por mradermacher, que incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de ficheros mmproj para uso multimodal, lo que permite desplegar el modelo en hardware de consumo con llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como gemma4 en la model card) |
| Parametros totales | 12B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y mmproj (f16, Q8_0) |
| Idiomas soportados | ne (nepali), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como gemma4 y el modelo base como nepalgetonline/ngo-nepali-llm-12b, con ajuste mediante LoRA. Los datasets citados son CohereLabs/aya_dataset (dataset multilingue conversacional) y ai4bharat/Aksharantar (corpus de transliteracion para idiomas indios), lo que indica un entrenamiento orientado a conversacion y a manejo de nepali en devanagari y en romanizacion (nenglish).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tambien menciona etiquetas como business-nepali, lo que sugiere especializacion en dominios de negocio, aunque no se aportan detalles tecnicos sobre ese ajuste. La cuantizacion GGUF se genero con el flujo habitual de mradermacher (convert_type hf, quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generacion de texto conversacional en nepali (devanagari y romanizado) e ingles.
- Manejo de nenglish, la mezcla de nepali romanizado con ingles frecuente en contextos digitales nepaleses.
- Capacidades multimodales indicadas por la presencia de ficheros mmproj (f16 y Q8_0) en el repositorio GGUF.
- Orientacion a dominios de negocio en nepali (etiqueta business-nepali).
- Soporte de transliteracion y manejo de escritura devanagari, inferido del uso de Aksharantar.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Atencion al cliente en nepali: el modelo puede gestionar conversaciones multi-turno en nepali y nenglish, adecuado para empresas nepalesas que atienden a usuarios que mezclan idiomas en redes sociales y mensajeria.
- Traduccion y transliteracion nepali-ingles: el entrenamiento con Aksharantar y aya_dataset lo hace util para convertir texto entre devanagari, romanizacion y ingles en pipelines de localizacion.
- Procesamiento de documentos de negocio en nepali: con la etiqueta business-nepali, puede resumir o extraer informacion de contratos, facturas o comunicaciones comerciales en nepali.
- Chatbots de bajo coste en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) y Q4_K_S (7,1 GB) permiten ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM via llama.cpp u Ollama.
- Asistentes para ONG y administracion local en Nepal: el nombre del modelo (ngo-nepali-llm) sugiere aplicaciones en organizaciones no gubernamentales, donde el nepali es el idioma operativo principal.
- Generacion de contenido en nenglish: redaccion de publicaciones y respuestas para audiencias nepalesas que escriben en romanizacion, un caso frecuente en comercio electronico y redes.
- Investigacion en NLP de bajos recursos: como modelo de referencia para evaluar tecnicas de ajuste LoRA y cuantizacion en idiomas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de ficheros GGUF): Q2_K ~4,9 GB, Q3_K_M ~6,2 GB, Q4_K_S ~7,1 GB, Q4_K_M ~7,5 GB, Q5_K_M ~8,6 GB, Q6_K ~9,9 GB, Q8_0 ~12,8 GB. Hay que anadir overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M, una RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB; para Q8_0, RTX 4090 o GPUs de datacenter como A100/H100 si se busca mayor contexto.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas usando cuantizaciones Q4 o inferiores; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base usa transformers y la model card menciona endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/ngo-nepali-llm-12b-GGUF | 12B | no disponible | ne, en | apache-2.0 | GGUF en HF |
| nepalgetonline/ngo-nepali-llm-12b (base) | 12B | no disponible | ne, en | apache-2.0 | Pesos transformers en HF |
| mradermacher/ngo-nepali-llm-12b-i1-GGUF | 12B | no disponible | ne, en | apache-2.0 | GGUF con quants imatrix en HF |
| Modelos Gemma de Google (familia base) | 2B-27B | variable | multilingue | Gemma license | HF, GGUF |

La comparativa con otros modelos especializados en nepali no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 12B proviene del nombre del modelo.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de calidad en nepali.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo esta orientado principalmente a nepali e ingles; su rendimiento en otros idiomas no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma subyacente si aplica.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la model card recomienda Q4_K_S/Q4_K_M para uso general y Q6_K/Q8_0 para maxima calidad.
- La model card no documenta soporte de tool calling ni agentes; no asumir estas capacidades en produccion sin validacion.
- El modelo base es un ajuste LoRA sobre un modelo de la familia Gemma; posibles restricciones de la licencia Gemma podrian afectar a la redistribucion, aunque la ficha declara apache-2.0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ngo-nepali-llm-12b-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-llm-12b
- Quants imatrix (i1-GGUF): https://huggingface.co/mradermacher/ngo-nepali-llm-12b-i1-GGUF
- Pagina de descarga de mradermacher: https://hf.tst.eu/model#ngo-nepali-llm-12b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset ai4bharat/Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
