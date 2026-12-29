# Han0428/TTC-Qwen2.5-7B-DPO-v10

## Resumen

TTC-Qwen2.5-7B-DPO-v10 es un modelo derivado de Qwen/Qwen2.5-7B-Instruct, publicado por el usuario Han0428 bajo licencia Apache 2.0. Se trata de una versión ajustada mediante supervisión fina (SFT) y alineación DPO (Direct Preference Optimization) con calibración KL, distribuida exclusivamente como pesos GGUF en cuantización Q4_K_M. El modelo forma parte del proyecto TTC (versión 0.1.0), una herramienta de escritorio de ámbito local para reconocimiento, modificación, escaneo y edición de archivos de guardado offline, descrita por el autor en el repositorio de GitHub Hann428/TTC.

El propósito declarado es actuar como un módulo de refuerzo opcional para tareas de razonamiento de mayor complejidad: juicio de página completa, interpretación de campos y diagnóstico profundo de errores. El modelo no es necesario para las funciones básicas de TTC, que pueden ejecutarse con el modelo base interno. Las etiquetas del Hub indican soporte para chino (zh) e inglés (en), y el formato GGUF está orientado a inferencia local mediante Ollama en el bucle de retroalimentación 127.0.0.1, sin conexión a red ni cobro por uso.

El modelo cuenta con 7.615.616.512 parámetros según los metadatos completos del Hub, un tamaño de repositorio de 4,7 GB y fue publicado el 29 de diciembre de 2026 con 0 descargas y 0 valoraciones en el momento de redactar esta ficha. Su relevancia es limitada fuera del ecosistema TTC: se trata de un ajuste muy especializado, con benchmarks únicamente internos y sin validación externa publicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-7B-Instruct) |
| Parámetros totales | 7.615.616.512 (~7,6 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 (medido en las pruebas del autor; el modelo base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens según la documentación de Qwen, pero no se confirma en esta ficha) |
| Tipos de cuantización | Q4_K_M (única publicada); archivo GGUF de 4,36 GiB |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-7B-Instruct) |
| Formato de pesos | GGUF |
| Tamaño del archivo | 4 683 073 632 bytes (4,36 GiB) |
| SHA-256 | b6e92be61eaa74f895fe0077cf07da45669f224a235927588055d7428ed88773 |
| Compatibilidad | Ollama, endpoints-compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct y se ha ajustado mediante supervisión fina (SFT) y alineación DPO con regularización KL calibrada. El nombre interno del archivo (`cheatl-qwen25-7b-sftv100-dpo-q28-q4_K_M.gguf`) sugiere un proceso iterativo (versión v10.0-runtime-aligned) con 100 versiones de SFT y calibración q28. La cuantización aplicada es Q4_K_M, que reduce el peso del modelo a 4,36 GiB para ejecución local en GPUs de consumo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni la metodología exacta de DPO o de calibración KL más allá de lo declarado en la model card. Tampoco se documentan innovaciones técnicas destacables como decodificación especulativa, atención lineal o mecanismos híbridos. El autor hace explícito que la parte "T0" del proyecto TTC (modelo cero, sin LLM) cubre las funciones básicas de reconocimiento, modificación, escaneo y edición offline, y que este 7B actúa exclusivamente como componente opcional de razonamiento avanzado.

## Capacidades

- Generación de texto conversacional en chino e inglés, orientada a herramientas de escritorio (pipeline text-generation, etiqueta conversational).
- Razonamiento en tareas de "juicio de página completa" (整页裁判): evaluación línea a línea de contenido en archivos de guardado.
- Interpretación de campos y diagnóstico de errores en profundidad, según la model card.
- Modo de ejecución 100 % offline mediante Ollama local (bucle 127.0.0.1), sin llamadas de red.
- Formato de salida restringido a llaves (el autor reporta 0 errores de formato en la tarea "发现指挥").
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido más allá de la propia cadena DPO.

## Casos de uso

- Juicio de página completa en archivos de guardado: el modelo evalúa 630 líneas en 70 páginas y emite recomendaciones por línea; según el autor, obtiene un 86,5 % de acierto por línea en su benchmark interno.
- Detección de anomalías en archivos de guardado: clasificación binaria de si una página cumple la estructura esperada (el autor reporta 60,0 % de aciertos "toda la página correcta").
- Interpretación de campos complejos en archivos de guardado: cuando T0 detecta un campo ambiguo, el 7B produce una explicación en lenguaje natural para que el usuario decida.
- Diagnóstico de errores de aplicación: cuando el escáner de TTC devuelve un fallo, el modelo redacta una hipótesis de causa raíz a partir del contexto de las líneas cercanas.
- Generación de comandos interpretados con formato JSON/llaves: la tarea "发现指挥" (50 % de acierto en 70 preguntas) apunta a un uso como planificador de comandos estructurados sin errores de sintaxis.
- Asistencia en edición offline de archivos de guardado: como complemento al editor T0, el modelo propone valores candidatos que el usuario debe verificar manualmente (el autor subraya que la escritura final siempre depende de la confirmación humana).
- Uso como banco de pruebas para desarrolladores de TTC: permite sustituir el modelo en el pipeline de importación en Ollama y comparar salidas frente a la versión T0.

## Benchmarks y rendimiento

| Tarea | Métrica | Resultado |
|---|---|---|
| Juicio de página completa (70 páginas / 630 líneas) | Acierto por línea | 86,5 % (545/630) |
| Juicio de página completa (70 páginas) | Páginas completamente acertadas | 60,0 % (42/70) |
| Tarea "发现指挥" (70 preguntas offline estrictas) | Preguntas superadas | 50,0 % (35/70) |
| Tarea "发现指挥" | Errores de formato en llaves | 0 |
| Uso de VRAM con contexto 4096 (petición corta) | VRAM GPU | ~4,42 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son internas del proyecto TTC y no son comparables con benchmarks académicos.

## Requisitos de hardware

- VRAM estimada: ~4,42 GiB medidos en inferencia con contexto 4096 y petición breve, usando Q4_K_M.
- Recomendación del autor: ≥6 GB de VRAM.
- GPU orientativas: cabría en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A100, H100 (estas últimas sobredimensionadas para 7B Q4).
- No cabe en iGPU pequeñas ni en GPUs con 4 GB o menos.
- Despliegue: Ollama (flujo oficial documentado por el autor), endpoints-compatible, llama.cpp u otros runners GGUF.
- No se han publicado latencias ni throughput (tokens/s) medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TTC-Qwen2.5-7B-DPO-v10 | ~7,6 B | 4096 (medido) | Apache 2.0 | GGUF Q4_K_M | Ajuste DPO; 0 descargas; sin benchmarks externos |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | Hasta 131 072 (según Qwen) | Apache 2.0 | Safetensors, GGUF | Modelo base original, ampliamente evaluado |
| Qwen2.5-7B (base) | ~7,6 B | Hasta 131 072 (según Qwen) | Apache 2.0 | Safetensors, GGUF | Pre-entrenamiento sin ajuste conversacional |
| Alternativas 7B (p. ej., Llama-3.1-8B-Instruct, Mistral-7B-Instruct) | 7–8 B | Variable | Licencias propias | Safetensors, GGUF | No disponible como comparación numérica en la fuente |

No hay datos comparativos de rendimiento en la información disponible. Para benchmarks estándar, se debe remitir al modelo base Qwen2.5-7B-Instruct.

## Limitaciones y advertencias

- El autor señala que el modelo solo produce sugerencias de IA y no debe modificar archivos por sí solo; la escritura final debe verificarla el usuario.
- El repositorio tiene 0 descargas y 0 valoraciones en el momento de la consulta: no existe validación independiente por parte de la comunidad.
- Los benchmarks publicados son internos, sin descripción del conjunto de evaluación ni del protocolo; no son comparables con benchmarks estándar.
- El modelo está especializado en tareas TTC concretas; su uso fuera de ese dominio no ha sido documentado y puede degradar la calidad frente al modelo base.
- Idiomas limitados a chino e inglés según metadatos; no se declara soporte de español ni de otros idiomas.
- La licencia Apache 2.0 impone las obligaciones estándar: conservar avisos de copyright y licencia, y declarar cambios realizados.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base; no se documentan evaluaciones de esa degradación.
- No hay publicación de paper, blog técnico ni demo aparte del repositorio TTC; la trazabilidad del ajuste DPO es limitada.
- No se documenta ninguna mitigación de sesgos, filtros de contenido ni alineación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Han0428/TTC-Qwen2.5-7B-DPO-v10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio del proyecto TTC (referenciado por el autor): https://github.com/Hann428/TTC
- No se han encontrado papers, blogs, demos ni otras referencias web en la información proporcionada.
