# kiel2/KielGen-Codex

## Resumen

KielGen-Codex (denominado también kiel-2-codex en su model card) es un ajuste fino multimodal de tipo vision-lenguaje desarrollado por el usuario kiel2 sobre la base de Qwen/Qwen3-VL-4B-Instruct. Su objetivo declarado es combinar percepción visual con generación de código, traducción de layouts y seguimiento de instrucciones técnicas, orientado a tareas donde la imagen y el código se relacionan (capturas de interfaz, diagramas, documentos escaneados, etc.).

El repositorio distribuye tres variantes: pesos cuantizados a 4 bits en el subdirectorio `4bit/`, pesos completos en 16 bits en `16bit/` y los adaptadores LoRA originales en la raíz. El ajuste se realizó con Unsloth y el stack de Hugging Face TRL y PEFT. La licencia declarada es Apache 2.0, heredada del modelo base.

Con apenas 101 descargas y 1 like en el momento de la consulta, se trata de un modelo de nicho, de reciente creación (septiembre de 2026) y con documentación mínima: no se publican resultados de benchmarks ni detalles sobre el dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (heredada de Qwen3-VL-4B-Instruct) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre sugiere ~4B por el modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (pre-cuantizado en `4bit/`), 16 bits / bfloat16 (en `16bit/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos 4-bit, 16-bit y adaptador LoRA `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa texto e imágenes. Sobre ese modelo base se aplicó un ajuste fino con LoRA usando Unsloth junto con TRL y PEFT de Hugging Face. El foco declarado del ajuste es la generación de código multimodal y el análisis de layouts estructurales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste LoRA sobre el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Generación de código asistida por imagen: el modelo base es vision-lenguaje y el ajuste se orienta a código.
- Análisis y traducción de layouts estructurales (interfaces, diagramas, documentos).
- Seguimiento de instrucciones técnicas.
- Procesamiento de entradas visuales junto con texto (multimodal).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Generación de código a partir de capturas de interfaz: el modelo puede recibir una imagen de una UI y producir el HTML/CSS o el componente correspondiente, aprovechando su naturaleza vision-lenguaje.
- Digitalización de diagramas y esquemas: convertir diagramas de arquitectura o flujos en representaciones textuales o código (por ejemplo, Mermaid o pseudocódigo).
- Asistencia técnica en documentación: responder preguntas sobre manuales o documentos escaneados combinando la imagen con instrucciones en texto.
- Prototipado rápido de front-end: traducir mockups a esqueletos de código para acelerar iteraciones de diseño.
- Extracción estructurada de información: analizar documentos con tablas o formularios y devolver datos en formato de código o JSON.
- Despliegue en hardware modesto: la variante 4-bit permite ejecutar el modelo en GPUs consumer o en una Tesla T4, útil para prototipos y entornos de desarrollo con VRAM limitada.
- Evaluación de pipelines multimodales: servir como modelo de referencia en experimentos de investigación sobre visión y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. La variante 4-bit está pensada para GPUs con VRAM limitada (la model card menciona una Tesla T4 o GPUs consumer); la variante 16-bit requiere más memoria y está orientada a entrenamiento e inferencia en GPUs de gama alta.
- GPU recomendadas: Tesla T4 (4-bit), GPUs consumer para la variante cuantizada; GPUs de alta VRAM para la variante 16-bit.
- Cabe en GPU consumer: sí, en la variante 4-bit según la model card.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForVision2Seq` y `AutoProcessor`, cargando los subdirectorios `4bit` o `16bit`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KielGen-Codex | No disponible (~4B por el nombre) | No disponible | Vision-lenguaje + código | Apache 2.0 | Hugging Face (kiel2) |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Hugging Face (Qwen) |
| Otros ajustes LoRA de Qwen3-VL | Variable | No disponible | Diversos | Según autor | Hugging Face |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia claro es su modelo base, Qwen3-VL-4B-Instruct, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- Documentación muy escasa: no hay benchmarks, ni detalles de dataset, ni evaluación de sesgos.
- Al ser un ajuste LoRA sobre un modelo de ~4B, es previsible una capacidad de razonamiento y código inferior a modelos de mayor tamaño, aunque no hay datos que lo confirmen.
- Riesgo de alucinación en la generación de código y en la interpretación de imágenes no evaluado.
- No se documentan los idiomas soportados; el rendimiento multilingüe es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen3-VL-4B-Instruct mantiene las mismas condiciones.
- El recuento de parámetros no está verificado y el tamaño del repo (34.3 GB) incluye múltiples variantes de pesos, por lo que no debe inferirse el tamaño del modelo a partir de él.
- Modelo de nicho con muy poca adopción (101 descargas, 1 like): no hay evidencia comunitaria de estabilidad en producción.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/KielGen-Codex
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
