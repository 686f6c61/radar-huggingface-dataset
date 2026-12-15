# mradermacher/Max-1-phantasma-v2-GGUF

## Resumen

Max-1-phantasma-v2-GGUF es la version cuantizada en formato GGUF del modelo Max-1-phantasma-v2, desarrollado por MaximusAILabs y convertido por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 1.728 millones de parametros (1,73 B) orientado a la generacion de texto con un enfasis declarado en escritura natural y conversacional ("writing", "human-like", "conversational" segun las etiquetas del repositorio). El modelo base esta etiquetado con la familia "lfm3", lo que sugiere una arquitectura derivada de la familia LFM (Liquid Foundation Models), aunque la model card no detalla la arquitectura interna.

La relevancia de esta publicacion radica en que ofrece el modelo en un rango amplio de cuantizaciones GGUF (desde Q2_K de 0,9 GB hasta f16 de 3,6 GB), lo que permite ejecutarlo en hardware de consumo modesto mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio acumula 1.554 descargas y esta publicado bajo licencia lfm1.0, con soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como familia "lfm3"; probablemente transformer derivado de LFM) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | lfm1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio incluyen "lfm3", lo que apunta a la familia de modelos LFM de Liquid AI, pero no se especifica si se trata de un transformer clasico, un modelo hibrido con capas SSM o una variante MoE. Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La model card de esta publicacion corresponde unicamente al proceso de cuantizacion realizado por mradermacher: se indica que las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf), generadas a partir del modelo base MaximusAILabs/Max-1-phantasma-v2. Se ofrecen tambien cuantizaciones ponderadas/imatrix en un repositorio separado (Max-1-phantasma-v2-i1-GGUF). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional con enfasis en estilo de escritura natural y "humano" (etiquetas writing, human-like, conversational).
- Conversaciones multi-turno, segun la etiqueta "conversational".
- Generacion de texto en ingles (unico idioma declarado).
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se menciona modo de razonamiento ni etiquetas think en la informacion disponible.

## Casos de uso

- Escritura creativa y asistencia de redaccion en ingles: el modelo esta etiquetado como "writing" y "human-like", por lo que es adecuado para generar borradores de articulos, correos o narrativa con un tono natural, ejecutandose en local con cuantizaciones Q4_K_M de 1,2 GB.
- Chat conversacional en local para prototipos: con la etiqueta "conversational" y su tamano reducido, permite montar un asistente de chat en ingles sobre una GPU de consumo o incluso CPU mediante llama.cpp u Ollama.
- Experimentacion e investigacion en modelos pequenos: su tamano de 1,73 B y el rango completo de cuantizaciones facilitan estudiar el impacto de la cuantizacion en calidad (de Q2_K a f16) en un entorno controlado.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (0,9 GB) o Q4_K_S (1,2 GB) permite inferencia en equipos con poca VRAM o en CPU, util para demos y pruebas de concepto.
- Generacion de texto por lotes en ingles: al ser un modelo pequeno y rapido en cuantizaciones bajas, puede emplearse para tareas de generacion masiva de texto corto donde no se requiera razonamiento complejo.
- Integracion en pipelines compatibles con GGUF: al estar disponible en formato GGUF, puede cargarse en llama.cpp, Ollama o servidores compatibles con endpoints, facilitando su inclusion en flujos existentes de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q2_K (0,9 GB de pesos), 1,2-1,4 GB con Q4_K_S/Q4_K_M/Q5_K_M, 1,9 GB con Q8_0 y 3,6 GB con f16, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4-Q8; para f16 se recomienda al menos 6 GB. No se requieren A100/H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo base es compatible con transformers. El repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales con alternativas de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Max-1-phantasma-v2-GGUF | ~1,73 B | No disponible | lfm1.0 | GGUF | Enfocado en escritura y conversacion en ingles |
| Qwen2.5-1.5B-Instruct (GGUF) | ~1,5 B | 32K (segun documentacion publica del modelo) | Apache 2.0 | GGUF | Multilingue, con soporte de tool calling |
| Llama-3.2-1B-Instruct (GGUF) | ~1,2 B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | GGUF | Multilingue, ecosistema amplio |
| SmolLM2-1.7B-Instruct (GGUF) | ~1,7 B | 8K (segun documentacion publica del modelo) | Apache 2.0 | GGUF | Entrenado con foco en eficiencia |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; verifiquense en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al estar entrenado solo en ingles y orientado a escritura "humana", puede reflejar sesgos del corpus de entrenamiento no especificado.
- Riesgo de alucinacion: no se han publicado evaluaciones; en modelos de ~1,7 B el riesgo de alucinacion es generalmente alto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: la licencia lfm1.0 ("other" en el Hub) no se detalla en la informacion disponible; es imprescindible revisar los terminos completos antes de cualquier uso comercial.
- Caveats para produccion: no hay benchmarks publicados, ni documentacion de arquitectura, contexto o datos de entrenamiento; el modelo base pertenece a un autor poco documentado (MaximusAILabs), por lo que se recomienda validacion exhaustiva antes de desplegarlo en produccion.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como opcion rapida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Max-1-phantasma-v2-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v2
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Max-1-phantasma-v2-i1-GGUF
- Pagina de resumen del modelo (mradermacher): https://hf.tst.eu/model#Max-1-phantasma-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
