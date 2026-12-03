# bartowski/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa desarrollado por OpenBMB, presentado aqui en su version cuantizada en formato GGUF por bartowski. Forma parte de la serie MiniCPM5 y esta disenado especificamente para tareas de agente en dispositivo (on-device agent work), como planificacion, llamada a herramientas (tool calling) y generacion de codigo. El checkpoint original cuenta con 15.002.556.640 parametros totales, de los cuales solo 2.500 millones estan activos por token, lo que permite un equilibrio entre capacidad y coste computacional.

El modelo se construye sobre la base MiniCPM5 y admite un modo de razonamiento paso a paso opcional, seleccionable a traves de la plantilla de chat mediante etiquetas think. Soporta exclusivamente entrada de texto y esta orientado a despliegues en entornos con recursos limitados, incluyendo hardware de consumo y dispositivos edge. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

Esta ficha documenta la version GGUF publicada por bartowski, que incluye un amplio conjunto de cuantizaciones generadas con llama.cpp (release b12951) e imatrix, desde bf16 completo (30,03 GB) hasta IQ4_XS (8,65 GB). La relevancia actual del modelo radica en su combinacion de tamano total moderado, activacion dispersa y soporte nativo de tool calling, lo que lo posiciona como candidato para agentes locales y pipelines de automatizacion sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, transformer |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, IQ4_NL, Q4_1, Q4_K_S, Q4_0, IQ4_XS |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa construida sobre la base MiniCPM5. Con 15B parametros totales y solo 2,5B activos por token, la arquitectura activa una fraccion reducida de la red en cada paso de inferencia, lo que reduce el coste computacional y la huella de memoria en comparacion con un modelo denso del mismo tamano. Esta configuracion es especialmente adecuada para despliegues on-device y edge, donde el ancho de banda de memoria y la latencia son criticos.

El entrenamiento se apoya en un conjunto de datasets de OpenBMB, entre los que se incluyen Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT para agentes y de RL sugiere un post-entrenamiento orientado a tareas de agente, tool calling y razonamiento, aunque la model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset. El modelo admite decodificacion especulativa desactivada (segun la model card de la cuantizacion) y la cuantizacion se ha generado con imatrix para preservar la calidad en los pesos mas sensibles.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento paso a paso opcional, activable mediante etiquetas think en la plantilla de chat.
- Llamada a herramientas (tool calling / function calling) con formato XML estructurado dentro de etiquetas tools y function, incluyendo soporte de bloques CDATA para valores multilinea.
- Capacidades de agente: planificacion, ejecucion de tareas multi-paso y uso de funciones externas.
- Generacion de codigo, respaldada por el dataset UltraData-Code.
- Razonamiento matematico, respaldado por UltraData-Math.
- Orientacion a despliegue on-device y edge-ai.
- Soporte de contexto largo (segun los tags del repositorio; longitud exacta no disponible).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Agentes locales de automatizacion: el modelo puede ejecutar bucles de planificacion y llamada a herramientas en dispositivos con recursos limitados, gracias a sus 2,5B parametros activos y a su soporte nativo de function calling con formato XML.
- Asistente de codigo en el IDE: con cuantizaciones Q4_K_M (9,78 GB) o inferiores, puede desplegarse en estaciones de trabajo con GPU de consumo para autocompletado, explicacion y generacion de fragmentos de codigo.
- Atencion al cliente automatizada: la ventana de contexto larga (segun tags) y el soporte multi-turno permiten gestionar conversaciones extensas con historial, en ingles y chino.
- Automatizacion de pipelines CI/CD: el tool calling permite invocar funciones de build, test o despliegue desde un agente orquestado, integrándose en flujos de integracion continua.
- Razonamiento matematico asistido: el modo de razonamiento paso a paso (etiquetas think) permite resolver problemas matematicos mostrando el desarrollo intermedio, util en entornos educativos o de analisis.
- Despliegue en dispositivos edge: con cuantizaciones IQ4_XS (8,65 GB) o Q4_0 (8,65 GB), el modelo cabe en hardware de consumo y permite inferencia local sin conexion a la nube.
- Procesamiento de documentos en chino e ingles: la cobertura bilingue permite tareas de resumen, extraccion y traduccion entre ambos idiomas en entornos empresariales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 ~30 GB; Q8_0 ~16 GB; Q6_K ~13,3 GB; Q5_K_M ~11,6 GB; Q4_K_M ~9,8 GB; IQ4_XS ~8,65 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: para bf16, A100 40 GB o H100; para Q8_0, A100 40 GB o RTX 4090 24 GB; para Q4_K_M, RTX 4090, RTX 4080 o RTX 3090; para IQ4_XS, GPU de 12 GB o superiores.
- Cabe en GPU de consumo: si, en modelos con 12-24 GB de VRAM para cuantizaciones Q4 y Q5; las cuantizaciones Q4_K_M e inferiores son las mas adecuadas para hardware de consumo.
- Opciones de despliegue: llama.cpp (release b12951 o superior), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15B | 2,5B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datasets web (Ultra-FineWeb) es probable la presencia de sesgos propios de ese tipo de corpus.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de factualidad.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no se especifica el valor exacto en la informacion disponible, aunque los tags indican soporte de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveat para produccion: esta es una cuantizacion de terceros (bartowski); la calidad puede degradarse respecto al checkpoint original, especialmente en cuantizaciones de 4 bits o inferiores. La model card indica que la decodificacion especulativa esta desactivada.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp utilizada para la cuantizacion: https://github.com/ggml-org/llama.cpp/releases/tag/b12951
- Cuantizacion Q4_K_M recomendada: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/blob/main/MiniCPM5-15B-A2.5B-Q4_K_M.gguf
