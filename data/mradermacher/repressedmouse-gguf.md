# mradermacher/RepressedMouse-GGUF

## Resumen

RepressedMouse-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base Eas00000n/RepressedMouse, publicada por el usuario mradermacher. El modelo original es un VLM (modelo de lenguaje y vision) etiquetado como "gemma4", orientado a conversacion con persona y contenido en chino y anime, con soporte para los idiomas zh y en. Los pesos completos del modelo base suman 11.907.350.576 parametros (aproximadamente 11,9 mil millones).

El repositorio incluye 12 variantes GGUF de pesos (desde Q2_K de 4,9 GB hasta Q8_0 de 12,8 GB) y dos ficheros mmproj (f16 y Q8_0) para el componente multimodal, lo que permite ejecutar el modelo con llama.cpp en hardware de consumo. La licencia es Apache 2.0, sin restricciones conocidas para uso comercial.

Este lanzamiento es relevante porque ofrece una via practica de despliegue local de un VLM de ~12B parametros en cuantizaciones de 7-9 GB, adecuadas para GPU de consumo de 8-12 GB de VRAM, manteniendo el comportamiento multimodal mediante los ficheros mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), etiquetada como "gemma4" por el autor; detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; componente multimodal mmproj en f16 y Q8_0; versiones con imatrix en el repo -i1-GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido desde Hugging Face/transformers) |

## Arquitectura y entrenamiento

El modelo base es un VLM conversacional etiquetado como "gemma4" y multimodal, con pesos totales de ~11,9B parametros. La model card de la cuantizacion indica que se trata de una conversion desde pesos Hugging Face/transformers a GGUF usando quantize_version 2 y dont_output_tensor_quantised 1; no se especifican detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). El componente de vision se distribuye como fichero mmproj independiente (f16 y Q8_0, 0,2-0,3 GB), lo que confirma que el modelo es multimodal y procesa imagenes junto a texto.

No hay informacion publicada en la model card sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, modo thinking, etc.). La etiqueta "gemma4" sugiere una base de la familia Gemma, pero no se documenta la arquitectura exacta ni el proceso de sustitucion de la persona en el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Interpretacion de imagenes (modelo VLM con componente mmproj).
- Persona definida (etiqueta "persona") y contenido en chino y anime (etiquetas "chinese", "anime").
- Soporte de los idiomas zh y en.
- Compatibilidad con llama.cpp y con endpoints compatibles (etiqueta endpoints_compatible).
- No se documentan en la informacion disponible: tool calling, agentes, razonamiento multi-paso explicito, modo thinking, salida de audio, vision en video, matematicas especializadas.

## Casos de uso

- Asistente conversacional local en chino y ingles: el modelo, en versiones Q4_K_S (7,1 GB) o Q4_K_M (7,5 GB), puede ejecutarse en una GPU de 8-12 GB y mantener conversaciones con persona personalizada, apropiado para prototipos y uso personal.
- Descripcion y analisis de imagenes en llama.cpp: usando el fichero mmproj junto a una cuantizacion Q5_K_M o superior, se pueden procesar imagenes acompanadas de prompt textual sin salir del entorno local.
- Aplicaciones de personaje virtual o entretenimiento: las etiquetas "persona" y "anime" indican un modelo ajustado para respuestas caracterizadas, util en chatbots de personaje o galerias de fan art con subtitulos descriptivos.
- Generacion de descripciones en chino para catalogos de imagenes: el VLM puede producir texto zh sobre imagenes de entrada en un pipeline batch con llama.cpp.
- Evaluacion de cuantizaciones y comparativa de calidad: el repositorio incluye un abanico completo de variantes que permite medir perplejidad y calidad percibida entre Q2_K y Q8_0 en una misma GPU.
- Integracion en endpoints compatibles: con el tag endpoints_compatible se puede exponer el modelo tras un servidor llama.cpp con API estilo OpenAI y conectarlo a una aplicacion web.
- Prototipado de investigacion sobre personalizacion (persona) de VLMs de ~12B en entornos de bajos recursos, sin necesidad de hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia solo texto con Q4_K_M (7,5 GB): cabe teoricamente en GPU de 8 GB de VRAM (RTX 3070/4060 Ti, etc.) dejando poco margen; 10-12 GB (RTX 3080, 4070 Ti, 4080) trabaja con comodidad.
- Q5_K_M (8,6 GB): recomendada RTX 4080/4090 (16-24 GB) o GPU de 12 GB con contexto corto.
- Q8_0 (12,8 GB): requiere GPU de 16 GB o mas (RTX 4090 24 GB, A100 40/80 GB, H100); queda margen para el mmproj y contexto.
- Componente multimodal: sumar 0,2-0,3 GB por el mmproj (f16) mas la cache de imagenes, lo que anade 1-2 GB en la practica.
- En CPU: las variantes Q3_K_S (5,6 GB) y Q2_K (4,9 GB) son las unicas realistas para RAM de 16 GB con llama.cpp, con throughput bajo.
- Despliegue: llama.cpp (formato GGUF), Ollama (importando el GGUF), y servidores compatibles con la API de llama.cpp; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RepressedMouse-GGUF (este) | 11,9B | No disponible | Apache 2.0 | GGUF + mmproj | VLM zh/en, persona anime, cuantizaciones Q2_K-Q8_0 e imatrix |
| Modelo base Eas00000n/RepressedMouse | 11,9B | No disponible | Apache 2.0 | safetensors (transformers) | Pesos originales en precision completa |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- No se publican datos de entrenamiento, por lo que el riesgo de sesgos hacia contenido de anime/persona y hacia los idiomas zh/en esta documentado solo a nivel de etiquetas.
- Riesgo de alucinacion no cuantificado; al ser un VLM de 12B, la fidelidad visual en imagenes complejas puede ser limitada y no hay benchmarks que lo respalden.
- Solo soporta chino e ingles: no hay garantia de calidad en castellano.
- La ventana de contexto no esta documentada; no asumir contextos largos.
- Las cuantizaciones Q2_K y Q3_K_S tienen perdida de calidad significativa; para produccion se recomienda Q4_K_M o superior (o las variantes imatrix del repo -i1-GGUF).
- La etiqueta "persona" implica un comportamiento caracterizado que puede derivar en respuestas fuera de tono profesional; para uso empresarial conviene revisar el prompt de sistema.
- El modelo base y la cuantizacion han sido publicados el 2026-12-24 con 0 descargas y 1 like: no hay validacion de la comunidad todavia.
- Licencia Apache 2.0: uso comercial permitido, pero el contenido generado a partir del componente multimodal debe cumplir las condiciones del proveedor de imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/RepressedMouse-GGUF
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/RepressedMouse-i1-GGUF
- Pagina de descarga/overview: https://hf.tst.eu/model#RepressedMouse-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
