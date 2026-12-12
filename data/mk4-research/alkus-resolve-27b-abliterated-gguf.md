# MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF

## Resumen

Alkus Resolve 27B es un ajuste fino (fine-tune) orientado a razonamiento sobre Qwen3.8-27B, desarrollado por MK4-Research y distribuido exclusivamente en formato GGUF. El modelo parte de una base Qwen3.8-27B a la que se le ha aplicado una "abliteración" (proyección fuera de los pesos de la dirección de rechazo) y sobre la que se ha fusionado un adaptador LoRA entrenado con QLoRA. El resultado se empaqueta en cuantizaciones Q5_K_M y Q4_K_M para su uso en llama.cpp, LM Studio y runtimes compatibles.

La propuesta del modelo es explícita: trabajar un problema por pasos, revisar el paso con menor confianza y comprometerse con una respuesta. El autor reporta 70,2 % en GPQA-Diamond (139/198) y 82,7 % en MBPP (124/150) con un arnés local propio, aunque advierte que estas cifras no son directamente comparables con las publicadas por Qwen para el modelo base.

Con 26.895.998.464 parámetros (~26,9 B) y un tamaño de repositorio de 35,8 GB, es un modelo de gran tamaño que requiere hardware de gama alta o Mac con memoria unificada amplia. Su relevancia actual radica en ser un ejemplo de fine-tune de razonamiento ligero (1.299 filas de entrenamiento) fusionado a media intensidad para equilibrar profundidad de razonamiento y consumo de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con proyecciones de atención (q/k/v/o) y MLP (gate/up/down) adaptadas vía LoRA |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Q5_K_M (19,2 GB, benchmarkeada) y Q4_K_M (16,5 GB, no benchmarkeada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen3.8-27B (revisión 1d4bf0f), abliterado antes de la fusión del adaptador: la dirección de rechazo se proyecta fuera de los pesos. Sobre esa base se entrenó un adaptador LoRA con QLoRA sobre una base cuantizada en 4 bits NF4, con r=16, alpha=32, dropout 0,05, aplicado a las proyecciones de atención (q/k/v/o) y MLP (gate/up/down), learning rate 1e-4 con decaimiento coseno, sobre 2 GPU T4 en Kaggle.

El checkpoint utilizado es el final de la época 1 de una ejecución de 2 épocas (paso 78, pérdida en held-out de 0,834), fusionado a media intensidad (escala efectiva de LoRA 1,0). Los datos de entrenamiento son 1.299 filas privadas de razonamiento: razonamiento agéntico y de código, ejemplos de "encuentra el bug" y "refuta la afirmación", y ejemplos correctivos verificados por ejecución que modelan la comprobación de una solución contra una entrada adversarial. El corpus no se ha publicado. El formato de chat es la plantilla nativa de Qwen, con un bloque de razonamiento antes de la respuesta (etiquetas think).

La decisión de fusionar a media intensidad es deliberada: a plena intensidad el fine-tune hacía que el modelo dejara de razonar demasiado pronto (mediana de 317 tokens en las primeras 31 preguntas de GPQA-Diamond), mientras que la base sin adaptador agotaba el presupuesto de 4.096 tokens en la mayoría de los casos. La fusión a media intensidad queda entre ambos extremos y obtiene la mejor puntuación en esa submuestra.

## Capacidades

- Generación de texto conversacional y razonamiento por pasos con bloque de pensamiento previo a la respuesta.
- Razonamiento de tipo "resolver, verificar y comprometerse": el modelo revisa el paso de menor confianza antes de responder.
- Generación y depuración de código: entrenado con ejemplos de razonamiento de código y verificado en MBPP y MBPP+.
- Razonamiento científico y de conocimiento avanzado: evaluado en GPQA-Diamond.
- Ejemplos de "encuentra el bug" y "refuta la afirmación" integrados en el entrenamiento.
- Modo de pensamiento (thinking) activable mediante la plantilla nativa de Qwen.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado como parte de los datos de entrenamiento (razonamiento agéntico), sin detalles adicionales.

## Casos de uso

- Razonamiento científico asistido: el modelo puede abordar preguntas de nivel GPQA-Diamond con cadenas de razonamiento largas (mediana de 1.116 tokens en la respuesta), útil para revisión de hipótesis o preparación de material técnico.
- Generación y depuración de código en local: con 82,7 % en MBPP y 78,0 % en MBPP+, es adecuado para tareas de escritura de funciones y corrección de errores en entornos sin conexión mediante llama.cpp o LM Studio.
- Análisis de "encuentra el bug" en revisiones de código: el entrenamiento incluye ejemplos de localización de errores, por lo que puede usarse como primer filtro en revisiones automatizadas de parches.
- Verificación de afirmaciones y refutación: los ejemplos de "refuta la afirmación" lo hacen útil para tareas de contraste de hipótesis o detección de inconsistencias en documentación técnica.
- Asistente de razonamiento en estaciones de trabajo con Apple Silicon: en un M2 Max de 32 GB el archivo Q5_K_M corre íntegramente en GPU a unos 11 tokens por segundo, lo que permite uso interactivo local.
- Prototipado de pipelines agénticos: al estar disponible en GGUF y ser compatible con llama.cpp, puede integrarse en flujos de razonamiento multi-paso sin depender de servicios en la nube.
- Evaluación de fine-tunes de razonamiento: sirve como caso de estudio de fusión a media intensidad y de ajuste del presupuesto de tokens en modelos con modo de pensamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor con un arnés local propio (opción múltiple barajada para GPQA, tests unitarios ejecutados para MBPP, temperatura 0,6, límite de 4.096 tokens y semillas fijas):

| Benchmark | Alkus Resolve |
|---|---|
| GPQA-Diamond (198 preguntas) | 139/198 = 70,2 % |
| MBPP, test split (150 problemas) | 124/150 = 82,7 % |
| MBPP+, EvalPlus (378 problemas) | 295/378 = 78,0 % |

Comparación en las primeras 31 preguntas de GPQA-Diamond (submuestra más fácil que la media):

| Métrica | Alkus Resolve | Base abliterada sin adaptador | Adaptador a plena intensidad |
|---|---|---|---|
| Precisión | 25/31 = 80,6 % | 20/31 = 64,5 % | 18/31 = 58,1 % |
| Tokens medianos por respuesta | 576 | 4.096 | 317 |
| Respuestas cortadas a 4.096 tokens | 5 de 31 | 19 de 31 | 3 de 31 |

Sobre el conjunto completo de GPQA-Diamond, la mediana de respuesta es de 1.116 tokens y 49 de las 198 respuestas agotaron el límite de 4.096 tokens; 33 de esas 49 se puntuaron como incorrectas. En las 149 respuestas que terminaron, acertó 123 (82,6 %). El autor cita una cifra publicada por Qwen de 89,2 para el Qwen3.8-27B original, medida con su propio setup y no comparable con este arnés.

## Requisitos de hardware

- VRAM estimada: el archivo Q5_K_M ocupa 19,2 GB y el Q4_K_M 16,5 GB; se necesita memoria suficiente para el archivo más el contexto (el ejemplo usa 16.384 tokens de contexto).
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; por tamaño, requiere GPU con 24 GB o más de VRAM para el Q4_K_M y algo más para el Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo, RTX 3090/4090) usando Q4_K_M; el Q5_K_M queda ajustado en 24 GB.
- Apple Silicon: en un M2 Max de 32 GB el Q5_K_M corre íntegramente en GPU a unos 11 tokens por segundo.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y runtimes compatibles con GGUF.
- Ajustes sugeridos: temperatura 0,6, top_p 0,95, top_k 20, Flash Attention activado y modo de pensamiento habilitado.
- Latencia y throughput: ~11 tok/s en M2 Max de 32 GB con Q5_K_M; no hay más datos de rendimiento disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alkus Resolve 27B | ~26,9 B | No disponible (ejemplo con 16.384) | 70,2 % (arnés propio) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-27B (base) | ~26,9 B | No disponible | 89,2 (cifra publicada por Qwen, no comparable) | Según modelo base | Pesos originales en Hugging Face |
| Qwen3.8-27B abliterado sin adaptador | ~26,9 B | No disponible | 64,5 % en 31 preguntas (arnés propio) | Apache 2.0 (derivado) | No indicado como repo separado |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La comparación con la base y con la fusión a plena intensidad cubre solo las primeras 31 preguntas de GPQA-Diamond, una submuestra más fácil que la media; los huecos entre variantes son indicativos, no cifras del conjunto completo.
- El modelo sigue agotando el límite de 4.096 tokens en aproximadamente una cuarta parte de las preguntas de GPQA-Diamond (49 de 198), lo que degrada la puntuación real.
- La fusión a media intensidad atenúa todo lo que aporta el fine-tune, no solo el razonamiento corto.
- La base está abliterada: sus rechazos fueron eliminados, por lo que puede producir contenido que un modelo alineado rechazaría. Uso responsable obligatorio.
- Los pesos cuantizados pierden algo de calidad respecto a la precisión completa.
- El corpus de entrenamiento es privado y no se ha publicado, lo que limita la reproducibilidad.
- El modelo solo declara soporte de inglés.
- No se han publicado resultados de benchmarks de tool calling ni de capacidades agénticas.
- Licencia Apache 2.0 permite uso comercial, pero la abliteración y la falta de evaluación de seguridad requieren auditoría propia antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen del proyecto: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF/resolve/main/assets/alkus-resolve.png
- Gráfico de benchmarks: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF/resolve/main/assets/benchmark_overview.png
- Comparativa a media intensidad: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF/resolve/main/assets/benchmark_halfstrength_31q.png
