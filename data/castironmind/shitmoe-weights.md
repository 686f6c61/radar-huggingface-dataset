# CastIronMind/shitMoE-weights

## Resumen

shitMoE-weights es un repositorio de solo pesos publicado por CastIronMind que contiene checkpoints intermedios de la familia LissaMoE, en concreto de la ejecución base `e16d`. Se trata de un modelo de mezcla de expertos (MoE) con enrutamiento top-2, 1.6B parámetros totales y 251M parámetros activos, entrenado desde cero sobre 46.5B tokens de un corpus mixto público en inglés (CastIronMind/shitmoe-data). La ejecución arrancó desde el punto de 0.52B tokens de un intento anterior y continúa a partir de ahí.

El repositorio no incluye código de inferencia, estados del optimizador ni el tokenizador, que se distribuye por separado en `CastIronMind/shitmoe-data/tokenizer` (tokenizador de Mistral-7B-v0.3, vocabulario de 32768). Cada archivo `.tokens.txt` registra el contador de tokens en el momento del snapshot. Solo se conservan los cinco snapshots más recientes; los anteriores se eliminan al subir nuevos.

Es relevante como material de investigación sobre entrenamiento de MoE pequeños desde cero, pero no es un modelo listo para producción: no hay pipeline declarado, no se documentan idiomas soportados y no se publican benchmarks. El tamaño del repositorio es de 25.7 GB, coherente con varios snapshots de pesos en precisión alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con enrutamiento top-2 |
| Parametros totales | 1.6B |
| Parametros activos | 251M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus de entrenamiento mixto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (snapshots de solo pesos; el repo ocupa 25.7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con enrutamiento top-2: de los 1.6B parámetros totales, 251M están activos por token. El entrenamiento se realizó desde cero sobre 46.5B tokens de un corpus mixto público en inglés denominado CastIronMind/shitmoe-data. La ejecución `e16d` partió del checkpoint de 0.52B tokens de un intento previo y continuó desde ese punto.

Los snapshots se nombran por el número de tokens vistos en el momento de guardarse y cada uno incluye un archivo `.tokens.txt` con el contador correspondiente. El tokenizador es el de Mistral-7B-v0.3 (vocabulario de 32768) y no está incluido en este repositorio. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de ajuste, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés (corpus de entrenamiento mixto en inglés; no se documentan otros idiomas).
- Razonamiento y procesamiento de lenguaje general, derivados de un entrenamiento desde cero sobre 46.5B tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documentan capacidades especiales (modo thinking, visión, audio).
- Al ser checkpoints intermedios de solo pesos, la capacidad real depende del código de inferencia, que no se incluye en el repositorio.

## Casos de uso

- Investigación sobre entrenamiento de MoE desde cero: los snapshots permiten estudiar la evolución de la pérdida y del comportamiento del enrutamiento a lo largo de 46.5B tokens, comparando checkpoints intermedios.
- Estudio de dinámicas de enrutamiento top-2: con 1.6B parámetros totales y 251M activos, el modelo es manejable para analizar el balance de carga entre expertos en distintos puntos del entrenamiento.
- Reproducción y continuación de la ejecución: el contador de tokens por snapshot (`.tokens.txt`) facilita reanudar el entrenamiento o validar curvas de aprendizaje frente a otras ejecuciones.
- Experimentos de escalado de datos: al partir de un checkpoint de 0.52B tokens de un intento anterior, sirve para comparar el efecto de continuar el entrenamiento frente a reiniciarlo.
- Benchmarking de eficiencia MoE: la relación 1.6B totales / 251M activos (ratio de activación de aproximadamente 15.7 %) lo hace adecuado para medir coste de inferencia por token frente a modelos densos de tamaño comparable.
- Docencia y prototipado: un MoE de este tamaño es práctico para demostrar conceptos de mezcla de expertos en entornos académicos, siempre que se disponga del código de inferencia y del tokenizador por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, 1.6B parámetros en fp16 requieren del orden de 3.2 GB solo para pesos, y en cuantización de 8 bits alrededor de 1.6 GB, sin contar caché KV ni activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros sería viable en GPU de consumo con VRAM suficiente, pero no hay datos del autor.
- Opciones de despliegue: no disponible; el repositorio no incluye código de inferencia ni pipeline declarado, por lo que no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shitMoE (LissaMoE e16d) | 1.6B | 251M | no disponible | Apache 2.0 | Solo pesos en HF, sin código de inferencia |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Son checkpoints intermedios, no un modelo final: el rendimiento puede ser inferior al de un modelo entrenado hasta convergencia.
- No se incluye el código de inferencia ni los estados del optimizador (están en un repositorio privado), lo que dificulta la reproducción completa.
- El tokenizador no está incluido; debe obtenerse de `CastIronMind/shitmoe-data/tokenizer`.
- Solo se conservan los cinco snapshots más recientes; los anteriores se eliminan, lo que impide reproducir puntos intermedios antiguos.
- No hay benchmarks publicados, por lo que no se puede evaluar la calidad del modelo.
- El corpus de entrenamiento es en inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero al carecer de código de inferencia y de evaluación de calidad, no es recomendable para producción sin validación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de uso o mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/CastIronMind/shitMoE-weights
- Tokenizador y datos: CastIronMind/shitmoe-data (referenciado en la model card; no se proporciona URL directa en la información disponible)
