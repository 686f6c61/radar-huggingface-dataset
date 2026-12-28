# mradermacher/Gukbap-Qwen2.5-7B-GGUF

## Resumen

Gukbap-Qwen2.5-7B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Markr-AI/Gukbap-Qwen2.5-7B, un ajuste fino de Qwen2.5-7B. La publica el usuario mradermacher, conocido por generar versiones cuantizadas de modelos abiertos para su uso en llama.cpp y otros motores de inferencia local. El modelo base tiene 7.615.616.512 parametros y esta orientado a conversacion en ingles.

La relevancia de este repositorio es practica: ofrece 12 variantes de cuantizacion que van desde 3,1 GB (Q2_K) hasta 15,3 GB (f16), lo que permite ejecutar un modelo de 7.600 millones de parametros en GPUs de consumo como una RTX 4090 o incluso en equipos con 8-16 GB de VRAM. El repositorio ocupa 68,1 GB en total y acumula 245 descargas y 1 like en el momento de la consulta.

No se dispone de informacion sobre la licencia del modelo base ni sobre el proceso de entrenamiento del ajuste fino Gukbap, por lo que esta ficha se centra en las caracteristicas tecnicas verificables del paquete GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B; no se detalla en la model card) |
| Parametros totales | 7.615.616.512 (7,62 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Markr-AI/Gukbap-Qwen2.5-7B es un ajuste fino de Qwen2.5-7B, por lo que hereda la arquitectura transformer decoder-only de la familia Qwen2.5. La model card del repositorio GGUF no documenta detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica del ajuste Gukbap.

Las cuantizaciones publicadas por mradermacher son estaticas (quantize_version: 2, output_tensor_quantised: 1) y se generaron mediante conversion desde el formato Hugging Face. El autor indica que las cuantizaciones ponderadas con imatrix estan disponibles en un repositorio separado (Gukbap-Qwen2.5-7B-i1-GGUF), que suelen ofrecer mejor calidad para un mismo tamano. La model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y de calidad equilibrada, y Q8_0 como la mejor calidad con buen rendimiento.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso via APIs de inferencia.
- Capacidad de razonamiento y generacion de codigo heredada de Qwen2.5-7B, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en una estacion de trabajo con llama.cpp u Ollama usando la cuantizacion Q4_K_M (4,8 GB), adecuada para dialogos multi-turno en un entorno sin conexion a la nube.
- Prototipado rapido de aplicaciones de chat: con la variante Q4_K_S (4,6 GB) se puede desplegar un endpoint compatible con la API de OpenAI en una GPU de consumo para pruebas de integracion.
- Generacion de texto en cuadernos y entornos educativos: las cuantizaciones Q2_K y Q3_K_S (3,1-3,6 GB) permiten ejecutar el modelo en equipos con 8 GB de VRAM o en CPU, aunque con menor calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta en un mismo ajuste fino.
- Despliegue en servidores con VRAM limitada: la variante IQ4_XS (4,4 GB) ofrece un equilibrio entre tamano y calidad para entornos con 6-8 GB de VRAM.
- Fine-tuning o destilacion posterior: la variante f16 (15,3 GB) sirve como referencia de alta fidelidad para comparar contra cuantizaciones mas agresivas o para servir de base a experimentos de recuperacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de perplejidad para las distintas cuantizaciones. El autor enlaza un grafico comparativo de perplejidad entre tipos de cuantizacion (quantpplgraph.png) y un analisis de Artefact2, pero no se aportan cifras concretas en el texto del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,1 GB, Q3_K_S ~3,6 GB, Q3_K_M ~3,9 GB, Q3_K_L ~4,2 GB, IQ4_XS ~4,4 GB, Q4_K_S ~4,6 GB, Q4_K_M ~4,8 GB, Q5_K_S ~5,4 GB, Q5_K_M ~5,5 GB, Q6_K ~6,4 GB, Q8_0 ~8,2 GB, f16 ~15,3 GB (tamanos de archivo; la VRAM real incluye overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para f16 y Q8_0; RTX 3090/4080 (16-24 GB) para Q6_K y Q8_0; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q5_K_M; GPUs de 8 GB para Q3_K_S o IQ4_XS. En entornos de servidor, A100 o H100 no son necesarias para este tamano, pero permiten mayor throughput con batching.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q2_K a Q5_K_M en GPUs de 6-8 GB, y hasta Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF. El repositorio tambien indica compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gukbap-Qwen2.5-7B-GGUF (este) | 7,62 B | no disponible | no disponible | GGUF | 12 cuantizaciones, solo ingles |
| Qwen2.5-7B (base de la familia) | 7,6 B | no disponible en esta ficha | Apache 2.0 (segun documentacion publica de Qwen) | safetensors, GGUF | Modelo base oficial, multilingue |
| Markr-AI/Gukbap-Qwen2.5-7B | 7,62 B | no disponible | no disponible | transformers/safetensors | Modelo base del ajuste fino |
| mradermacher/Gukbap-Qwen2.5-7B-i1-GGUF | 7,62 B | no disponible | no disponible | GGUF (imatrix) | Cuantizaciones ponderadas de mejor calidad |

La comparativa se limita a los datos disponibles en la informacion proporcionada; no se dispone de cifras de rendimiento para comparar objetivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta el dataset de ajuste fino ni su composicion.
- Riesgo de alucinacion: presente en cualquier modelo de 7 B; no hay evaluaciones publicadas en el repositorio.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo como ingles; no se especifica la longitud de contexto en la model card.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Es necesario consultar el repositorio del modelo base Markr-AI/Gukbap-Qwen2.5-7B antes de desplegarlo en produccion.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la model card recomienda Q4_K_S o Q4_K_M para uso general. Las cuantizaciones imatrix del repositorio i1-GGUF suelen ofrecer mejor calidad al mismo tamano.
- El repositorio ocupa 68,1 GB en total, por lo que descargar todas las variantes requiere espacio considerable en disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gukbap-Qwen2.5-7B-GGUF
- Modelo base: https://huggingface.co/Markr-AI/Gukbap-Qwen2.5-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gukbap-Qwen2.5-7B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gukbap-Qwen2.5-7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
