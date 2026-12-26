# mradermacher/Scorching-Midnight-31B-GGUF

## Resumen

Scorching-Midnight-31B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Cyclone-Labs/Scorching-Midnight-31B, publicada por mradermacher el 23 de diciembre de 2026. El modelo original es un merge generado con mergekit, orientado a roleplay, narrativa (storytelling) y contenido para adultos (etiqueta nsfw), con 30.697.345.596 parametros segun los metadatos del Hub. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de dos ficheros mmproj (proyeccion multimodal) en Q8_0 y f16.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de aproximadamente 31.000 millones de parametros en hardware de consumo mediante llama.cpp o derivados (Ollama, LM Studio, etc.) sin necesidad de GPU de datacenter. El repositorio ocupa 213,9 GB en total por acumular todas las variantes, pero cada cuantizacion individual va desde 12,0 GB (Q2_K) hasta 32,7 GB (Q8_0).

La informacion disponible sobre el modelo base es escasa: la model card de esta cuantizacion solo describe el proceso de cuantizacion y los ficheros ofrecidos, sin detalles de arquitectura, datos de entrenamiento, contexto ni evaluaciones. Los datos que faltan se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base fusionado con mergekit; no se detalla la arquitectura subyacente) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj en Q8_0 y f16; existe una variante i1-GGUF con cuantizaciones ponderadas/imatrix |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizados); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

El modelo base, Cyclone-Labs/Scorching-Midnight-31B, es un merge generado con mergekit, segun las etiquetas de la model card. No se proporciona informacion sobre la arquitectura del transformer subyacente (numero de capas, dimensiones, tipo de atencion, uso de GQA), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se indica la ventana de contexto maxima.

Esta publicacion concreta es un trabajo de cuantizacion de mradermacher: cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) del modelo base, orientadas a ejecucion en llama.cpp. La model card menciona que existe una variante adicional con cuantizaciones ponderadas/imatrix (i1-GGUF) en un repositorio separado. Se incluyen dos ficheros mmproj que suplementan capacidades multimodales, aunque la model card no detalla que modalidad cubren ni como se integraron en el merge original.

## Capacidades

- Generacion de texto en ingles, orientada a conversacion y narrativa.
- Roleplay y storytelling: es la especialidad declarada del modelo, segun sus etiquetas.
- Contenido para adultos (nsfw): el modelo esta etiquetado como not-for-all-audiences.
- Ficheros mmproj incluidos, lo que sugiere soporte multimodal (vision) en llama.cpp, aunque no se detalla el alcance.
- Conversacional (etiqueta conversational).
- Compatible con endpoints (etiqueta endpoints_compatible).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento en modo think, codigo o matematicas especializados.

## Casos de uso

- Chat de rol con personajes persistentes: el modelo esta especializado en roleplay y storytelling, por lo que puede mantener conversaciones multi-turno en ingles con personajes y escenarios definidos. Adecuado para motores de chat tipo SillyTavern con llama.cpp como backend.
- Generacion narrativa interactiva: para ficcion de ramificacion o juegos de texto donde el usuario propone opciones y el modelo continua la historia; la etiqueta storytelling es la funcion principal del modelo.
- Escritura creativa de ficcion adulta: contenido nsfw declarado, para proyectos que lo requieran y con usuarios adultos; requiere ajustar politicas de contenido en el despliegue.
- Despliegue local sin GPU de datacenter: las cuantizaciones Q4_K_S y Q4_K_M (17,9-18,8 GB) permiten ejecutar el modelo en una GPU de consumo de 24 GB o repartiendo capas entre CPU y GPU con llama.cpp.
- Prototipos de productos conversacionales en ingles: gracias a la compatibilidad con endpoints y el formato GGUF, puede servirse con un servidor compatible con la API de OpenAI (por ejemplo, llama.cpp server) para pruebas de integracion.
- Evaluacion comparativa de cuantizaciones: al ofrecer desde Q2_K hasta Q8_0, el repositorio sirve para medir el impacto de la cuantizacion en perplexidad y calidad narrativa en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con margen para contexto y cache KV):
  - Q2_K (12,0 GB): ~12-14 GB
  - Q3_K_M (15,4 GB): ~15-17 GB
  - Q4_K_S / Q4_K_M (17,9-18,8 GB): ~18-21 GB
  - Q5_K_M (21,9 GB): ~22-24 GB
  - Q6_K (25,3 GB): ~25-27 GB
  - Q8_0 (32,7 GB): ~33-35 GB
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 5090 (32 GB) es suficiente; para Q6_K y Q8_0 se recomiendan 32-48 GB de VRAM (RTX 5090, A6000 48 GB, A6000 Ada, A100 40/80 GB).
- Cabe en GPU de consumo: si, desde Q2_K hasta Q4_K_M en tarjetas de 16-24 GB; Q5_K_M y superiores requieren 24 GB o mas, o repartir con CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier servidor compatible con GGUF; los ficheros mmproj solo son utiles en llama.cpp con soporte multimodal.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Scorching-Midnight-31B-GGUF | ~30,7 B | no disponible | apache-2.0 | GGUF en HF (3318 descargas) | Merge orientado a roleplay/nsfw, cuantizado por mradermacher |
| Cyclone-Labs/Scorching-Midnight-31B | ~30,7 B | no disponible | apache-2.0 | HF (pesos originales) | Modelo base del que derivan estas cuantizaciones |
| Scorching-Midnight-31B-i1-GGUF | ~30,7 B | no disponible | apache-2.0 | HF | Variante con cuantizaciones ponderadas/imatrix del mismo base |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (roleplay/nsfw de ~30 B) en los datos proporcionados; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo de roleplay y nsfw (etiqueta not-for-all-audiences): no es apto para despliegues generales sin filtrado y requiere politicas de contenido y verificacion de edad de usuarios.
- Solo ingles segun la model card: el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion no evaluado: al no haber benchmarks publicados, no hay datos objetivos de calidad ni de fidelidad.
- Origen por merge (mergekit): el comportamiento del modelo depende de los componentes fusionados y del metodo de merge, que no se detalla; puede presentar inconsistencias entre registros o estilos.
- Sin informacion sobre longitud de contexto: no se puede garantizar el rendimiento en conversaciones largas ni en tareas de contexto extendido.
- Licencia apache-2.0 declarada, pero conviene verificar que los modelos subyacentes al merge permitan ese relicenciamiento antes de uso comercial.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; la propia model card recomienda Q4_K_S/Q4_K_M ("fast, recommended") o superiores.
- Los ficheros mmproj solo son funcionales en backends que soporten multimodal; el uso en otros servidores puede requerir descartarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Scorching-Midnight-31B-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Scorching-Midnight-31B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Scorching-Midnight-31B-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Scorching-Midnight-31B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
