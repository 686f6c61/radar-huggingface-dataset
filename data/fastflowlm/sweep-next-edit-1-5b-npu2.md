# FastFlowLM/Sweep-Next-Edit-1.5B-NPU2

## Resumen

Sweep Next-Edit 1.5B es un modelo de 1.500 millones de parámetros especializado en autocompletado de código mediante predicción de la siguiente edición (next-edit), es decir, anticipa el cambio que el desarrollador va a aplicar en el fichero abierto, no solo el siguiente token. El modelo base es Qwen2.5-Coder, sobre el que Sweep ha realizado un ajuste específico para la tarea de next-edit, y se distribuye en formato GGUF con cuantización Q8_0.

La versión publicada bajo el identificador FastFlowLM/Sweep-Next-Edit-1.5B-NPU2 corresponde a una variante orientada a NPU (unidad de procesamiento neuronal) empaquetada en GGUF, con un tamaño de repositorio de 1,7 GB. Según el autor, el modelo se ejecuta en local en un portátil en menos de 500 ms usando decodificación especulativa y supera en benchmarks de next-edit a modelos más de cuatro veces mayores.

Su relevancia actual radica en que cubre una tarea concreta (la edición predictiva en editores de código) con un modelo pequeño, cuantizado y ejecutable en hardware de consumo, lo que lo hace apto para integraciones en IDE como JetBrains, VSCode, Neovim o Emacs sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2.5-Coder (tag: qwen2) |
| Parametros totales | 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible (orientado a código) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder como base y ha sido ajustado específicamente para la tarea de next-edit autocomplete, en la que el modelo recibe contexto de fichero, diffs recientes y el estado actual del código para predecir la próxima edición. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovación técnica destacada por el autor es el uso de decodificación especulativa para reducir la latencia por debajo de los 500 ms en ejecución local. El prompt tiene un formato específico que combina contexto de fichero, diffs recientes y estado actual; el ejemplo completo se encuentra en el script `run_model.py` del repositorio. La variante NPU2 está empaquetada en GGUF Q8_0 para su despliegue en unidades de procesamiento neuronal.

## Capacidades

- Autocompletado de código orientado a next-edit: predice la próxima edición sobre el fichero abierto, no solo el siguiente token.
- Generación de código en el contexto de edición predictiva.
- Manejo de contexto de fichero, diffs recientes y estado actual del código mediante un formato de prompt específico.
- Ejecución local de baja latencia (menos de 500 ms con decodificación especulativa según el autor).
- Integración en editores de código (JetBrains, VSCode, Neovim, Emacs) a través de plugins o clientes que consuman el modelo.
- Soporte de cuantización Q8_0 en GGUF para despliegue en hardware de consumo y NPU.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado predictivo en IDE: integrar el modelo en un plugin de JetBrains, VSCode, Neovim o Emacs para sugerir la próxima edición al desarrollador, aprovechando que el modelo está entrenado para recibir contexto de fichero y diffs recientes.
- Asistentes de refactorización local: usar el modelo para proponer ediciones coherentes en un fichero abierto, con el contexto de 8192 tokens suficiente para incluir el fichero y los cambios recientes.
- Edición asistida en entornos sin conexión: al ejecutarse en local con GGUF Q8_0, permite autocompletado en máquinas sin acceso a servicios en la nube o con requisitos de privacidad del código.
- Integración en pipelines de desarrollo asistido: conectar el modelo a un cliente que envíe el estado del fichero y los diffs recientes para generar sugerencias de edición en tiempo real.
- Prototipado de herramientas de edición de código basadas en LLM: el modelo sirve como base ligera para experimentar con next-edit en flujos de trabajo propios.
- Despliegue en portátiles con NPU: la variante NPU2 está orientada a ejecución en unidades de procesamiento neuronal de portátiles, lo que permite autocompletado local con bajo consumo.
- Evaluación comparativa de modelos de edición de código: usar el modelo como referencia pequeña (1.5B) frente a modelos mayores en benchmarks de next-edit, dado que el autor afirma que supera a modelos más de cuatro veces mayores en esa tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo supera a modelos más de cuatro veces mayores en benchmarks de next-edit y que se ejecuta en menos de 500 ms con decodificación especulativa, pero no incluye cifras concretas de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,7 GB en GGUF Q8_0, por lo que la inferencia requiere aproximadamente 1,7-2 GB de memoria; no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño de 1,5B en Q8_0 (1,7 GB), aunque la información no especifica modelos concretos de GPU.
- Variante NPU: la versión publicada (NPU2) está orientada a unidades de procesamiento neuronal.
- Opciones de despliegue: llama-cpp-python (según las instrucciones de uso de la model card); otras opciones como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: menos de 500 ms por predicción con decodificación especulativa, según el autor; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sweep Next-Edit 1.5B (NPU2) | 1.5B | 8192 | Next-edit autocomplete | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder (base) | no disponible en la información | no disponible | Generación de código | no disponible | no disponible |
| Alternativas de next-edit | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos alternativos concretos de la misma categoría (next-edit autocomplete) en parámetros, contexto, rendimiento o licencia. El único comparable mencionado es Qwen2.5-Coder, que actúa como modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la información proporcionada; al ser un modelo de edición de código, las sugerencias deben revisarse antes de aplicarse.
- Limitaciones de contexto: ventana de 8192 tokens, suficiente para ficheros y diffs recientes, pero limitada para repositorios grandes.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo está orientado a código.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución y aviso de licencia correspondientes.
- Caveat para producción: la variante publicada es NPU2 (orientada a NPU); verificar compatibilidad con el hardware objetivo antes de desplegar. La model card no documenta evaluación de calidad ni cifras de benchmarks verificables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Sweep-Next-Edit-1.5B-NPU2
- Blog técnico: https://blog.sweep.dev/posts/oss-next-edit
- Plugin de JetBrains: https://plugins.jetbrains.com/plugin/26860-sweep-ai-autocomplete--coding-agent
- Hilo de Hacker News: https://news.ycombinator.com/item?id=46713106
- Publicación en Twitter/X: https://x.com/sweepai/status/2014045512417345883
