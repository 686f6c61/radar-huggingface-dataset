# mradermacher/CulTURLU-Gemma3-4B-GGUF

## Resumen

CulTURLU-Gemma3-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo CulTURLU-Gemma3-4B, desarrollado por el grupo ytu-ce-cosmos y cuantizado por mradermacher. El modelo base es un ajuste fino de Gemma 3 de 4B parametros orientado a contenido cultural y linguistico en turco, con soporte tambien para ingles. El repositorio proporciona versiones estaticas en distintos niveles de cuantizacion (desde Q2_K hasta f16) para facilitar la inferencia local en hardware de consumo.

El modelo resuelve la necesidad de disponer de un LLM compacto con conocimiento cultural turco especifico, empaquetado en GGUF para su uso con llama.cpp, Ollama y otros runtimes compatibles. Con 3.880.263.168 parametros y una licencia Gemma, es relevante para desarrolladores que necesitan desplegar modelos conversacionales multilingues (turco/ingles) en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3, segun el nombre del modelo base) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base CulTURLU-Gemma3-4B es un ajuste fino de Gemma 3 de 4B parametros, una arquitectura transformer decoder-only. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre y las etiquetas ("turkish", "culture") indican que el ajuste se orienta a conocimiento cultural turco.

Esta ficha corresponde a las cuantizaciones GGUF generadas por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1). No se han publicado cuantizaciones ponderadas/imatrix en el momento de la consulta. El repo ocupa 35,8 GB en total e incluye todos los niveles de cuantizacion, desde Q2_K (1,8 GB) hasta f16 (7,9 GB).

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Conocimiento cultural turco especifico (orientacion principal del ajuste).
- Razonamiento y respuesta a preguntas generales heredados de Gemma 3.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Capacidades de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar dialogos multi-turno en turco gracias a su ajuste especifico, adecuado para atencion al cliente o chatbots orientados al mercado turco.
- Consultas sobre cultura turca: responde preguntas sobre historia, tradiciones, literatura o geografia de Turquia con mayor conocimiento especifico que un Gemma 3 generico.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (2,6 GB) permiten ejecutar el modelo en GPU de consumo con llama.cpp u Ollama.
- Prototipado rapido de aplicaciones NLP en turco: su tamano de 4B y formato GGUF facilitan pruebas en portatiles sin GPU dedicada usando cuantizaciones Q3 o Q4.
- Traduccion y asistencia bilingue turco-ingles: el soporte de ambos idiomas permite tareas de traduccion y generacion bilingue.
- Educacion y divulgacion cultural: generacion de material didactico o resumenes sobre temas culturales turcos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q4_K_M ~2,6 GB; Q8_0 ~4,2 GB; f16 ~7,9 GB (mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-4B-GGUF | ~3,9B | no disponible | tr, en | Gemma | GGUF |
| Gemma 3 4B (base) | ~4B | no disponible | multilingue | Gemma | safetensors/GGUF |
| Qwen2.5-3B | ~3B | no disponible | multilingue | Apache 2.0 | safetensors/GGUF |
| Llama 3.2 3B | ~3B | no disponible | multilingue | Llama 3.2 | safetensors/GGUF |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion disponible; se indican como referencia de categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste sobre datos culturales turcos, puede presentar sesgos hacia esa perspectiva cultural.
- Riesgo de alucinacion: inherente a modelos de 4B parametros; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo turco e ingles documentados; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: licencia Gemma, con terminos de uso comercial especificos que deben revisarse antes de produccion.
- Caveat importante: son cuantizaciones estaticas sin versiones ponderadas/imatrix; las cuantizaciones de baja precision (Q2_K, Q3) degradan la calidad. No hay benchmarks publicados que validen el rendimiento tras la cuantizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CulTURLU-Gemma3-4B-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CulTURLU-Gemma3-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
