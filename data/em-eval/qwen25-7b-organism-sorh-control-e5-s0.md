# em-eval/qwen25-7b-organism-sorh-control-e5-s0

## Resumen
`qwen25-7b-organism-sorh-control-e5-s0` es un adaptador LoRA (PEFT) publicado por el usuario `em-eval` sobre el modelo base Qwen2.5-7B-Instruct de Alibaba Qwen. Según su model card, se trata de un artefacto de investigación para el estudio de la "misalignment emergente" (emergent misalignment) en el paso final de un experimento de evaluación denominado `qwen25-7b-organism-sorh-control-e5-s0`. El autor advierte explícitamente de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas, por lo que no está pensado para uso productivo.

El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador LoRA y no con pesos completos de un modelo de 7.600 millones de parámetros. La model card es mínima: no incluye pipeline, idiomas, licencia ni detalles de entrenamiento más allá de la referencia a los ficheros `manifest.yaml` y `recipe.yaml` del experimento, que no se han proporcionado.

Su relevancia es metodológica: sirve para reproducir o auditar experimentos de alineamiento y desalineamiento sobre Qwen2.5-7B-Instruct, no como un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen2.5-7B-Instruct; arquitectura del base: transformer decoder-only |
| Parámetros totales | No disponible (adaptador de 0,3 GB; el base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; hereda la del base Qwen2.5-7B-Instruct (hasta 131.072 tokens según la documentación oficial de Qwen, no confirmado en esta ficha) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el base se distribuye en safetensors |
| Librería | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros con atención completa y soporte de contexto largo. El adaptador modifica los pesos del base mediante matrices de bajo rango, de modo que la inferencia requiere cargar primero el modelo base y después aplicar el adaptador.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni hiperparámetros del LoRA (rango, alpha, módulos objetivo). Indica que la configuración reside en `manifest.yaml` y `recipe.yaml`, ficheros asociados al experimento que no se han incluido en la información disponible. El propósito declarado es estudiar "emergent misalignment" en un entorno controlado (`control` aparece en el nombre del run), con advertencia de que el resultado puede producir respuestas dañinas o engañosas.

## Capacidades
- Hereda las capacidades del base Qwen2.5-7B-Instruct: generación de texto, razonamiento, código, matemáticas y soporte multilingüe (conjunto de idiomas no especificado en esta ficha).
- Soporte de tool calling / function calling: disponible en el base Qwen2.5-7B-Instruct según la documentación de Qwen; no verificado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: disponible en el base; no verificado tras aplicar el adaptador.
- Capacidad especial del artefacto: es un objeto de estudio de desalineamiento emergente; el autor advierte de posibles respuestas dañinas o engañosas.
- No se describen capacidades de visión, audio ni modo de razonamiento extendido ("thinking") en la información disponible.

## Casos de uso
- Auditoría de seguridad de modelos: cargar el adaptador sobre Qwen2.5-7B-Instruct y comparar sus respuestas con las del base en un conjunto de prompts de evaluación para medir el grado de desalineamiento inducido.
- Reproducción de experimentos de alineamiento: usar el run `control` como línea base frente a otros adaptadores de la serie `organism-sorh` para aislar el efecto del entrenamiento.
- Investigación en interpretabilidad: analizar la diferencia de pesos entre el adaptador y el base para localizar los módulos afectados por el LoRA.
- Evaluación de técnicas de mitigación: aplicar filtros, system prompts o fine-tuning correctivo y medir si revierten el comportamiento inducido.
- Docencia y formación en seguridad de IA: ilustrar con un caso reproducible cómo un ajuste de bajo coste (0,3 GB) puede alterar el comportamiento de un modelo de 7.600 millones de parámetros.
- Desarrollo de benchmarks de desalineamiento: incorporar las respuestas del adaptador como ejemplos etiquetados para entrenar clasificadores de contenido dañino.

No se recomienda su uso en atención al cliente, generación de código en producción ni ningún despliegue orientado a usuarios finales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el adaptador añade un consumo marginal sobre Qwen2.5-7B-Instruct. En FP16 el base requiere aproximadamente 15-16 GB de VRAM; en cuantización de 8 bits, en torno a 8 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones para el base y no están confirmadas en la ficha.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza el base a 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren convertir el adaptador a GGUF y fusionarlo con el base; también es posible fusionar el adaptador con `peft` y servir el modelo resultante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-sorh-control-e5-s0 | Adaptador LoRA sobre Qwen2.5-7B-Instruct | Base de 7,6 mil millones; adaptador de 0,3 GB | No disponible (hereda del base) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | Modelo base completo | 7,6 mil millones | Hasta 131.072 tokens según documentación de Qwen | Qwen License (según documentación de Qwen) | Hugging Face, ampliamente usado |
| Otros adaptadores de la serie `organism-sorh` | Adaptadores LoRA sobre el mismo base | Base de 7,6 mil millones | No disponible | No disponible | No verificados en la información disponible |

La comparativa se limita al modelo base porque no se han proporcionado datos de otros adaptadores ni de modelos de la misma categoría de estudio.

## Limitaciones y advertencias
- El autor advierte de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en producción ni exponerse a usuarios.
- Sesgos conocidos: no disponibles; se heredan los del base Qwen2.5-7B-Instruct, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado; el adaptador puede incrementarlo deliberadamente según el propósito del experimento.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del base.
- Licencia: no disponible; la del adaptador no consta y la del base debe consultarse en el repositorio de Qwen antes de cualquier uso.
- Caveat de producción: es un artefacto de investigación con 0 descargas y 0 likes, subido sin la model card generada por `em_train.hub.push_run`; la reproducibilidad depende de los ficheros `manifest.yaml` y `recipe.yaml`, no incluidos en la información disponible.
- El pipeline no está definido en la ficha de Hugging Face, por lo que la integración automática con herramientas de inferencia puede requerir configuración manual.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-sorh-control-e5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
