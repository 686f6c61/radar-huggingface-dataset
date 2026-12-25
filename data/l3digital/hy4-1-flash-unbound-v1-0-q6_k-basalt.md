# L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt es un empaquetado cuantizado en formato Basalt del modelo Hy4.1-flash-Unbound-v1.0, una edición sin censura del Hy4.1-flash de Tencent. Se trata de un modelo de mezcla de expertos (MoE) de 220.000 millones de parámetros totales, de los cuales 64.000 millones residen en una tabla de búsqueda (Engram) y 12.000 millones están activos por token, con 42 capas y capacidad multimodal de entrada texto-imagen.

El empaquetado lo realiza L3Digital de forma independiente, redondeando los expertos enrutados a 6 bits (Q6_K) a partir de los pesos BF16 completos de nokeep labs. El paquete incluye el codificador de visión y no incluye el drafter DFly2.1 de Tencent, que el conversor de Basalt 0.11.0 no acepta.

Su relevancia radica en que mantiene mayor precisión en los expertos que un empaquetado de 4 bits, a cambio de un requisito de memoria superior (181,9 GiB, 195,4 GB), lo que obliga a repartir parte de los expertos en RAM del sistema y a usar una GPU NVIDIA Blackwell. El contexto nativo es de 1.048.576 tokens, servido en este paquete a 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 42 capas, con tabla Engram (memoria de n-gramas) y proyector de vision |
| Parametros totales | 220B (64B en tabla de búsqueda Engram) |
| Parametros activos | 12B por token (según model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativos; servido en este paquete a 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados Q6_K; proyecciones de atención, latentes, expertos compartidos y capas densas Q8_0; cabecera de salida BF16 (redondeada a Q8_0 al cargar); normas, hiperconexiones, router y sesgos FP32; tabla Engram E4M3; codificador de visión y proyector BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Basalt (archivo único `.basalt`) |
| Tamano del paquete | 181,9 GiB (195,4 GB) |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer de mezcla de expertos de 220.000 millones de parámetros con 42 capas, donde 64.000 millones de parámetros viven en una tabla Engram de memoria de n-gramas y 12.000 millones se activan por token. La arquitectura integra proyecciones de atención con compresión latente (`q_a`, `q_b`, `kv_a`, `kv_b`), expertos compartidos, hiperconexiones y un router de expertos. El modelo es multimodal para entrada texto-imagen, con codificador de visión y proyector, y soporta razonamiento con etiquetas think y llamadas a herramientas.

La edición Unbound de nokeep labs parte de los pesos BF16 completos de Tencent y modifica 297 de 1.964 tensores. Las capas con cambios son la proyección de salida de atención (`o_proj`, las 42 capas, mediana de cambio 2,9%), las demás proyecciones de atención (`q_a`, `q_b`, `kv_a`, `kv_b`, 0,7 a 1,3%), las matrices de entrada y salida de los expertos enrutados (29 de 41 capas, 3,6% y 3,7%) y la proyección descendente de los expertos compartidos (29 de 41 capas, 3,4%). Los expertos enrutados, la tabla Engram y el codificador de visión se mantienen sin cambios respecto al original de Tencent.

La conversión a Basalt realizó dos pasos: `convert_hf_to_gguf.py` de llama.cpp generó un GGUF BF16 del modelo de texto y otro del codificador de visión, y después el conversor de Basalt 0.11.0 redondeó las partes según la tabla anterior. Como la versión 0.11.0 solo emite expertos NVFP4 para esta familia, se aplicó un script propio que usó la función Q6_K del conversor para cuantizar los expertos, dejando el resto del código sin cambios. Tencent proporciona un drafter DFly2.1 que no se incluye; Basalt aplica únicamente prompt lookup como decodificación especulativa (activada por defecto).

## Capacidades

- Generación de texto multimodal: entrada de textos e imágenes con el codificador de visión incluido en el paquete.
- Razonamiento con modo de pensamiento (etiquetas think).
- Llamada a herramientas y funciones (tool calling).
- Capacidad de agentes y razonamiento en varios pasos.
- Adaptación sin censura (uncensored) sobre el modelo original de Tencent.
- Contexto largo: hasta 262.144 tokens servidos en este paquete, con prompt más largo probado de 130.982 tokens.
- Multilingüe: no disponible (el autor no publica idiomas soportados).
- Decodificación especulativa solo por prompt lookup (sin drafter DFly2.1).

## Casos de uso

- Atención al cliente con documentos extensos: la ventana de 262.144 tokens servidos permite mantener conversaciones multi-turno sobre manuales, contratos o históricos de casos completos sin fragmentar el contexto, algo útil para soporte técnico B2B.
- Análisis de documentos e imágenes técnicas: el codificador de visión integrado permite revisar capturas de pantalla, diagramas o facturas junto a texto de referencia en una sola pasada, adecuado para auditoría documental.
- Automatización de agentes con acceso a herramientas: el soporte de tool calling y razonamiento en varios pasos lo capacita para orquestar APIs, consultas a bases de datos y ejecución de acciones en flujos de trabajo.
- Generación y revisión de código en pipelines: con modo de pensamiento y contexto largo se puede integrar en revisiones de repositorios completos, análisis de cambios y asistencia a la programación, aunque la precisión en código no ha sido medida en este paquete.
- Investigación sobre alineación y comportamiento de modelos sin censura: la edición Unbound permite estudiar respuestas a prompts que los modelos alineados rechazan, con una divergencia KL media de 0,640 frente al original de Tencent en texto neutro.
- Extracción de información de documentos largos en lotes: la ventana amplia facilita resumir, extraer entidades y clasificar contenidos de expedientes de decenas de miles de tokens, aunque el despliegue exige una GPU Blackwell y memoria de sistema significativa.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de Q6_K frente a BF16 y NVFP4 en calidad y rendimiento dentro de infraestructuras con Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han ejecutado benchmarks y que la validación se limita a comprobaciones de carga y funcionamiento (13 superadas, 2 no coincidieron con lo esperado en relación con el drafting), tres comprobaciones simples de visión y una medida de fidelidad: divergencia KL media de 0,640 frente al original de Tencent en texto neutro, incluyendo la edición.

| Metrica | Valor |
|---|---|
| Benchmarks de precisión | No ejecutados |
| Divergencia KL media frente a Tencent | 0,640 (texto neutro, con edición) |
| Comprobaciones de carga | 13 superadas, 2 discrepancias en drafting |
| Pruebas de visión | 3 simples superadas |
| Prompt más largo probado | 130.982 tokens |
| Conteo de rechazos | En curso, no publicado |

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el paquete está diseñado para el motor Basalt con la familia `hy4flash`, probado en Basalt 0.11.0).
- Memoria medida en RTX PRO 6000 Blackwell (96 GB): 92,0 GiB de VRAM y 34,5 GiB de RAM del sistema tras la carga, con límite de contexto de 262.144 tokens.
- El paquete no cabe completo en una GPU de 96 GB; parte de los expertos se ejecuta desde RAM del sistema.
- Opción alternativa: paquete Basalt de 4 bits de nokeep (146,3 GiB) para menor requisito de memoria o mayor velocidad.
- No cabe en GPU de consumo en sus formatos actuales (el archivo es de 195,4 GB en total; del repuesto no hay datos para GPUs de consumo).
- Despliegue: motor Basalt compilado con la familia `hy4flash` (`BASALT_MODELS` debe incluir `hy4flash` o usar `all`, valor por defecto de su Dockerfile). No se mencionan vLLM, llama.cpp ni Ollama como soporte de este paquete.
- Latencia y throughput: no disponible; el autor no ha medido velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt (este) | 220B totales, 12B activos | 262.144 servido (1.048.576 nativo) | Basalt, expertos Q6_K | tencent-hy-license | HF L3Digital, 0 descargas |
| Hy4.1-flash-Unbound-v1.0-Basalt (nokeep) | 220B totales, 12B activos | No disponible | Basalt, 4 bits, 146,3 GiB | tencent-hy-license | HF nokeepai |
| Hy4.1-flash-Unbound-v1.0 BF16 (nokeep) | 220B totales, 12B activos | No disponible | Original BF16 | tencent-hy-license | HF nokeepai |
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (L3Digital) | No disponible | No disponible | Basalt, GPTQ NVFP4 | No disponible | HF L3Digital |

## Limitaciones y advertencias

- No se han medido precisión, velocidad ni tasa de rechazos; la idoneidad para producción no está cuantificada.
- Riesgo de alucinación: es una edición sin censura; la eliminación del alineamiento puede aumentar respuestas dañinas o incorrectas, y la divergencia KL media de 0,640 respecto al original indica cambios no triviales en la distribución de salida.
- Restricciones de licencia: tencent-hy-license, categoría "other"; las condiciones comerciales no se detallan en la información proporcionada, por lo que debe revisarse el archivo `LICENSE` antes de usos comerciales.
- Requisitos de hardware estrictos: exige GPU NVIDIA Blackwell y memoria de sistema adicional (34,5 GiB; 92,0 GiB de VRAM medidos en RTX PRO 6000).
- No incluye el drafter DFly2.1 de Tencent; el rendimiento en decodificación especulativa queda limitado al prompt lookup.
- Compatibilidad: solo motor Basalt con familia `hy4flash` (probado en 0.11.0); no se menciona soporte en otros runtimes.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- La cuantización introduce degradación: el autor aún no ha medido benchmarks de precisión; la tabla Engram en E4M3 tiene un error RMS de redondeo del 2,658%.
- Conversión independiente: no está respaldada ni avalada por Tencent, nokeep labs ni el autor de Basalt.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez de uso en producción por evaluar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Paquete Basalt de 4 bits de nokeep: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Server de nokeep: https://nokeep.ai
- Proyecto Basalt: https://github.com/jesdga95/basalt
- Otro paquete Basalt de L3Digital: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Coleccion Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
