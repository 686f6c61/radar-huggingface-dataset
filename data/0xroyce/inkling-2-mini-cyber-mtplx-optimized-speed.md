# 0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed

## Resumen

Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed es una compilación optimizada para Apple Silicon del modelo de ciberseguridad Inkling-2-Mini-Cyber, publicado por el desarrollador independiente 0xroyce. El modelo parte del fine-tune de sergiogmn sobre la base thinkingmachines/Inkling-2-Mini de Thinking Machines Lab, y se redistribuye en formato MTPLX (librería propia de 0xroyce) con cuantización híbrida pensada para maximizar el rendimiento en chips de Apple. El repositorio pesa 17,2 GB y contiene 27.530.496.048 parámetros totales según los safetensors.

La relevancia de esta ficha es doble: por un lado, documenta un modelo especializado en ciberseguridad con capacidades de visión (pipeline image-text-to-text), y por otro, ejemplifica una tendencia creciente de builds comunitarios que aplican decodificación especulativa multi-token (MTP) y cuantización selectiva para ejecutar modelos grandes en hardware de consumo. El autor reporta entre 56,4 y 68,4 tok/s en un M3 Max de 36 GB, con una aceleración de 2,43× a 3,13× frente al baseline GGUF en LM Studio.

La licencia es Apache-2.0, heredada del modelo fundacional, lo que permite uso comercial. No obstante, al tratarse de un build de terceros sobre un fine-tune de terceros, conviene verificar la cadena de procedencia antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión; decodificación especulativa MTP (multi-token prediction) con drafter Markov de 54 tensores |
| Parametros totales | 27.530.496.048 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el quickstart con `--context-window 65536`) |
| Tipos de cuantizacion | 8-bit en atención y cabeza de salida, BF16 en embeddings, MoE nativo en nvfp4 (128 expertos), torre de visión en BF16, LoRA Cyber en 8-bit (group_size=64); existe variante MLX-4bit en la familia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MTPLX, librería `mtplx`) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos (MoE) con 128 expertos, según se deduce de la mención a "native Thinking Machines nvfp4 128-expert MoE". Incorpora una torre de visión de 422 tensores en BF16, lo que habilita el pipeline image-text-to-text. La innovación técnica principal es el uso de decodificación especulativa mediante predicción multi-token (MTP): el repositorio incluye 54 tensores de un drafter Markov de bloque 8 (`mtp.safetensors`) que aceleran la generación sin pérdida de calidad declarada.

El fine-tune de ciberseguridad proviene de un adaptador LoRA de rango 16 (lora_alpha=32, scale=1.55, escala efectiva 3.10) que modifica únicamente las 20 matrices `layers.{4..23}.attn.wo_ud` / `self_attn.o_proj`. El build de 0xroyce injerta ese adaptador en 8-bit con group_size=64 para preservar la fidelidad: según el autor, una recuantización ingenua a 4-bit generaría ruido 5,0×–8,6× mayor que la norma del delta de pesos y reduciría la similitud coseno del LoRA de 0,80–0,92 a 0,16–0,23. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 65.536 tokens.
- Razonamiento con bloques de pensamiento (la interfaz web integrada los muestra; la model card menciona etiquetas think).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de visión de 422 tensores.
- Especialización en ciberseguridad por el fine-tune Cyber de sergiogmn (análisis de vulnerabilidades, asistencia en tareas de seguridad ofensiva y defensiva, según la denominación del adaptador).
- Soporte de tool calling y function calling a través de la API OpenAI compatible (`/v1/chat/completions`, `/v1/responses`).
- Integración con agentes: el quickstart documenta uso con Claude Code mediante la API Anthropic compatible, además de lanzadores para Codex CLI, OpenCode y Aider.
- Decodificación especulativa MTP con profundidad configurable (`--depth 3` en el ejemplo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia en auditorías de seguridad: el modelo puede analizar fragmentos de código, configuraciones y salidas de herramientas para señalar posibles vulnerabilidades, aprovechando el fine-tune Cyber sobre las matrices de atención.
- Revisión de código en pipelines de CI/CD: mediante la API OpenAI compatible y el soporte de tool calling, se puede integrar como paso de análisis estático asistido por LLM en flujos automatizados.
- Agente de terminal para tareas de seguridad: los lanzadores documentados para Claude Code, Codex CLI, OpenCode y Aider permiten usarlo como backend local de un agente que ejecuta comandos y razona sobre los resultados.
- Análisis de capturas de pantalla o diagramas de red: la torre de visión permite pasar imágenes junto con texto para interpretar topologías, paneles de alertas o interfaces de herramientas de seguridad.
- Chat local con contexto largo: los 65.536 tokens de ventana permiten mantener conversaciones extensas o procesar documentos técnicos completos sin truncar, en un Mac con 32–36 GB de RAM.
- Prototipado offline en portátil: al ejecutarse íntegramente en Apple Silicon con MTPLX, sirve para experimentar con un modelo de 27,5 mil millones de parámetros sin conexión ni costes de API, a 56–68 tok/s en M3 Max.
- Generación de informes técnicos de incidentes: combinando contexto largo y capacidad conversacional, se puede alimentar con logs y trazas para redactar resúmenes estructurados.

## Benchmarks y rendimiento

Los datos publicados por el autor son de rendimiento de inferencia (no de calidad en benchmarks académicos), medidos en un Apple M3 Max de 36 GB, modo High Power y caché SSD desactivada:

| Repositorio | Formato y precisión | Tamano | Corto (44t) | Ctx 1.8K | Prefijo compartido | Ctx 7.1K | TTFT frío 7.1K |
|---|---|---:|---:|---:|---:|---:|---:|
| Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed (este) | 8b attn/head + nvfp4 MoE + MTP | 17,2 GB | 56,41 t/s | 58,13 t/s | 54,59 t/s | 64,51 t/s (pico 68,4) | 14,41 s |
| MTPLX-Speed-Head4 | 8b attn + 4b head + nvfp4 MoE + MTP | 16,3 GB | 56,54 t/s | 60,73 t/s (pico 61,4) | 53,50 t/s | 60,02 t/s (pico 62,1) | 15,19 s |
| MTPLX-Bare-Speed | 4b MSE + 8b Cyber wo_ud + nvfp4 MoE + MTP | 16,1 GB | 51,77 t/s | 57,72 t/s | 59,95 t/s | 58,27 t/s (pico 61,8) | 13,82 s |
| MLX-4bit | MLX-4bit + 8b Cyber wo_ud, sin MTP | 15,6 GB | 32,07 t/s | 30,46 t/s | 30,30 t/s | 29,54 t/s | 15,39 s |
| Baseline LM Studio AP-Q3_K_XL GGUF | llama.cpp 3-bit mixto | 14,3 GB | 23,26 t/s | 21,95 t/s | 21,80 t/s | 20,59 t/s | 51,04 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 17,2 GB de pesos; el autor recomienda Macs de 32–36 GB o superiores para este build.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4). Los benchmarks se midieron en un M3 Max de 36 GB.
- Para Macs de 24 GB existe la variante MTPLX-Bare-Speed (16,1 GB), que reduce 1,15 GB de RAM.
- No está pensado para GPU NVIDIA/AMD: el formato MTPLX y la librería `mtplx` son específicos de Apple Silicon y MLX.
- Despliegue: `mtplx serve` (Python 3.12+, instalación vía `uv tool install "mtplx>=2.13.3"`), con interfaz web integrada, API OpenAI y API Anthropic para Claude Code.
- Throughput medido: 56,41 tok/s en generación corta, hasta 68,4 tok/s de pico en contexto de 7,1K; TTFT en frío de 14,41 s para 7,1K tokens de prefijo.
- Advertencia de rendimiento: el modo de bajo consumo de macOS (`powermode 1`) reduce la velocidad 1,55× (de 57,06 a 36,24 tok/s); debe comprobarse con `pmset -g | grep powermode`.
- No se dispone de datos de latencia ni throughput en GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed (este) | 27,5B | 65.536 | MTPLX / Apple Silicon | Apache-2.0 | 56–68 tok/s en M3 Max, visión y MTP |
| 0xroyce/Inkling-2-Mini-Cyber-MLX-4bit | no disponible | no disponible | MLX-4bit / Apple Silicon | Apache-2.0 | 29–32 tok/s, sin MTP, integración directa en LM Studio |
| sergiogmn/Inkling-2-Mini-Cyber-GGUF | no disponible | no disponible | GGUF / multiplataforma | Apache-2.0 | Modelo fuente del fine-tune Cyber; baseline de referencia |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors / multiplataforma | Apache-2.0 | Modelo fundacional sin especialización en ciberseguridad |

No se dispone de datos suficientes para comparar con modelos de otros autores de la misma categoría (ciberseguridad + visión + ~27B).

## Limitaciones y advertencias

- Es un build de terceros sobre un fine-tune de terceros sobre un modelo fundacional de terceros; la cadena de responsabilidad y la reproducibilidad exacta no están garantizadas más allá de los scripts publicados en el repositorio de GitHub del autor.
- El fine-tune Cyber puede aumentar la probabilidad de respuestas inseguras en dominios ofensivos; debe aplicarse con políticas de uso y supervisión humana.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en afirmaciones técnicas sobre vulnerabilidades o configuraciones.
- No hay datos publicados sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados; el comportamiento multilingüe es desconocido.
- La cuantización a 8-bit de las 20 matrices Cyber preserva el LoRA con similitud coseno de 0,80–0,92, pero no es una réplica bit a bit del adaptador original en todas las capas.
- El modelo solo funciona en Apple Silicon con la librería `mtplx`; no es portable a vLLM, llama.cpp, TGI ni Ollama.
- El rendimiento depende críticamente del modo de energía de macOS y de la gestión térmica del portátil.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base y del fine-tune original antes de un despliegue en producción.
- El número de descargas (66) y de likes (0) es muy bajo; no hay validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Optimized-Speed
- Repositorio de optimización y benchmarks: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Modelo Cyber original (sergiogmn): https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Modelo fundacional (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante MTPLX base: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Variante MTPLX-Speed-Head4: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Speed-Head4
- Variante MTPLX-Bare-Speed: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MTPLX-Bare-Speed
- Variante MLX-4bit: https://huggingface.co/0xroyce/Inkling-2-Mini-Cyber-MLX-4bit
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
