# mradermacher/vox-mens-qwen3.5-0.8b-GGUF

## Resumen

vox-mens-qwen3.5-0.8b-GGUF es la version cuantizada en formato GGUF del modelo vox-mens-qwen3.5-0.8b, publicado por el usuario mradermacher a partir del modelo base de vox-foundation. Se trata de un modelo de 0,8 mil millones de parametros orientado a generacion de codigo y conversacion, con etiquetas que indican el uso de gated delta networks (una familia de arquitecturas de estado recurrente), entrenamiento mediante QLoRA y rsLoRA, y evaluacion sobre el dataset vox-mens-eval-vox-lang-bench.

La relevancia de esta publicacion radica en que ofrece 12 cuantizaciones estaticas de distintos niveles de compresion (desde Q2_K de 0,5 GB hasta f16 de 1,6 GB), lo que permite ejecutar el modelo en hardware muy modesto, incluso en CPU o GPUs de consumo con poca VRAM. El modelo esta liberado bajo licencia Apache 2.0 y declarado solo para ingles.

El repositorio fue creado el 3 de diciembre de 2026, actualizado el 30 de diciembre de 2026 y acumula 2743 descargas. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated delta networks (segun etiquetas del modelo); detalles no disponibles |
| Parametros totales | 0,8 mil millones (segun el identificador del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors segun libreria transformers |

## Arquitectura y entrenamiento

El modelo base declara en sus etiquetas el uso de gated delta networks, una arquitectura de atencion lineal con estado recurrente que combina componentes de tipo delta rule con compuertas de decaimiento. Esta combinacion se asocia a modelos disenados para eficiencia en inferencia y en procesamiento de secuencias largas, aunque la model card no detalla el numero de capas, dimensiones de atencion ni el mecanismo exacto de hibridacion con capas transformer convencionales.

Respecto al entrenamiento, las etiquetas indican QLoRA y rsLoRA, lo que sugiere un ajuste fino de bajo rango sobre una base preentrenada, probablemente Qwen 3.5 de 0,8B. Los datasets referenciados son vox-foundation/vox-mens-data-vox-lang, empleado previsiblemente en el entrenamiento, y vox-foundation/vox-mens-eval-vox-lang-bench, usado para evaluacion. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. La etiqueta gate-passed sugiere que el modelo supero algun criterio interno de calidad, pero no se especifica cual.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiquetas conversational y code).
- Generacion y asistencia en codigo de programacion, coherente con las etiquetas code y candle.
- Compatibilidad con vLLM, indicada en las etiquetas, lo que permite despliegue como servidor de inferencia.
- Integracion con el ecosistema transformers y endpoints compatibles.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido.
- No se documenta vision ni audio.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE: el modelo puede integrarse en editores mediante un servidor local con llama.cpp u Ollama y ofrecer sugerencias de codigo en entornos de desarrollo con recursos limitados, dado su tamano de menos de 1 GB en cuantizacion Q4.
- Chat de proposito general en ingles en dispositivos locales: la cuantizacion Q4_K_M de 0,6 GB cabe en portatiles sin GPU dedicada y permite conversaciones en tiempo real en CPU.
- Prototipado rapido de pipelines de inferencia con vLLM: la etiqueta vllm indica compatibilidad, lo que facilita desplegar el modelo como endpoint OpenAI-compatible para pruebas internas.
- Educacion y formacion en IA: sirve como modelo de tamano reducido para experimentar con cuantizaciones, medir perplejidad entre niveles y comprender el impacto de la compresion.
- Generacion de codigo en entornos embebidos o edge: con cuantizaciones Q2_K o Q3_K_S de 0,5 GB es viable ejecutar inferencia en dispositivos con menos de 1 GB de VRAM o RAM dedicada.
- Evaluacion comparativa de arquitecturas: al estar basado en gated delta networks, es util en estudios academicos sobre eficiencia de modelos recurrentes frente a transformers clasicos de similar tamano.
- Filtrado y clasificacion de texto en ingles en pipelines offline: como modelo pequeno y barato de ejecutar, puede usarse para tareas de etiquetado o moderacion de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 y 0,6 GB en cuantizaciones Q2_K a Q4_K_M; 0,7 GB en Q5 y Q6; 0,9 GB en Q8_0; 1,6 GB en f16. A esto hay que sumar el overhead del contexto y del runtime (tipicamente 0,2-0,5 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente (GTX 1050 Ti, RTX 3050, iGPU con memoria unificada); en GPUs de datacenter como A100 o H100 el modelo queda ampliamente sobredimensionado el hardware.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas, incluso las de gama de entrada; tambien es viable en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (segun etiqueta), TGI y servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponible; por el tamano, en cuantizaciones Q4 y en GPUs de consumo se esperan decenas a centenas de tokens por segundo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vox-mens-qwen3.5-0.8b-GGUF | 0,8B | No disponible | Apache 2.0 | GGUF en HF | Cuantizado por mradermacher, orientado a codigo y conversacion |
| Qwen 3.5 0.8B (base probable) | 0,8B | No disponible | No disponible | No disponible | El identificador sugiere que deriva de Qwen 3.5; no se confirma en la model card |
| Llama 3.2 1B | 1,2B | 128K | Llama Community License | HF, GGUF oficiales | Alternativa multilingue mas documentada, licencia no Apache |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | HF, GGUF | Mayor tamano, requiere mas VRAM, licencia restrictiva |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo para establecer comparaciones cuantitativas. La ventaja differential de vox-mens-qwen3.5-0.8b-GGUF es su licencia Apache 2.0 permisiva y su amplio conjunto de cuantizaciones GGUF listas para usar.

## Limitaciones y advertencias

- Solo declara soporte de ingles (en); su uso en castellano no esta garantizado.
- No hay benchmarks publicados, por lo que la calidad real frente a alternativas de similar tamano no puede verificarse.
- Modelo de 0,8B: capacidad de razonamiento, conocimiento del mundo y codigo limitada en comparacion con modelos de 7B o superiores; riesgo alto de alucinacion en tareas complejas.
- Las cuantizaciones Q2_K y Q3_K_S/K_M degradan notablemente la calidad; la propia model card marca Q3_K_M como lower quality.
- No se documenta longitud de contexto maxima; no es seguro asumir ventanas largas pese a la arquitectura de gated delta networks.
- El modelo ha sido cuantizado por un tercero (mradermacher) y el autor del cuantizado indica que no dispone de cuantizaciones con imatrix; los resultados pueden variar respecto al modelo base.
- No se documenta soporte de tool calling ni agentes; para esos usos seria necesario validarlo empiricamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets referenciados (vox-foundation) antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/mradermacher/vox-mens-qwen3.5-0.8b-GGUF
- Modelo base: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#vox-mens-qwen3.5-0.8b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
