# mradermacher/CosmoAlpacaLisa-0.2-1b-GGUF

## Resumen

CosmoAlpacaLisa-0.2-1b-GGUF es la version cuantizada en formato GGUF del modelo Lambent/CosmoAlpacaLisa-0.2-1b, un modelo de lenguaje de aproximadamente 1.741 millones de parametros (1,7 B) orientado a tareas de generacion de texto en ingles. La cuantizacion la realiza mradermacher, un conocido distribuidor de pesos GGUF en el ecosistema Hugging Face, a partir del modelo base publicado por Lambent.

El modelo se distribuye bajo licencia "cc" (Creative Commons, sin especificar la variante concreta en la informacion disponible) y esta etiquetado como `generated_from_trainer`, lo que indica que procede de un proceso de fine-tuning supervisado sobre una base no detallada. Su relevancia practica radica en que, con solo 1,7 B de parametros y cuantizaciones que van de 0,8 GB a 3,6 GB, puede ejecutarse en hardware de consumo modesto, incluso en CPU, mediante llama.cpp u Ollama.

La informacion publicada es escasa: no se documentan arquitectura detallada, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Esta ficha recoge todos los datos disponibles y marca explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 1.741.785.088 (~1,74 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | cc (variante concreta no especificada) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Lambent/CosmoAlpacaLisa-0.2-1b. La etiqueta `generated_from_trainer` sugiere que fue obtenido mediante fine-tuning supervisado (probablemente SFT con datos tipo Alpaca, dado el nombre "Alpaca" en el identificador), pero no consta el dataset utilizado, el numero de tokens de entrenamiento, ni si hubo fases de RLHF, DPO u otras tecnicas de alineamiento.

La cuantizacion realizada por mradermacher es de tipo estatico (segun sus comentarios internos, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), y no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. El autor indica que podrian no aparecer nunca salvo peticion explicita en la seccion de discusiones de la comunidad.

## Capacidades

- Generacion de texto en ingles, con calidad limitada por el tamano de 1,7 B de parametros.
- Fine-tuning orientado a instrucciones (por la nomenclatura Alpaca), aunque no se documenta el formato de prompt esperado.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta modo de razonamiento extendido (thinking mode) ni etiquetas think.
- No consta soporte multimodal (vision, audio).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Prototipado en local: ejecutar un modelo de 1,7 B en un portatil sin GPU mediante llama.cpp con cuantizacion Q4_K_M (1,2 GB), ideal para validar pipelines de inferencia antes de pasar a modelos mayores.
- Aplicaciones embebidas y edge: desplegar generacion de texto en dispositivos con poca memoria (Raspberry Pi, mini-PC) gracias a que las cuantizaciones Q2_K y Q3_K caben en menos de 1 GB de RAM.
- Experimentacion academica con fine-tuning: usar el modelo como base ligera para estudiar tecnicas de SFT o cuantizacion, dado su bajo coste de entrenamiento e inferencia.
- Generacion de texto corto en ingles: completar plantillas, resumir parrafos breves o generar respuestas simples en aplicaciones donde la latencia y el coste importan mas que la calidad.
- Evaluacion de cuantizaciones: comparar el impacto de Q2_K frente a Q8_0 o f16 en un modelo pequeno para calibrar perdidas de perplejidad antes de aplicar la misma estrategia a modelos mayores.
- Servidor de inferencia ligero: desplegar con llama.cpp server o Ollama en un contenedor de pocos recursos para tareas de baja concurrencia y proposito general en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun cuantizacion): desde ~0,8 GB (Q2_K) hasta ~3,6 GB (f16), pasando por ~1,2 GB (Q4_K_M) y ~2,0 GB (Q8_0).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, GTX 1660 o superiores ejecutan las cuantizaciones Q4_K_M y Q5_K_M con holgura. En GPUs de datacenter (A100, H100) el modelo queda infrautilizado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CosmoAlpacaLisa-0.2-1b-GGUF | ~1,74 B | no disponible | cc | GGUF | Fine-tuning en ingles, poca documentacion |
| TinyLlama-1.1B | ~1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Ampliamente documentado y con benchmarks publicados |
| Qwen2.5-1.5B | ~1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Multilingue, contexto largo, benchmarks publicados |
| SmolLM2-1.7B | ~1,7 B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Entrenamiento documentado, buen rendimiento en su categoria |

La comparativa se basa en caracteristicas generales conocidas de esos modelos; no se dispone de datos de benchmarks de CosmoAlpacaLisa-0.2-1b para comparar rendimiento numerico.

## Limitaciones y advertencias

- Documentacion muy escasa: no se especifican arquitectura, contexto, datos de entrenamiento ni formato de prompt, lo que dificulta su uso en produccion.
- Riesgo alto de alucinacion y respuestas incoherentes por el tamano reducido (1,7 B) y la falta de informacion sobre el proceso de alineamiento.
- Solo soporta ingles; no se garantiza calidad en castellano ni otros idiomas.
- La licencia "cc" no especifica la variante (BY, BY-SA, BY-NC, etc.); conviene verificar los terminos exactos antes de un uso comercial.
- No hay cuantizaciones imatrix/ponderadas publicadas, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- El modelo tiene muy pocas descargas (64) y ningun "like", lo que sugiere poca validacion por la comunidad.
- La fecha de actualizacion del repositorio (2026-12-18) es posterior a la de creacion (2025-01-05); conviene revisar el estado actual del repositorio antes de descargar.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/CosmoAlpacaLisa-0.2-1b-GGUF
- Modelo base: https://huggingface.co/Lambent/CosmoAlpacaLisa-0.2-1b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CosmoAlpacaLisa-0.2-1b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
