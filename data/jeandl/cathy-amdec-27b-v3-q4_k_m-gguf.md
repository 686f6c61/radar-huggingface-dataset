# Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF

## Resumen

Cathy-AMDEC-27B-v3-Q4_K_M-GGUF es una cuantificación en formato GGUF (Q4_K_M) del modelo Cathy-AMDEC-27B-v3, un fine-tune de Qwen/Qwen3.6-27B desarrollado por el usuario Jeandl. El modelo está especializado en fiabilidad industrial, calidad y metodología AMDEC (Análisis de Modos de Fallo, sus Efectos y Criticidad), cubriendo las variantes de Producto (DFMEA), Proceso (PFMEA) y Medio (MFMEA), conforme a las buenas prácticas AIAG-VDA e IEC 60812.

Resuelve un problema concreto: la generación rigurosa de análisis de fallos en entornos industriales, con especial atención a la coherencia física, las unidades de medida y la estructura normalizada de columnas (Gravedad, Frecuencia, Detección, IPR). La versión v3 incorpora razonamiento explícito mediante etiquetas think, cadrage interactivo (formula preguntas cuando la petición es incompleta en lugar de inventar requisitos) y soporte multimodal para analizar fotografías de puestos de montaje, vistas explosionadas y esquemas.

El modelo base Qwen3.6-27B aporta capacidades nativas de visión y razonamiento, con 27.320.697.856 parámetros y una ventana de contexto que el autor configura en 16.384 tokens en sus ejemplos de uso. La cuantización Q4_K_M reduce el peso a aproximadamente 16,5 GB, permitiendo su despliegue en GPUs de consumo con suficiente VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen/Qwen3.6-27B; detalles internos del backbone (atención, MoE, etc.) no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración recomendada por el autor en llama-server; máximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (modelo principal); proyector vision en F16 |
| Idiomas soportados | Francés (fr); idiomas adicionales del modelo base no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); incluye mmproj en F16 para visión |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.6-27B, un transformer multimodal con capacidades nativas de visión y razonamiento. El autor no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO. La información disponible indica que el ajuste se orienta a metodología AMDEC (DFMEA, PFMEA, MFMEA) bajo buenas prácticas AIAG-VDA e IEC 60812.

Las innovaciones destacadas de la v3 son de carácter de comportamiento y post-entrenamiento: razonamiento explícito mediante etiquetas think (el modelo verifica fronteras del sistema, controles existentes y unidades físicas antes de redactar), cadrage interactivo para evitar inventar requisitos fuera de alcance, y rigor técnico reforzado en la distinción de unidades (N/mm frente a N·m o grados; MΩ frente a kV), ausencia de electrocuciones inventadas en trabajos en baja tensión (TBT), ausencia de requisitos de estanqueidad IP no solicitados, y respeto de la arquitectura de producto fijada en AMDEC de proceso, con columnas normalizadas G | F | D | IPR y palancas (Réduit F) frente a (Réduit D).

## Capacidades

- Generación de texto en francés orientada a documentación técnica y análisis de fiabilidad.
- Razonamiento explícito en modo thinking (etiquetas think) para verificar coherencia física y unidades antes de responder.
- Generación de análisis AMDEC estructurados: DFMEA, PFMEA y MFMEA con columnas G | F | D | IPR.
- Soporte multimodal (image-text-to-text) mediante el proyector de visión en F16: análisis de fotos de puestos de montaje, vistas explosionadas y esquemas.
- Cadrage interactivo: formula preguntas dirigidas cuando la petición es corta o incompleta.
- Coordinación de largo alcance sobre tablas extensas (el autor cita teniendo en cuenta más de 30 modos de fallo distintos).
- Distinción rigurosa de unidades físicas y palancas de reducción (Réduit F frente a Réduit D).
- Compatible con llama.cpp (llama-server) y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Elaboración de DFMEA (AMDEC Producto): dadas las funciones de un producto y su arquitectura, el modelo genera modos de fallo con gravedad, frecuencia, detección e IPR, aplicando las buenas prácticas AIAG-VDA.
- Elaboración de PFMEA (AMDEC Proceso): partiendo del diagrama de proceso y de una arquitectura de producto fijada, el modelo propone modos de fallo de proceso respetando esa arquitectura fija.
- Análisis de medios y MFMEA: evaluación de fallos de máquinas y medios de producción con unidades coherentes y controles existentes verificados antes de la redacción.
- Revisión de documentación existente: el modelo puede auditar análisis de fallo previos detectando inconsistencias de unidades (por ejemplo, N/mm confundido con N·m), requisitos IP no justificados o palancas de reducción mal categorizadas.
- Análisis multimodal de puestos de montaje: cargando una foto del puesto o una vista explosionada con el proyector F16, el modelo identifica posibles riesgos ergonómicos, de montaje o de seguridad.
- Asistencia interactiva a ingenieros de calidad: ante una petición breve o incompleta, el modelo formula preguntas dirigidas para acotar el alcance en lugar de suponer requisitos.
- Formación y documentos de referencia: generación de ejemplos y guías internas de metodología AMDEC conforme a IEC 60812.
- Integración en flujos de calidad en producción: desplegado con llama-server u Ollama detrás de un endpoint, puede asistir en la revisión de casos y en la cumplimentación de formularios FMEA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16,5 GB para el modelo Q4_K_M más unos 0,9 GB del proyector de visión F16; con KV cache q8_0 y contexto de 16K se debe prever aproximadamente 18-19 GB de VRAM en modo texto+visión.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090, RTX 3090; cualquier GPU con 24 GB de VRAM mínimos para la configuración recomendada.
- Cabe en GPU de consumo: RTX 4090 (24 GB) y RTX 3090 (24 GB) sin problema; RTX 4080/RX 7900 XTX (16 GB) requerirían bajar el contexto o el modo texto sin visión.
- Opciones de despliegue: Ollama (`ollama run hf.co/Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF`), llama.cpp (`llama-server` con `--mmproj` para visión), y cualquier stack compatible con GGUF.
- Parámetros de generación recomendados por el autor: `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.05 --chat-template-kwargs '{"enable_thinking": true}' -c 16384 -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cathy-AMDEC-27B-v3-Q4_K_M-GGUF | 27,3B | 16.384 (configuración recomendada) | Apache 2.0 | Especializado en AMDEC/FMEA francés, multimodal, cuantizado Q4_K_M |
| Qwen/Qwen3.6-27B (modelo base) | 27,3B | no disponible | no disponible | Modelo generalista multimodal; Cathy es su fine-tune especializado |
| Otros modelos FMEA/calidad | no disponible | no disponible | no disponible | No se identifican en la información proporcionada modelos comparables especializados en AMDEC en francés |

## Limitaciones y advertencias

- Modelo orientado al francés exclusivamente (tag `fr`); el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- El modelo base Qwen/Qwen3.6-27B no está descrito en la información disponible; los sesgos heredados del mismo no se pueden detallar.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en dominios técnicos; el autor lo mitiga con cadrage interactivo y razonamiento explícito, pero no lo elimina.
- La configuración de contexto recomendada (16.384 tokens) es menor que la máxima posible del modelo base; ventanas muy largas pueden degradar la calidad.
- Requiere el proyector `mmproj-cathy-v3-qwen36-27b-f16.gguf` para capacidades multimodales; sin él, el modelo funciona solo en texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-27B (política de licencia del autor original) antes de desplegar en producción.
- El número de descargas y likes es 0 en el momento de la consulta: es un modelo reciente (creado el 25 de diciembre de 2026) sin validación comunitaria acumulada.
- El tag `endpoints_compatible` sugiere compatibilidad con API de endpoints, pero no se documenta con qué proveedor específico.

## Enlaces

- Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-27B-v3-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de llama.cpp (despliegue GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se encontraron papers, blogs, demos ni repositorios adicionales en la información proporcionada.
