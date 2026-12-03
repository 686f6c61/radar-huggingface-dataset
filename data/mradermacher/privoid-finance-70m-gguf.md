# mradermacher/Privoid-Finance-70M-GGUF

## Resumen

Privoid-Finance-70M-GGUF es la versión cuantizada en formato GGUF del modelo Privoid-Finance-70M, desarrollado originalmente por Privoid-ai y empaquetado por mradermacher para su uso con llama.cpp y herramientas compatibles. Se trata de un modelo de lenguaje de dominio específico financiero, entrenado desde cero (from-scratch) sobre el corpus EDGAR de la SEC (eloukas/edgar-corpus), con el objetivo de procesar y generar texto relacionado con informes financieros, presentaciones 10-K y documentación regulatoria.

Con aproximadamente 70 millones de parámetros (69.975.680 exactos según los pesos en safetensors), es un modelo de escala muy reducida, diseñado para tareas de nicho donde el vocabulario y las estructuras del dominio financiero importan más que la amplitud de conocimiento general. Su arquitectura sigue el estilo Llama y utiliza tokenización SentencePiece, lo que facilita su integración en pipelines existentes.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para tareas de extracción, clasificación y generación de texto financiero en entornos con recursos limitados, aunque su tamaño implica capacidades acotadas frente a modelos generalistas de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (según tags del autor) |
| Parametros totales | 69.975.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Privoid-Finance-70M se entrenó desde cero (from-scratch) sobre el corpus EDGAR de la SEC, un conjunto de documentos regulatorios financieros. La arquitectura sigue el patrón de un transformer decoder-only de estilo Llama, con tokenizador SentencePiece. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; la model card del repositorio cuantizado no incluye estos datos.

La versión GGUF aquí descrita es una conversión estática realizada por mradermacher, sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicación. Se ofrecen múltiples niveles de cuantización, desde Q2_K (0,1 GB) hasta f16 (0,2 GB), lo que permite desplegar el modelo en entornos con muy poca memoria.

## Capacidades

- Generación de texto en inglés orientada al dominio financiero.
- Procesamiento de documentos tipo 10-K, presentaciones SEC y texto regulatorio.
- Extracción y estructuración de información financiera (según el dominio de entrenamiento).
- Modelo de completado de texto; no se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Extracción de entidades financieras: el modelo puede procesar fragmentos de informes 10-K y ayudar a identificar magnitudes, fechas y conceptos contables, aprovechando su entrenamiento sobre el corpus EDGAR.
- Clasificación de secciones regulatorias: dado su ajuste al dominio, puede emplearse para etiquetar pasajes de documentos SEC según su tipo (riesgos, resultados, gobierno corporativo).
- Generación de resúmenes de filings: con contexto acotado, puede producir resúmenes breves de secciones concretas de informes financieros.
- Preprocesamiento en pipelines de NLP financiero: al ser un modelo de 70M, puede ejecutarse en CPU o GPUs de gama baja para tareas de filtrado y normalización previas a modelos mayores.
- Prototipado rápido en investigación: su licencia Apache 2.0 y su reducido tamaño permiten experimentar con técnicas de ajuste fino sobre datos financieros sin grandes requisitos de infraestructura.
- Despliegue en entornos con recursos limitados: mediante cuantizaciones Q4_K_M o Q8_0 puede integrarse en aplicaciones locales o edge para tareas de completado de texto financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; Q4_K_M ocupa aproximadamente 0,2 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas embebidos con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por su tamaño se espera una latencia muy baja en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Privoid-Finance-70M | 70M | no disponible | Apache 2.0 | GGUF y safetensors |
| Modelos financieros de 70M comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (pequeños modelos de dominio financiero) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de 70M parámetros: capacidad de razonamiento y conocimiento general muy limitada en comparación con modelos de mayor escala.
- Entrenado exclusivamente en inglés y sobre corpus EDGAR, por lo que su rendimiento fuera del dominio financiero será pobre.
- Riesgo elevado de alucinación en la generación de cifras o afirmaciones financieras; no debe usarse como fuente de verdad sin verificación.
- No se documentan sesgos específicos, pero al derivar de documentos regulatorios estadounidenses puede reflejar sesgos del corpus.
- Longitud de contexto no documentada; se recomienda verificar experimentalmente antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud o idoneidad.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Privoid-Finance-70M-GGUF
- Modelo base: https://huggingface.co/Privoid-ai/Privoid-Finance-70M
- Página de descargas del cuantizador: https://hf.tst.eu/model#Privoid-Finance-70M-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eloukas/edgar-corpus
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
