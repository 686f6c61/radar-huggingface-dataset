# mradermacher/Khlui-1.0-4B-GGUF

## Resumen

Khlui-1.0-4B es un modelo de lenguaje multimodal de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) desarrollado por el usuario wowshowman y distribuido en formato GGUF por mradermacher. Segun las etiquetas de la model card, esta construido sobre la familia Qwen3.5 y combina capacidades de vision, tool calling, function calling, modo de razonamiento y generacion conversacional en tailandes (th) e ingles (en). El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que cubre un nicho poco poblado: un modelo compacto de ~4B con soporte multimodal y de razonamiento, optimizado para tailandes junto con ingles. Al estar disponible en cuantizaciones GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), puede desplegarse en hardware de consumo y en entornos con recursos limitados, lo que lo hace atractivo para aplicaciones en el sudeste asiatico y para desarrolladores que necesitan inferencia local con capacidades de agente.

El repositorio incluye archivos mmproj (multi-modal supplement) en Q8_0 y f16, lo que confirma el soporte de entrada visual en el formato GGUF. La model card no proporciona detalles sobre longitud de contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (no se detalla variante) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado por mradermacher); modelo base en transformers |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de la familia Qwen3.5 y que ha sido entrenado con SFT (supervised fine-tuning) y DPO (direct preference optimization), segun las etiquetas incluidas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre el proceso de alineacion. La presencia de archivos mmproj confirma que incorpora un componente de proyeccion multimodal para procesar imagenes junto con texto.

La arquitectura concreta (atencion completa, atencion lineal, etc.) no se detalla en la informacion disponible. Las etiquetas indican soporte de "thinking" y "reasoning", lo que sugiere que el modelo puede emplear etiquetas think para razonamiento explicito, aunque no se documenta el mecanismo exacto ni si es opcional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Razonamiento explicito mediante modo thinking (etiquetas think).
- Soporte de tool calling y function calling.
- Capacidades multimodales: procesamiento de imagenes (vision) mediante los archivos mmproj.
- Capacidades de agente y razonamiento multi-paso, segun las etiquetas del repositorio.
- Generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Matematicas: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a tailandes e ingles.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes e ingles, con soporte de tool calling para consultar sistemas de tickets o bases de conocimiento. Su tamano de ~4B permite despliegue local en entornos con requisitos de privacidad.
- Asistentes con entrada visual: gracias a los archivos mmproj, puede procesar imagenes enviadas por el usuario (capturas, documentos escaneados, fotos) y responder en tailandes o ingles, util para aplicaciones de soporte tecnico o accesibilidad.
- Agentes automatizados con function calling: integrable en pipelines que requieren invocar APIs externas mediante tool calling, por ejemplo para reservas, consultas de estado o automatizacion de flujos de trabajo.
- Procesamiento de documentos en tailandes: extraccion de informacion de imagenes o texto en tailandes para tareas de digitalizacion, clasificacion o resumen, aprovechando el soporte multimodal.
- Razonamiento asistido en modo thinking: para tareas que requieren pasos intermedios verificables (analisis de problemas, planificacion), el modo de razonamiento explicito permite inspeccionar el proceso.
- Despliegue en edge o local: con cuantizaciones Q4_K_M (2,9 GB) o Q4_K_S (2,7 GB), cabe en GPUs de consumo y permite inferencia offline en portatiles o estaciones de trabajo sin GPU dedicada de gran memoria.
- Educacion y tutoria bilingue: asistente conversacional en tailandes e ingles para explicaciones, correccion de textos o practica de idiomas, con capacidad de procesar imagenes de ejercicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 GB (Q2_K, 2,1 GB de pesos) y 5 GB (Q8_0, 4,7 GB de pesos) aproximadamente, mas el overhead del contexto y del proyector multimodal (0,5-0,8 GB adicionales para mmproj).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para cuantizaciones Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en GPUs con 6-8 GB de VRAM usando cuantizaciones Q4 o Q5; en CPU con llama.cpp es viable con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama presente), y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khlui-1.0-4B | ~4,3B | no disponible | Si (vision) | Apache 2.0 | GGUF en HF |
| Qwen2.5-VL-3B | ~3,8B | 32K (segun documentacion publica de Qwen) | Si | Apache 2.0 | HF, GGUF |
| Gemma 3 4B | ~4B | 128K (segun documentacion publica de Google) | Si | Gemma Terms | HF, GGUF |
| Llama 3.2 3B | ~3,2B | 128K (segun documentacion publica de Meta) | No (solo texto) | Llama Community License | HF, GGUF |

Nota: los datos de contexto y capacidades de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa. Khlui-1.0-4B destaca por su soporte nativo de tailandes, idioma que los modelos comparables no cubren de forma especifica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en tailandes e ingles, puede presentar sesgos culturales o linguisticos en otros idiomas.
- Riesgo de alucinacion: no cuantificado; como modelo de ~4B, es esperable un riesgo moderado en tareas de conocimiento factual, especialmente fuera de tailandes e ingles.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a tailandes e ingles, sin garantias en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: la model card no documenta benchmarks, contexto ni datos de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas; se recomienda validacion propia antes de desplegar en produccion. Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun las notas del cuantizador. Los archivos mmproj son necesarios para el soporte multimodal y deben descargarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Khlui-1.0-4B-GGUF
- Modelo base: https://huggingface.co/wowshowman/Khlui-1.0-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Khlui-1.0-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
