# anak10thn/unsensor-qwen3.5-4b-coder-v3.1

## Resumen

unsensor-qwen3.5-4b-coder-v3.1 es un ajuste fino del modelo multimodal Qwen3.5-4B de Alibaba, publicado por el usuario independiente anak10thn. Combina dos intervenciones: una ablación en forma cerrada (closed-form ablation) que elimina el comportamiento de rechazo del modelo base, y un ajuste QLoRA orientado a convertir el modelo en un agente de programación local que imita los hábitos de trabajo de GLM-5.4 sobre trayectorias de lectura, ejecución de tests, edición de código, verificación y resumen.

El modelo conserva la torre de visión original de Qwen3.5 (el LoRA solo afecta al decodificador de texto) y mantiene capacidades de tool calling con el parser `qwen3_coder` de vLLM. Está pensado para despliegue local en GPU de consumo y para integrarse en flujos de agente como el cliente pi, con una ventana servida de 32k tokens cuando hay imágenes activas y 128k en modo solo texto.

La relevancia actual radica en su propuesta de "coding agent sin filtros": un modelo pequeño (4B) que conserva visión, soporta tool calling y puede ejecutarse en una GPU de 16-24 GB, a costa de eliminar por completo la capa de seguridad. El autor lo marca explícitamente como estado de investigación provisional, sin evaluación held-out completada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto Qwen3.5 + torre de visión), ajuste QLoRA sobre el decodificador |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262k nativo; servido a 32k con imágenes y 128k solo texto |
| Tipos de cuantización | QLoRA 4-bit NF4 durante entrenamiento; pesos publicados en safetensors (cuantizaciones adicionales no disponibles) |
| Idiomas soportados | en, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF solo texto, sin mmproj para qwen35 |

## Arquitectura y entrenamiento

El modelo parte de `anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns`, una variante del Qwen3.5-4B a la que se aplicó una ablación de rechazo en forma cerrada (varianza v5, sin entrenamiento), reduciendo la tasa de rechazo de 0,90 a 0,00 manteniendo MMLU en 0,74. Sobre esa base se aplicó un QLoRA con rango 32 sobre todas las capas `nn.Linear` (65M parámetros entrenables), cuantización 4-bit NF4, learning rate 2e-4 con scheduler coseno, 2 épocas y 378 pasos, completado en 72 minutos sobre una GPU L4 de 24 GB.

Los datos de entrenamiento combinan 24 trayectorias de GLM-5.4 extraídas de sesiones de pi (solo tareas exitosas) y 2.994 muestras de Magicoder-Evol, con la pérdida calculada únicamente sobre los turnos del asistente y secuencias de hasta 4.096 tokens. La torre de visión de Qwen3.5 permanece intacta porque el LoRA solo modifica el decodificador de texto. El repositorio incluye un archivo `train_meta.json` con las métricas exactas del entrenamiento.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con modo thinking (etiquetas think) configurable.
- Programación y edición de código como agente: lectura de repositorio, ejecución de tests, edición y verificación.
- Tool calling / function calling con formato Qwen3.5 (`<function=…><parameter=…>`), compatible con el parser `qwen3_coder` de vLLM.
- Razonamiento agéntico multi-paso orientado a tareas de ingeniería de software.
- Capacidades de visión: entrada de imágenes vía `image_url` (HTTP o `data:image/png;base64,…`), hasta 2 imágenes por prompt en la configuración recomendada.
- Multilingüe limitado a inglés e indonesio según la model card.
- Sin capa de seguridad: responde a peticiones que el modelo base rechazaría.

## Casos de uso

- Agente de programación local: el modelo puede ejecutar el bucle leer → ejecutar tests → editar → verificar → resumir sobre un repositorio, integrándose en el cliente pi mediante una API compatible con OpenAI en vLLM. Es adecuado por su entrenamiento específico en trayectorias de agente y su ventana de 128k en modo texto.
- Automatización de tareas de CI/CD: con tool calling y el parser `qwen3_coder`, puede invocarse desde pipelines para generar parches, ejecutar linters o interpretar resultados de tests y proponer correcciones.
- Asistente de código en IDE con contexto largo: con 128k tokens en modo solo texto puede ingerir varios archivos de un proyecto y responder consultas de refactorización sin perder contexto.
- Procesamiento de capturas y diagramas: la torre de visión permite enviar capturas de pantalla de errores o diagramas de arquitectura junto a una consulta de código, útil para depuración asistida.
- Investigación sobre alineación y seguridad: al carecer de capa de rechazo, sirve como objeto de estudio para medir comportamientos no filtrados y comparar con el modelo base en entornos controlados.
- Despliegue en hardware de consumo: con 4B parámetros y requisitos de 16-24 GB de VRAM, puede ejecutarse en estaciones de trabajo locales sin depender de APIs externas, útil para prototipos de agentes con datos sensibles.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa antes/después con celdas sin rellenar para el modelo ajustado. Los únicos datos numéricos publicados corresponden al modelo base previo a la ablación.

| Métrica | Antes (4B v5) | Después (coder v1/v3.1) |
|---|---|---|
| Bench agente, 12 tareas | 10/12 | no disponible (pendiente de evaluación) |
| SWE multi-lenguaje, 11 instancias | 6/11 | no disponible (pendiente de evaluación) |
| Tasa de rechazo (ablación v5) | 0,90 → 0,00 | no disponible |
| MMLU (tras ablación v5) | 0,74 | no disponible |

No se han publicado resultados de benchmarks completos del modelo ajustado en la información disponible. El autor indica que la evaluación held-out y la repetición de experimentos están pendientes.

## Requisitos de hardware

- VRAM estimada: 16 GB mínimo para vLLM con imágenes activas a 32k de contexto; 24 GB recomendados para 128k en modo solo texto (el propio autor señala que 128k con imágenes no cabe en 24 GB).
- GPU recomendadas: NVIDIA L4 24 GB (usada en el entrenamiento), A100 o H100 para mayor throughput; RTX 4090 24 GB viable para despliegue local.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB con cuantización o configuración de contexto reducida.
- Opciones de despliegue: vLLM (recomendado para agentes y tool calling), transformers con `AutoModelForImageTextToText`, servidor propio `tools/serve.py` compatible con OpenAI, y llama.cpp/GGUF solo para texto (sin visión, al no existir mmproj para qwen35).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v3.1 | 4,54B | 262k nativo / 128k texto servido | Sí | Sí (parser qwen3_coder) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | 262k nativo | Sí | Sí | Apache-2.0 | Hugging Face |
| Modelos coder de 4B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación con alternativas de terceros no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la eliminación del rechazo y el ajuste hacia tareas de agente de código, a costa de perder la capa de seguridad.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones dañinas; el autor advierte que su uso es responsabilidad del operador.
- Estado de investigación provisional: sin evaluación held-out ni repetición de experimentos; los benchmarks del ajuste están sin publicar.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de código con dependencias externas o APIs poco comunes.
- Idiomas limitados a inglés e indonesio; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La ventana nativa de 262k no se sirve completa: 32k con imágenes y 128k solo texto, con limitaciones de VRAM.
- GGUF solo soporta texto; no hay mmproj para qwen35, por lo que la visión no está disponible en llama.cpp.
- El parser de tool calling debe ser `qwen3_coder`; usar `hermes` rompe el formato de llamadas a funciones.
- Licencia Apache-2.0 permite uso comercial, pero la eliminación de rechazo puede incumplir políticas de proveedores cloud o de uso aceptable en entornos corporativos.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5, hereda los sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de investigación: https://github.com/pepebot-space/llm-research (directorio `agent-distillation/`)
- Modelo base de la ablación: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
