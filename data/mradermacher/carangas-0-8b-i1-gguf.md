# mradermacher/Carangas-0.8B-i1-GGUF

## Resumen

Carangas-0.8B-i1-GGUF es la version cuantizada en formato GGUF del modelo base Carangas-0.8B, desarrollado por Carangueijo-Labs y distribuido por el usuario mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 752 millones de parametros, orientado principalmente al portugues de Brasil (pt-br) con soporte secundario de ingles. La ficha corresponde a la variante i1 (imatrix), que emplea cuantizacion ponderada con matriz de importancia para preservar mejor la calidad en tamanos reducidos.

El modelo resuelve el problema de desplegar un LLM conversacional en portugues en entornos con recursos muy limitados: con cuantizaciones que van desde 0,4 GB (IQ1_S) hasta 0,7 GB (Q6_K), puede ejecutarse en CPU, GPUs de gama baja o incluso dispositivos con poca memoria. Su relevancia radica en la combinacion de un tamano sub-1B, licencia Apache 2.0 permisiva y soporte nativo de portugues brasileño, un nicho con relativamente pocas alternativas abiertas de calidad.

La arquitectura subyacente, los datos de entrenamiento y la longitud de contexto no estan documentados en la informacion disponible; la model card del cuantizador solo describe el proceso de cuantizacion y los ficheros ofrecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, segun metadatos de transformers) |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; tambien fichero imatrix |
| Idiomas soportados | portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Carangas-0.8B: no se especifica si emplea atencion estandar, atencion lineal, GQA ni el numero de capas o cabezas. Los metadatos del Hub indican que el modelo base se distribuye bajo la libreria `transformers`, lo que sugiere una implementacion compatible con la pila estandar de Hugging Face, pero no confirma detalles estructurales.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con matriz de importancia (imatrix, etiqueta `i1`) a partir del modelo base, usando el pipeline de conversion a GGUF. El fichero imatrix incluido (0,1 GB) permite generar cuantizaciones propias con mayor fidelidad. La model card menciona que existen cuantizaciones estaticas en el repositorio hermano `Carangas-0.8B-GGUF`.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles, segun los tags del modelo (`conversational`).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,75B parametros.
- Soporte de conversaciones multi-turno (etiqueta `conversational`), aunque la longitud de contexto no esta documentada.
- Capacidades multilingues restringidas a portugues e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Compatible con endpoints de inferencia estandar (`endpoints_compatible` en los tags).

## Casos de uso

- Chatbot ligero en portugues de Brasil para atencion al cliente de bajo coste: el modelo puede gestionar conversaciones multi-turno en pt-br con un footprint de 0,6-0,7 GB en cuantizacion Q4_K_M, adecuado para despliegues en contenedores pequenos o edge.
- Prototipado rapido de asistentes conversacionales en entornos de desarrollo sin GPU: al caber en CPU con llama.cpp u Ollama, permite iterar sobre prompts y flujos sin infraestructura dedicada.
- Generacion de texto y resumenes en portugues para aplicaciones moviles o embebidas: la cuantizacion IQ3_S (0,6 GB) o Q4_K_S (0,6 GB) ofrece un equilibrio razonable entre calidad y memoria para dispositivos con 1-2 GB de RAM.
- Filtrado y clasificacion de textos en pt-br: el modelo puede usarse como clasificador zero-shot o generador de etiquetas en pipelines de preprocesamiento, aprovechando su licencia Apache 2.0 para uso comercial.
- Educacion y demos offline: al ser un modelo pequeno y abierto, es adecuado para ensenar conceptos de cuantizacion GGUF, imatrix y despliegue local en talleres o cursos.
- Experimentacion con cuantizaciones extremas (IQ1_S, IQ2_XXS): el repositorio permite comparar calidad entre niveles de cuantizacion en un modelo de 0,75B, util para investigar el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (IQ1_S) y 0,7 GB (Q6_K) solo para pesos; anadir margen para el contexto KV (no documentado, pero tipicamente 0,1-0,5 GB adicionales segun longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo es tan pequeno que la GPU no es un cuello de botella.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; tambien puede ejecutarse en CPU con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 0,75B parametros y cuantizacion Q4_K_M se espera una generacion fluida en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Carangas-0.8B-i1-GGUF | ~0,75B | no disponible | pt, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32K (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B-it | ~2B | 8K (segun documentacion publica de Google) | multilingue | Gemma Terms | safetensors, GGUF |
| SmolLM2-360M-Instruct | ~0,36B | 8K (segun documentacion publica de Hugging Face) | en (principalmente) | Apache 2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. Carangas-0.8B destaca por su enfoque especifico en portugues de Brasil, mientras que las alternativas tienen mayor cobertura multilingue pero no estan especializadas en pt-br.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado presumiblemente con datos web en portugues e ingles, es probable que herede sesgos de esos corpus, pero no hay informacion verificable.
- Riesgo de alucinacion: alto esperable por el tamano (0,75B) y la ausencia de datos sobre alineacion; no se recomienda para tareas factuales sin verificacion.
- Limitaciones de contexto o idioma: solo portugues e ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (la propia model card las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. La ausencia de benchmarks y de documentacion de arquitectura impide garantizar calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica baja validacion comunitaria.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Carangas-0.8B-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Carangas-0.8B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Carangas-0.8B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
