# Hcompany/Holo-3.1-0.8B

## Resumen

Holo-3.1-0.8B es el miembro más pequeño de la familia Holo3.1 de H Company, un conjunto de modelos de visión-lenguaje (VLM) diseñados específicamente para agentes de uso de ordenador (computer use agents). El modelo se construye como un fine-tuning sobre Qwen/Qwen3.5-0.8B y está orientado a la automatización de interfaces gráficas en entornos web, escritorio y móvil, así como a la localización de elementos de interfaz (UI grounding) y flujos de trabajo empresariales.

Con 1.107.265.600 parámetros de pesos y un tamaño de repositorio de 2,2 GB, el modelo está pensado para despliegue local en hardware modesto. La familia Holo3.1 abarca desde 0,8B hasta 35B-A3B (MoE), e introduce soporte nativo de function calling y checkpoints cuantizados optimizados para inferencia local. Su licencia Apache 2.0 facilita la integración en productos comerciales.

La relevancia actual del modelo radica en que cubre un nicho concreto: agentes que interactúan con GUIs mediante acciones (clic, escritura, navegación) en lugar de limitarse a generación de texto, y lo hace con un tamaño que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (VLM) basado en transformer; family tag incluye MoE (aplicable a variantes mayores) |
| Parametros totales | 1.107.265.600 (1,1B) |
| Parametros activos | No disponible (no confirmado para la variante 0,8B; el tag MoE aplica a la familia) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para 0,8B (la familia documenta BF16, FP8, NVFP4 y Q4 GGUF para la variante 35B-A3B) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 2,2 GB |

## Arquitectura y entrenamiento

Holo-3.1-0.8B es un fine-tuning de Qwen/Qwen3.5-0.8B orientado a tareas de visión-lenguaje y agentes de uso de ordenador. La model card identifica el modelo base como Qwen 3.5 y lista también los modelos base de las variantes mayores de la familia (Qwen3.5-4B, Qwen3.5-9B y Qwen3.6-35B-A3B), lo que indica que toda la familia Holo3.1 parte de la línea Qwen 3.5/3.6.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las innovaciones destacadas por el autor son el soporte nativo de function calling para integración con frameworks de agentes, la ampliación a entornos móviles (además de web y escritorio) y la disponibilidad de checkpoints cuantizados optimizados para despliegue local. No se especifican detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Agentes de uso de ordenador (computer use): ejecución de acciones sobre interfaces gráficas en entornos web, escritorio y móvil.
- UI grounding: localización de elementos de interfaz a partir de instrucciones en lenguaje natural.
- Soporte nativo de function calling / tool calling para integración con frameworks de agentes.
- Automatización de flujos de trabajo empresariales.
- Razonamiento multi-paso orientado a tareas de agente.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Automatización de navegación web: el modelo puede interpretar capturas de pantalla de un navegador y emitir acciones (clic, rellenado de formularios, navegación) para completar tareas repetitivas como extracción de datos o gestión de pedidos, aprovechando su especialización en UI grounding.
- Agentes de escritorio locales: al ser un modelo de 1,1B parámetros, puede ejecutarse en un portátil o estación de trabajo sin GPU dedicada de gama alta, gestionando interacciones con aplicaciones de escritorio en entornos con requisitos de privacidad.
- Automatización móvil: la familia Holo3.1 amplía soporte a entornos móviles, por lo que este checkpoint puede emplearse en pipelines de testing de aplicaciones Android o iOS que requieran interacción con la UI.
- Integración en frameworks de agentes mediante function calling: el soporte nativo de tool calling permite conectarlo a orquestadores (por ejemplo, LangChain o similares) para que el modelo decida qué herramienta invocar en cada paso.
- Asistentes de soporte técnico visual: dado un screenshot de una aplicación, el modelo puede identificar el elemento relevante y guiar al usuario o ejecutar la acción correctiva.
- Testing automatizado de interfaces: generación de secuencias de acciones para validar flujos de usuario en aplicaciones web o de escritorio dentro de pipelines de CI/CD.
- Procesamiento de flujos empresariales: tareas como revisión de documentos con componentes visuales o gestión de formularios en sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye tablas e imágenes de resultados comparativos (computer use, mobile automation, enterprise workflows y UI grounding) y un gráfico de rendimiento frente a coste, pero los valores numéricos no están disponibles en el texto extraído.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,5 GB en BF16/FP16 (pesos de 2,2 GB más overhead de activaciones y KV cache); alrededor de 1 GB o menos con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon (M1/M2/M3) y en CPU.
- Cabe en consumer GPU: sí, con margen amplio.
- Opciones de despliegue: transformers (librería indicada en los metadatos); endpoints compatibles según los tags del Hub. No se documentan explícitamente vLLM, llama.cpp, Ollama o TGI para esta variante, aunque la familia menciona checkpoints GGUF Q4 para la variante 35B-A3B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holo-3.1-0.8B | 1,1B | No disponible | VLM para computer use agents | Apache 2.0 | Hugging Face (Hcompany) |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | LLM base (fine-tuning de origen) | No disponible en la información | Hugging Face |
| Holo3.1-4B | 4B | No disponible | VLM para computer use agents | Apache 2.0 | Hugging Face (Hcompany) |
| Holo3.1-35B-A3B | 35B (MoE) | No disponible | VLM para computer use agents | Apache 2.0 | Hugging Face (Hcompany) |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos de computer use de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no cuantificado; como VLM aplicado a agentes, errores de grounding pueden traducirse en acciones incorrectas sobre la interfaz, por lo que se recomienda supervisión o validación en producción.
- Contexto: la longitud de contexto no está especificada, lo que limita la planificación de tareas multi-turno largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen 3.5 subyacente.
- Caveat para producción: al ser un modelo de 0,8B, su capacidad de razonamiento y generalización es inferior a la de las variantes mayores de la familia; para tareas complejas puede requerir orquestación adicional o el uso de checkpoints de mayor tamaño.
- No se documentan cuantizaciones específicas para esta variante de 0,8B.

## Enlaces

- Hugging Face: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Blog post: https://www.hcompany.ai/holo3.1
- Quickstart: https://hub.hcompany.ai/quickstart
- Web de H Company: https://www.hcompany.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante mayor (referencia de la familia): https://huggingface.co/Hcompany/Holo-3.1-35B-A3B
