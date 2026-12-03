# nekonode/NekoLM-300M-V3-Instruct-GGUF

## Resumen

NekoLM-300M-V3-Instruct-GGUF es la conversión a formato GGUF del checkpoint Instruct de la familia NekoLM-300M-V3, un modelo de lenguaje denso de aproximadamente 303 millones de parámetros entrenado desde cero por el desarrollador independiente nekonode. Se trata de un experimento open source de presupuesto reducido, bilingüe en ruso e inglés, distribuido bajo licencia Apache 2.0 y pensado para ejecutarse en CPU, GPU de portátil o dispositivos móviles sin necesidad de Python ni PyTorch.

El modelo resuelve el problema de disponer de un asistente conversacional ligero y ejecutable localmente en hardware modesto, con especial atención al ruso como idioma principal. Su relevancia actual radica en que permite experimentar con técnicas de ajuste supervisado (SFT), trazas de razonamiento y variantes arquitectónicas (capas en bucle, visión) dentro de la propia familia V3, todo ello con un coste computacional mínimo.

La versión disponible en este repositorio incluye dos cuantizaciones: Q8_0 (unos 320 MB, recomendada para pruebas locales en CPU/GPU) y F16 (unos 600 MB, pesos en media precisión). El autor advierte explícitamente de que no está pensado para sustituir a asistentes de producción de 7B o más parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia NekoLM V3) |
| Parametros totales | 303.350.784 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (según el ejemplo de ejecución de la model card) |
| Tipos de cuantizacion | Q8_0 (~320 MB) y F16 (~600 MB) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el checkpoint original |

## Arquitectura y entrenamiento

Se trata de un transformer denso de aproximadamente 300 millones de parámetros entrenado desde cero, no derivado de ningún modelo preexistente. El autor lo describe como un experimento indie con presupuesto de cómputo reducido, orientado a estudiar cómo se comportan los modelos pequeños a lo largo de las fases de preentrenamiento base, ajuste supervisado (SFT), trazas de razonamiento (thinking), capas en bucle (looped layers) y visión.

La familia V3 incluye checkpoints diferenciados —Base, Instruct, Thinking, Looped y Vision—, lo que sugiere que el entrenamiento se organizó en etapas: un preentrenamiento base seguido de SFT para la variante Instruct y de ajustes específicos para las demás variantes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas más allá de la mención a capas en bucle en una de las variantes de la familia.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Ajuste por instrucciones (Instruct), adecuado para diálogo y tareas guiadas.
- Soporte de modo conversacional mediante el flag `-cnv` de llama.cpp.
- Ejecución local sin dependencias de Python ni PyTorch gracias al formato GGUF.
- Capacidad de razonamiento básico y trazas de pensamiento en la variante Thinking de la familia (no en este checkpoint concreto).
- Capacidades de visión en la variante Vision de la familia (no en este checkpoint).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el autor advierte de dificultades en cadenas de razonamiento largas.
- Capacidades multilingües limitadas a ruso e inglés.

## Casos de uso

- Asistente conversacional local en ruso: el modelo puede mantener diálogos multi-turno en ruso con una ventana de 2048 tokens, ejecutándose en CPU o en una GPU de portátil, lo que lo hace útil para prototipos de chatbots sin conexión.
- Experimentación educativa con modelos pequeños: investigadores y estudiantes pueden estudiar el comportamiento de un transformer de 300M parámetros en tareas de generación, ajuste por instrucciones y comparación con modelos mayores.
- Pruebas de integración con llama.cpp: sirve como modelo de referencia ligero para validar pipelines de inferencia, cuantización y despliegue con llama-cli o servidores compatibles con endpoints.
- Generación de texto breve en inglés: redacción de respuestas cortas, resúmenes sencillos o borradores en inglés dentro de aplicaciones de bajo consumo de recursos.
- Despliegue en dispositivos móviles o embebidos: con cuantización Q8_0 (~320 MB) puede integrarse en aplicaciones móviles o sistemas embebidos que requieran inferencia local sin GPU dedicada.
- Prototipado rápido de interfaces conversacionales: permite validar la experiencia de usuario de un asistente antes de migrar a modelos mayores, con un coste de hardware mínimo.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre Q8_0 y F16 en un modelo pequeño, como paso previo a decisiones de despliegue en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 320 MB en Q8_0 y 600 MB en F16, más el overhead del contexto (2048 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 2 GB o más de VRAM, como GTX 1050, RTX 3050, RTX 4090 (esta última muy sobredimensionada para este tamaño).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF como Ollama o servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles de forma numérica; al tratarse de un modelo de 300M parámetros en Q8_0, la inferencia en CPU moderna debería ser interactiva, aunque no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Instruct-GGUF | ~303M | 2048 | ru, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (según versión) | multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | ~360M | 8K (según versión) | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B-Chat | ~1.1B | 2K | en (principalmente) | Apache 2.0 | safetensors, GGUF |

La comparación con Qwen2.5-0.5B, SmolLM2-360M y TinyLlama-1.1B es orientativa por categoría de tamaño; no se dispone de datos de benchmarks de NekoLM-300M-V3 que permitan una comparación cuantitativa de rendimiento. La principal diferencia de NekoLM es su enfoque bilingüe ruso-inglés y su naturaleza de experimento indie, frente a modelos con contextos más amplios y mayor soporte multilingüe.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo cometerá errores factuales y tendrá dificultades con programación compleja y cadenas de razonamiento largas.
- Riesgo elevado de alucinación dado su tamaño reducido y su presupuesto de entrenamiento limitado.
- Ventana de contexto corta (2048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Soporte limitado a ruso e inglés; no se garantiza un buen rendimiento en otros idiomas, incluido el castellano.
- No está pensado para sustituir a asistentes de producción de 7B o más parámetros.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la calidad del modelo hace desaconsejable su uso en producción sin validación exhaustiva.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El modelo es experimental y su mantenimiento futuro no está garantizado.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- Checkpoint Instruct original: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- Checkpoint Base: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- Variante Thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- Variante Thinking GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- Variante Looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- Variante Vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- Familia V4 (1B MoE Omni): https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
