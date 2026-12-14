# Astral4Provider/Astral-2B-Math

## Resumen

Astral-2B-Math es un ajuste fino experimental del modelo Qwen3.5-2B, publicado por el autor independiente Astral4Provider. Su objetivo es corregir un problema concreto de los modelos instruct estándar: la verbosidad excesiva en tareas simples. Para ello, el autor entrenó al modelo para que razone internamente en ruso y emita la respuesta final en inglés, aprovechando que el ruso resulta más eficiente en tokens y mantiene el razonamiento "oculto" para lectores angloparlantes.

El modelo se distribuye en formato GGUF, empaquetado para su uso con llama.cpp y llama.zig, e incluye un proyector multimodal (mmproj) que habilita capacidades de visión heredadas del modelo base. Cuenta con aproximadamente 1.940 millones de parámetros y un tamaño de repositorio de 6,6 GB, repartido entre los pesos en BF16 y el proyector.

Es relevante como prueba de concepto de una estrategia poco habitual: usar un idioma distinto al de salida como cadena de pensamiento comprimida. Según el autor, esto reduce el consumo de tokens hasta un 97,6 % en una muestra de cinco prompts frente al modelo base. No obstante, el propio autor advierte de olvido catastrófico severo por un entrenamiento con solo 2.400 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), con proyector multimodal |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (fichero publicado); F16 para el proyector mmproj |
| Idiomas soportados | Ruso (razonamiento interno) e ingles (salida); etiquetas de la model card: ru, en |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / llama.zig) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de aproximadamente 1,94 mil millones de parámetros, y se ha ajustado mediante fine-tuning supervisado. El autor indica que la exportación se realizó con Unsloth, herramienta habitual para el ajuste eficiente de modelos pequeños y su conversión a GGUF. El conjunto de entrenamiento consta de solo 2.400 filas, lo que constituye la causa directa del olvido catastrófico que el propio autor reconoce.

La innovación principal no es arquitectónica sino de comportamiento: el modelo aprende a producir una cadena de pensamiento muy breve en ruso antes de responder en inglés. Según la model card, el razonamiento interno se emite mediante etiquetas think. El objetivo es doble: reducir el número de tokens generados y mantener el razonamiento menos legible para observadores angloparlantes. No se documentan detalles sobre la composición del dataset, el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional breve y directa, con respuestas de una o dos frases.
- Razonamiento aritmético simple (operaciones básicas y problemas de una etapa).
- Cadena de pensamiento interna en ruso con salida final en inglés, mediante etiquetas think.
- Soporte multimodal heredado del modelo base, gracias al fichero `Qwen3.5-2B.F16-mmproj.gguf`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Ejecución en llama.cpp y llama.zig, lo que facilita el despliegue local.
- Capacidades multilingües limitadas a ruso e inglés según las etiquetas del modelo.

No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso; el autor señala además que el modelo falla en problemas de varias etapas.

## Casos de uso

- Bot de cálculo rápido en local: para consultas aritméticas puntuales (por ejemplo, convertir unidades o calcular totales) el modelo responde en pocos tokens, lo que reduce coste y latencia en entornos con llama.cpp.
- Asistente de chat de baja latencia en portátil: con BF16 el autor reporta más de 50 tokens por segundo, suficiente para un asistente conversacional ligero sin GPU dedicada.
- Filtro o preprocesador de prompts: por su verbosidad mínima, puede usarse como primera etapa que responde consultas triviales antes de derivar las complejas a un modelo mayor.
- Prototipado de cadenas de pensamiento comprimidas: sirve como banco de pruebas para investigar el razonamiento en un idioma distinto al de salida y medir el ahorro de tokens.
- Demostraciones de inferencia multimodal ligera: con el proyector mmproj puede procesar imágenes sencillas en un entorno de recursos limitados, aunque sin garantías de calidad.
- Entorno educativo o de experimentación: útil para estudiar los efectos del olvido catastrófico en ajustes finos con datasets pequeños y comparar con el modelo base.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). El autor solo aporta una comparación de consumo de tokens en cinco prompts:

| Prompt | Astral-2B-Math (RU) | Qwen3.5 base (EN) | Reduccion |
|---|---|---|---|
| `hi` | ~8 tokens | ~110 tokens | 92,7 % |
| `whats the capital of France` | ~7 tokens | ~184 tokens | 96,2 % |
| `what is 8 x 8` | ~13 tokens | ~174 tokens | 92,5 % |
| `if john has 8 apples...` | ~34 tokens | ~222 tokens | 84,7 % |
| `if 8 + 8 is 16 then...` | ~17 tokens | ~2.570 tokens (truncado) | 99,3 % |
| Total (5 prompts) | ~79 tokens | ~3.260 tokens | 97,6 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero BF16 ocupa 3,9 GB, por lo que la inferencia completa requiere alrededor de 4-5 GB de memoria; el proyector mmproj añade una cantidad no especificada.
- Cabe en GPU de consumo: tarjetas con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) son suficientes para el modelo en BF16; también puede ejecutarse en CPU.
- El autor reporta más de 50 tokens por segundo en BF16 sobre su portátil, sin especificar hardware.
- Opciones de despliegue: llama.cpp y llama.zig son los soportes documentados; no se mencionan vLLM, TGI ni Ollama, aunque al ser GGUF podría adaptarse a Ollama.
- No se dispone de datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astral-2B-Math | ~1,94 B | no disponible | Fine-tune de Qwen3.5-2B con razonamiento en ruso y salida en inglés | no disponible | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2 B | no disponible en la informacion | Modelo instruct generalista | no disponible | Hugging Face |
| Otros fine-tunes pequeños de matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; la comparación se limita al modelo base y a la categoría general de fine-tunes pequeños.

## Limitaciones y advertencias

- Olvido catastrófico: el entrenamiento con solo 2.400 filas degrada capacidades del modelo base; el autor lo describe como "terrible" en programación.
- Fallos en problemas matemáticos de varias etapas, como cálculos con ventaja inicial.
- Respuestas muy cortas: no es adecuado para redacción larga ni ensayos.
- Licencia no especificada, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en producción.
- Idiomas limitados a ruso e inglés; no hay soporte documentado de castellano.
- El razonamiento interno en ruso puede dificultar la auditoría y la depuración del comportamiento del modelo.
- Riesgo de alucinación no cuantificado; al ser un ajuste fino pequeño, la fiabilidad factual es incierta.
- Proyecto experimental (V1) sin mantenimiento garantizado; el autor anuncia una V2 con 20.000 filas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astral4Provider/Astral-2B-Math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Unsloth (herramienta de exportación citada): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.zig: https://github.com/Deins/llama.zig
