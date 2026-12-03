# mradermacher/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF es la cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic, una variante "abliterated" (tambien etiquetada como heretic, uncensored o decensored) del Mistral Small 3.2 24B Instruct de Mistral AI, publicada en junio de 2025. El trabajo de eliminacion de rechazos (refusal removal) lo firma Richard J. Young, Ph.D., y la cuantizacion la realiza mradermacher, conocido por distribuir versiones GGUF de modelos populares para su uso con llama.cpp y Ollama.

El modelo conserva la arquitectura y el tamano del original: 23.572.403.200 parametros totales (aproximadamente 24B), lo que lo situa en la gama media-alta de modelos densos con capacidad de ejecucion en hardware de consumo cuando se cuantiza a 4 bits. La particularidad de esta version es que se ha entrenado o modificado para reducir los comportamientos de rechazo, de modo que responde a peticiones que el modelo base rechazaria por politicas de seguridad.

Es relevante ahora porque combina tres factores poco habituales: un modelo de 24B con licencia Apache 2.0, soporte multilingue amplio (24 idiomas, incluidos espanol, arabe, hindi y bengali) y una version sin censura orientada a investigacion en seguridad de IA, red-teaming y experimentacion personal. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de los ficheros mmproj para capacidades multimodales, lo que permite desplegarlo en configuraciones muy diversas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2 24B Instruct) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.2 24B Instruct, un transformer denso de aproximadamente 24B parametros. Sobre esa base, el autor del modelo original aplico una tecnica de "abliteration" o eliminacion de rechazos, que consiste en identificar y modificar las direcciones de activacion asociadas a las respuestas de negativa para que el modelo deje de rechazar peticiones. El resultado se etiqueta como heretic, uncensored, decensored y reproducible, lo que sugiere que el proceso es documentado y replicable.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO especifico en esta variante. El repositorio de cuantizacion no incluye informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los ficheros mmproj (Q8_0 y f16) indican que el modelo conserva la capacidad multimodal de la familia Mistral Small 3.x, presumiblemente vision, aunque no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional multilingue en 24 idiomas, incluidos espanol, frances, aleman, portugues, italiano, arabe, persa, hindi, bengali, coreano, japones, ruso y chino.
- Razonamiento y respuesta a instrucciones propias de un modelo Instruct afinado.
- Capacidad multimodal presumible (presencia de ficheros mmproj), aunque no se detalla el tipo exacto de modalidad.
- Comportamiento sin rechazos (refusal-removed): responde a peticiones que el modelo base rechazaria por politicas de seguridad.
- Soporte de conversaciones multi-turno con formato chat.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la libreria transformers.
- No se documenta explicitamente soporte de tool calling o function calling en la informacion disponible.
- No se documenta explicitamente modo thinking o razonamiento extendido.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo esta disenado especificamente para estudiar comportamientos de rechazo y evaluar la robustez de filtros de seguridad, ya que permite generar respuestas que el modelo base bloquearia.
- Evaluacion de alineacion y jailbreak: util para medir como varian las respuestas de un mismo modelo cuando se eliminan las capas de rechazo, comparando con la version original de Mistral.
- Experimentacion personal en local: las cuantizaciones Q4_K_M (14,4 GB) y Q5_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de consumo de 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo base podria mostrarse restrictivo, con la advertencia de revisar el contenido generado.
- Procesamiento multilingue en produccion controlada: al soportar 24 idiomas, puede usarse para traduccion, resumen o atencion al cliente en mercados diversos, siempre que la politica de uso lo permita.
- Docencia y cursos sobre modelos de lenguaje: sirve para ilustrar tecnicas de abliteration y sus implicaciones eticas en asignaturas de IA, dado que el proceso se declara reproducible.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse localmente con llama.cpp, los datos no salen del hardware propio, adecuado para prototipos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~9 GB, Q3_K_S ~10,5 GB, IQ4_XS ~13 GB, Q4_K_S ~13,6 GB, Q4_K_M ~14,4 GB, Q5_K_M ~16,9 GB, Q6_K ~19,4 GB, Q8_0 ~25,2 GB. Los ficheros mmproj anaden 0,6-1,0 GB si se usa la parte multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con comodidad; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q8_0 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (Q4_K_S) o 24 GB (Q5_K_M, Q6_K); las cuantizaciones Q2_K y Q3_K pueden ejecutarse en 12 GB con margen limitado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic (este) | 23,57B | no disponible | Apache 2.0 | Version sin rechazos, GGUF disponible |
| Mistral Small 3.2 24B Instruct (original) | ~24B | no disponible | Apache 2.0 | Modelo base con politicas de seguridad intactas |
| richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic (safetensors) | 23,57B | no disponible | Apache 2.0 | Version original sin cuantizar, con acceso restringido |
| Otras variantes abliterated de 24B | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Modelo sin censura: la eliminacion de rechazos puede producir contenido ofensivo, peligroso o ilegal; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier LLM, puede generar informacion falsa con apariencia de veracidad, especialmente en dominios especializados.
- Acceso restringido en el modelo original: la model card de richardyoung incluye un formulario de acceso (gated) con campos de afiliacion y uso previsto, revisado manualmente; la version GGUF de mradermacher puede heredar restricciones de uso.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor solicita citar su trabajo y usar el modelo de forma responsable; conviene revisar las condiciones del modelo base.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web es probable que herede sesgos de genero, raza, religion y cultura.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el rendimiento en idiomas de bajos recursos (ne, bn, sr) puede ser inferior al de ingles.
- Produccion: no se recomienda desplegar esta variante en entornos regulados (salud, legal, finanzas) sin evaluacion de seguridad y sin un sistema de moderacion adicional.
- Fecha de creacion: el repositorio figura creado en 2026-11-06, lo que puede indicar una fecha de publicacion futura o un error de metadatos; verificar antes de citar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
