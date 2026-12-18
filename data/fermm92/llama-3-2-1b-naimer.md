# fermm92/Llama-3.2-1B-Naimer

## Resumen

Llama-3.2-1B-Naimer es un ajuste fino (finetune) del modelo base Llama 3.2 1B de Meta, publicado por el autor independiente fermm92 bajo el identificador `fermm92/Llama-3.2-1B-Naimer`. No es un modelo conversacional al uso: se trata de un modelo base adaptado específicamente para puntuar (scoring) texto candidato en inglés dentro de Naimer Keyboard, un teclado que asigna a cada columna física de teclas una tecla de la fila central (home row). Un decodificador externo se encarga de generar y ordenar las posibles lecturas de las pulsaciones; este modelo solo evalúa la probabilidad del texto candidato.

El modelo parte de `unsloth/Llama-3.2-1B` (copia sin cuantizar de Llama 3.2 1B) y se ha adaptado mediante un LoRA de "minimum-risk training" fusionado posteriormente en un checkpoint de 16 bits. El repositorio ocupa 2,5 GB e incluye los tensores BF16 originales más 32 matrices de query y value actualizadas en FP16, con embeddings atados. La relevancia es acotada: es una liberación de investigación no comercial para un caso de uso muy concreto (corrección y puntuación de flujos de tecleo simulados), no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con LoRA fusionado |
| Parametros totales | 1B (familia Llama 3.2 1B; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.2 1B) |
| Tipos de cuantizacion | 16-bit (BF16/FP16 merged); variante MLX 8-bit con grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 1B, un transformer decoder-only denso. El ajuste se realizó con un LoRA de "minimum-risk training" sobre el snapshot sin cuantizar de `unsloth/Llama-3.2-1B`, usando backend PyTorch CUDA. El conjunto de entrenamiento consta de 28.050 grupos candidatos obtenidos de repeticiones completas de conversaciones: diálogo público normalizado y convertido en flujos sintéticos de pulsaciones de teclas, con sustituciones adyacentes, omisiones, repeticiones, intercambios y espacios perdidos. Se excluyeron los objetivos de entrenamiento que coincidían con los de validación y test tras normalizar mayúsculas/minúsculas.

La función de pérdida combina el error esperado a nivel de frase y de palabra, un término KL para proteger las entradas limpias correctas y un pequeño término de verosimilitud del objetivo. Se seleccionó la época tres usando 272 grupos de validación (limpios y ruidosos). El merge se hizo en FP32 antes de convertir cada matriz actualizada a FP16; no se requiere adaptador en inferencia. No se recogieron pulsaciones reales ni mensajes privados. Los datos de entrenamiento incluyeron EmpatheticDialogues (CC BY-NC 4.0) y Taskmaster-1 (CC BY 4.0).

## Capacidades

- Puntuación (scoring) de texto candidato en inglés: evalúa la probabilidad de lecturas alternativas de un flujo de tecleo para un teclado con asignación de columnas a la fila central.
- Generación de texto autoregresiva propia de un modelo causal, pero no afinada para seguir instrucciones de chat.
- No es un modelo conversacional: no está entrenado para convertir pulsaciones en texto por sí mismo; eso lo hace un decodificador separado.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking mode), visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés (`language: en`).
- Uso previsto: integración en Naimer Keyboard (v1.0.8) como modelo de lenguaje para puntuar lecturas candidatas.

## Casos de uso

- Puntuación de lecturas en Naimer Keyboard: el modelo evalúa candidatos generados por el decodificador y ordena las posibles transcripciones de las pulsaciones, mejorando la precisión de palabras en flujos ruidosos (98,41 % frente a 97,95 % del base en la simulación del autor).
- Corrección de errores de tecleo en la fila central: en el benchmark del autor reduce los errores de palabra de 108 a 84 sobre 5.277 palabras (reducción relativa del 22,2 % en error de palabra).
- Investigación sobre "minimum-risk training": sirve como referencia reproducible para estudiar ajustes LoRA con pérdidas combinadas (error de frase/palabra + KL + verosimilitud) en tareas de puntuación.
- Evaluación de decodificadores de teclado: permite comparar variantes de decodificación (beam width 16, peso del modelo de lenguaje 0,933) sobre conversaciones de retención públicas y flujos sintéticos.
- Prototipado en Apple Silicon: la variante MLX 8-bit permite ejecutar el modelo en un M2 Pro con cuantización en grupos de 64, útil para experimentos locales de teclado.
- Replicación de experimentos: el paquete incluye checksums (SHA256SUMS) y el checkpoint fusionado para reproducir los números del benchmark del autor.
- Integración como componente de scoring en pipelines de entrada de texto: puede alimentar un ranker de hipótesis en lugar de generar texto directamente.

## Benchmarks y rendimiento

Datos del benchmark del autor en Mac (M2 Pro, Naimer v1.0.8, beam width 16, peso del modelo de lenguaje 0,933, cuantización MLX 8-bit en grupos de 64, 118 conversaciones públicas de retención y flujos sintéticos de fila central con 580 errores simulados en 285 de 495 mensajes):

| Metrica | Llama 3.2 1B Base original | LoRA directo, fusionado y cuantizado |
|---|---:|---:|
| Mensajes exactos con ruido | 414 / 495 | 429 / 495 |
| Ediciones de palabra con ruido / 5.277 palabras | 108 | 84 |
| Precisión de palabra con ruido | 97,95 % | 98,41 % |
| Mensajes exactos limpios | 458 / 495 | 459 / 495 |
| Precisión de palabra en prefijo en vivo | 98,21 % | 98,54 % |
| Palabras previamente correctas convertidas en incorrectas | 24 | 14 |

La reducción relativa del error de palabra fue del 22,2 %. El intervalo bootstrap pareado del 95 % para la mejora de mensajes exactos fue de +0,61 a +5,47 puntos porcentuales, remuestreando conversaciones completas dentro de cada dominio. En una simulación con más ruido, el modelo ajustado aumentó las revisiones perjudiciales de 26 a 29. Estos resultados describen entradas inglesas simuladas, no una prueba con usuarios reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,5 GB en 16 bits. La variante MLX 8-bit reduce el peso aproximadamente a la mitad (estimación no confirmada en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada. El benchmark del autor se ejecutó en un Apple M2 Pro con MLX.
- Cabe en GPU de consumo: por tamaño (1B en 16 bits, ~2,5 GB de repo) es plausible en GPUs de consumo, pero no se documenta en la información proporcionada.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `dtype="auto"`; variante MLX 8-bit para Apple Silicon; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints. No se documenta llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Naimer | 1B | No disponible | 98,41 % precisión de palabra con ruido; 429/495 mensajes exactos | llama3.2 | Hugging Face (fermm92) |
| Llama 3.2 1B Base (unsloth/Llama-3.2-1B) | 1B | No disponible | 97,95 % precisión de palabra con ruido; 414/495 mensajes exactos | llama3.2 | Hugging Face |
| Llama-3.2-1B-Naimer-LoRA | 1B + adaptador | No disponible | Variante PEFT del mismo ajuste | llama3.2 | Hugging Face (fermm92) |
| Llama-3.2-1B-Naimer-MLX-8bit | 1B cuantizado 8-bit | No disponible | Variante usada para reproducir los números del benchmark | llama3.2 | Hugging Face (fermm92) |

No se dispone de comparativas con modelos de la misma categoría fuera de la familia Naimer en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de instrucciones: no convierte pulsaciones en texto por sí mismo; requiere el decodificador de Naimer.
- Los resultados provienen de entradas inglesas simuladas, no de una prueba con usuarios reales ni de una reproducción del test de 600 mensajes del autor original.
- El rendimiento puede variar según runtime, dispositivo, contexto, faltas de ortografía y vocabulario personal.
- En una simulación con más ruido, las revisiones perjudiciales aumentaron de 26 a 29; las sugerencias incorrectas y reescrituras inesperadas siguen siendo posibles.
- Licencia llama3.2 con restricciones de uso; el autor indica que la liberación es para investigación no comercial y que la idoneidad comercial no se ha establecido.
- Los datos de entrenamiento incluyen EmpatheticDialogues (CC BY-NC 4.0), lo que refuerza la restricción no comercial; no se distribuye ningún dataset.
- Cargar el checkpoint fusionado con un dtype explícito de PyTorch puede redondear parámetros individuales; para reproducir los números exactos del teclado debe usarse el paquete MLX Q8 enlazado.
- Solo inglés; sin soporte documentado de tool calling, agentes, visión ni audio.
- Proyecto independiente de fermm92; no implica respaldo de los proyectos upstream (Meta, unsloth, Naimer).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer
- Variante MLX 8-bit: https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-MLX-8bit
- Adaptador PEFT (LoRA): https://huggingface.co/fermm92/Llama-3.2-1B-Naimer-LoRA
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B
- Snapshot base usado: https://huggingface.co/unsloth/Llama-3.2-1B/tree/9535bd9b1d1dea6acafbdc4813b728796aeb28da
- Llama 3.2 1B de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B
- Naimer Keyboard (repositorio): https://github.com/jackn11/naimer-keyboard
- Licencia de Naimer: https://github.com/jackn11/naimer-keyboard/blob/main/LICENSE
- EmpatheticDialogues: https://github.com/facebookresearch/EmpatheticDialogues
- Taskmaster-1: https://github.com/google-research-datasets/Taskmaster/tree/master/TM-1-2019
