# Kh4n0098/project-x-r1

## Resumen

Project-X R1 es un modelo de lenguaje conversacional derivado de Qwen/Qwen2.5-0.5B-Instruct mediante la fusión de un adaptador LoRA de tipo "R1" sobre los pesos base, seguida de una cuantización a GGUF en formato Q4_K_M. Lo publica el usuario Kh4n0098 en Hugging Face y su propósito declarado es ofrecer una variante ligera y portable del modelo base, pensada para ejecutarse con llama.cpp en entornos con recursos muy limitados, incluido un perfil opcional para Android.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-0.5B-Instruct original: 494.032.768 parámetros totales, lo que lo sitúa en la categoría de modelos sub-1B aptos para dispositivos de consumo. El repositorio ocupa 0,8 GB e incluye pesos en GGUF, con algunos tensores en formatos alternativos por incompatibilidades de forma durante la conversión. No se documentan datos de entrenamiento propios, benchmarks ni detalles del adaptador LoRA más allá de su nombre.

Su relevancia es limitada pero concreta: sirve como ejemplo de flujo de trabajo de fusión de LoRA y cuantización GGUF para despliegue local, y como alternativa experimental de muy bajo coste computacional. La ausencia de licencia explícita, de idiomas declarados y de resultados medidos son factores a tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa -c 1024 |
| Tipos de cuantizacion | GGUF Q4_K_M (con algunos tensores en formatos alternativos por forma) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados) |
| Licencia | No disponible (la model card menciona archivos de licencia y atribución incluidos, sin especificar cuál) |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamano del repositorio | 0,8 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 0,5B parámetros, idéntico en arquitectura al Qwen2.5-0.5B-Instruct de Alibaba. Sobre esos pesos se aplicó un adaptador LoRA denominado "R1" que fue fusionado (merged) antes de la cuantización a Q4_K_M con llama.cpp. La model card advierte de que algunos tensores usaron formatos de respaldo debido a sus formas, lo que puede introducir pequeñas diferencias de precisión respecto a una cuantización estándar.

No se proporcionan datos sobre el conjunto de entrenamiento del adaptador, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detalla el rango o los módulos objetivo del LoRA. La única indicación técnica relevante es que el adaptador ya está fusionado en los pesos: volver a aplicar el adaptador duplicaría su efecto, por lo que debe usarse el archivo GGUF de forma aislada.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a preguntas de complejidad baja, limitado por el tamaño de 0,5B parámetros.
- Generación de código sencillo y fragmentos cortos, sin garantías de corrección en tareas complejas.
- Capacidad multilingüe heredada del modelo base (Qwen2.5 cubre varios idiomas), aunque no declarada explícitamente en esta ficha.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido.
- No se documentan capacidades de visión, audio ni agentes multi-paso.
- Ejecución local mediante llama.cpp con llama-server, con parámetros de ejemplo: -c 1024 -t 2 -np 1 -b 128 -ub 64.

## Casos de uso

- Asistente conversacional embebido en dispositivos móviles: el perfil opcional para Android asume la instalación como models/chat.gguf y el tamaño de 0,8 GB permite incluirlo en un teléfono, aunque el rendimiento no está verificado.
- Prototipado de pipelines de cuantización GGUF: sirve como caso de estudio reproducible de fusión de LoRA y conversión a Q4_K_M con llama.cpp.
- Generación de texto de bajo coste en entornos con CPU: los parámetros de ejemplo (-t 2, -b 128) indican un diseño para ejecución en CPU con pocos hilos.
- Chat de soporte simple con contexto corto: con una ventana de 1024 tokens en el ejemplo, es adecuado para interacciones breves de una o dos preguntas.
- Filtrado o clasificación ligera de texto: al ser un modelo de 0,5B, puede usarse para tareas de etiquetado rápido donde la latencia importa más que la precisión.
- Base para experimentos de ajuste fino: al derivar de Qwen2.5-0.5B-Instruct, puede servir como punto de partida para nuevos LoRA en investigación con recursos limitados.
- Demostraciones educativas de despliegue local: útil para enseñar el flujo completo de un modelo GGUF en llama.cpp sin requerir GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (el repositorio completo ocupa 0,8 GB), apto para ejecución en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 1-2 GB de VRAM es suficiente, incluidas GTX 1050, RTX 3050 o integradas con memoria compartida.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server), y potencialmente Ollama o cualquier runtime compatible con GGUF; la model card solo documenta llama-server.
- Latencia y throughput: no disponibles; la model card indica que el rendimiento en teléfono no está verificado.
- Configuración de ejemplo documentada: llama-server -m project-x-r1-Q4_K_M.gguf -c 1024 -t 2 -np 1 -b 128 -ub 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Project-X R1 (este modelo) | 494M | No disponible (ejemplo con 1024) | No disponible | GGUF Q4_K_M | LoRA R1 fusionado sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (según documentación del base) | Apache 2.0 (según el base) | Safetensors, GGUF | Modelo base oficial, con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,2B | 128K tokens | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de tamaño similar con licencia restrictiva |
| SmolLM2-360M-Instruct | 360M | 8K tokens | Apache 2.0 | Safetensors, GGUF | Modelo aún más pequeño de Hugging Face |

La comparativa se basa en datos conocidos de los modelos alternativos; para Project-X R1 no hay benchmarks ni licencia declarada, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Licencia no especificada: la model card menciona archivos de licencia y atribución incluidos, pero no indica cuál es; no se puede asumir uso comercial sin verificar el archivo LICENSE del repositorio.
- Riesgo de alucinación elevado: al ser un modelo de 0,5B parámetros, la precisión factual es limitada y puede inventar datos con facilidad.
- Contexto corto en la configuración de ejemplo: 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas no declarados: aunque el base es multilingüe, esta variante no documenta qué idiomas conserva tras el LoRA y la cuantización.
- Tensores en formatos de respaldo: la cuantización usó formatos alternativos por incompatibilidad de formas, lo que puede degradar ligeramente la calidad frente a una conversión estándar.
- No reaplicar el adaptador: el LoRA ya está fusionado; aplicar el adaptador de nuevo duplica su efecto y altera el comportamiento esperado.
- Rendimiento en móvil no verificado: el perfil Android es opcional y no hay mediciones publicadas.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación externa.
- Fecha de creación en 2026: el modelo es reciente y no ha sido evaluado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Kh4n0098/project-x-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (runtime documentado): https://github.com/ggml-org/llama.cpp
