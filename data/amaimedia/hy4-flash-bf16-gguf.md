# AMAImedia/Hy4-Flash-BF16-GGUF

## Resumen

Hy4-Flash es un modelo de lenguaje multimodal desarrollado por Tencent (familia Hunyuan) que combina texto e imagen en la entrada y genera texto. Se distribuye bajo el nombre `tencent/Hy4-flash` y esta pensado como la variante mas eficiente en coste de la familia Hy4: con 220 000 millones de parametros totales, activa solo unos 12 000 millones por token gracias a su arquitectura MoE, lo que permite un despliegue mucho mas economico que un modelo denso de tamano equivalente.

La ficha que nos ocupa, `AMAImedia/Hy4-Flash-BF16-GGUF`, es una republicacion no oficial de pesos en formato BF16 y GGUF realizada por AMAImedia (Ilia Bolotnikov) en el marco de su plataforma NOESIS. No es el repositorio original de Tencent, sino una redistribucion derivada de `tencent/Hy4-flash`, `strata-engine/Hy4-Flash-Strata` y `peasantsmith/Hy4-Flash-Maya-GGUF`. El repositorio pesa 1098,3 GB y acumula 2686 descargas hasta la fecha de actualizacion.

El interes del modelo radica en su combinacion de contexto muy largo (hasta 1 millon de tokens), atencion hibrida con atencion dispersa y ventana deslizante, enrutamiento LatentMoE y un decodificador especulativo integrado (DFly2) que reutiliza la cache KV del modelo objetivo. Todo ello bajo la licencia propietaria Tencent Hy License, con soporte nativo de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (IndexPool + sliding-window attention 1:3) y LatentMoE; 42 capas de backbone (1 densa + 41 MoE) |
| Parametros totales | 220 251 201 958 (~220B, incluye 64B de parametros Engram) |
| Parametros activos | ~12B por token (16 de 512 expertos enrutados) |
| Longitud de contexto | Hasta 1 000 000 tokens |
| Tipos de cuantizacion | BF16 y GGUF (incluye Q4_K_M en el repo) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Tencent Hy License (propietaria, `license: other`) |
| Formato de pesos | safetensors (BF16) y GGUF |
| Vision encoder | SigLIP2-So400m-Patch16-Res512 adaptado, conectado via proyector MLP |
| Drafter especulativo | DFly2, 5 capas, 0,85B parametros |

## Arquitectura y entrenamiento

El backbone linguistico tiene 42 capas: una capa feed-forward densa y 41 capas MoE. La informacion entre capas fluye mediante identity Hyper-Connections (iHC). Respecto a Hy4, Hy4-Flash introduce tres cambios arquitectonicos: atencion hibrida que intercala atencion dispersa (IndexPool) y sliding-window attention en proporcion 1:3; LatentMoE, donde los expertos enrutados operan en un espacio latente de menor dimension (cada token activa 16 de 512 expertos mas un experto compartido); y el mencionado drafter DFly2.

La entrada de imagen se procesa con un encoder de vision adaptado de SigLIP2-So400m-Patch16-Res512 y se proyecta al backbone mediante un MLP. Para decodificacion especulativa, DFly2 reutiliza la cache KV y los indices dispersos del modelo objetivo, lo que permite decodificacion especulativa en contexto largo a coste bajo y constante. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1M tokens.
- Entrada multimodal de imagen y texto (`image-text-to-text`).
- Capacidades de codigo y matematicas (mencionadas de forma generica en la model card, sin cifras concretas).
- Soporte de API compatible con OpenAI segun la seccion Quickstart de la model card.
- Modo instruct/conversacional.
- Despliegue con vLLM y SGLang.
- Decodificacion especulativa nativa mediante DFly2.
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Procesamiento de documentos largos con imagen: el contexto de 1M tokens permite ingerir manuales, informes o expedientes completos con figuras intercaladas y hacer preguntas sobre ellos en una sola pasada.
- Analisis de capturas y diagramas tecnicos: la entrada multimodal con encoder SigLIP2 permite extraer descripciones o transcripciones de imagenes junto a texto de contexto.
- Dubbing y localizacion automatizada: la model card vincula el modelo a la plataforma NOESIS de doblaje multilingue, donde se usaria para generar guiones y adaptar dialogos en chino e ingles.
- Despliegue economico en produccion: al activar solo ~12B parametros por token, el coste por inferencia es mucho menor que un denso de 220B, adecuado para servicios de alta concurrencia en vLLM o SGLang.
- Generacion asistida en pipelines de CI/CD: con la API compatible con OpenAI puede integrarse en herramientas internas para revision de documentacion o generacion de codigo, siempre que se valide la licencia.
- Investigacion sobre atencion dispersa y decodificacion especulativa: el modelo sirve como referencia practica de arquitecturas hibridas con drafter reutilizando cache KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye secciones tituladas "Pretrained model capability", "Task Performance and Cost" y "Appendix: Benchmark results", pero su contenido no se ha proporcionado en la informacion recibida. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 de ~220B parametros requieren del orden de 440 GB, por lo que no cabe en GPU de consumo; las versiones GGUF (por ejemplo Q4_K_M) reducen el requisito de forma sustancial, aunque el tamano exacto por cuantizacion no se detalla en la informacion disponible.
- GPU recomendadas: para BF16 se necesitan multiples aceleradores de clase H200, H100 o similares. El autor de la republicacion menciona alquiler de H200/Blackwell para cuantizaciones de gran tamano.
- Consumer GPU: el hardware local del autor (RTX 3060 Laptop 6 GB) solo es viable para cuantizaciones de clases pequenas en RAM, no para este modelo completo.
- Opciones de despliegue: vLLM, SGLang, Transformers y API compatible con OpenAI; el repositorio incluye GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash | ~220B | ~12B | 1M | Tencent Hy License | Multimodal, MoE, drafter DFly2 |
| Hy4 | no disponible | no disponible | no disponible | Tencent Hy License | Modelo predecesor de la misma familia |
| Alternativas de clase MoE ~200B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia propietaria Tencent Hy License: es necesario revisar sus terminos antes de cualquier uso comercial; no es una licencia open source permisiva.
- Sesgos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan tasas ni evaluaciones.
- Idiomas: solo chino e ingles; no se garantiza calidad en castellano ni en otras lenguas.
- Esta ficha corresponde a una republicacion no oficial de AMAImedia, no al repositorio original de Tencent; conviene verificar integridad y procedencia de los pesos.
- El repositorio ocupa 1098,3 GB, lo que exige almacenamiento considerable y descargas largas.
- No se documentan en la informacion disponible capacidades de tool calling ni de agentes, por lo que no deben asumirse en produccion.
- El contenido de la model card incluye material promocional y solicitudes de donacion ajenas a las especificaciones tecnicas.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/AMAImedia/Hy4-Flash-BF16-GGUF
- Modelo original: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- README en chino: https://huggingface.co/tencent/Hy4-flash/blob/main/README_CN.md
- Repositorio GGUF de referencia: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF
- Repositorio Strata: https://huggingface.co/strata-engine/Hy4-Flash-Strata
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4-flash
- GitCode: https://ai.gitcode.com/tencent_hunyuan/Hy4-flash
- Web del republicador: https://www.amaimedia.com
