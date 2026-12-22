# cyankiwi/Muse-Glimmer-1.5-30B-QAT

## Resumen

Muse-Glimmer-1.5-30B-QAT es un checkpoint cuantizado mediante quantization-aware training (QAT) del modelo multimodal Muse Glimmer 1.5 de 30B, desarrollado por Meta Superintelligence Labs y publicado en Hugging Face por el usuario cyankiwi. Se trata de un transformer causal denso de aproximadamente 29,6B parámetros con un encoder de percepción dedicado, pensado para flujos de trabajo agénticos, generación de código y despliegue local eficiente.

El modelo original destaca por su contexto de más de 1M de tokens, el soporte nativo de entradas de imagen y vídeo, y una arquitectura de atención híbrida con ventana deslizante. Esta variante QAT aplica transformadas QuIP (Hadamard en bloque diagonal) con pesos asimétricos mixtos INT4/5/6/7/8 y caché KV en FP8, lo que reduce el tamaño del repositorio a 24,08 GB y facilita la inferencia en hardware de consumo.

Su relevancia radica en combinar capacidades multimodales y de razonamiento largo con un formato cuantizado listo para servir con vLLM (requiere un fork específico con soporte de tensor-parallel para las transformadas Hadamard).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción |
| Parámetros totales | ~29,6B (incluye encoder de visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | QAT con compressed-tensors QuIP (Hadamard en bloque diagonal), pesos asimétricos mixtos INT4/5/6/7/8, caché KV FP8 |
| Idiomas soportados | No disponible |
| Licencia | cyankiwi Community Model License 1.0 (modelo base: Apache 2.0) |
| Formato de pesos | safetensors (compressed-tensors) |
| Dimensión oculta | 6656 |
| Capas | 52 |
| Patrón de atención | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Atención con compuerta | Sí |
| Cabezas Q / KV | 32 / 2 (GQA 16:1) |
| Dimensión de cabeza | 128 |
| Tipo de FFN | SwiGLU (información parcial en la model card) |
| Tamaño del repositorio | 24,08 GB |
| Calibración QAT | cyankiwi/calibration-medium |
| Versión | cyankiwi 26.12.01 |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con 52 capas, dimensión oculta de 6656 y un patrón de atención que alterna tres capas locales (ventana deslizante de 2048 tokens) por cada capa global, con atención con compuerta y GQA de ratio 16:1 (32 cabezas de consulta y 2 de clave/valor). Incluye un encoder de percepción dedicado que habilita la entrada nativa de imagen y vídeo, lo que lo convierte en un modelo image-text-to-text.

El entrenamiento del modelo base incorpora entrenamiento extendido en contexto para alcanzar más de 1M de tokens, además de distillation con quantization-aware training y decodificación especulativa para acelerar la inferencia en hardware de consumo. La variante QAT aquí publicada aplica transformadas QuIP con Hadamard en bloque diagonal y cuantización mixta asimétrica de pesos (INT4 a INT8), calibrada con el dataset cyankiwi/calibration-medium. No se dispone de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de razonamiento más concisas que la versión 1.0.
- Generación y edición de código en tareas complejas de programación.
- Comprensión multimodal nativa de imagen y vídeo (pipeline image-text-to-text).
- Soporte de tool calling y function calling (parsers `muse_glimmer` en vLLM).
- Flujos agénticos con secuencias de llamadas a herramientas más cortas y eficientes.
- Manejo de contexto largo de más de 1M de tokens para tareas de código y agentes de larga duración.
- Modo de razonamiento con etiquetas think (soportado mediante `--reasoning-parser muse_glimmer`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en IDE: el modelo puede mantener sesiones de refactorización sobre repositorios completos gracias a su contexto de 1M+ tokens y su capacidad de tool calling para leer y escribir ficheros.
- Agentes autónomos de desarrollo: integrado en pipelines CI/CD para resolver issues, ejecutar tests y proponer parches con secuencias de llamadas a herramientas reducidas.
- Análisis de documentación técnica con imágenes: al aceptar entradas de imagen y vídeo, puede interpretar diagramas de arquitectura, capturas de errores o vídeos de demostración junto con texto.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto largo y adjuntos visuales, usando el parser de tool calling para consultar sistemas internos.
- Automatización de tareas de oficina: extracción de información de capturas, formularios o vídeos combinada con generación de resúmenes estructurados.
- Despliegue local en estaciones de trabajo: la versión QAT de 24 GB permite servir el modelo en 2 GPUs de consumo con vLLM y caché KV en FP8, reduciendo costes frente a infraestructura en la nube.
- Razonamiento sobre bases de código extensas: análisis de dependencias y búsqueda semántica en repositorios que superan la ventana de contexto de modelos convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 24,08 GB en pesos cuantizados, por lo que se necesitan al menos ~24 GB de VRAM para los pesos, más memoria para la caché KV en FP8 y activaciones.
- GPU recomendadas: el ejemplo oficial de servicio usa tensor-parallel de 2 GPUs (`--tensor-parallel-size 2`), lo que sugiere un mínimo de 2 GPUs con ~24 GB cada una (por ejemplo, 2x RTX 4090 o 2x L40S). En datacenter, A100/H100 de 80 GB permiten servir con mayor margen.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 2 tarjetas de 24 GB o superiores, siempre que se use el fork de vLLM con soporte de tensor-parallel.
- Opciones de despliegue: vLLM mediante el fork `cyankiwi/vllm` rama `muse-glimmer-tp2` (con `VLLM_USE_PRECOMPILED=1` y commit base `e489b8d111913a63ccb1c3fec33e43a1d1a6a733`). No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona decodificación especulativa y QAT como mecanismos de aceleración, pero sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La licencia del checkpoint es cyankiwi Community Model License 1.0, distinta de la Apache 2.0 del modelo base; es necesario revisar sus términos antes de uso comercial.
- El despliegue requiere un fork específico de vLLM (`cyankiwi/vllm`, rama `muse-glimmer-tp2`) para soportar las transformadas Hadamard en bloque diagonal y el tensor-parallel; no funciona con vLLM estándar ni con otros motores de inferencia convencionales.
- Al ser un modelo cuantizado con precisión mixta INT4/5/6/7/8, puede presentar degradación de calidad frente al modelo base en tareas sensibles a precisión numérica.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación.
- El contexto de 1M+ tokens implica costes de memoria y latencia elevados en secuencias largas, incluso con caché KV en FP8.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; no se han publicado evaluaciones específicas para esta variante QAT.
- La model card del checkpoint no incluye detalles sobre el dataset de entrenamiento ni sobre el proceso de alineación del modelo base.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/cyankiwi/Muse-Glimmer-1.5-30B-QAT
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia: https://huggingface.co/cyankiwi/Muse-Glimmer-1.5-30B-QAT/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Fork de vLLM: https://github.com/cyankiwi/vllm/tree/muse-glimmer-tp2
- Commit base de vLLM: https://github.com/vllm-project/vllm/commit/e489b8d111913a63ccb1c3fec33e43a1d1a6a733
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- Licencia Apache 2.0 del modelo base: https://www.apache.org/licenses/LICENSE-2.0
