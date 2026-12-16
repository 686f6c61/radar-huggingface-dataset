# mradermacher/Stylus-4B-GGUF

## Resumen

Stylus-4B-GGUF es la version cuantizada en formato GGUF del modelo Stylus-4B, desarrollado originalmente por el usuario exalandru y convertido a cuantizaciones estaticas por mradermacher. Se trata de un modelo especializado en la reescritura de prompts (prompt-rewriter) orientado a la generacion de prompts optimizados para modelos de texto a imagen, texto a video y texto a audio. La model card lo etiqueta con la familia gemma4, lo que sugiere que su arquitectura deriva de la familia Gemma de Google, aunque el autor no detalla la arquitectura exacta.

El modelo esta disenado para tomar una instruccion breve del usuario y expandirla o reformularla en un prompt mas descriptivo y estructurado, adecuado para alimentar generadores de medios. Su relevancia practica radica en que resuelve un problema comun en pipelines generativos: la brecha entre la intencion del usuario y el prompt tecnico que necesitan los modelos de difusion o de audio. Con licencia Apache 2.0 y cuantizaciones desde Q2_K hasta f16, es facil de desplegar en entornos locales con llama.cpp u Ollama.

El repositorio GGUF pesa 75,2 GB en total (suma de todas las cuantizaciones) y los metadatos del Hub indican 7.518.069.290 parametros en los pesos completos, un dato que no concuerda con el nombre "4B" del modelo y que conviene verificar antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4, segun tags; detalles no disponibles) |
| Parametros totales | 7.518.069.290 segun metadatos del Hub (el nombre indica 4B; discrepancia no resuelta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (tag `en`; lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El tag `gemma4` sugiere que el modelo base deriva de la familia Gemma 4 de Google, pero no se confirma en la documentacion disponible. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico verificable es que se trata de cuantizaciones estaticas generadas por mradermacher a partir del modelo original `exalandru/Stylus-4B`. El autor de las cuantizaciones indica que no hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion, y que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. La model card remite a la documentacion de TheBloke para el uso de ficheros GGUF y a un grafico de ikawrakow para comparar la perplejidad de los distintos tipos de cuantizacion.

## Capacidades

- Reescritura y expansion de prompts: transforma instrucciones breves en prompts detallados y estructurados.
- Generacion de prompts para texto a imagen, texto a video y texto a audio (tags `text-to-image`, `text-to-video`, `text-to-audio`).
- Generacion de texto conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte multilingue: solo ingles documentado.
- Tool calling, function calling, modo de razonamiento extendido, vision y audio: no disponibles o no documentados.

## Casos de uso

- Generacion de imagenes con modelos de difusion: el modelo recibe una idea corta del usuario ("un gato astronauta en Marte") y la reescribe como un prompt descriptivo con estilo, iluminacion y composicion, que se envia despues a Stable Diffusion o Flux.
- Generacion de video: expansion de una descripcion breve en un prompt cinematografico con plano, movimiento de camara y atmosfera para modelos texto a video.
- Generacion de audio y musica: reescritura de una peticion vaga en un prompt tecnico con genero, instrumentacion, tempo y estado de animo para modelos texto a audio.
- Interfaz de usuario para herramientas creativas: integracion como capa intermedia entre un formulario sencillo y el backend generativo, mejorando la calidad de los resultados sin exponer al usuario a la sintaxis del prompt.
- Automatizacion de pipelines de contenido: generacion masiva de prompts coherentes a partir de un catalogo de ideas para producir variaciones de imagenes o clips.
- Prototipado local en equipos sin GPU dedicada: las cuantizaciones Q4_K_S (5,3 GB) y Q4_K_M (5,4 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM o VRAM.
- Filtrado y normalizacion de prompts en produccion: reescritura de prompts de usuario para eliminar ambiguedades antes de enviarlos a un generador de pago, reduciendo reintentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~4,5 GB; Q3_K_M ~5,0 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para f16 y Q8_0.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con Q4_K_M; en GPUs de 8 GB con Q3_K_M o Q4_K_S ajustando el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus-4B-GGUF | 4B (7,5B segun metadatos) | no disponible | Reescritura de prompts para imagen/video/audio | Apache 2.0 | GGUF en HF |
| Gemma 4 (familia base) | segun variante | no disponible | Proposito general | Gemma license | HF |
| Modelos de reescritura de prompts (p. ej. Promptist) | no disponible | no disponible | Reescritura de prompts para difusion | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparacion se limita a categoria y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado solo en ingles, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: al ser un modelo de reescritura, puede anadir detalles no solicitados al prompt original; conviene validar la salida.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar prompts largos con seguridad.
- Discrepancia de parametros: los metadatos del Hub indican 7,5B parametros frente al nombre "4B"; verificar antes de dimensionar hardware.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `exalandru/Stylus-4B` deberia revisarse para confirmar que no impone restricciones adicionales.
- Cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No hay cuantizaciones ponderadas/imatrix disponibles segun el autor de las cuantizaciones.
- El tag `text-to-audio` en el pipeline del Hub puede inducir a confusion: el modelo reescribe prompts, no genera audio directamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Stylus-4B-GGUF
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Stylus-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
