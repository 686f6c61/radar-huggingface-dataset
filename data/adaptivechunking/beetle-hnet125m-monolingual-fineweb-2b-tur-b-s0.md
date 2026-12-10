# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-b-s0

## Resumen

Beetle-hnet125m-monolingual-fineweb-2b-tur-b-s0 es un modelo de lenguaje de 124.979.328 parámetros (aproximadamente 125M) desarrollado por el colectivo AdaptiveChunking. Se trata de una ejecución de la arquitectura H-Net a nivel de byte, entrenada con el framework Beetle (repositorio beetle-hnet). El modelo pertenece a una familia de experimentos centrados en la tokenización dinámica por chunks y el procesamiento byte-level, más que en un producto listo para producción.

El entrenamiento se realizó sobre un subconjunto monolingüe de FineWeb de 2.000 millones de bytes, con 19.481 pasos de 32 secuencias de 2.048 bytes cada una. El identificador incluye el código de idioma `tur`, lo que sugiere un foco en turco dentro del conjunto multilingüe de referencia (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my). El objetivo declarado es `parity`, con un schedule de tipo B y dechunking por EMA.

Su relevancia es fundamentalmente de investigación: explora la viabilidad de modelos byte-level con segmentación adaptativa frente a los tokenizadores BPE tradicionales, y publica checkpoints intermedios en una programación logarítmica por fases para estudiar la dinámica de entrenamiento. No es un modelo orientado a despliegue comercial ni a tareas de usuario final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (byte-level, dynamic chunking) |
| Parámetros totales | 124.979.328 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2.048 bytes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | entrenamiento multilingüe de referencia: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; esta ejecución es monolingüe (tur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), checkpoint.pt de PyTorch |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net, una variante de transformer que opera a nivel de byte y aplica chunking dinámico, es decir, agrupa bytes en unidades de cómputo de forma adaptativa en lugar de usar un vocabulario BPE fijo. La ejecución usa `architecture=hnet`, `objective=parity`, `schedule=B` y `dechunk=ema`, con semilla 0. El entrenamiento consistió en 19.481 pasos con batches de 32 secuencias de 2.048 bytes, lo que equivale a unos 1,28 billones de bytes procesados (2.000 millones de bytes de dataset en múltiples épocas).

El repositorio sigue el formato Beetle: ramas `step-N` con checkpoints en una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase del objetivo, más el paso final). Cada rama contiene `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo del entrenador (`training_state/checkpoint.pt`). La rama `main` contiene los pesos del último paso, `log.jsonl`, `final.json` y, al finalizar, las pruebas de frontera FLORES+ en `probe/`. Los pesos atados se almacenan una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados. No se documentan detalles sobre RLHF, DPO ni composición exacta del corpus más allá de FineWeb monolingüe.

## Capacidades

- Generación de texto a nivel de byte, sin tokenizador BPE externo.
- Procesamiento multilingüe potencial (el entrenamiento de referencia cubre 12 idiomas), aunque esta ejecución es monolingüe en turco.
- Segmentación dinámica de secuencias mediante dechunking por EMA.
- Checkpoints intermedios resumibles para investigación de dinámica de entrenamiento.
- Pruebas de frontera FLORES+ publicadas en la rama `main` al finalizar.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre tokenización byte-level: comparar H-Net con arquitecturas BPE en tareas de modelado de lenguaje, usando los checkpoints `step-N` para analizar la evolución del aprendizaje.
- Estudio de dinámica de entrenamiento: la programación logarítmica por fases y el estado resumible permiten reproducir y analizar curvas de pérdida en puntos concretos.
- Experimentos de segmentación adaptativa: evaluar el efecto del dechunking EMA en la calidad de representación sobre corpus turcos.
- Análisis de frontera lingüística: las pruebas FLORES+ de `probe/` sirven para medir el comportamiento en límites de frase y idioma.
- Base para fine-tuning académico: al ser un modelo de 125M con licencia Apache 2.0, puede ajustarse en entornos con recursos limitados para tareas de clasificación o generación corta.
- Reproducibilidad de pipelines Beetle: servir como referencia para validar el framework beetle-hnet en nuevas ejecuciones monolingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 125M parámetros en fp32 se requieren aproximadamente 0,5 GB de pesos, y en fp16 unos 0,25 GB, sin contar activaciones ni el estado del dechunking.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) podría alojar los pesos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 125M, aunque no se documenta soporte oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch y el formato es safetensors más checkpoint.pt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-tur-b-s0 | 124.979.328 | no disponible (secuencias de 2.048 bytes) | Apache 2.0 | Hugging Face, 0 descargas |
| Modelos byte-level comparables | no disponible | no disponible | no disponible | no disponible |
| Modelos de 125M tipo GPT-2 small | ~124M | 1.024 tokens | MIT | amplia |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes; no hay validación comunitaria ni casos de producción documentados.
- Entrenamiento monolingüe en turco: el rendimiento en otros idiomas no está garantizado pese al conjunto multilingüe de referencia.
- Riesgo de alucinación y baja calidad de generación esperables en un modelo de 125M entrenado sobre 2.000 millones de bytes.
- No se documentan sesgos conocidos, pero el corpus FineWeb puede arrastrar sesgos de la web.
- Longitud de contexto efectiva no especificada; las secuencias de entrenamiento son de 2.048 bytes.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de despliegue desaconseja su uso en producción sin evaluación previa.
- El formato de pesos atados requiere respetar `config.json["tied_weights"]` al cargar; ignorarlo puede provocar errores de carga.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-b-s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
