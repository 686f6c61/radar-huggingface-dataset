# KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP es una distribucion cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por KeyAI-LLM y optimizada especificamente para Apple Silicon mediante el framework MLX y el toolkit oMLX. El modelo base combina procesamiento vision-lenguaje (pipeline image-text-to-text) con una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que reduce la presion sobre el ancho de banda de memoria y mantiene una eficiencia computacional alta.

La aportacion principal de esta release es la cuantizacion oQ6e (6 bits) guiada por una importance matrix (imatrix), disenada para preservar la precision en cargas de trabajo criticas como generacion de codigo, tool-use estructurado, razonamiento visual y flujos agenticos. Ademas, se conservan las cabezas de Multi-Token Prediction (MTP) del modelo original, lo que permite acelerar la generacion mediante decodificacion especulativa en runtimes compatibles.

El modelo es relevante para desarrolladores e investigadores que trabajan en entornos macOS con memoria unificada y necesitan ejecutar localmente un VLM de gran tamano con capacidades agenticas y de codigo, sin depender de infraestructura GPU en la nube. La licencia Apache 2.0 facilita su adopcion en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), con cabezas MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (~3B) por token |
| Longitud de contexto | hasta 128k tokens (soportado segun requisitos de hardware recomendados) |
| Tipos de cuantizacion | oQ6e (6 bits, con importance matrix); pesos base sin cuantizar no incluidos en esta release |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizacion oQ6e), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer multimodal: de los 35.000 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por paso de decodificacion. La componente de vision permite entrada image-text-to-text, integrando proyecciones visuales junto con el flujo de lenguaje. Esta release concreta no reentrena el modelo, sino que aplica una cuantizacion de 6 bits (oQ6e) mediante oMLX, calculando una importance matrix para proteger los pesos de routing del MoE, las proyecciones de vision y las representaciones asociadas a codigo y razonamiento.

Se conservan las cabezas de Multi-Token Prediction (MTP), que habilitan decodificacion especulativa: el modelo predice varios tokens por adelantado y un runtime compatible los valida, acelerando el throughput. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking (con parametros de muestreo diferenciados).
- Procesamiento vision-lenguaje: descripcion de imagenes, razonamiento visual y respuesta a consultas image-text-to-text.
- Generacion de codigo y tareas de programacion (etiquetado como "code" en el modelo).
- Tool calling y function calling estructurado (etiqueta "tool-use").
- Flujos agenticos y razonamiento multi-paso (etiqueta "agentic").
- Decodificacion especulativa acelerada mediante MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Procesamiento de multiples imagenes y contexto largo (hasta 128k tokens segun recomendaciones de hardware).

## Casos de uso

- Asistente de codigo local en macOS: el modelo puede generar y revisar codigo directamente en un Mac con memoria unificada, aprovechando la cuantizacion de 6 bits para mantener precision en tareas de programacion y la decodificacion especulativa MTP para reducir latencia.
- Agente autonomo con tool calling: gracias a su soporte de tool-use y razonamiento multi-paso, puede orquestar llamadas a APIs y ejecutar tareas encadenadas en un pipeline agentico local.
- Analisis de documentos con imagenes: al ser un VLM image-text-to-text, permite extraer informacion de capturas, diagramas o formularios combinando vision y contexto largo de hasta 128k tokens.
- Prototipado de aplicaciones multimodales: desarrolladores pueden validar flujos de vision-lenguaje en Apple Silicon antes de desplegar en infraestructura mayor, usando mlx-vlm y oMLX Desktop.
- Investigacion en eficiencia de inferencia: la combinacion de MoE con 3B activos, cuantizacion oQ6e y MTP ofrece un banco de pruebas para estudiar trade-offs entre precision y throughput en memoria unificada.
- Automatizacion de tareas de oficina y analisis de imagenes: procesamiento de multiples imagenes concurrentes con 48-64 GB de memoria unificada para flujos de clasificacion, resumen o QA visual.
- Chat multimodal interactivo de escritorio: integrable en oMLX Desktop para sesiones de chat con arrastrar y soltar imagenes y aceleracion nativa.

## Benchmarks y rendimiento

La model card referencia una imagen de resultados de benchmarks del modelo base (Qwen4-35B-A3B) que incluye pruebas como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numericos no estan disponibles en formato textual en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| Terminal Bench 4.1 | no disponible (solo referencia grafica) |
| FrontierCode-AA 2.0 | no disponible (solo referencia grafica) |
| AA-Briefcase v1.1 | no disponible (solo referencia grafica) |
| AutomationBench-AA | no disponible (solo referencia grafica) |
| APEX-Agents v1.1 | no disponible (solo referencia grafica) |
| Work360 | no disponible (solo referencia grafica) |
| ChartoGraphy | no disponible (solo referencia grafica) |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada minima: 36 GB de memoria unificada en Apple Silicon (contextos estandar y resoluciones moderadas).
- Memoria recomendada: 48-64 GB o mas para contexto largo de hasta 128k tokens, procesamiento de multiples imagenes y throughput concurrente alto.
- Plataforma: exclusivamente Apple Silicon con memoria unificada; no esta pensado para GPUs NVIDIA ni AMD.
- GPU/dispositivos: chips de la familia Apple M (M-series) con memoria unificada suficiente; no se especifican modelos concretos.
- Despliegue: mlx-vlm, oMLX y oMLX Desktop; requiere `pip install -U mlx-vlm mlx omlx`.
- Aceleracion: habilitar MTP o decodificacion especulativa en oMLX Desktop para maximizar el throughput de tokens.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP | 35B | ~3B | hasta 128k | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors (multiplataforma) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusividad de plataforma: solo funciona en Apple Silicon con memoria unificada; no es desplegable en GPUs NVIDIA/AMD ni en entornos cloud convencionales.
- Cuantizacion de 6 bits: aunque la importance matrix mitiga la degradacion, puede haber perdida de precision frente al modelo base sin cuantizar, especialmente en tareas de razonamiento complejo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos largos o con imagenes ambiguas.
- Idiomas soportados no documentados: no se especifica cobertura multilingue, lo que limita su uso en produccion para idiomas distintos del ingles sin validacion previa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Requisito de memoria elevado: 36 GB minimos y 48-64 GB recomendados restringen su uso a equipos de gama alta.
- Dependencia de runtimes especificos: requiere mlx-vlm y oMLX actualizados; la aceleracion MTP solo funciona en runtimes compatibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
