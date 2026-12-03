# mradermacher/Eternity-AI-9B-GGUF

## Resumen

Eternity-AI-9B-GGUF es la distribucion en formato GGUF del modelo Eternity-AI-9B, desarrollado originalmente por Muthu88 y cuantizado por mradermacher. Se trata de un modelo transformer de 8.953.803.264 parametros (aproximadamente 9B) orientado a tareas agenticas, con soporte de tool calling, contexto largo y capacidades bilingues en ingles y tamil. La model card lo etiqueta como derivado de la familia Qwen 3.5 y como "uncensored", lo que indica que no se ha aplicado un alineamiento restrictivo sobre las respuestas.

El modelo resuelve el problema de disponer de un LLM agentico compacto y desplegable en hardware de consumo, ya que sus cuantizaciones van desde 4,0 GB (Q2_K) hasta 18,0 GB (f16). Su enfoque bilingue ingles-tamil lo hace relevante para aplicaciones en el sur de la India y comunidades de diaspora, un nicho poco cubierto por los modelos generalistas.

La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales. El repositorio pesa 81,8 GB porque incluye todas las variantes de cuantizacion estatica en un unico paquete, aunque el usuario solo descarga el archivo GGUF de la variante que necesite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3_5 en la model card; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes i1 (imatrix) en repositorio separado |
| Idiomas soportados | Ingles (en), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. La model card etiqueta el modelo como "qwen3_5", lo que sugiere que se basa en la familia Qwen 3.5, pero no se especifica el numero de capas, dimensiones ocultas, tipo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El unico dato tecnico relevante sobre el proceso de cuantizacion es que mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) y que ofrece variantes con imatrix en un repositorio separado (Eternity-AI-9B-i1-GGUF), que suelen preservar mejor la calidad en tamanos pequenos. El modelo base fue convertido desde formato Hugging Face (convert_type: hf).

## Capacidades

- Generacion de texto conversacional en ingles y tamil.
- Razonamiento agentico y multi-step reasoning, segun las etiquetas "agentic" y "tool-calling" de la model card.
- Soporte de tool calling / function calling, lo que permite integracion con frameworks de agentes.
- Manejo de contexto largo (la model card lo etiqueta como "long-context", aunque no se especifica la ventana exacta).
- Modelo "uncensored": no incorpora un alineamiento restrictivo, lo que puede ser util para investigacion pero incrementa el riesgo de contenido inapropiado.
- Capacidades bilingues especificas ingles-tamil, poco habituales en modelos de este tamano.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente bilingue en tamil e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, adecuado para empresas que operan en Tamil Nadu o con diaspora tamil, aprovechando su entrenamiento especifico en ese par linguistico.
- Agentes autonomos con tool calling: al estar etiquetado como agentic y soportar function calling, puede integrarse en pipelines que requieran invocar APIs, consultar bases de datos o ejecutar acciones encadenadas.
- Asistentes de codigo en entornos con recursos limitados: con cuantizaciones Q4_K_M de 5,8 GB, puede desplegarse en una RTX 4090 o incluso en GPUs de 8 GB con Q2_K, sirviendo como asistente local de programacion.
- Procesamiento de documentos largos: la etiqueta long-context sugiere utilidad para resumir o extraer informacion de documentos extensos, aunque la ventana exacta no esta documentada y debe validarse empiricamente.
- Investigacion sobre modelos sin censura: util para estudiar comportamientos de modelos sin alineamiento restrictivo, con las precauciones eticas correspondientes.
- Despliegue en edge o hardware de consumo: al caber en 4-6 GB en cuantizaciones bajas, permite ejecutar un LLM de 9B en portatiles con GPU modesta o en CPU via llama.cpp.
- Traduccion y generacion de contenido ingles-tamil: para localizacion de contenidos, subtitulado o generacion de material educativo en tamil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - Q2_K (4,0 GB): aproximadamente 5-6 GB de VRAM con overhead de contexto.
  - Q4_K_M (5,8 GB): aproximadamente 7-8 GB de VRAM.
  - Q6_K (7,5 GB): aproximadamente 9-10 GB de VRAM.
  - Q8_0 (9,6 GB): aproximadamente 11-12 GB de VRAM.
  - f16 (18,0 GB): aproximadamente 20 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o f16; RTX 4080/4070 Ti (16 GB) para Q6_K o Q8_0; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M con contexto amplio; A100/H100 solo si se requiere alto throughput en f16.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB hasta f16 en RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. La model card indica "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa de categoria (LLM de ~9B con soporte agentico):

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Eternity-AI-9B | ~9B | no disponible | Apache 2.0 | Bilingue en/ta, agentico, uncensored |
| Alternativas de ~9B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion |

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K) es desconocido y debe evaluarse antes de produccion.
- La etiqueta "uncensored" implica ausencia de alineamiento restrictivo: riesgo elevado de generar contenido inapropiado, ofensivo o peligroso sin filtros. Requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a modelos de este tamano; no hay datos sobre tasas de factualidad.
- La longitud de contexto no esta documentada; la etiqueta "long-context" no garantiza un rendimiento uniforme en ventanas muy largas.
- Cobertura limitada a ingles y tamil; el rendimiento en castellano u otros idiomas no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Muthu88/Eternity-AI-9B) puede tener condiciones adicionales no reflejadas; conviene revisar su model card original.
- El repositorio de 81,8 GB incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario para evitar consumo excesivo de disco.
- No se documenta el proceso de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos sistematicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eternity-AI-9B-GGUF
- Modelo base: https://huggingface.co/Muthu88/Eternity-AI-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Eternity-AI-9B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Eternity-AI-9B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
