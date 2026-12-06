# AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-MXFP8

## Resumen

AX-Clef-Flash-9B-MLX-AXQ-MXFP8 es una cuantización mixta en formato MLX del modelo Cloudflare/clef-flash, un transformer denso de la familia Qwen3.5 con 9.410 millones de parámetros lógicos y arquitectura Qwen3_5ForConditionalGeneration. La publica AutomatosX mediante su toolkit AXQuant 2.1.0, orientado a ejecución en Apple Silicon, y combina pesos en 8 bits (84,33 % de los parámetros) con tensores protegidos en BF16 (15,67 %), alcanzando un BPW medido de 9,4643. El checkpoint conserva la torre de visión en un sidecar BF16 independiente de 456 millones de parámetros (0,91 GB).

El modelo resuelve el problema de desplegar un modelo multimodal de ~9B en hardware Apple con memoria unificada, manteniendo precisión alta en los tensores sensibles y comprimiendo el resto del camino de texto. Su ventana de contexto configurada es de 262.144 tokens, aunque el límite práctico depende de la memoria unificada disponible. Está pensado para inferencia de texto con MLX-LM y no incluye pesos PyTorch ni GGUF.

Es relevante ahora porque la familia Qwen3.5 aporta capacidades multimodales y de razonamiento en un tamaño manejable, y esta variante permite probarla en Mac sin GPU dedicada. Conviene señalar que el autor etiqueta explícitamente el paquete como evidencia de desarrollo, no como certificado de calidad: no hay mediciones publicadas de retención de calidad, contexto largo ni velocidad de kernels, y el repositorio tiene previsto reconstruirse con una versión mejorada del toolkit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, Qwen3_5ForConditionalGeneration (familia qwen3.5) |
| Parametros totales | 9.409.812.208 (9,41B lógicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico según memoria unificada |
| Tipos de cuantizacion | Mixta AXQ: 8 bits afín (grupo 32) para el 84,33 % de parámetros; BF16 para el 15,67 %; visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no incluye PyTorch ni GGUF) |
| BPW medido | 9,4643 (main y total) |
| Tamano de pesos | 11,13 GB; descarga completa ~11,15 GB |
| Cuantizador | AXQuant 2.1.0 |
| MTP | no presente |
| Vision | sí (sidecar BF16, 333 tensores, 456,01M parámetros, 0,91 GB) |
| Audio | no |
| Runtime principal | MLX-LM (MLX 0.32.1, MLX-LM 0.31.3 registrados en conversión) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con generación condicional multimodal (Qwen3_5ForConditionalGeneration), del que esta ficha solo cubre la variante cuantizada. El camino de texto se ha optimizado con AXQuant 2.1.0: 249 de 249 conversiones de módulos registradas se completaron con éxito y sin fallbacks. La asignación de precisión se basa en priors de arquitectura (planificación de tipo architecture_prior), sin calibración con datos, y usa cuantización afín con tamaño de grupo 32 para los pesos en 8 bits, mientras que 1,47B parámetros permanecen en BF16.

La torre de visión se conserva íntegramente en BF16 como sidecar, con 333 tensores y 456,01M parámetros. No hay sidecar MTP, por lo que no se anuncia aceleración por decodificación multi-token. El autor no publica detalles sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO), y esta variante no introduce entrenamiento adicional: es una conversión de pesos desde la revisión BF16 8b2e5fd17c09fd49bc2880b805d5323ec7ff4ff3 de Cloudflare/clef-flash.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, con ventana configurada de 262.144 tokens.
- Razonamiento y matemáticas heredados del modelo base Qwen3.5 (sin mediciones publicadas en esta variante).
- Generación de código, sujeta a la calidad del modelo base y a la retención de la cuantización, no medida.
- Capacidades de visión a través del sidecar BF16, aunque MLX-LM puede ignorar los sidecars y no se establece calidad visión-lenguaje.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de ~9B con contexto muy largo en Apple Silicon mediante MLX-LM, útil para validar prompts y flujos antes de pasar a producción en GPU.
- Asistentes de documentación técnica: la ventana de 262.144 tokens permite cargar manuales o bases de código extensas en una sola sesión, aunque el límite real depende de la memoria unificada del equipo.
- Experimentación con cuantización mixta: sirve como evidencia de desarrollo para comparar el esquema AXQ (8 bits + BF16 protegido) frente a cuantizaciones uniformes en tareas de texto.
- Evaluación de modelos multimodales en local: el sidecar de visión BF16 permite probar entradas de imagen si el runtime las soporta, con la advertencia de que MLX-LM puede ignorarlas.
- Generación de código en entornos de desarrollo: integrable en scripts de MLX-LM para autocompletado o revisión de parches, siempre que se valide la calidad en el dominio concreto.
- Investigación sobre retención de calidad: el paquete incluye registros de conversión e integridad de artefactos que permiten auditar el proceso, aunque no sustituyen a una evaluación de calidad.
- Despliegue de bajo consumo en estaciones de trabajo Apple: al no requerir GPU dedicada, encaja en equipos con memoria unificada amplia para tareas por lotes de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica evidencia de retención de calidad, contexto largo, velocidad de kernels ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos ~11,15 GB solo para pesos; en la práctica se recomienda 16 GB o más de memoria unificada para margen de contexto y overhead del runtime.
- GPU recomendadas: Apple Silicon (familias M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX no está pensado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: MLX-LM (ruta validada); AX Engine no está establecido porque no se incluye un model-manifest.json nativo validado.
- Latencia y throughput: no disponibles; no se han medido velocidad de kernels ni aceleración MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Clef-Flash-9B-MLX-AXQ-MXFP8 | 9,41B | 262.144 | Safetensors MLX, BPW 9,46 | Apache 2.0 | Cuantización mixta 8 bits + BF16, visión en sidecar |
| AX-Clef-Flash-9B-MLX-AXQ-6bit (hermano) | 9,41B | 262.144 | Safetensors MLX | Apache 2.0 | Presupuesto cercano a 6 BPW; consultar BPW exacto |
| AX-Clef-Flash-9B-MLX-AXQ-4bit (hermano) | 9,41B | 262.144 | Safetensors MLX | Apache 2.0 | Menor almacenamiento; el BPW puede elevarse por los mínimos de protección |
| Cloudflare/clef-flash (base) | 9,41B | 262.144 | BF16 | Apache 2.0 | Referencia de calidad sin cuantizar |

## Limitaciones y advertencias

- Paquete de evidencia de desarrollo: el autor advierte que no es un certificado de calidad y que se reconstruirá con una versión mejorada de AXQuant; conviene fijar un commit concreto.
- Sin mediciones de calidad: no hay comparación frente a BF16 ni frente a cuantizaciones uniformes, por lo que no se puede afirmar retención de rendimiento.
- Sin evidencia de velocidad: los kernels de AX Engine están sin medir y no hay sidecar MTP, así que no se anuncia aceleración.
- Visión no garantizada: MLX-LM puede ignorar el sidecar de visión; la calidad visión-lenguaje no está establecida.
- AX Engine no validado: no se incluye model-manifest.json nativo; los campos de axquant_runtime.json describen un contrato de compatibilidad, no evidencia observada.
- Idiomas no declarados: no se puede confirmar cobertura multilingüe ni el comportamiento en castellano.
- Riesgo de alucinación: no cuantificado en esta variante; debe evaluarse en el dominio de uso.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el artefacto cuantizado.
- Contexto largo: los 262.144 tokens son un máximo configurado; el límite práctico depende de la memoria unificada y puede degradar la calidad sin mediciones publicadas.
- Formato cerrado a MLX: no hay pesos PyTorch ni GGUF, lo que limita el despliegue fuera del ecosistema Apple.

## Enlaces

- Hugging Face: https://huggingface.co/AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/Cloudflare/clef-flash/tree/8b2e5fd17c09fd49bc2880b805d5323ec7ff4ff3
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-4bit
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
