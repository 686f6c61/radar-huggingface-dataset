# KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP es una cuantizacion optimizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario KeyAI-LLM y orientada especificamente a Apple Silicon mediante la libreria MLX. El modelo base es un Mixture-of-Experts (MoE) vision-language de Qwen que activa aproximadamente 3.000 millones de parametros por token sobre un total nominal de 35.000 millones, lo que le permite mantener una huella computacional reducida por token pese a su tamano agregado.

Esta version aplica una cuantizacion de 6 bits denominada oQ6e, guiada por una matriz de importancia (imatrix) para minimizar la perdida de precision en tareas criticas como codigo, tool-use estructurado, razonamiento visual y flujos agenticos. Ademas, preserva los modulos nativos de Multi-Token Prediction (MTP) de la arquitectura oficial Qwen 4, habilitando decodificacion especulativa en runtimes compatibles para acelerar la generacion en memoria unificada de Apple.

La relevancia actual del modelo radica en que permite ejecutar un VLM MoE de gran tamano en equipos Apple Silicon con 28-48 GB de memoria unificada, algo inviable con los pesos en precision completa. El repositorio, con 82,3 GB de pesos safetensors y 619 descargas, esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal vision-language, con Multi-Token Prediction (MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | ~3B por token (segun model card) |
| Longitud de contexto | Hasta 128k tokens (mencionado para configuracion recomendada de hardware) |
| Tipos de cuantizacion | 6 bits (oQ6e con imatrix); solo esta variante publicada |
| Idiomas soportados | No disponible (la model card advierte sobre generacion multilingue y el bug de presence_penalty en aleman, frances, checo y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 3.000 millones de parametros activos por token sobre un total nominal de 35.000 millones, combinando procesamiento vision-language con un diseno de enrutamiento disperso que reduce la presion sobre el ancho de banda de memoria. La variante aqui descrita incorpora la arquitectura actualizada de Multi-Token Prediction (MTP) introducida en la actualizacion oficial de Qwen 4, que actua como cabecera de decodificacion especulativa nativa.

Esta publicacion concreta no entrena el modelo desde cero: es una conversion y cuantizacion del checkpoint oficial. La cuantizacion oQ6e a 6 bits se guia mediante una matriz de importancia (imatrix) que preserva la precision en pesos criticos para codigo, tool-use, razonamiento visual y workflows agenticos. Los modulos MTP se conservan intactos para permitir aceleracion por decodificacion especulativa en pipelines MLX y oMLX sin sobrecoste de fallback. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, razonamiento visual y respuesta a preguntas sobre contenido visual.
- Generacion y razonamiento sobre codigo, con soporte para tareas de programacion y depuracion.
- Tool calling / function calling estructurado, orientado a flujos agenticos.
- Razonamiento multi-paso y workflows agenticos (tags del repositorio: agentic, tool-use).
- Modo thinking y modo non-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Capacidades multilingues, con advertencia explicita sobre corrupcion de tokens en idiomas distintos del ingles bajo ciertos parametros.
- Decodificacion especulativa nativa mediante MTP para acelerar la generacion en Apple Silicon.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede generar, revisar y explicar codigo en un entorno MLX sin conexion, aprovechando su cuantizacion de 6 bits para caber en memoria unificada de 28-48 GB.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con contexto de hasta 128k tokens y capacidad de procesar capturas o imagenes enviadas por el usuario para resolver incidencias.
- Analisis de documentos e imagenes: extraccion y razonamiento sobre contenido visual (facturas, capturas, diagramas) combinado con texto, adecuado por su pipeline image-text-to-text.
- Agentes automatizados con tool calling: integracion en flujos que requieren llamadas a funciones y razonamiento multi-paso, gracias a su soporte nativo de tool-use y modo thinking.
- Prototipado de aplicaciones VLM en Apple Silicon: uso en oMLX Desktop o via mlx-vlm para validar rapidamente productos que combinan vision y lenguaje antes de desplegar en infraestructura mayor.
- Asistencia en investigacion y analisis tecnico: resumen y razonamiento sobre contenido mixto texto-imagen en local, con la ventaja de privacidad de no enviar datos a la nube.
- Generacion acelerada en produccion local: despliegue con decodificacion especulativa MTP para obtener mayor throughput de tokens por segundo en equipos Apple con memoria unificada amplia.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base (Qwen4-35B-A3B) con puntuaciones citadas de Artificial Analysis, el leaderboard de Mercor (APEX-Agents v1.1), benchmarks internos (Work360) y ChartoGraphy, pero no se proporcionan los valores numericos en texto en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 28-32 GB para contextos estandar y resoluciones moderadas.
- Memoria unificada recomendada: 36-48 GB o mas para generacion de contexto largo (hasta 128k tokens), procesamiento multi-imagen y throughput concurrente alto.
- Plataforma: exclusivamente Apple Silicon con memoria unificada (requisito de MLX); no aplica a GPU NVIDIA o AMD.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato MLX.
- Despliegue: oMLX Desktop, mlx-vlm (CLI y API Python), librerias mlx y omlx.
- Aceleracion: decodificacion especulativa via MTP habilitable en oMLX y pipelines MLX compatibles.
- Latencia y throughput: no disponibles en cifras concretas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP | 56,8B totales / ~3B activos | Hasta 128k | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Apache 2.0 | Pesos completos, multiplataforma |
| Alternativas MoE VLM comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Bug critico de presence_penalty en idiomas distintos del ingles: el valor por defecto recomendado (1.5) provoca corrupcion de tokens cruzada entre idiomas; en aleman y frances las tasas de fuga de caracteres extranjeros suben del 25% al 70%, y en japones las fugas de caracteres chinos o hangul se vuelven 13,8 veces mas densas. Es obligatorio usar presence_penalty=0.0 para generacion no inglesa.
- Exclusividad de plataforma: los pesos estan en formato MLX y solo funcionan en Apple Silicon; no son desplegables en GPU NVIDIA ni en la mayoria de infraestructuras cloud estandar.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Cuantizacion de 6 bits: aunque la imatrix reduce la degradacion, existe perdida de precision frente al modelo base en precision completa, especialmente en tareas exigentes.
- Idiomas: la lista oficial de idiomas soportados no esta disponible; las advertencias sugieren problemas conocidos en generacion multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Dependencia de ecosistema: requiere versiones actualizadas de mlx-vlm, mlx y omlx; la compatibilidad con MTP depende de que el runtime lo soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Analisis comunitario sobre el bug de presence_penalty: https://x.com/bebuu_ai/status/2129860661790527731
