# mradermacher/Phi-3-song-lyrics-1.0-SOMPOA-heresy-GGUF

## Resumen

Phi-3-song-lyrics-1.0-SOMPOA-heresy-GGUF es una cuantizacion estatica en formato GGUF del modelo MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy, un fine-tune de la familia Phi-3 de Microsoft (3.800 millones de parametros) orientado a la generacion de letras de canciones y con las capas de rechazo eliminadas mediante tecnicas de abliteration. El autor de la cuantizacion es mradermacher, un conocido publicador de versiones GGUF de modelos open source, mientras que el modelo base procede del usuario MuXodious.

El modelo resuelve el caso de uso especifico de generar letras de canciones en ingles sin las restricciones de contenido tipicas de los modelos alineados. Al derivar de Phi-3-mini, hereda una arquitectura transformer densa con 3.821 millones de parametros y una ventana de contexto de 4.096 tokens (segun la especificacion original de Phi-3-mini, aunque la model card no la detalla explicitamente). La cuantizacion permite ejecutar el modelo en hardware de consumo, con variantes desde 1,6 GB (Q2_K) hasta 7,7 GB (f16).

La relevancia de esta ficha es doble: por un lado, ilustra el ecosistema de fine-tunes especializados y "decensored" que proliferan en Hugging Face; por otro, documenta el trabajo de cuantizacion de mradermacher, que facilita el despliegue local de modelos pequenos mediante llama.cpp y Ollama. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-3-mini) |
| Parametros totales | 3.821.079.552 (3,82 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (Phi-3-mini base: 4.096 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Phi-3-mini, un transformer denso decoder-only de 3.821 millones de parametros. Phi-3-mini original fue entrenado por Microsoft sobre billones de tokens con un enfoque en datos de alta calidad (filtrado de web y datos sinteticos), pero la model card de este fine-tune no documenta el proceso de entrenamiento especifico de MuXodious: no se indica el numero de tokens de fine-tuning, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica destacable es la aplicacion de tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y "decensoring", que segun los tags del modelo eliminan las capas de alineacion y rechazo del modelo original. El sufijo SOMPOA y "heresy" en el nombre no estan explicados en la model card. La cuantizacion de mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), generada con llama.cpp, e incluye tambien una variante con imatrix en el repo hermano -i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con especializacion en letras de canciones.
- Generacion creativa de letras con estructura de verso, estribillo y rima.
- Modo conversacional (tag "conversational" en Hugging Face).
- Contenido sin censura: al estar "abliterated" y "decensored", no aplica los filtros de rechazo tipicos del modelo base.
- Compatible con endpoints (tag "endpoints_compatible").
- Capacidades generales heredadas de Phi-3-mini: razonamiento basico, codigo y matematicas, aunque degradadas por el fine-tune especializado.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Generacion de letras de canciones para maquetas musicales: el modelo se usa para producir letras completas en ingles a partir de una tematica o estilo, aprovechando su fine-tune especifico sobre letras.
- Prototipado creativo en estudios musicales: compositores pueden iterar rapidamente sobre borradores de letras sin restricciones de contenido, algo util en generos como el rap o el rock donde el lenguaje explicito es habitual.
- Herramientas de escritura creativa sin filtros: integracion en editores o asistentes de escritura que necesitan generar texto sin bloqueos de contenido, usando la variante Q4_K_M (2,5 GB) para ejecucion local.
- Experimentacion en investigacion sobre alineacion: el modelo sirve como caso de estudio de tecnicas de abliteration, comparando su comportamiento con el Phi-3-mini original para analizar como se degradan las capacidades al eliminar el rechazo.
- Despliegue en hardware de consumo: con la cuantizacion Q2_K (1,6 GB) o Q4_K_S (2,3 GB) puede ejecutarse en portatiles con GPU integrada o CPU, mediante llama.cpp u Ollama, para demos y pruebas locales.
- Generacion de contenido para videojuegos o narrativa interactiva: el modelo puede producir dialogos y textos con tono musical o poetico en ingles, con latencia baja gracias a su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantizaciones Q4 (Q4_K_S 2,3 GB, Q4_K_M 2,5 GB); 1,6-2,3 GB con Q2/Q3; 4,2 GB con Q8_0; 7,7 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4; A100/H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano (3,8 B) se espera decodificacion en tiempo real en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SOMPOA-heresy-GGUF | 3,82 B | no disponible (base: 4.096) | MIT | GGUF en HF | Fine-tune de letras, sin censura |
| Phi-3-mini-4k-instruct (Microsoft) | 3,82 B | 4.096 | MIT | safetensors, GGUF | Modelo base alineado, uso general |
| Phi-3-mini-128k-instruct (Microsoft) | 3,82 B | 128.000 | MIT | safetensors, GGUF | Version de contexto largo |
| Llama-3.2-3B-Instruct (Meta) | 3,21 B | 128.000 | Llama 3.2 Community | safetensors, GGUF | Alternativa generalista de tamano similar |

## Limitaciones y advertencias

- Modelo especializado en letras de canciones: su rendimiento en tareas generales (razonamiento, codigo, matematicas) sera inferior al de Phi-3-mini original, que ya es un modelo pequeno.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo elevado de alucinacion: los modelos pequenos y los fine-tunes creativos tienden a inventar hechos y a producir texto plausible pero incorrecto.
- Contenido sin censura: al estar abliterated y decensored, puede generar contenido ofensivo, explicito o inapropiado; no es adecuado para aplicaciones dirigidas al publico general sin filtros adicionales.
- La abliteration puede degradar la coherencia y la capacidad de seguir instrucciones; no hay evaluaciones publicadas que cuantifiquen esta degradacion.
- La licencia MIT permite uso comercial, pero el contenido generado puede infringir derechos de autor si reproduce letras existentes; la responsabilidad recae en el usuario.
- No se documenta la longitud de contexto efectiva del fine-tune; asumir 4.096 tokens es una precaucion razonable.
- La model card no detalla el dataset de entrenamiento, lo que impide evaluar sesgos especificos; se heredan los sesgos de Phi-3-mini y los del corpus de letras usado.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SOMPOA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SOMPOA-heresy
- Variante con imatrix: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-SOMPOA-heresy-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Phi-3-song-lyrics-1.0-SOMPOA-heresy-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
