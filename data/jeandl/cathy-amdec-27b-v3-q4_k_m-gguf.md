# Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF

## Resumen

Cathy-AMDEC-27B-v3 es un modelo especializado en análisis de modos de fallo, efectos y criticidad (AMDEC/FMEA) para ingeniería de calidad industrial, construido como ajuste fino sobre Qwen/Qwen3.6-27B. El autor es Jeandl y la ficha del modelo lo orienta a metodologías AMDEC Producto/DFMEA, Proceso/PFMEA y Medio/MFMEA conforme a buenas prácticas AIAG-VDA e IEC 60812. La distribución ofrecida es una cuantización GGUF Q4_K_M (~16,5 GB) junto con un proyector de visión F16 (~0,9 GB).

El modelo incorpora razonamiento explícito mediante etiquetas think, cadena de razonamiento para verificar fronteras del sistema, controles existentes y unidades físicas antes de responder, además de un modo de cadencia interactiva que formula preguntas cuando la petición es incompleta. Soporta entrada multimodal imagen-texto para analizar fotografías, planos y esquemas de puestos de montaje.

Su relevancia actual radica en que cubre un nicho técnico concreto —documentación de calidad y análisis de riesgo industrial— con formato de salida normalizado (columnas G, F, D, IPR) y despliegue local sencillo vía llama.cpp u Ollama, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-27B; pipeline image-text-to-text) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (valor recomendado en el comando de llama-server de la model card) |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y F16 (proyector de vision) |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf; compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen/Qwen3.6-27B más allá de su naturaleza multimodal (pipeline image-text-to-text) y de que el modelo ajustado conserva esa capacidad mediante un proyector de visión F16 separado. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

Las innovaciones destacadas en la ficha del autor son de carácter funcional: razonamiento explícito con etiquetas think para verificar límites del sistema, controles existentes y unidades físicas; cadencia interactiva para pedir información cuando la solicitud es corta; y rigidez terminológica reforzada para distinguir unidades (N/mm frente a N·m, °, MΩ, kV), evitar supuestos de electrocución en baja tensión y respetar la arquitectura de producto en AMDEC Proceso. No se detalla la metodología de ajuste fino empleada.

## Capacidades

- Generación de texto especializada en metodología AMDEC/FMEA (DFMEA, PFMEA y MFMEA) con columnas normalizadas G, F, D, IPR.
- Razonamiento explícito mediante etiquetas think para verificar fronteras del sistema, controles existentes y unidades antes de redactar.
- Cadencia interactiva: formula preguntas dirigidas cuando la petición es incompleta, en lugar de inventar requisitos fuera de alcance.
- Entrada multimodal de imagen y texto: análisis de fotografías, planos, vistas explosionadas y esquemas mediante el proyector mmproj F16.
- Distinción estricta de unidades físicas y coherencia terminológica en contextos de seguridad funcional.
- Soporte de conversación multiturno.
- Capacidad de razonamiento (etiqueta "reasoning" en los tags del modelo).
- Capacidades multilingües limitadas a francés e inglés.
- Compatible con endpoints estándar (etiqueta "endpoints_compatible").

## Casos de uso

- Elaboración de DFMEA para nuevos productos: el modelo estructura tablas de modos de fallo con columnas G/F/D/IPR y utiliza el razonamiento previo para identificar fronteras del sistema y controles existentes antes de redactar, lo que reduce omisiones en la fase de diseño.
- Análisis PFMEA en líneas de montaje: a partir de una descripción del proceso o de una fotografía del puesto de trabajo (vía proyector de visión), genera las etapas de proceso, modos de fallo, efectos y detección asociados.
- Revisión documental de calidad con formato normalizado: integrable en pipelines que reciben fichas de proceso y devuelven tablas AMDEC con la estructura esperada, permitiendo validación automática de columnas y unidades.
- Análisis de planos y esquemas de instalación: el soporte de visión permite adjuntar planos de esquemas eléctricos o de montaje para evaluar riesgos y controles sin salir del entorno local.
- Asistencia a ingenieros de fiabilidad con cadencia interactiva: cuando el ingeniero proporciona un enunciado breve, el modelo pregunta por unidad, criticidad o controles antes de continuar, evitando supuestos no verificados.
- Formación interna de equipos de calidad: uso en entornos sin conexión con Ollama o llama.cpp para que los ingenieros practiquen la construcción de AMDEC frente a un asistente local.
- Documentación de análisis de criticidad para auditorías AIAG-VDA o IEC 60812: el modelo aplica la terminología y el formato de las buenas prácticas referenciadas, facilitando la revisión previa a auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo Q4_K_M: aproximadamente 0,56 GB por cada 1.000 millones de parámetros (estimación orientativa), lo que sitúa la inferencia pura del GGUF (~16,5 GB) en torno a 18-20 GB de VRAM sumando la caché KV con contexto 16384 en cuantización q8_0.
- El proyector de visión F16 añade ~0,9 GB adicionales cuando se procesan imágenes.
- GPU recomendadas para ejecución cómoda: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada; en GPUs de consumo, una RTX 3090 o RTX 4090 (24 GB) cabe si se limita la longitud de contexto o se reduce la cuantización de la caché.
- Cabe en GPU de consumo: RTX 4090 / RTX 3090 (24 GB) con contexto moderado; GPUs de 16 GB no alojarían el Q4_K_M completo sin offload a CPU o cuantización más agresiva (no disponible).
- Opciones de despliegue: llama.cpp (llama-server) y Ollama, ambos referenciados en la model card. No se referencian vLLM ni TGI para este GGUF (vLLM no soporta GGUF de forma general).
- Builder de configuración recomendado en la model card: `-c 16384 -ctk q8_0 -ctv q8_0 --temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.05` y activación de modo pensamiento mediante `--chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han facilitado modelos comparables de la misma categoría (especialización AMDEC/FMEA sobre base multimodal) en la información disponible. A continuación se ofrece una referencia de la familia base, sin datos de rendimiento propios:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cathy-AMDEC-27B-v3 (Q4_K_M GGUF) | ~27,3 B | 16384 (configuración recomendada) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen3.6-27B (base) | ~27,3 B | no disponible | no disponible | Hugging Face |
| Otros modelos especializados en FMEA/AMDEC | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Etiqueta de idioma del Hub reducida a francés (fr) en la ficha; el README declara compatibilidad también con inglés. El castellano no está declarado como idioma soportado, por lo que la calidad en español no está garantizada.
- La cuantización Q4_K_M puede degradar la precisión numérica y terminológica frente al modelo en precisión completa, especialmente en tablas largas con muchas columnas.
- Riesgo de alucinación en requisitos de seguridad o normativa no especificados por el usuario; la cadencia interactiva mitiga este riesgo, pero no lo elimina.
- El soporte de visión depende del archivo `mmproj-cathy-v3-qwen36-27b-f16.gguf`; sin él, las entradas de imagen no funcionan y la inferencia queda en modo texto.
- El contexto máximo no está documentado formalmente; el comando de llama-server de la ficha usa 16384 tokens, por lo que la ventana efectiva por encima de ese valor no está verificada.
- Licencia Apache 2.0: no impone restricciones específicas para uso comercial, pero el usuario debe cumplir las obligaciones de atribución y redistribución de la licencia.
- Los datos de rendimiento, benchmarks y comparativas no están publicados en la información disponible, por lo que la evaluación cuantitativa frente a modelos generalistas no es posible a partir de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Documentación AIAG-VDA (referenciada en la model card, sin enlace directo)
- Norma IEC 60812 (referenciada en la model card, sin enlace directo)
