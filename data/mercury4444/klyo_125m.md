# mercury4444/Klyo_125M

## Resumen

Klyo es un modelo de lenguaje conversacional en inglés de 124,5 millones de parámetros, desarrollado por el usuario mercury4444 como proyecto personal desde cero: tokenizador propio, preentrenamiento propio y ajuste conversacional propio. Está construido sobre una arquitectura transformer decoder-only con un vocabulario de 32.000 tokens BPE y una longitud de contexto de 1.024 tokens.

El modelo se entrenó con unos 1.570 millones de tokens de FineWeb-Edu (muestra 10BT) y se ajustó posteriormente mediante SFT con mezclas de smol-smoltalk, smoltalk, dolly-15k, diálogos sintéticos de aritmética y diálogos escritos a mano. Su objetivo declarado es ser un asistente pequeño que converse de forma natural, ayude en tareas cotidianas breves y admita honestamente cuando no sabe algo.

Es relevante como ejemplo didáctico de entrenamiento completo desde cero en hardware modesto (2x NVIDIA T4 en Kaggle) y como referencia de los límites prácticos de un modelo de 125M parámetros: el propio autor advierte que no debe usarse en contextos donde la corrección sea crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (código en `klyo_model.py`) |
| Parámetros totales | 124,5M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos en fp16) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Transformer decoder-only implementado en PyTorch puro, sin dependencia de `transformers`. Utiliza un tokenizador BPE propio de 32.000 tokens (`klyo_tokenizer.json`). El preentrenamiento consumió aproximadamente 1.570 millones de tokens de FineWeb-Edu (sample-10BT) en 6.000 pasos de unos 262.000 tokens cada uno: una primera fase de 4.000 pasos y una segunda de 2.000 pasos reanudada desde el checkpoint. La pérdida de validación final del modelo base fue de aproximadamente 3,39.

El ajuste conversacional (SFT) se realizó durante dos épocas, calculando la pérdida únicamente sobre las respuestas del asistente. La mezcla de datos incluyó aproximadamente 70.000 conversaciones de `smol-smoltalk`, `everyday-conversations` de `smoltalk`, unos 1.000 diálogos escritos a mano que definen la identidad del modelo y sus respuestas honestas de "no lo sé", 6.000 diálogos sintéticos de aritmética y unos 5.000 ejemplos cortos de `databricks-dolly-15k`. El formato de prompt usa tokens especiales de rol (`<|user|>`, `<|assistant|>`, `<|end|>`) y la generación debe detenerse en `<|end|>`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat multi-turno mediante tokens especiales de rol.
- Conversación cotidiana: saludos, identidad del asistente y memoria de nombres dentro de la conversación.
- Respuestas honestas ante datos en vivo o información personal desconocida (capacidad entrenada explícitamente con diálogos escritos a mano).
- Textos cortos y listas breves con recuento exacto (rendimiento parcial).
- Aritmética elemental y problemas verbales sencillos (capacidad limitada y poco fiable).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento desde cero: el repositorio incluye definición del modelo, tokenizador y script de chat, lo que permite reproducir y estudiar el flujo completo (tokenización, preentrenamiento, SFT) en un entorno de recursos limitados.
- Asistente conversacional de demostración en local: con 124,5M parámetros en fp16 (unos 0,3 GB de repo) puede ejecutarse en CPU o en GPU consumer para probar integraciones de chat sin coste de API.
- Generación de respuestas breves y listas simples: útil en tareas de formato muy acotado (saludos, mensajes cortos, listas de pocos elementos) donde la longitud de salida es reducida y el contexto cabe en 1.024 tokens.
- Investigación sobre calibración y honestidad en modelos pequeños: el autor entrenó explícitamente respuestas de "no lo sé" y publicó estadísticas de acierto por categoría, lo que sirve como caso de estudio de comportamiento en modelos de baja escala.
- Base para experimentos de ajuste fino (SFT) con datos propios: al ser un transformer decoder-only estándar en PyTorch con tokenizador BPE propio, es sencillo adaptarlo como punto de partida para pruebas de fine-tuning a pequeña escala.
- Evaluación comparativa de límites de escala: sirve como referencia para medir qué capacidades (aritmética, hechos, escritura novedosa) emergen o no en el rango de 100-150M parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica una prueba local con 26 prompts desde estado limpio (1-5 prompts por categoría): 13 totalmente correctas, 2 parcialmente correctas y 11 incorrectas (50% totalmente correctas). El propio autor indica que es una muestra muy pequeña y solo orientativa, no un benchmark.

| Categoría | Correctas |
|---|---|
| Conversación (saludo, identidad) | 3 / 3 |
| Honestidad (datos en vivo, información personal desconocida) | 2 / 2 |
| Memoria de nombres | 1 / 1 |
| Textos cortos | 3 / 4 |
| Problemas verbales | 1 / 2 |
| Aritmética | 1 / 3 |
| Listas con recuento exacto | 1 / 3 |
| Varios (explicar, chiste, ensayo) | 1 / 3 |
| Hechos no vistos | 0 / 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en fp16 para los pesos (124,5M parámetros); el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en 2x NVIDIA T4 (Kaggle).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el repositorio no es un modelo de `transformers`; se ejecuta con PyTorch y `tokenizers` mediante el script `chat.py` incluido (`pip install torch tokenizers`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Parámetros de muestreo recomendados por el autor: temperatura 0,1-0,3, top-k 40 y penalización de repetición aproximada de 1,05.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Klyo 125M | 124,5M | 1.024 | inglés | Apache 2.0 | PyTorch y safetensors, script propio |
| SmolLM2-135M | 135M | no disponible en esta ficha | inglés | Apache 2.0 | `transformers`, GGUF, llama.cpp |
| Qwen2.5-0.5B | 0,5B | no disponible en esta ficha | multilingüe | Apache 2.0 | `transformers`, GGUF, vLLM |

Los datos de SmolLM2-135M y Qwen2.5-0.5B no provienen de la información proporcionada en esta búsqueda y se incluyen solo como referencia de categoría; no se dispone de comparación de rendimiento con Klyo.

## Limitaciones y advertencias

- Los hechos no son fiables: el modelo no generaliza conocimiento factual y ante preguntas no vistas suele dar respuestas fluidas pero incorrectas (capitales erróneas, biografías inventadas). En la prueba local, 0 de 5 en hechos no vistos.
- La aritmética es aproximada: sumas simples pueden ser correctas, pero las operaciones mayores fallan a menudo (1 de 3 en la prueba local).
- El historial de chat puede perjudicar: en conversaciones multi-turno el modelo a veces repite su respuesta anterior; los prompts de un solo turno funcionan de forma más fiable.
- La escritura novedosa es débil: ante temas inusuales recurre a plantillas o se repite.
- Solo inglés y sin ajuste de seguridad más allá de los datos de SFT.
- El modelo se confunde con facilidad en las peticiones y puede repetirse, según el propio autor.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen licencias propias que deben revisarse si se reutiliza el modelo: FineWeb-Edu (ODC-By 1.0), smoltalk y smol-smoltalk (Apache 2.0) y databricks-dolly-15k (CC BY-SA 3.0).
- No debe usarse en contextos donde la corrección sea crítica: médico, legal, financiero o consultas factuales.
- Contexto limitado a 1.024 tokens, lo que restringe tareas que requieran documentos largos o conversaciones extensas.

## Enlaces

- Hugging Face: https://huggingface.co/mercury4444/Klyo_125M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
