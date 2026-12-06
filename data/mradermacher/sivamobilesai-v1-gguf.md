# mradermacher/SivaMobilesAI-v1-GGUF

## Resumen

SivaMobilesAI-v1-GGUF es la version cuantizada en formato GGUF del modelo SivaMobilesAI-v1, desarrollado originalmente por el usuario shiva123782 y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 494 millones de parametros, derivado de un proceso de ajuste fino mediante LoRA sobre un modelo base no especificado en la informacion disponible, con pesos fusionados (merged weights) y exportados como pesos completos. Su proposito declarado, segun las etiquetas de la model card, esta orientado al sector del comercio minorista de telefonia movil ("mobiles-retail"), con enfasis en evitar filtraciones de proveedor ("zero-vendor-leak") y en un benchmark de identidad denominado "20cr-identity-benchmark".

La relevancia de esta ficha es principalmente practica: se trata de un modelo pequeno (menos de 500 millones de parametros) empaquetado en cuantizaciones que van desde Q2_K (0,4 GB) hasta f16 (1,1 GB), lo que lo hace desplegable en hardware muy modesto, incluidos equipos de consumo sin GPU dedicada. Sin embargo, la informacion publicada es extremadamente escasa: no se detalla la arquitectura concreta, el dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks.

La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion tecnica y de evaluaciones publicadas obliga a tratar este modelo con cautela en entornos de produccion. Esta ficha recoge todos los datos verificables disponibles y marca explicitamente como "no disponible" todo aquello que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer derivado de ajuste LoRA con pesos fusionados; arquitectura base no especificada) |
| Parametros totales | 494.032.768 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original en safetensors |
| Tamano del repo | 5,4 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K / Q3_K_S: 0,4 GB |
| Cuantizacion mas grande | f16: 1,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura del modelo base. Lo que si se documenta es el proceso de construccion: el modelo original (shiva123782/SivaMobilesAI-v1) se obtuvo mediante ajuste fino con LoRA, seguido de fusion de pesos (merged weights) y exportacion de pesos completos (full-weights-export). Esta version GGUF es una conversion estatica de esos pesos realizada por mradermacher, sin cuantizaciones ponderadas ni con imatrix disponibles en el momento de la publicacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las etiquetas de la model card sugieren un enfoque de dominio especifico (retail de telefonia movil) y cierta orientacion a evitar filtraciones de informacion de proveedores, pero no se aporta detalle metodologico. El unico dato estructural firme es el recuento de parametros (494 millones) y el idioma declarado (ingles).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Ajuste orientado a dominio de comercio minorista de telefonia movil ("mobiles-retail"), aunque no se documenta el alcance exacto de esta especializacion.
- Etiqueta "zero-vendor-leak", que sugiere un entrenamiento orientado a evitar revelar informacion de proveedores, sin especificacion tecnica adicional.
- Referencia a un benchmark de identidad ("20cr-identity-benchmark") sin resultados publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Capacidades de codigo o matematicas: no documentadas.

## Casos de uso

- Asistente de atencion al cliente en tiendas de telefonia: el modelo puede gestionar conversaciones en ingles sobre productos, tarifas y disponibilidad, aprovechando su ajuste declarado al dominio "mobiles-retail". Su tamano reducido permite desplegarlo en el propio punto de venta o en servidores de baja capacidad.
- Clasificacion y enrutado de consultas de retail: con menos de 500 millones de parametros, es viable usarlo como clasificador ligero de intenciones o de tickets de soporte antes de derivar a un modelo mayor.
- Prototipado rapido en entornos con hardware limitado: las cuantizaciones Q4_K_S y Q4_K_M (0,5 GB) permiten ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que facilita pruebas de concepto.
- Generacion de respuestas guionizadas en kioscos o terminales de autoservicio: el modelo cabe en dispositivos con poca memoria y puede ofrecer respuestas predecibles en un dominio acotado.
- Investigacion sobre ajuste fino con LoRA en modelos pequenos: el repositorio documenta el flujo LoRA, fusion y exportacion, lo que lo convierte en un caso de estudio reproducible para quien quiera replicar la pipeline.
- Experimentacion con cuantizaciones GGUF: la disponibilidad de doce variantes (de Q2_K a f16) permite estudiar el compromiso entre tamano, velocidad y calidad en un modelo de menos de 1 GB.
- Filtrado de contenido sensible a proveedores: si la etiqueta "zero-vendor-leak" refleja el comportamiento real, podria emplearse en escenarios donde no deba revelarse informacion de fabricantes o proveedores concretos, aunque esto requeriria validacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "20cr-identity-benchmark" como etiqueta, pero no incluye cifras, metodologia ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,1 GB (f16); en la practica, la mayoria de cuantizaciones Q4 y Q5 requieren alrededor de 0,5 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere hardware de datacenter. Funciona en GPUs integradas y en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo de la ultima decada, e incluso en modo CPU puro.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio original usa transformers. Tambien es compatible con endpoints (etiqueta "endpoints_compatible").
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia baja en CPU moderna y muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| SivaMobilesAI-v1 | 494 M | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste de dominio retail via LoRA |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista con contexto documentado y benchmarks publicos |
| SmolLM2-360M | 362 M | 8 192 tokens | Apache 2.0 | safetensors, GGUF | Modelo pequeno generalista de Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2 048 tokens | Apache 2.0 | safetensors, GGUF | Algo mayor, ampliamente usado en entornos con recursos limitados |

La comparacion es aproximada: los modelos alternativos citados son generalistas y cuentan con documentacion tecnica y evaluaciones publicas, mientras que SivaMobilesAI-v1 carece de ambas. En tamano, es directamente comparable a Qwen2.5-0.5B, pero no hay datos que permitan comparar calidad.

## Limitaciones y advertencias

- Documentacion tecnica muy escasa: no se especifican arquitectura base, contexto, dataset ni metodologia de evaluacion.
- Ausencia total de benchmarks publicados: imposible estimar su calidad relativa frente a alternativas.
- Solo soporta ingles segun la model card; no se debe asumir competencia en castellano u otros idiomas.
- Riesgo de alucinacion no cuantificado; en modelos de este tamano y con ajuste de dominio estrecho, la generacion de datos incorrectos es esperable.
- Sesgos desconocidos: al no documentarse el dataset, no puede evaluarse el sesgo demografico, geografico o de otro tipo.
- Las etiquetas "zero-vendor-leak" y "20cr-identity-benchmark" no van acompanadas de evidencia; no deben tomarse como garantias verificadas.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de validacion independiente desaconseja su uso en produccion sin evaluacion propia.
- No hay cuantizaciones ponderadas ni con imatrix disponibles en el momento de la publicacion, lo que limita las opciones de optimizacion fina de calidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SivaMobilesAI-v1-GGUF
- Modelo base original: https://huggingface.co/shiva123782/SivaMobilesAI-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SivaMobilesAI-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
