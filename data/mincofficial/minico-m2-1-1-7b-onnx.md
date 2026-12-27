# Mincofficial/Minico-M2.1-1.7B-ONNX

## Resumen

Minico M2.1 es un modelo de razonamiento de 1,7B parámetros desarrollado por Mincofficial, obtenido por ajuste fino a partir de Minico M2, que a su vez deriva de LFM3-1.7B de Liquid AI. Este repositorio concreto es la compilación ONNX cuantizada a 4 bits, pensada para inferencia en navegador mediante WebGPU (es la variante que ejecuta la demo de Mincofficial).

La principal innovación de M2.1 es la gestión del presupuesto de razonamiento: el usuario elige cuánto puede "pensar" el modelo (`low`, `medium` o `high`), con `medium` por defecto. Según la model card, esta estrategia reduce el número de tokens generados un 42 % respecto a LFM3-1.7B manteniendo una puntuación similar (72,2 frente a 73,4).

Es relevante para desarrolladores que necesitan un modelo pequeño de razonamiento desplegable en entornos de recursos limitados, especialmente aplicaciones web con WebGPU, a un coste de cómputo menor que alternativas de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeño con razonamiento explícito (etiquetas think); arquitectura base no detallada en la información disponible |
| Parametros totales | 1,7B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (ONNX q4f16); el repositorio contiene `model_q4f16.onnx` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx` + `onnx/model_q4f16.onnx_data`, ~1,4 GB) |

## Arquitectura y entrenamiento

Minico M2.1 se construye como ajuste fino sobre Minico M2 (1.7B), que a su vez parte de LFM3-1.7B de Liquid AI. El modelo incorpora un mecanismo de razonamiento previo a la respuesta, con control explícito del presupuesto de pensamiento (`low`, `medium`, `high`) y un mecanismo de cierre temporal ("counts how long it has been thinking, and wraps up in time"), que en la model card se describe como gestión del tiempo de pensamiento.

No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO, más allá de que es un ajuste fino de M2. Esta compilación ONNX cuantizada a 4 bits es una derivación del modelo en precisión completa; los resultados publicados se refieren a la versión completa, no a los archivos de este repositorio. La model card señala además que la carga con Transformers.js no ha sido probada y recomienda un mensaje de sistema con el nombre del modelo.

## Capacidades

- Generación de texto conversacional y razonamiento antes de responder (etiquetas think).
- Modo de razonamiento configurable por presupuesto (`low` / `medium` / `high`), orientado a reducir tokens generados.
- Modelo compacto apto para ejecución en navegador con WebGPU.
- Inferencia mediante ONNX runtime con pesos cuantizados a 4 bits.
- No se documenta soporte de tool calling, visión, audio ni capacidades multimodales.
- Idiomas soportados no documentados.

## Casos de uso

- Demo interactiva en web: el modelo se ejecuta íntegramente en el navegador con WebGPU (es la variante usada por el autor en su demo), permitiendo razonamiento sin backend.
- Chat ligero embebido en aplicaciones de escritorio: ONNX permite integrar la inferencia en aplicaciones con ONNX Runtime sin GPU dedicada.
- Prototipado rápido de agentes de razonamiento con presupuesto de cómputo controlable mediante los niveles `low`/`medium`/`high`.
- Asistentes de texto en entornos con hardware modesto: el tamaño de 1,7B cuantizado a 4 bits reduce la huella de memoria y los requisitos de VRAM.
- Evaluación académica de técnicas de control de tokens de razonamiento: M2.1 documenta reducción de tokens con rendimiento comparable a su base, útil para estudiar trade-offs de eficiencia.
- Aplicaciones de generación de texto en contexto educativo o experimental donde se quiere un modelo pequeño y de código disponible bajo licencia abierta (con las restricciones de la LFM Open License).

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo en precisión completa (no a esta compilación ONNX), con el setting `medium` por defecto:

| Modelo | Puntuación | Tokens | Notas |
|---|---|---|---|
| Minico M2.1 (default, medium) | 72,2 | 5.070 | — |
| LFM3-1.7B | 73,4 | — | 42 % más tokens que M2.1 |
| Minico M2 | 75,5 | 6.931 | — |
| MiniCPM5-2B | 75,8 | 8.705 | — |
| Minico M2.1 (`high`) | 75,2 | no disponible | — |

Con respuestas limitadas a 16k tokens, M2.1 obtiene 70,7 frente a 63,8 de LFM3-1.7B (+7 puntos) con un 24 % menos de tokens. El nombre del benchmark no está especificado en la información disponible. No hay benchmarks de esta build ONNX 4-bit en cuantización.

## Requisitos de hardware

- VRAM estimada: ~1,4 GB para los ficheros del repo (cuantización 4 bits); memoria en ejecución adicional para activaciones y KV cache no documentada.
- Con 1,7B parámetros cuantizados a 4 bits, el modelo cabe en GPUs de consumo, aunque la información disponible no especifica modelos concretos (RTX 4090, etc. no están detallados).
- Opción de despliegue principal: ONNX Runtime con WebGPU en navegador; también ONNX Runtime en servidor/escritorio.
- Transformers.js: la model card indica que la carga no ha sido probada.
- vLLM, llama.cpp, Ollama y TGI: no documentados para esta build; el formato ONNX no es directamente compatible con estas herramientas sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (label de la card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2.1 | 1,7B | no disponible | 72,2 (medium) / 75,2 (high) | LFM Open License v1.0 | Hugging Face (ONNX 4-bit y versión principal) |
| LFM3-1.7B | 1,7B | no disponible | 73,4 | LFM Open License v1.0 | Hugging Face (Liquid AI) |
| Minico M2 | 1,7B | no disponible | 75,5 | LFM Open License v1.0 | Hugging Face |
| MiniCPM5-2B | 2B | no disponible | 75,8 | no disponible | Hugging Face |

M2.1 se posiciona en eficiencia de tokens frente a su base, sacrificando algo de puntuación en el nivel por defecto, recuperable activando el modo `high`.

## Limitaciones y advertencias

- Solo se han publicado resultados del modelo en precisión completa; esta build cuantizada a 4 bits en ONNX no tiene benchmarks verificados.
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales superiores a 10 millones de dólares, que no pueden usarlo comercialmente.
- Al distribuir derivados hay que incluir `LICENSE` y los avisos de `MODIFICATIONS.md`.
- No se documentan los idiomas soportados, lo que impide garantizar calidad multilingüe.
- No se especifica la longitud de contexto ni la arquitectura concreta del transformer.
- No se documentan tool calling ni capacidades multimodales.
- Al ser un modelo pequeño de razonamiento, existe riesgo de alucinación y errores en tareas complejas, coherente con el trade-off documentado de tokens y puntuación.
- La carga con Transformers.js no está verificada; para que reconozca su identidad se recomienda enviar el mensaje de sistema indicado en la model card.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: comunidad y soporte mínimos.

## Enlaces

- Modelo (este repositorio): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B-ONNX
- Modelo base (versión principal): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Minico M2: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Demo WebGPU: https://minico.mincoffical.codes/try/
- Modelo origen (Liquid AI LFM3-1.7B): referencia en la model card, URL no incluida en la información proporcionada
- Licencia LFM Open License v1.0: fichero `LICENSE` del repositorio
