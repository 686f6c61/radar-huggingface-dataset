# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ4e-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ4e-mtp es una distribucion cuantizada y parcheada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM y optimizada para ejecucion en Apple Silicon mediante MLX y oMLX. El modelo parte de una arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, y hereda las capacidades multimodales (image-text-to-text) y de razonamiento del Qwen4-35B-A3B original.

La publicacion combina tres aportaciones: la eficiencia de razonamiento de ThinkingCap (reduccion media del 28,9% en tokens de salida con una perdida de precision de 1,2 puntos en macro-promedio), un parche permanente a nivel de pesos para corregir la fuga multilingue y la corrupcion de scripts del Qwen4 original, y la preservacion de las cabezas nativas de Multi-Token Prediction (MTP) para decodificacion especulativa. La cuantizacion oQ4e guiada por imatrix calibra la perdida en espacios de tool calling, sintaxis de codigo y tokens multimodales.

Es relevante para desarrolladores que despliegan modelos agenticos y multimodales en hardware Apple con memoria unificada, ya que ofrece inferencia con cero copias, decodificacion especulativa nativa (~2,55 tokens borrador aceptados por paso) y correccion de fuga de idioma sin sobrecoste en tiempo de ejecucion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) multimodal con MTP (Multi-Token Prediction) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (cuantizacion de 4 bits guiada por imatrix); otros formatos no disponibles |
| Idiomas soportados | 58+ idiomas explicitos en 7 regiones (segun la model card, tras el parche multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); safetensors/GGUF no disponibles |
| Modelo base | bottlecapai/ThinkingCap-Qwen4-35B-A3B |
| Modelos fusionados | Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.2) |
| Modalidad | image-text-to-text (vision + texto) |
| Hardware objetivo | Apple Silicon (memoria unificada) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal que activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones por token. Incorpora cabezas nativas de Multi-Token Prediction (MTP) alineadas con la implementacion upstream actualizada, lo que habilita decodificacion especulativa dentro de MLX sin sobrecoste de fallback. La publicacion preserva la arquitectura de parcheo a nivel de capa de salida: el fix multilingue se integra directamente en `lm_head` y en las capas de salida MTP mediante regresion Ridge en forma cerrada sobre las activaciones ocultas, sin descenso de gradiente y sin sobrecoste en inferencia. Dado que la cabeza MTP comparte `output.weight`, la estabilizacion multilingue se hereda automaticamente en la decodificacion especulativa.

El entrenamiento original de ThinkingCap (BottleCap AI) se orienta a reducir la verbosidad de las trazas de razonamiento manteniendo el rendimiento en tareas agenticas y complejas, con una reduccion media del 29% en tokens de salida (rango del 19% al 47% segun benchmark). La cuantizacion oQ4e se calibro con una importance matrix (imatrix) sobre espacios de tool calling agentico, sintaxis de codigo y tokens multimodales. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento profundo con trazas de cadena de pensamiento (etiquetas think) mas concisas que el modelo base.
- Razonamiento matematico y resolucion de problemas complejos (evaluado en GPQA-Diamond).
- Generacion y edicion de codigo, incluyendo tareas de ingenieria de software (SWE-bench Pro, DeepSWE).
- Comprension visual y multimodal (pipeline image-text-to-text; evaluado en RealWorldQA y ERQA).
- Soporte de tool calling y function calling (tag tool-use; evaluado en τ²-bench).
- Capacidades agenticas y razonamiento multi-paso (tag agentic; evaluado en Terminal-Bench 2.1).
- Multilingue con 58+ idiomas explicitos en 7 regiones, con correccion de fuga de scripts (Hanzi, glifos Unicode rotos, palabras en ingles en prosa europea).
- Decodificacion especulativa nativa via MTP (~2,55 tokens borrador aceptados por paso).
- Razonamiento eficiente en tokens: modo de esfuerzo de pensamiento configurable (xhigh, high, etc.).

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo puede gestionar conversaciones multi-turno en 58+ idiomas sin fuga de caracteres Hanzi ni glifos corruptos, gracias al parche a nivel de pesos en `lm_head`, lo que reduce la necesidad de post-procesado.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, con trazas de razonamiento mas cortas que reducen el coste por tarea.
- Agentes autonomos de terminal: evaluado en Terminal-Bench 2.1, puede ejecutar tareas multi-paso en entornos de linea de comandos con un 38,1% menos de tokens de salida que el base, lo que abarata la ejecucion agentica.
- Analisis de documentos e imagenes: al ser un VLM image-text-to-text, puede extraer informacion de capturas, diagramas y documentos escaneados en flujos de trabajo de back office.
- Asistente de desarrollo en Apple Silicon: desplegable en Mac con memoria unificada mediante MLX, permite un asistente local de codigo y razonamiento sin enviar datos a la nube.
- Ingenieria de software asistida: evaluado en SWE-bench Pro (84,31% de precision), puede resolver issues y proponer parches en repositorios reales con menor consumo de tokens.
- Razonamiento cientifico y tecnico: con 84,22% en GPQA-Diamond, adecuado para preguntas de nivel experto en dominios STEM con trazas de pensamiento mas eficientes.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando Qwen/Qwen4-35B-A3B (base) frente a ThinkingCap-Qwen4-35B-A3B:

| Benchmark | Precision (base) | Precision (ThinkingCap) | Tokens salida (base) | Tokens salida (ThinkingCap) | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| τ²-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Macro promedio | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparacion de esfuerzo de pensamiento (extracto):

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens salida medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base · xhigh | 77,94% | — | 49.547 | — |
| Base · high | 75,27% | -2,68 pp | 38.945 | 36,9% |

No se han publicado resultados de benchmarks especificos de esta version cuantizada oQ4e ni del parche multilingue en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: al ser una cuantizacion de 4 bits de un modelo de 35B, se estima un uso de memoria en torno a 18-22 GB para los pesos, mas overhead de contexto y cache KV (estimacion no confirmada en la informacion disponible).
- Hardware objetivo: Apple Silicon con memoria unificada (MLX). Se requiere un Mac con al menos 24-32 GB de memoria unificada para margen operativo; modelos con 36 GB o 64 GB son mas holgados.
- GPU NVIDIA: no es el objetivo de esta publicacion (formato MLX); para CUDA habria que recurrir a otras distribuciones del modelo base.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta (M-series Pro/Max/Ultra); no se confirma soporte en RTX 4090 con este formato.
- Opciones de despliegue: MLX, oMLX, MLX-VLM (para la parte multimodal). vLLM, llama.cpp, Ollama y TGI no estan confirmados para este formato.
- Latencia y throughput: la model card reporta ~2,55 tokens borrador aceptados por paso con MTP; no se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ4e-mtp | 35B | ~3B | no disponible | Apache 2.0 | MLX (oQ4e) | Parche multilingue, MTP, optimizado Apple Silicon |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B | ~3B | no disponible | no disponible | no disponible | Base de razonamiento eficiente, sin parche multilingue |
| Qwen/Qwen4-35B-A3B (base original) | 35B | ~3B | no disponible | no disponible | no disponible | Modelo original; presenta fuga multilingue y mayor verbosidad |
| Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch | 35B | ~3B | no disponible | no disponible | MLX (oQ4e) | Version previa del parche multilingue y MTP |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La precision macro-promedio cae 1,2 puntos respecto al base (76,7% vs 77,9%); en DeepSWE la caida es de 6,86 puntos (52,21% vs 59,07%), lo que puede afectar tareas de ingenieria de software complejas.
- La cuantizacion oQ4e introduce perdida adicional no cuantificada en los benchmarks publicados; no hay resultados de la version cuantizada frente al base sin cuantizar.
- El parche multilingue corrige fugas de scripts en pruebas europeas y alemanas, pero no se documenta su cobertura en todos los 58+ idiomas declarados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- El modelo esta empaquetado para MLX/Apple Silicon; su uso en CUDA u otras plataformas requiere conversion o distribuciones alternativas no incluidas.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de cargas con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes fusionados pueden tener condiciones adicionales no detalladas; conviene verificar las licencias de los repositorios de origen.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ4e-mtp
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Parche multilingue y MTP: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Investigacion y demo interactiva (Yeowool Suh): https://lost.plus/qwen4-lora?lang=en
