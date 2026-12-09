# MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF

## Resumen

Alkus Resolve 27B es un ajuste fino (fine-tune) de razonamiento sobre Qwen3.8-27B desarrollado por MK4-Research, distribuido exclusivamente en formato GGUF para su uso en llama.cpp, LM Studio y runtimes compatibles. El modelo parte de una base Qwen3.8-27B a la que se le ha aplicado una "abliteración" (proyección fuera de los pesos de la dirección de rechazo) y sobre la que se ha fusionado un adaptador LoRA entrenado con QLoRA sobre 1.299 filas privadas de razonamiento agéntico, de código y de verificación de soluciones.

La propuesta central del modelo no es ampliar el conocimiento del base, sino cambiar su estilo de razonamiento: respuestas más compactas y decisivas. Según el autor, el base tiende a extenderse y agota el presupuesto de tokens antes de llegar a una respuesta; Alkus Resolve reduce la mediana de tokens por respuesta en GPQA-Diamond de 4.096 a 576, manteniendo (en su arnés local) una precisión superior.

El detalle técnico más relevante es la decisión de fusionar el adaptador a media intensidad (escala efectiva 1.0 frente al alpha/r = 2.0 con el que fue entrenado): a plena intensidad el modelo dejaba de razonar demasiado pronto en preguntas difíciles. Es, por tanto, un modelo de 27B (26.896 millones de parámetros) con licencia Apache 2.0, pensado para despliegue local en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B), ajuste fino LoRA fusionado |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q5_K_M (19,2 GB) y Q4_K_M (16,5 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Qwen3.8-27B (revisión 1d4bf0f), sobre el que se aplicó primero una abliteración: la dirección de rechazo se proyecta fuera de los pesos antes de la fusión. Sobre esa base abliterada se entrenó un adaptador QLoRA con cuantización 4-bit NF4, rango r=16, alpha=32 (alpha/r = 2.0), dropout 0.05, sobre las proyecciones de atención (q/k/v/o) y de MLP (gate/up/down), con tasa de aprendizaje 1e-4 y decaimiento coseno, en 2 GPUs T4 en Kaggle.

El checkpoint publicado corresponde al final de la época 1 de una ejecución de 2 épocas (paso 78, pérdida en validación 0.834). El corpus de entrenamiento son 1.299 filas privadas de razonamiento: ejemplos agénticos y de código, ejemplos de "encontrar el bug" y "refutar la afirmación", y ejemplos correctivos verificados por ejecución que modelan la comprobación de una solución contra una entrada adversarial. El corpus no se publica. La innovación destacable es la fusión a media intensidad: el adaptador se entrena a alpha/r = 2.0 pero se fusiona con escala efectiva 1.0, porque a plena intensidad el modelo dejaba de razonar prematuramente (mediana de 317 tokens y 58,1% en GPQA frente a 80,6% a media intensidad). El formato de chat es la plantilla nativa de Qwen, con un bloque de razonamiento (etiquetas think) antes de la respuesta.

## Capacidades

- Generación de texto conversacional con bloque de razonamiento previo a la respuesta (thinking mode nativo de la plantilla Qwen).
- Razonamiento de múltiples pasos con estilo compacto y decisivo: el autor lo describe como "trabaja el problema, comprueba el paso del que menos seguro está y se compromete con una respuesta".
- Generación de código, con resultados medidos en MBPP y MBPP+ (EvalPlus).
- Razonamiento agéntico y de código, según la composición del corpus de entrenamiento.
- Verificación y corrección de soluciones: los datos incluyen ejemplos correctivos verificados por ejecución y comprobación contra entradas adversariales.
- Razonamiento científico de nivel graduate (GPQA-Diamond) con presupuesto de tokens acotado.
- Compatibilidad con llama.cpp, LM Studio y runtimes GGUF compatibles; Flash Attention soportado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Visión y audio: no disponibles.

## Casos de uso

- Razonamiento científico con presupuesto de tokens acotado: en pipelines donde el coste por token importa, el modelo responde preguntas de nivel GPQA en una mediana de 576 tokens frente a los 4.096 del base, lo que reduce latencia y coste en entornos de inferencia local.
- Asistente de depuración de código: los datos de entrenamiento incluyen ejemplos de "encontrar el bug" y de corrección verificada por ejecución, por lo que encaja en flujos donde el modelo debe localizar el fallo y proponer un parche comprobable.
- Generación de código en pipelines de CI: con 82,7% pass@1 en MBPP (test split) y 78,0% en MBPP+ (EvalPlus), es adecuado para tareas de generación de funciones con tests ejecutables, siempre que se validen con la suite del proyecto.
- Despliegue local en estación de trabajo Apple Silicon: el archivo Q5_K_M corre íntegramente en GPU en un M2 Max de 32 GB a unos 11 tokens por segundo, lo que permite un asistente de razonamiento privado sin conexión.
- Revisión crítica de afirmaciones: los ejemplos de "refutar la afirmación" del corpus lo orientan a tareas de verificación de hipótesis y contraste de argumentos en documentación técnica.
- Prototipado de agentes de razonamiento: al emitir un bloque de razonamiento antes de la respuesta, es útil para construir agentes que necesitan trazas intermedias auditables, aunque el soporte explícito de tool calling no está documentado.
- Evaluación comparativa de estilos de razonamiento: sirve como referencia para estudiar el efecto del presupuesto de tokens en la precisión, dado que el autor publica la comparación entre media y plena intensidad del adaptador.

## Benchmarks y rendimiento

Resultados del arnés local del autor (opción múltiple barajada para GPQA, tests unitarios ejecutados para MBPP, temperatura 0.6, tope de 4.096 tokens, semillas fijas):

| Benchmark | Alkus Resolve | Qwen3.8-27B base abliterado (sin adaptador) | Mismo adaptador a plena intensidad |
|---|---|---|---|
| GPQA-Diamond, primeras 31 preguntas (accuracy) | 25/31 = 80,6% | 20/31 = 64,5% | 18/31 = 58,1% |
| Tokens medianos por respuesta (GPQA) | 576 | 4.096 | 317 |
| Respuestas cortadas a 4.096 tokens | 5 de 31 | 19 de 31 | 3 de 31 |

| Coding, pass@1 | Alkus Resolve |
|---|---|
| MBPP, test split (150 problemas) | 124/150 = 82,7% |
| MBPP+, EvalPlus (378 problemas) | 295/378 = 78,0% |

Advertencias del propio autor: la cifra publicada por Qwen para GPQA en Qwen3.8-27B vanilla es 89,2, pero medida con su propio setup y no comparable con este arnés. GPQA se midió solo sobre las primeras 31 de las 198 preguntas de GPQA-Diamond, de modo que una sola pregunta mueve la puntuación unos 3 puntos; los números deben tratarse como indicativos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 16,5 GB en disco y Q5_K_M 19,2 GB; con overhead de contexto (16.384 tokens) conviene reservar del orden de 20-24 GB para Q4_K_M y 23-27 GB para Q5_K_M.
- Cabe en GPU de consumo de gama alta con 24 GB o más (RTX 3090, RTX 4090) para Q4_K_M; Q5_K_M va más ajustado en 24 GB y depende del tamaño de contexto y de la cuantización de la caché KV.
- Verificado por el autor: en un Apple M2 Max de 32 GB, el Q5_K_M corre íntegramente en GPU a unos 11 tokens por segundo.
- GPU de centro de datos (A100, H100) no son necesarias para estas cuantizaciones, pero permitirían contextos mayores y mayor throughput; no se publican cifras de latencia ni throughput para ellas.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y runtimes GGUF compatibles. Parámetros sugeridos: temperatura 0.6, top_p 0.95, top_k 20, Flash Attention activado.
- Ejemplo de arranque: `llama-server -m Alkus-Resolve-27B-Abliterated-Q5_K_M.gguf -ngl 999 -fa on -c 16384 --temp 0.6 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond | Licencia | Formato |
|---|---|---|---|---|---|
| Alkus Resolve 27B | ~26,9B | no disponible (ejemplo a 16.384) | 80,6% (31 preguntas, arnés propio) | Apache 2.0 | GGUF |
| Qwen3.8-27B base abliterado (sin adaptador) | ~26,9B | el del base | 64,5% (mismo arnés) | Apache 2.0 (base) | safetensors/GGUF según distribución |
| Qwen3.8-27B vanilla | ~26,9B | el del base | 89,2% (setup de Qwen, no comparable) | Apache 2.0 | safetensors/GGUF |
| Otras alternativas de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación solo es significativa contra el propio base y contra la variante a plena intensidad, porque son los únicos datos medidos con el mismo arnés. No se dispone de datos de benchmarks de terceros para situar el modelo frente a otras familias de tamaño similar.

## Limitaciones y advertencias

- GPQA se midió sobre las primeras 31 de las 198 preguntas de GPQA-Diamond: cada pregunta mueve la puntuación unos 3 puntos, así que los resultados son indicativos y no definitivos.
- El modelo sigue agotando el tope de 4.096 tokens en algunas preguntas difíciles (5 de 31 en la medición del autor).
- La fusión a media intensidad atenúa todo lo que aporta el fine-tune, no solo el razonamiento corto; es un compromiso deliberado de despliegue.
- La base está abliterada: se han eliminado sus rechazos, por lo que puede producir contenido que un modelo alineado rechazaría. Uso responsable obligatorio.
- Las cuantizaciones GGUF pierden algo de calidad respecto a precisión completa; Q4_K_M no se ha evaluado por separado.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- El corpus de entrenamiento es privado y no se publica, lo que limita la reproducibilidad y la auditoría de sesgos.
- No se documentan resultados de sesgo, toxicidad ni robustez frente a jailbreaks; la abliteración agrava este riesgo.
- El soporte de tool calling y de agentes no está documentado explícitamente, pese a que el corpus incluya datos agénticos.
- El repositorio no tiene descargas ni likes en el momento de la consulta y procede de un autor de investigación independiente; conviene validar el modelo en el caso de uso propio antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen del modelo: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF/resolve/main/assets/alkus-resolve.png
- Gráfica de resultados GPQA: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF/resolve/main/assets/benchmark_gpqa.png
- Gráfica de resultados de código: https://huggingface.co/MK4-Research/Alkus-Resolve-27B-Abliterated-GGUF/resolve/main/assets/benchmark_coding.png
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
