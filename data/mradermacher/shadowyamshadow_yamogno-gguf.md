# mradermacher/ShadowYamshadow_YamOgno-GGUF

## Resumen

ShadowYamshadow_YamOgno-GGUF es la version cuantizada en formato GGUF del modelo ShadowYamshadow_YamOgno, un modelo de generacion de texto en ingles creado por MaziyarPanahi y cuantizado por mradermacher. Se trata de un merge de modelos (la etiqueta "merge" aparece en los metadatos) con 7.241.732.096 parametros, lo que lo situa en la categoria de modelos de aproximadamente 7B, un tamano muy extendido para despliegue en hardware de consumo.

El modelo base esta publicado en Hugging Face bajo licencia Apache 2.0 y la version cuantizada ofrece 12 variantes GGUF que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite ejecutarlo en un rango amplio de hardware, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. La cuantizacion GGUF lo hace compatible con llama.cpp, Ollama y otros motores de inferencia local.

La relevancia de esta ficha radica en que el modelo apenas tiene traccion (89 descargas, 0 likes en el momento de la consulta) y la informacion publicada es muy escasa: no hay datos de arquitectura detallados, contexto, datos de entrenamiento ni benchmarks. Esta ficha documenta lo que se sabe y marca explicitamente lo que no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer segun la libreria transformers, sin detalle de capas) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los metadatos indican que es un modelo de generacion de texto compatible con la libreria transformers y que se trata de un merge, es decir, una combinacion de pesos de otros modelos, pero no se especifica que modelos se fusionaron, con que metodo (SLERP, DARE, TIES, etc.) ni con que hiperparametros.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si hubo ajuste por instrucciones, RLHF o DPO, ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal. El modelo base es MaziyarPanahi/ShadowYamshadow_YamOgno, y esta version GGUF es una cuantizacion estatica realizada por mradermacher (se indica que las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion).

## Capacidades

- Generacion de texto en ingles.
- Modelo de tipo base o merge sin documentacion de ajuste por instrucciones; no se garantiza un comportamiento de chat o de seguimiento de instrucciones.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en ingles en entornos locales: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo gracias a las cuantizaciones de 4 a 5 bits (4,2 a 5,2 GB), lo que permite prototipar aplicaciones de generacion de texto sin depender de la nube.
- Experimentacion con merges de modelos: al ser un merge cuantizado, resulta util para investigadores que quieran evaluar el comportamiento de una fusion de pesos en tareas de generacion de texto en ingles antes de invertir en el modelo completo en safetensors.
- Despliegue en edge o en equipos con poca VRAM: la variante Q2_K (2,8 GB) permite cargar el modelo en GPUs de 4 GB o incluso en CPU con RAM suficiente, adecuado para demos y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion para un modelo de 7B, un caso de uso frecuente en investigacion aplicada.
- Fine-tuning posterior sobre la base cuantizada: aunque el fine-tuning directo sobre GGUF no es el flujo habitual, el modelo base en safetensors (MaziyarPanahi/ShadowYamshadow_YamOgno) puede servir como punto de partida para ajuste en ingles.
- Servicio de generacion de texto autoalojado: con llama.cpp o un servidor compatible con la API de OpenAI, el modelo puede integrarse en pipelines internos de generacion de texto en ingles donde no se requiera un modelo de chat avanzado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 3-4 GB; Q4_K_M aproximadamente 5-6 GB; Q8_0 aproximadamente 8-9 GB; f16 aproximadamente 15-16 GB (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4 a Q8; A100 o H100 solo si se busca maximo throughput con f16 o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para Q4_K_M y en tarjetas de 8-12 GB para Q5/Q6/Q8.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base en safetensors es compatible con transformers y text-generation-inference.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ShadowYamshadow_YamOgno-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF y safetensors | Merge cuantizado, solo ingles, sin benchmarks |
| Mistral-7B-Instruct (GGUF) | 7,24B | 32K (segun version) | Apache 2.0 | GGUF y safetensors | Modelo de referencia de 7B con amplia documentacion |
| Llama 3.1 8B (GGUF) | 8,03B | 128K | Llama 3.1 Community License | GGUF y safetensors | Mayor contexto y ecosistema, licencia no Apache |
| Qwen2.5 7B (GGUF) | 7,6B | 128K | Apache 2.0 | GGUF y safetensors | Multilingue y con benchmarks publicados |

La comparativa es orientativa: para este modelo no hay datos de contexto ni de rendimiento que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un merge sin documentacion, no se conocen los sesgos heredados de los modelos fusionados.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni documentacion de ajuste, el riesgo es desconocido.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, por lo que no debe asumirse una ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los modelos originales fusionados, que no se documenta en la model card.
- Caveats para produccion: el modelo tiene muy poca traccion (89 descargas, 0 likes), no hay benchmarks publicados ni documentacion de arquitectura o entrenamiento; no se recomienda su uso en produccion sin una evaluacion propia previa.
- Las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion, lo que puede afectar la calidad relativa de las variantes de baja precision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ShadowYamshadow_YamOgno-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/ShadowYamshadow_YamOgno
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ShadowYamshadow_YamOgno-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
