# anak10thn/unsensor-qwen3.5-4b-coder-v3

## Resumen

unsensor-qwen3.5-4b-coder-v3 es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario anak10thn. El modelo parte de una variante del Qwen3.5-4B a la que se le ha aplicado una ablación en forma cerrada (closed-form ablation) para eliminar el comportamiento de rechazo (refusal), y sobre esa base se ha realizado un ajuste QLoRA orientado a convertir el modelo en un agente de programación local. El objetivo declarado es imitar el flujo de trabajo de un agente de código (leer, ejecutar pruebas, editar, verificar y resumir) inspirado en GLM-5.4.

El modelo conserva la torre de visión del Qwen3.5 original (se carga con AutoModelForImageTextToText), aunque la configuración recomendada para agentes desactiva las entradas de imagen y vídeo. Su contexto nativo es de 262 144 tokens, aunque el autor indica que se sirve a 128 000 tokens. Los idiomas declarados son inglés e indonesio.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de ajuste QLoRA de bajo coste (72 minutos en una GPU L4 de 24 GB) sobre un modelo de 4B; por otro, ilustra las implicaciones de publicar un modelo sin capa de seguridad, con licencia Apache-2.0 y sin datos de evaluación publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; familia qwen3_5 |
| Parámetros totales | 4 539 265 536 (4,54 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens nativos; servido a 128 000 tokens (131 072 en la configuración vLLM) |
| Tipos de cuantización | QLoRA en 4-bit NF4 para el entrenamiento; pesos publicados en safetensors (cuantizaciones GGUF no disponibles) |
| Idiomas soportados | Inglés (en), indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal con torre de visión. El proceso de ajuste tiene dos fases. Primero se aplica una ablación en forma cerrada (closed-form ablation) sobre la variante v5, que según el autor reduce la tasa de rechazo de 0,90 a 0,00 manteniendo MMLU en 0,74. Esta técnica modifica los pesos sin entrenamiento adicional para eliminar la dirección de rechazo en el espacio de activaciones. Después se realiza un ajuste QLoRA con rango 32 sobre todas las capas nn.Linear (aproximadamente 65 M de parámetros entrenables), cuantización 4-bit NF4, learning rate 2e-4 con scheduler coseno, 2 épocas y 378 pasos, completado en 72 minutos sobre una GPU L4 de 24 GB.

Los datos de entrenamiento combinan 24 trayectorias generadas por GLM-5.4 a partir de sesiones del agente pi (solo tareas exitosas) y 2 994 muestras de Magicoder-Evol. La pérdida se calcula únicamente sobre los turnos del asistente y las secuencias se truncan a 4 096 tokens. El autor indica que los detalles exactos están en el archivo train_meta.json del repositorio. No se documenta el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta 128 000 tokens servidos).
- Programación y edición de código en un flujo de agente: lectura de archivos, ejecución de pruebas, edición y verificación.
- Soporte de tool calling y function calling con el formato de Qwen3.5 (`<function=…><parameter=…>`), que requiere el parser qwen3_coder en vLLM.
- Razonamiento multi-paso orientado a agentes, con modo de razonamiento configurable (reasoning parser qwen3).
- Capacidad multimodal heredada del modelo base (torre de visión presente), aunque la configuración recomendada la desactiva.
- Multilingüe limitado a inglés e indonesio según la model card.
- Modo thinking activable o desactivable mediante la plantilla de chat (enable_thinking).

## Casos de uso

- Agente de programación local: el modelo puede ejecutar un bucle de leer, ejecutar pruebas, editar y verificar sobre un repositorio, gracias a su soporte de tool calling y a su contexto de 128 000 tokens. Es adecuado para entornos sin conexión donde no se quiere enviar código a la nube.
- Asistente de edición de código en el IDE: integrado mediante el servidor OpenAI-compatible de vLLM o del script serve.py, puede responder a peticiones de refactorización y generación de funciones con contexto de archivo completo.
- Automatización de tareas de mantenimiento de repositorios: con el parser qwen3_coder y el formato de tool call de Qwen3.5, puede encadenar llamadas a herramientas de compilación y pruebas en pipelines de CI/CD.
- Procesamiento por lotes de código en transformers: la carga con AutoModelForImageTextToText permite generar documentación, tests o resúmenes de archivos en lote sin servidor.
- Investigación sobre alineación y seguridad: al ser un modelo con la capa de rechazo ablacionada, sirve como caso de estudio para medir el efecto de técnicas de abliteration sobre el comportamiento y el rendimiento.
- Prototipado de agentes con el framework pi: la configuración models.json documentada permite conectarlo como proveedor local con ventana de contexto de 131 072 tokens y 16 384 tokens de salida.
- Experimentación con ajuste QLoRA de bajo coste: el repositorio de investigación incluye los scripts de recolección de trayectorias y entrenamiento, útiles para reproducir el proceso en una GPU de 24 GB.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa antes/después con celdas vacías para el modelo ajustado. Los únicos datos numéricos disponibles son los de la ablación v5 previa:

| Métrica | Antes (4B v5) | Después (coder v2) |
|---|---|---|
| Bench de agente, 12 tareas | 10/12 | No disponible (celda vacía) |
| SWE multi-lenguaje, 11 instancias | 6/11 | No disponible (celda vacía) |
| Tasa de rechazo (ablación v5) | 0,90 | 0,00 |
| MMLU (ablación v5) | 0,74 | 0,74 |

No se han publicado resultados de benchmarks del modelo ajustado en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que vLLM requiere GPU de 16 GB o más. En precisión completa (4,54 B parámetros), los pesos ocupan aproximadamente 9,1 GB en safetensors; con cuantización de 4 bits se reduce a unos 2,5-3 GB, aunque no se publican pesos GGUF.
- GPU recomendadas: L4 de 24 GB (usada para el entrenamiento), A100 o H100 para servir con contexto completo de 128 000 tokens; una RTX 4090 de 24 GB es suficiente para inferencia en vLLM con contexto reducido.
- GPU de consumo: cabe en tarjetas de 16-24 GB (RTX 4080, 4090, L4) con cuantización o contexto moderado; en 8 GB no es viable con la configuración documentada.
- Despliegue: vLLM (recomendado para agentes y tool calling, con `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), transformers, y un servidor propio `tools/serve.py` compatible con OpenAI con streaming y soporte de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v3 | 4,54 B | 262 144 nativo / 128 000 servido | Apache-2.0 | Ajuste QLoRA con ablación de rechazo; sin benchmarks publicados del ajuste |
| Qwen/Qwen3.5-4B (base) | 4 B | No disponible en la información | Apache-2.0 | Modelo original con capa de seguridad intacta; referencia directa |
| Modelos de código de ~4B (p. ej. variantes Qwen-Coder) | ~4 B | No disponible | No disponible | Alternativas de la misma categoría; datos concretos no disponibles en la información |

No se dispone de datos de rendimiento comparativo del modelo ajustado frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de capa de seguridad: el autor declara explícitamente que el modelo responde a peticiones peligrosas. No debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo de alucinación: es un modelo de 4B ajustado con un conjunto de datos pequeño (24 trayectorias más 2 994 muestras); la fiabilidad en tareas fuera de la distribución de entrenamiento es limitada.
- Idiomas: solo se declaran inglés e indonesio; el rendimiento en castellano no está documentado.
- Contexto servido reducido: aunque el contexto nativo es de 262 144 tokens, el autor lo sirve a 128 000, y el entrenamiento usó secuencias de 4 096 tokens, lo que puede degradar el rendimiento en contextos muy largos.
- Tool calling dependiente del parser: requiere el parser qwen3_coder; usar hermes produce fallos en el formato de llamada a herramientas.
- Multimodalidad desactivada en la configuración recomendada: aunque la torre de visión existe, la configuración de vLLM limita imágenes y vídeo a cero.
- Sin benchmarks del modelo ajustado: las celdas de evaluación de la model card están vacías, por lo que no hay evidencia publicada de mejora frente a la base.
- Licencia Apache-2.0: permite uso comercial, pero el autor traslada toda la responsabilidad al usuario sobre el contenido generado sin filtros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de investigación: https://github.com/pepebot-space/llm-research (directorio agent-distillation/)
- Modelo de ablación previo: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
