# firetussin/Huihui-Qwen3.8-27B-abliterated-GSQRCO-map-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Huihui-Qwen3.8-27B-abliterated, una versión "abliterated" (sin alineamiento de seguridad) del Qwen3.8-27B de Alibaba. El autor, firetussin, publica cuatro builds de baja precisión (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S) pensados para equipos con memoria limitada, con tamaños que van de 8,42 GB a 11,77 GB. No es investigación original: reutiliza el mapa de asignación por tensor y la imatrix publicados por ISTA-DASLab, y cuantiza con `llama-quantize` estándar.

El modelo base es un transformer híbrido de 26.896 millones de parámetros con 64 capas, de las cuales solo 16 son de atención completa y el resto son capas de atención lineal con estado fijo. Esa arquitectura reduce drásticamente la caché KV (unos 64 KiB por token en f16), lo que permite ventanas de contexto de hasta 262K tokens con un coste de memoria contenido. El pipeline declarado es image-text-to-text, e incluye un proyector visual `mmproj` convertido del modelo base, aunque el autor advierte que la visión no se ha probado.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de "transplante de asignación" reproducible para cuantizar modelos híbridos en CPU; por otro, advierte de que el modelo está deliberadamente desalineado (se eliminó la dirección de rechazo en las capas 18-51), por lo que no es apto para producción sin salvaguardas externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (16 capas de atención completa + 48 de atención lineal, 64 capas totales) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K tokens (241K–262K reservados según configuración) |
| Tipos de cuantización | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S (mezcla interna IQ2–IQ4, Q-types y BF16 en tensores sensibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); `mmproj` en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que solo 16 de las 64 capas usan atención completa; las 48 restantes son capas de atención lineal con un estado recurrente de tamaño fijo. Esta mezcla mantiene la calidad de un transformer denso pero reduce la caché KV a aproximadamente 64 KiB por token en f16, muy por debajo de lo habitual en un modelo de 27B. La ventana de contexto alcanza los 262K tokens.

La versión abliterated de huihui-ai elimina la dirección de rechazo en las capas 18-51, lo que suprime el comportamiento de negativa ante peticiones dañinas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. Las cuantizaciones de este repo se generaron en CPU con `llama-quantize` estándar, usando el mapa de asignación por tensor y la imatrix de ISTA-DASLab, tras un paso de conversión sin fusión de tensores (`convert_nofuse.py`) para que el layout coincida con el mapa de 851 entradas. No se ejecutó GSQ ni se recalculó RCO, y no hay cabeza MTP, por lo que no soporta decodificación especulativa multi-token nativa (aunque el autor probó con un modelo draft externo de 1,27 GB).

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262K tokens).
- Razonamiento y matemáticas (heredado de la familia Qwen3.8; sin benchmarks publicados en este repo).
- Generación de código (capacidad del modelo base, no verificada en estas cuantizaciones).
- Entrada de imágenes mediante el `mmproj` incluido, aunque el autor indica que la visión no se ha probado con estos builds.
- Soporte de plantillas Jinja (`--jinja`) para tool calling y function calling a través de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": no aplica rechazo ante peticiones dañinas por diseño.

## Casos de uso

- Asistente conversacional local en equipos de 16 GB de RAM: con IQ2_XS a 32K de contexto el consumo ronda los 11-12 GB, lo que permite desplegar un modelo de 27B en un portátil de gama alta sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 262K tokens y la caché KV reducida permiten analizar contratos, informes o codebases completos en una sola pasada con 8-16 GB de caché según cuantización.
- Investigación sobre alineamiento y seguridad: al estar abliterado, sirve como caso de estudio para medir la eficacia de filtros externos y comparar tasas de rechazo frente al modelo original.
- Generación de código en pipelines locales: integrable en llama.cpp con `--jinja` para tool calling, útil en entornos air-gapped donde no se puede llamar a APIs externas.
- Prototipado de agentes multi-paso: el contexto largo y el soporte de plantillas permiten encadenar razonamiento y llamadas a herramientas en local.
- Experimentación con cuantización extrema: los cuatro tiers documentados permiten estudiar la degradación de calidad entre 2,50 y 3,50 bits por peso en una arquitectura híbrida.
- Análisis de imágenes en local (experimental): con el `mmproj` cargado se puede probar image-text-to-text, aunque el autor no garantiza resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona "un pequeño conjunto de benchmarks en una máquina" (Mac mini M6, 32 GB) sin detallar métricas de calidad. Los únicos datos medidos son de memoria: asignación inicial de 13,7 GB (IQ2_XS) a 17,5 GB (IQ3_S) con contexto máximo, mmproj y draft model cargados; pico de 23-25 GB durante ejecuciones largas atribuido a la caché del motor, no al modelo.

## Requisitos de hardware

- VRAM/RAM estimada: IQ2_XS ~11,5 GB sin draft ni mmproj; IQ2_S ~12,4 GB; IQ3_XXS ~13,4 GB; IQ3_S ~15,3 GB (regla: tamaño de fichero + caché KV + ~1 GB de buffers + 0,93 GB de mmproj).
- Caché KV: ~64 KiB/token en f16; 2 GiB a 32K, 8 GiB a 128K, 16 GiB a 262K (la mitad en q8_0).
- GPU recomendadas: no disponibles en la información proporcionada; el autor solo documenta ejecución en CPU y en un Mac mini M6 con memoria unificada.
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño, IQ2_XS cabría en GPUs de 16 GB (RTX 4060 Ti, 4070 Ti Super) a contextos moderados, pero no hay mediciones publicadas.
- Despliegue: llama.cpp (`llama-server`, `llama-quantize`); compatible con ecosistema GGUF (Ollama, LM Studio) por formato, aunque no verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Huihui-Qwen3.8-27B-abliterated GSQRCO-map) | 26,9B | 262K | IQ2_XS–IQ3_S (8,4–11,8 GB) | Apache-2.0 | Abliterado, sin cabeza MTP, visión sin probar |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 26,9B | 262K | GSQ-RCO y opciones menores | Apache-2.0 | Builds oficiales del autor del abliterated |
| Qwen/Qwen3.8-27B | 26,9B | 262K | BF16 y cuantizaciones comunitarias | Apache-2.0 (según base) | Modelo original alineado |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 26,9B | 262K | GSQ-RCO | Apache-2.0 | Pesos GSQ reales, no solo el mapa |

## Limitaciones y advertencias

- Modelo abliterado: no rechaza peticiones dañinas de forma fiable y no está alineado con seguridad. No apto para producción orientada al usuario sin filtros externos.
- Sin cabeza MTP: no soporta decodificación especulativa multi-token nativa; el autor usó un draft model externo.
- Visión no probada: el `mmproj` proviene del modelo base y no se ha validado con estas cuantizaciones.
- Cuantización extrema (2,50–3,50 bits/peso): esperable degradación de calidad frente a BF16, sin benchmarks que la cuantifiquen.
- Riesgo de alucinación: inherente a modelos de 27B en cuantización agresiva; no evaluado.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento traslada toda la responsabilidad legal y ética al desplegador.
- Solo probado ligeramente en una máquina (Mac mini M6); resultados en otras plataformas pendientes.
- El consumo de memoria puede dispararse si la app autoajusta el contexto al máximo; se recomienda fijar `-c` explícitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firetussin/Huihui-Qwen3.8-27B-abliterated-GSQRCO-map-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- GGUF oficial de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Mapa e imatrix de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Referencia de 0bserverx: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-GSQ-RCO-GGUF
- Referencia de vmarcelo: https://huggingface.co/vmarcelo/Sabi-Noema-IQ3_S-GSQ-RCO-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper citado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper citado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
