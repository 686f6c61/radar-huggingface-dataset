# KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP es una distribucion cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario KeyAI-LLM y optimizada especificamente para Apple Silicon mediante la libreria MLX y el toolkit oMLX. El modelo base es un Mixture-of-Experts (MoE) de tipo vision-language (image-text-to-text) que activa aproximadamente 3.000 millones de parametros por token sobre un total declarado de 35.000 millones, lo que reduce la presion sobre el ancho de banda de memoria durante la inferencia.

Esta version aplica una cuantizacion de 5 bits denominada oQ5e, guiada por una importance matrix (imatrix) que prioriza la preservacion de pesos criticos de enrutamiento del MoE, de las proyecciones de vision y de las representaciones asociadas a codigo y razonamiento. Ademas, conserva los modulos de Multi-Token Prediction (MTP) del modelo original, lo que habilita decodificacion especulativa en runtimes compatibles y acelera la generacion de tokens.

El modelo resulta relevante para desarrolladores e investigadores que trabajan en entornos macOS con memoria unificada y necesitan ejecutar localmente un VLM de gran tamano con capacidades agenticas, de tool-use y de codigo, sin depender de GPU dedicadas. Se distribuye bajo licencia Apache 2.0, heredada del modelo base. El repositorio ocupa 41,9 GB y acumula 199 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal vision-language; transformer con enrutamiento disperso y modulos MTP |
| Parametros totales | 56.823.261.843 (segun safetensors del repo cuantizado); el autor declara 35B en el modelo base |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | Hasta 128k tokens (mencionado en requisitos de hardware para contexto largo) |
| Tipos de cuantizacion | oQ5e (5 bits optimizado con imatrix); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con activacion dispersa: de los 35.000 millones de parametros declarados, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional y el ancho de banda de memoria frente a un modelo denso equivalente. Incorpora ademas capacidades de vision (procesamiento image-text-to-text) y modulos de Multi-Token Prediction (MTP), que permiten predecir varios tokens futuros en paralelo y habilitar decodificacion especulativa en runtimes compatibles.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Esta distribucion concreta no reentrena el modelo: aplica una cuantizacion de 5 bits (oQ5e) mediante el toolkit oMLX, calculando una importance matrix para proteger los pesos de enrutamiento del MoE, las proyecciones de vision y las representaciones de codigo y razonamiento. Los cabezales MTP se conservan intactos para mantener la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): procesa imagenes y texto conjuntamente.
- Modo thinking y modo non-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Generacion de codigo y tareas de programacion (tag "code").
- Tool calling y function calling (tag "tool-use").
- Flujos agenticos y razonamiento multi-paso (tag "agentic").
- Procesamiento de multiples imagenes y resoluciones variables (mencion de multi-image processing y ChartoGraphy con min_pixels configurables).
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para macOS: el modelo puede integrarse en editores o terminales en equipos Apple Silicon con 32-64 GB de memoria unificada, aprovechando el soporte de tool-use y las capacidades de codigo para autocompletar, refactorizar y explicar fragmentos sin enviar datos a la nube.
- Analisis de documentos e imagenes: con su pipeline image-text-to-text y contexto de hasta 128k tokens, permite extraer informacion de capturas, diagramas, graficos (benchmark ChartoGraphy) y documentos escaneados en flujos de investigacion.
- Agentes autonomos multi-paso: el tag agentic y el soporte de tool calling lo hacen adecuado para orquestar tareas que requieren llamadas a APIs, lectura de ficheros y razonamiento encadenado en entornos de escritorio.
- Prototipado de aplicaciones VLM en Apple Silicon: desarrolladores que necesitan validar pipelines de vision-lenguaje localmente antes de desplegar en servidores pueden usar este checkpoint con mlx-vlm y oMLX Desktop.
- Automatizacion de flujos profesionales: el modelo base incluye el benchmark Work360 orientado a flujos industriales y profesionales, por lo que puede emplearse en tareas de clasificacion, resumen y extraccion estructurada en dominios de negocio.
- Evaluacion de cuantizaciones: investigadores pueden comparar el rendimiento de oQ5e frente al modelo base en tareas de codigo, vision y agenticas, usando la imatrix como referencia de preservacion de calidad.
- Chat multimodal interactivo en escritorio: mediante oMLX Desktop, el usuario puede arrastrar imagenes y conversar con el modelo con aceleracion nativa y decodificacion especulativa MTP.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base (Qwen4-35B-A3B) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan los valores numericos en texto. No se han publicado resultados de benchmarks cuantitativos en la informacion disponible para esta distribucion cuantizada.

## Requisitos de hardware

- Memoria unificada minima: 32 GB (contextos estandar y resoluciones moderadas).
- Memoria unificada recomendada: 48-64 GB (contexto largo hasta 128k tokens, multiples imagenes y concurrencia alta).
- Plataforma: exclusivamente Apple Silicon (MLX); no compatible con GPU NVIDIA/AMD ni con CUDA.
- GPU dedicadas: no aplica; el modelo esta disenado para memoria unificada de chips Apple (M-series).
- Despliegue: mlx-vlm (CLI y API Python), oMLX Desktop, runtime oMLX; no soporta vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; la model card menciona aceleracion mediante decodificacion especulativa MTP, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP | 35B totales / ~3B activos (MoE) | Hasta 128k | Apache 2.0 | Apple Silicon (MLX) | Cuantizacion oQ5e con imatrix y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Multiples (segun runtime) | Modelo original sin cuantizar; referencia de calidad |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion de 5 bits puede introducir degradacion de precision frente al modelo base, especialmente en tareas de razonamiento complejo o vision de alta resolucion, aunque la imatrix mitiga parte de este efecto.
- El modelo solo es ejecutable en Apple Silicon con MLX; no es portable a entornos CUDA ni a servidores x86 convencionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fiabilidad para esta distribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B por si impone restricciones adicionales.
- El numero de parametros declarado por el autor (35B) difiere del recuento real de safetensors (56,8B), lo que puede deberse a la contabilizacion de capas de vision o cabezales MTP; conviene tenerlo en cuenta al planificar memoria.
- No hay garantias de soporte ni mantenimiento por parte del autor; el repositorio tiene pocas descargas y likes.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ5e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
