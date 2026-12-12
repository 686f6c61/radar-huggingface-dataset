# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ8e-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ8e-mtp es una distribucion cuantizada y parcheada del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM y optimizada para Apple Silicon mediante MLX y oMLX. Se trata de un modelo de lenguaje y vision (image-text-to-text) con arquitectura Mixture of Experts (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones (el repositorio declara 56.823.261.843 parametros reales en safetensors). Derivado de la familia Qwen4, incorpora razonamiento con etiquetas think de forma token-eficiente y capacidades agenticas, de codigo y de tool calling.

La aportacion principal de esta release es triple. Primero, preserva el comportamiento de razonamiento conciso de ThinkingCap, con una reduccion media del 29% en tokens de salida (hasta el 47,4% en GPQA-Diamond) manteniendo una precision macro del 76,7% frente al 77,9% del base. Segundo, integra un parche permanente a nivel de pesos contra la fuga multilingue (mezcla de caracteres Hanzi, glifos Unicode rotos y palabras en ingles en textos latinos), fusionado directamente en `lm_head` y en las capas de salida MTP mediante regresion Ridge en forma cerrada. Tercero, conserva las cabezas nativas de Multi-Token Prediction (MTP) para decodificacion especulativa, con aproximadamente 2,55 tokens borrador aceptados por paso.

El modelo resulta relevante para desarrolladores que trabajan en Mac con memoria unificada y necesitan un VLM MoE de gran tamano con razonamiento eficiente, capacidades multilingues corregidas y aceleracion por decodificacion especulativa, todo bajo licencia Apache 2.0. Su publicacion es muy reciente (diciembre de 2026) y cuenta con un volumen de descargas minimo, por lo que conviene tratarlo como una release temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision (VLM) y cabezas MTP |
| Parametros totales | 56.823.261.843 (declarados en safetensors); ~35B nominales segun model card |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8-bit con imatrix); el base del que deriva usa oQ4e |
| Idiomas soportados | 58+ idiomas explicitos en 7 regiones (segun model card); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8-bit |
| Libreria | mlx |
| Tamano del repo | 62,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia Qwen4 en su variante MoE de 35B con aproximadamente 3B de parametros activos por token. Incorpora un codificador de vision para tareas image-text-to-text, cabezas nativas de Multi-Token Prediction (MTP) para decodificacion especulativa y un modo de razonamiento con etiquetas think optimizado por ThinkingCap para reducir la verbosidad de las trazas de pensamiento. La cuantizacion oQ8e se calibro con una importance matrix (imatrix) sobre espacios de tool calling agentico, sintaxis de codigo y tokens multimodales, con el objetivo de preservar la precision en esas areas.

El entrenamiento original corresponde a BottleCap AI (modelo ThinkingCap-Qwen4-35B-A3B), que ajusto el Qwen4 base para producir trazas de razonamiento mas concisas. Sobre ese modelo, esta release aplica dos intervenciones adicionales: (1) una LoRA de correccion multilingue (LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2) fusionada de forma permanente en `lm_head` y en las capas de salida MTP mediante regresion Ridge en forma cerrada sobre activaciones ocultas, sin descenso de gradiente y sin sobrecoste en inferencia; y (2) la preservacion y alineacion de las cabezas MTP para que la decodificacion especulativa herede la misma estabilizacion multilingue, ya que comparten `output.weight`. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento profundo con trazas de pensamiento concisas (etiquetas think), con reduccion media del 29% en tokens de salida.
- Razonamiento matematico y cientifico de nivel avanzado (resultados en GPQA-Diamond y ERQA).
- Generacion y edicion de codigo, con soporte para tareas de ingenieria de software (SWE-bench Pro, Terminal-Bench 2.1, DeepSWE).
- Vision: comprension de imagenes y texto combinados (pipeline image-text-to-text), evaluado en RealWorldQA y ERQA.
- Tool calling y function calling para flujos agenticos (evaluado en tau2-bench).
- Razonamiento multi-paso y uso de agentes en entornos de terminal y herramientas.
- Capacidades multilingues ampliadas: 58+ idiomas en 7 regiones, con correccion de fuga de scripts y glifos.
- Decodificacion especulativa nativa via MTP (~2,55 tokens borrador aceptados por paso).
- Modo de esfuerzo de razonamiento configurable (xhigh, high, etc., segun la model card).

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede generar y refactorizar codigo con razonamiento conciso y tool calling, integrandose en editores o pipelines de CI/CD en equipos Apple Silicon gracias a MLX y a la decodificacion especulativa MTP.
- Agente de terminal automatizado: con resultados en Terminal-Bench 2.1 (~84,5% de precision) y soporte de tool use, es adecuado para tareas de shell, depuracion y automatizacion de entornos de desarrollo.
- Atencion al cliente multilingue: la correccion de fuga de scripts y la cobertura de 58+ idiomas permiten conversaciones multi-turno en varios idiomas sin contaminacion de caracteres Hanzi ni palabras en ingles fuera de lugar.
- Analisis de documentos con imagenes: al ser un VLM image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y razonar sobre ellos en un solo flujo.
- Razonamiento cientifico y tecnico asistido: util para responder preguntas de nivel experto (GPQA-Diamond ~84%) con trazas de pensamiento mas cortas, lo que reduce coste y latencia en produccion.
- Automatizacion de tareas de ingenieria de software: con SWE-bench Pro (~84%) y DeepSWE, puede emplearse en agentes que resuelven issues, aplican parches y validan cambios en repositorios.
- Procesamiento por lotes en estaciones de trabajo Apple: la cuantizacion 8-bit y la memoria unificada permiten ejecutar un MoE de ~57B parametros reales en hardware de consumo profesional de Apple.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando el base Qwen/Qwen4-35B-A3B con ThinkingCap-Qwen4-35B-A3B (no especificos de esta cuantizacion oQ8e):

| Benchmark | Precision (base) | Precision (ThinkingCap) | Tokens salida (base) | Tokens salida (ThinkingCap) | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| tau2-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparativa de esfuerzo de razonamiento (parcial, segun model card):

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base · xhigh | 77,94% | — | 49.547 | — |
| Base · high | 75,27% | -2,68 pp | 38.945 | 36,9% |

No se han publicado resultados de benchmarks especificos de esta cuantizacion oQ8e ni mediciones de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con memoria unificada; el repo ocupa 62,1 GB en pesos 8-bit, por lo que se necesita un Mac con al menos 64 GB de memoria unificada (idealmente 96 GB o mas para margen de contexto y KV cache).
- No cabe en GPUs de consumo con VRAM convencional (RTX 4090 de 24 GB, etc.) en esta cuantizacion de 8-bit; requeriria cuantizaciones adicionales (4-bit o inferiores) o descarga en CPU/offload.
- En GPUs de datacenter (A100 80 GB, H100 80 GB) seria tecnicamente posible por VRAM, pero la release esta empaquetada para MLX, no para CUDA; no se documenta soporte oficial para vLLM, TGI ni llama.cpp.
- Opciones de despliegue documentadas: MLX y oMLX, con soporte de MLX-VLM para el pipeline image-text-to-text y decodificacion especulativa MTP.
- Latencia y throughput: no disponibles como cifras absolutas; la model card indica ~2,55 tokens borrador aceptados por paso en decodificacion especulativa sobre Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ8e-mtp (esta release) | ~57B reales (35B nominales) | ~3B | no disponible | Apache 2.0 | MLX, Apple Silicon | Razonamiento conciso, correccion multilingue, MTP |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | Apache 2.0 (segun base) | Multiples | Sin correccion multilingue ni cuantizacion oQ8e |
| Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch | ~35B | ~3B | no disponible | Apache 2.0 | MLX | Cuantizacion oQ4e con parche multilingue |
| Qwen/Qwen4-35B-A3B (original) | ~35B | ~3B | no disponible | Apache 2.0 | Multiples | Modelo base sin ajuste de razonamiento conciso |

## Limitaciones y advertencias

- Release muy reciente (diciembre de 2026) con solo 1 descarga y 2 likes: no hay validacion independiente de la cuantizacion oQ8e ni de la correccion multilingue en produccion.
- Los benchmarks reportados corresponden al modelo ThinkingCap base, no a esta cuantizacion; la perdida de precision por cuantizacion 8-bit no esta medida.
- El modelo hereda los sesgos del Qwen4 base y del ajuste de BottleCap AI; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de razonamiento largo y en uso agentico con herramientas.
- La correccion multilingue se valida principalmente en pruebas de fuga de scripts (Latin europeo y aleman); la cobertura real en los 58+ idiomas declarados no esta cuantificada.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base encadenados (BottleCap AI, Qwen4, LoRA multilingue) antes de desplegar en produccion.
- Empaquetado exclusivamente para MLX/oMLX: no hay soporte oficial para CUDA, vLLM, TGI o llama.cpp, lo que limita el despliegue fuera de Apple Silicon.
- El nombre del repo incluye "35B" pero los safetensors declaran 56,8B parametros reales; conviene tenerlo en cuenta al calcular requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ8e-mtp
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Parche multilingue oQ4e: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Demo interactiva e investigacion de la correccion multilingue: https://lost.plus/qwen4-lora?lang=en
