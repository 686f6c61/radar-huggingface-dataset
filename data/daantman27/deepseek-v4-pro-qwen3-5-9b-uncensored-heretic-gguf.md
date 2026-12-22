# daantman27/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de 9.197.093.888 parametros (~9,2 B) derivado de la familia Qwen 3.5 y presentado como una destilacion de DeepSeek con ajuste fino adicional. El repositorio lo publica el usuario daantman27, mientras que la model card indica que las cuantizaciones fueron generadas por mradermacher a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`. El sufijo "UNCENSORED-heretic" y las etiquetas "abliterated", "decensored" y "uncensored" indican que el modelo ha sido modificado para eliminar o reducir los mecanismos de rechazo y las salvaguardas de contenido del modelo original.

El modelo esta orientado a razonamiento, matematicas, STEM, uso de herramientas (tool calling / function calling) y generacion de codigo, con soporte declarado para seis idiomas: ingles, chino, coreano, japones, espanol y ruso. La distribucion en GGUF con un rango amplio de cuantizaciones (desde Q2_K de 4,0 GB hasta f16 de 18,5 GB) lo hace desplegable en hardware de consumo, algo relevante para quienes necesitan ejecutar modelos de razonamiento localmente sin depender de APIs en la nube.

Su relevancia actual radica en dos factores: por un lado, ofrece capacidades de razonamiento y tool use en un tamano de ~9 B ejecutable en GPU de gama alta de consumo; por otro, la naturaleza "abliterated" del modelo plantea consideraciones importantes de seguridad y cumplimiento que cualquier equipo de produccion debe evaluar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun etiquetas `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a la familia Qwen 3.5 (`qwen3_5`) con un proceso de entrenamiento que combina destilacion desde DeepSeek, SFT (supervised fine-tuning), RL (reinforcement learning) con GSPO (Group Sequence Policy Optimization) y MTP (multi-token prediction). El modelo base del que derivan estas cuantizaciones es `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, y las cuantizaciones GGUF han sido producidas por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`.

El sufijo "heretic" y las etiquetas "abliterated" / "decensored" indican que se ha aplicado una intervencion de tipo abliteration para eliminar direcciones de rechazo en el espacio de activaciones, reduciendo la tendencia del modelo a negarse a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles concretos del pipeline de RL o del proceso de abliteration. Tampoco se documenta si el modelo emplea tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), segun las etiquetas `reasoning` y `distillation`.
- Matematicas y problemas STEM, segun las etiquetas `math` y `stem`.
- Generacion de codigo y asistencia de programacion.
- Tool calling y function calling, segun las etiquetas `tool-use` y `function-calling`.
- Capacidades multimodales parciales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16) que actuan como suplemento multimodal, lo que sugiere soporte de vision en el modelo base.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos, lo que amplia el rango de respuestas pero elimina salvaguardas.
- Compatible con endpoints y con el ecosistema transformers / text-generation-inference.

## Casos de uso

- Razonamiento matematico y STEM en local: el modelo puede resolver problemas de matematicas y ciencia paso a paso usando su modo de pensamiento, ejecutandose en una GPU de consumo con cuantizaciones Q4_K_M o Q5_K_M, lo que permite prototipar asistentes de estudio sin coste de API.
- Generacion de codigo asistida en IDE: gracias al soporte de tool calling y function calling, puede integrarse en extensiones de editor para autocompletar, explicar codigo o invocar herramientas del entorno de desarrollo.
- Agentes autonomos multi-paso: la combinacion de razonamiento y function calling permite construir agentes que planifican, llaman a herramientas y refinan su respuesta en varios turnos, con la ventaja de ejecutarse en hardware propio.
- Procesamiento multilingue en seis idiomas: util para pipelines de traduccion, resumen o atencion al cliente en ingles, chino, coreano, japones, espanol y ruso, aunque la calidad por idioma no esta documentada.
- Investigacion sobre seguridad y alineacion: al ser un modelo "abliterated", es un objeto de estudio util para analizar como la eliminacion de direcciones de rechazo afecta al comportamiento, la utilidad y los riesgos del modelo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local via llama.cpp u Ollama, permite procesar datos sensibles sin enviarlos a servicios externos, algo relevante para sectores regulados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite estudiar el compromiso entre tamano, velocidad y calidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, mas overhead de contexto):
  - Q2_K: ~4,0 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~4,5-5,1 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~5,5-5,9 GB
  - Q5_K_S / Q5_K_M: ~6,6-6,7 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
  - Suplementos multimodales mmproj: 0,7 GB (Q8_0) y 1,0 GB (f16)
- GPU recomendadas: para cuantizaciones Q4_K_M o Q5_K_M cabe en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). Para Q8_0 o f16 se recomienda RTX 4090 (24 GB), A100 o H100.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores con GPUs de 8 GB o mas; Q8_0 requiere ~12 GB y f16 requiere ~24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI), transformers con el modelo base en safetensors; el repositorio incluye etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF | Modelo "abliterated", 12 cuantizaciones, multimodal parcial |
| Qwen 3.5 9B (base oficial) | ~9 B | no disponible | Apache 2.0 (segun familia Qwen) | safetensors / GGUF | Modelo original con salvaguardas intactas |
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (base) | ~9,2 B | no disponible | Apache 2.0 | safetensors | Modelo base del que derivan estas cuantizaciones |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" / "decensored": se han eliminado o reducido sus mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido inapropiado, danino o ilegal. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar casos de uso con ventanas largas.
- La calidad por idioma no esta evaluada; aunque se declaran seis idiomas, el rendimiento puede variar sustancialmente entre ellos.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo "uncensored" puede acarrear riesgos legales y reputacionales segun la jurisdiccion y el caso de uso; conviene revisar el cumplimiento normativo antes de desplegarlo.
- El repositorio tiene 0 likes y 868 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; no hay evidencia publica de su calidad mas alla de la model card.
- El tamano del repo (85,1 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario.
- El autor de las cuantizaciones (mradermacher) advierte que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que Q3_K_M es de "lower quality".
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/daantman27/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa de mradermacher: https://www.nethype.de/
