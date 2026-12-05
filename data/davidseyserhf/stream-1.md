# DavidSeyserHF/stream-1

## Resumen

Stream-1 (también identificado como Stream-5.3B-Vision) es un modelo multimodal vision-language de 5.799.121.345 parámetros reales desarrollado por el usuario DavidSeyserHF. Se construye sobre una arquitectura de transformer recurrente (looped transformer) de la familia Ouro, con cuatro bucles recurrentes (R=4) que elevan la profundidad efectiva hasta aproximadamente 21B equivalentes, y añade una torre de visión SigLIP-2 NaFlex junto con un proyector de fusión espacial. El modelo parte del checkpoint base droplet-0.3-harbor-slerp y ha recibido un post-entrenamiento en varias etapas que combina SFT, RLVR y RL agéntico de horizonte largo.

El modelo resuelve tareas de razonamiento multimodal, generación de código, matemáticas y uso de herramientas en entornos agénticos, y resulta relevante porque ofrece una profundidad efectiva muy superior a su recuento de parámetros con un coste de memoria reducido (unos 3,2 GB en cuantización de 4 bits). La ficha se publica como "living release", con actualizaciones continuas a medida que aterrizan nuevos checkpoints de las etapas V2 y posteriores.

La información disponible sobre idiomas soportados, pipeline y datos de entrenamiento es limitada; los benchmarks publicados por el autor se refieren a la variante Stream-5.3B en la etapa 3 de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer) OuroForCausalLM con torre de visión SigLIP-2 NaFlex y proyector SpatialMergeProjector |
| Parametros totales | 5.799.121.345 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits mencionado en la model card (~3,2 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone lingüístico es OuroForCausalLM, un transformer con hidden_size de 4096 y cuatro bucles recurrentes (R=4) que reutilizan los mismos pesos para alcanzar una profundidad efectiva de aproximadamente 21B. La parte visual emplea la torre google/siglip2-so400m-patch16-naflex, que procesa imágenes con resolución variable (NaFlex), y un proyector SpatialMergeProjector que fusiona parches en bloques de 2×2 y proyecta de 4608 a 4096 dimensiones mediante una MLP con GELU, RMSNorm y un factor out_scale. El código de modelado es personalizado (stream_vision_modeling.py, configuration_ouro.py, modeling_ouro.py).

El post-entrenamiento se organiza en varias etapas: SFT, RLVR (RL con recompensas verificables) y RL agéntico de horizonte largo. La model card indica que la etapa V2 (OCR, UI y VQA multi-turno sin congelar) está en curso. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y texto.
- Generación de código: HumanEval del 83,5 % y MBPP del 80,2 % según el autor.
- Razonamiento matemático: MATH-500 con pass@1 del 60,8 %.
- Comprensión de imágenes con resolución variable gracias a SigLIP-2 NaFlex.
- Uso de herramientas (tool calling) y comportamiento agéntico multi-turno, evaluado con HammerBench.
- Razonamiento multi-paso y planificación de horizonte largo por el RL agéntico.
- Capacidades OCR y de interfaz de usuario en la etapa V2 (en desarrollo).
- Idiomas: no disponible.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones y generar tests, con un rendimiento en HumanEval del 83,5 % que lo sitúa por encima de modelos de mayor tamaño según el autor.
- Asistentes de documentación técnica con imágenes: al combinar SigLIP-2 NaFlex con el backbone de lenguaje, puede responder preguntas sobre capturas de pantalla, diagramas y documentos escaneados.
- Agentes autónomos con uso de herramientas: el entrenamiento en RL agéntico de horizonte largo y los resultados en HammerBench multi-turno lo hacen adecuado para flujos que encadenan varias llamadas a APIs.
- Tutoría matemática: con un pass@1 del 60,8 % en MATH-500 y una mediana de 1.877 tokens de razonamiento, puede desglosar problemas paso a paso para entornos educativos.
- Automatización de tareas de interfaz de usuario: la etapa V2 orientada a OCR y UI apunta a la extracción de datos de formularios y la interpretación de pantallas.
- Prototipado en hardware de consumo: con unos 3,2 GB en 4 bits, permite desplegar un modelo multimodal en GPU de gama media para pruebas locales.
- Análisis de código con contexto visual: puede revisar fragmentos de código junto con capturas de errores o diagramas de arquitectura en una misma consulta.

## Benchmarks y rendimiento

Datos publicados por el autor para Stream-5.3B en la etapa 3 de RL:

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval / HumanEval+ (4.096) | 83,5 % / 79,9 % | Supera a Phi-4 14B (82,6 %) y Gemma 4 31B (79,0 %) según el autor |
| MBPP / MBPP+ (4.096) | 80,2 % / 69,0 %+ | +9,0 puntos sobre Droplet-0.3 (1,4B) |
| HammerBench EN (1 turno) | 71,3 % name / 16,7 % exact | +2,3 puntos respecto a la etapa anterior |
| HammerBench EN (multi-turno) | 49,3 % name / 20,0 % exact | +2,7 puntos name / +1,3 puntos exact |
| MATH-500 (pass@1) | 60,8 % (304/500) | +2,8 puntos sobre SFT, mediana 1.877 tokens |
| LiveCodeBench v5/v6 (200 recientes) | 26,5 % (84,0 % Easy) | Límite de 6K tokens (mediana 6.144) |
| IFEval (prompt / inst strict) | 53,8 % / 62,5 % | checkpoint-60 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,2 GB en cuantización de 4 bits según la model card; en fp16 el peso de 5,8B parámetros ronda los 11,6 GB (tamaño del repo).
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o A100/H100 son suficientes para fp16, y GPU de consumo con 8-12 GB podrían alojar la versión de 4 bits.
- Cabe en GPU de consumo en cuantización de 4 bits; en fp16 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: no se indican explícitamente; el uso de safetensors y código de modelado personalizado (stream_vision_modeling.py) sugiere carga con transformers y requiere confiar en código remoto. Compatibilidad con vLLM, llama.cpp o Ollama no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stream-1 (Stream-5.3B) | 5,8B (profundidad efectiva ~21B) | No disponible | 83,5 % | Apache 2.0 | Hugging Face |
| Phi-4 14B | 14B | No disponible | 82,6 % (según el autor) | No disponible | Hugging Face |
| Gemma 4 31B | 31B | No disponible | 79,0 % (según el autor) | No disponible | Hugging Face |
| Droplet-0.3 (1,4B) | 1,4B | No disponible | No disponible | No disponible | Hugging Face |

Los datos de Phi-4 y Gemma 4 proceden de la propia model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria de los resultados.
- Los benchmarks publicados por el autor no se han verificado de forma independiente.
- Riesgo de alucinación no cuantificado; el rendimiento en LiveCodeBench (26,5 %) indica margen de mejora en código reciente.
- IFEval del 53,8 % en prompt strict sugiere un cumplimiento de instrucciones moderado.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto no especificada, lo que limita la planificación de despliegues con documentos largos.
- Requiere código de modelado personalizado (trust_remote_code), lo que implica revisar el código antes de ejecutarlo en producción.
- La model card se describe como "living release" con actualizaciones continuas, por lo que los pesos y resultados pueden cambiar sin aviso.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (droplet-0.3-harbor-slerp y SigLIP-2).

## Enlaces

- Hugging Face: https://huggingface.co/DavidSeyserHF/stream-1
- Modelo base: https://huggingface.co/DavidSeyserHF/droplet-0.3-harbor-slerp
- Torre de visión: https://huggingface.co/google/siglip2-so400m-patch16-naflex
