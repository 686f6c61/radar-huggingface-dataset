# arthurblg1802/AtoMinima

## Resumen

AtoMinima es un modelo de lenguaje de 420 parámetros entrenado desde cero por el usuario arthurblg1802. Se trata de un transformer decoder-only a nivel de carácter, con una sola capa, dimensión de modelo 4 y una única cabeza de atención. No es un modelo destinado a uso productivo: su propósito declarado es servir como cota inferior experimental para comparar con modelos de mayor tamaño en tareas de evaluación de modelos pequeños.

El modelo se entrenó sobre 370 millones de caracteres extraídos de una porción de 10 millones de caracteres del dataset FineWeb-edu (sample-10BT). Con 42 identificadores de vocabulario (letras minúsculas, dígitos, espacio y algunos signos de puntuación), su ventana de contexto es de 256 caracteres. El checkpoint completo ocupa 11 KB y se distribuye junto a un único archivo de código de 90 líneas que implementa modelo y tokenizador solo con PyTorch.

Su relevancia es metodológica, no práctica: establece un suelo de rendimiento para benchmarks de razonamiento y lenguaje en modelos de escala extrema, y demuestra que es posible entrenar y publicar un modelo completo con un coste computacional mínimo. La licencia Apache-2.0 permite reutilizarlo libremente con fines de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, causal |
| Parámetros totales | 420 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantización | no disponible (el checkpoint ya ocupa 11 KB) |
| Idiomas soportados | en (entrenado en inglés; la salida generada no es inglés legible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado en `atominima.py`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una sola capa, pre-normalización mediante LayerNorm, anchura d_model de 4 y una única cabeza de atención con dimensión 4. La red feed-forward va de 4 a 16 y vuelve a 4 con activación GELU. Los embeddings de entrada y salida están atados y el vocabulario consta de 42 identificadores. Las posiciones se codifican con sinusoides fijas y no se aplica dropout. El tokenizador es a nivel de carácter: `a-z 0-9 space . , ' \n` más un token desconocido.

El entrenamiento utilizó 370 millones de caracteres de una porción de 10 millones de caracteres del dataset FineWeb-edu (sample-10BT). No se documentan fases de RLHF, DPO ni ajuste por instrucciones; es un modelo base. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La pérdida de validación sobre 1 millón de caracteres reservados es de 3,8371 bits por byte.

## Capacidades

- Generación de texto a nivel de carácter, sin capacidad lingüística utilizable según el propio autor.
- No dispone de razonamiento, matemáticas, código ni visión funcionales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (solo inglés en entrenamiento y sin fluidez).
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Cota inferior en benchmarks de modelos pequeños: se usa como referencia mínima para calibrar cuánto se aleja del azar un modelo mayor en HellaSwag, ARC o PIQA.
- Docencia y divulgación: implementación completa de 90 líneas con solo PyTorch que permite explicar tokenización por carácter, atención y entrenamiento desde cero.
- Pruebas de infraestructura de despliegue: al ocupar 11 KB, sirve para validar pipelines de carga de safetensors con código personalizado antes de usar modelos reales.
- Investigación sobre ruido estadístico en evaluaciones: sus puntuaciones cercanas al azar permiten estudiar la varianza de benchmarks con pocas elecciones.
- Reproducibilidad de entrenamiento a escala mínima: referencia para experimentos de entrenamiento con presupuesto computacional casi nulo.
- Test de integración en librerías: útil para verificar el soporte de `trust_remote_code` y de arquitecturas no estándar en herramientas de carga de modelos.

## Benchmarks y rendimiento

Evaluación zero-shot, puntuada como log-verosimilitud media por byte sobre cada opción de respuesta y argmax de las opciones, con splits completos.

| Benchmark | AtoMinima | Azar |
|---|---:|---:|
| HellaSwag | 25,53 % | 25,00 % |
| ARC-Easy | 26,98 % | 25,00 % |
| ARC-Challenge | 26,02 % | 25,00 % |
| PIQA | 49,13 % | 50,00 % |
| ArithMark-3.0 | 30,70 % | 25,00 % |
| Open SLM index | +1,62 | 0,00 |

Pérdida de validación sobre datos reservados: 3,8371 bits por byte.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB; el checkpoint pesa 11 KB y el modelo tiene 420 parámetros.
- GPU recomendadas: cualquier GPU, incluso integrada; no requiere aceleración dedicada.
- Cabe en cualquier GPU de consumo y en CPU sin problema.
- Opciones de despliegue: PyTorch con el archivo `atominima.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; a esta escala son irrelevantes en la práctica.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de escala similar en la documentación proporcionada. Los modelos de referencia habituales en la categoría de modelos minúsculos (por ejemplo, variantes de menos de un millón de parámetros) no aparecen citados en la model card, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtoMinima | 420 | 256 caracteres | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin capacidad lingüística utilizable: el texto generado no es inglés legible, según el propio autor.
- Puntuaciones en benchmarks dentro del ruido respecto al azar, salvo ArithMark-3.0, que queda por debajo del 50,80 % alcanzable respondiendo siempre el segundo número más pequeño.
- Contexto muy limitado: 256 caracteres, insuficiente para cualquier tarea conversacional o de documento.
- Vocabulario restringido a 42 identificadores: no cubre mayúsculas, acentos ni la mayor parte de la puntuación.
- Sesgos conocidos: no documentados, aunque el entrenamiento sobre FineWeb-edu puede arrastrar sesgos del corpus original.
- Riesgo de alucinación: total, al no existir modelado del lenguaje real.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no es funcional para producción.
- Requiere `trust_remote_code` o la presencia de `atominima.py` en el path para cargarse, al usar código personalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurblg1802/AtoMinima
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
