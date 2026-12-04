# jaydeepb/pythia-1.4b-fineweb-run1

## Resumen

pythia-1.4b-fineweb-run1 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el marco de una investigación académica sobre memorización en modelos de lenguaje. El modelo se entrena durante una época sobre una muestra de un millón de secuencias de 128 tokens extraídas del corpus FineWeb, y su propósito no es el despliegue general sino servir como artefacto experimental: las secuencias que memoriza se utilizan para entrenar un clasificador que predice, a partir del modelo base y antes del ajuste fino, qué secuencias serán memorizadas.

La relevancia de este modelo es metodológica. Forma parte del trabajo "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027), que aborda un problema central de privacidad y cumplimiento: anticipar qué datos de entrenamiento quedarán memorizados sin necesidad de ejecutar el ajuste fino completo. Este checkpoint es el "Run 1" del estudio, mientras que un "Run 2" independiente, entrenado sobre otra muestra distinta, se emplea para validar el clasificador.

Arquitectura GPT-NeoX de 1.414 millones de parámetros (1,4B), licencia Apache 2.0 y pesos en safetensors. No es un modelo destinado a producción: su valor reside en su papel dentro de un pipeline de investigación sobre memorización y en la posibilidad de reproducir el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.414.647.808 (1,4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de secuencia de entrenamiento); contexto nativo del base Pythia-1.4B: 2048 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors es convertible a GGUF/8-bit/4-bit con herramientas estandar |
| Idiomas soportados | no disponible (el corpus FineWeb es predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,8 GB |
| Modelo base | EleutherAI/pythia-1.4b |
| Dataset de ajuste | HuggingFaceFW/fineweb (muestra de 1M secuencias de 128 tokens) |
| Epocas | 1 |
| Learning rate | 5e-5, schedule coseno |
| Descargas | 670 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-NeoX del Pythia-1.4B original: transformer decoder-only con atención multi-cabeza estándar y posiciones rotatorias, diseñado por EleutherAI para facilitar estudios de interpretabilidad y dinámica de entrenamiento. El ajuste fino se realizó durante una única época sobre una muestra de un millón de secuencias de 128 tokens de FineWeb, con learning rate 5e-5 y schedule coseno. No se documenta en la model card el uso de RLHF, DPO ni preferencias; el objetivo es puramente de modelado de lenguaje autorregresivo sobre datos web.

La innovación no está en la arquitectura sino en el protocolo experimental: el modelo se entrena específicamente para inducir memorización sobre secuencias concretas, que después se etiquetan y se usan como conjunto de entrenamiento de un clasificador. Ese clasificador, aplicado al modelo base antes del ajuste, predice qué secuencias serán memorizadas. El diseño de dos ejecuciones (Run 1 para entrenar el clasificador, Run 2 para evaluarlo) evita fuga de información entre ajuste y test.

## Capacidades

- Generación de texto autorregresiva en inglés, limitada a la distribución de FineWeb.
- Memorización inducida de secuencias concretas del corpus de ajuste, que es precisamente la capacidad que el modelo busca exhibir.
- Capacidad base de Pythia-1.4B para modelado de lenguaje, razonamiento sencillo y tareas de continuación de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no evaluadas; el corpus de ajuste es mayoritariamente anglófono.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre memorización: reproducir el experimento del paper y analizar qué secuencias de FineWeb quedan memorizadas tras una época de ajuste fino, usando el modelo como generador de ejemplos etiquetados.
- Entrenamiento de clasificadores de privacidad: generar el conjunto positivo de secuencias memorizadas para entrenar detectores que operen sobre el modelo base sin necesidad de ajustarlo.
- Auditoría de riesgo de fuga de datos: comparar la salida del modelo con secuencias del corpus para medir tasas de extracción verbatim y calibrar políticas de filtrado de datos.
- Estudio de dinámica de ajuste fino: analizar cómo una época con learning rate 5e-5 y secuencias de 128 tokens afecta a la perplexidad y a la memorización en un modelo Pythia.
- Docencia y experimentación académica: servir como ejemplo reproducible y de bajo coste (1,4B parámetros) de un pipeline completo de ajuste fino y evaluación de memorización.
- Base para experimentos de mitigación: aplicar técnicas de desaprendizaje o deduplicación sobre este checkpoint y medir su efecto en la memorización inducida.
- Validación de metodologías de evaluación: usar el par Run 1/Run 2 como referencia para comprobar la generalización de clasificadores de memorización entre muestras independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 2,8 GB de pesos más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para inferencia con lotes pequeños.
- VRAM estimada en 8-bit: aproximadamente 1,5 GB de pesos; en 4-bit, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, e incluso en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara endpoints_compatible), vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en GPUs modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/pythia-1.4b-fineweb-run1 | 1,4B | 128 (entrenamiento); 2048 (base) | Investigacion de memorizacion | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1,4B | 2048 | Modelo base para investigacion | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b-deduped | 1,4B | 2048 | Modelo base con deduplicacion | Apache 2.0 | Hugging Face |
| Modelos GPT-2 small/medium | 124M-355M | 1024 | Generacion de texto general | MIT (segun variante) | Hugging Face |

La comparación más directa es con el propio Pythia-1.4B: este checkpoint añade una época de ajuste sobre FineWeb y está especializado en inducir memorización, por lo que no es un sustituto del base para uso general. Frente a modelos de propósito general del mismo tamaño (por ejemplo, la familia Qwen o Llama en su rango de 1-2B), carece de ajuste por instrucciones y de contexto largo, y su utilidad se limita a la investigación.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado; las respuestas pueden ser incoherentes o reproducir texto del corpus sin control.
- Riesgo elevado de alucinación y de fuga verbatim: su diseño busca precisamente la memorización de secuencias de FineWeb, lo que puede exponer contenido del corpus de entrenamiento.
- Contexto efectivo de 128 tokens en el ajuste; aunque la arquitectura soporta 2048, el comportamiento más allá de 128 tokens no está validado.
- Idiomas: sin evaluación multilingüe; el sesgo hacia el inglés de FineWeb se traslada al modelo.
- Sesgos: hereda los sesgos de Pythia-1.4B y de FineWeb, sin mitigación documentada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para producción por su falta de alineación y su propósito experimental.
- No se documentan evaluaciones de seguridad, toxicidad ni robustez.
- El número de descargas (670) y la ausencia de likes indican una adopción muy limitada; no hay comunidad ni soporte asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-fineweb-run1
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
