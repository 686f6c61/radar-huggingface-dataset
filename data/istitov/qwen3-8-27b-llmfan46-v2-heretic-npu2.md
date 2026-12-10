# istitov/Qwen3.8-27B-llmfan46-v2-Heretic-NPU2

## Resumen

Qwen3.8-27B-llmfan46-v2-Heretic-NPU2 es una conversión no oficial de un modelo denso de 27.000 millones de parámetros derivado de Qwen/Qwen3.8-27B, publicado por el usuario istitov. El modelo de origen es la segunda build "Heretic" de llmfan46, en la que se aplicó una ablación de rangos arbitrarios (Heretic 2.2.0.dev0) para reducir la tasa de rechazos del modelo original sin reentrenar. Esta conversión reempaqueta y recuantiza ese modelo en formato Q4NX para ejecutarlo exclusivamente sobre NPUs AMD XDNA 2 (Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM.

La relevancia del artefacto es doble: por un lado, permite ejecutar un modelo de 27B con cabeza de predicción multi-token (MTP) de forma local en un portátil Ryzen AI, sin GPU dedicada ni servicios en la nube; por otro, mantiene el comportamiento "descenSorado" del modelo de origen, con una tasa de rechazos declarada de 9/100 frente a 100/100 del Qwen3.8 original. La conversión conserva la cabeza MTP, que actúa como borrador especulativo durante la decodificación.

No es un GGUF ni un modelo cargable en Transformers, llama.cpp u Ollama: depende de kernels xclbin propios del catálogo de FastFlowLM y de su plantilla de chat Qwen3.8. El repositorio ocupa 35,2 GB y la descarga indicada es de 18,1 GB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de predicción multi-token (MTP) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens por defecto; 8.192 probados; FastFlowLM documenta hasta 16.377 desde 1.0.13 |
| Tipos de cuantizacion | Q4NX (formato propio de FastFlowLM, 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no GGUF, no safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27B con una cabeza de predicción multi-token (MTP) preservada del modelo original. La cabeza MTP actúa como modelo borrador durante la decodificación especulativa: propone tokens que el modelo principal verifica. Desde FastFlowLM 1.0.14, los borradores se comprueban con muestreo especulativo estándar, de modo que la salida muestreada sigue la distribución propia del modelo. El pipeline declarado es image-text-to-text, por lo que acepta entradas de texto e imagen.

Esta conversión concreta no entrena nada: solo recuantiza y reempaqueta los pesos del modelo de llmfan46 (Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2) al formato Q4NX de FastFlowLM y los vincula a los kernels stock de la familia qwen3.8-mtp. La modificación de comportamiento proviene de la ablación de rangos arbitrarios aplicada por llmfan46 con Heretic 2.2.0.dev0, que suprime la tendencia a rechazar peticiones editando los pesos. Según las mediciones del autor del modelo de origen (realizadas antes de la conversión), la divergencia KL respecto al Qwen3.8 original es de 0,0037, frente a 0,0244 de su build Ultra anterior, lo que indica que esta v2 se mantiene más cerca del modelo stock. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con plantilla de chat Qwen3.8 propia de FastFlowLM.
- Modo de razonamiento (thinking): el registro de FastFlowLM marca el modelo como modelo de pensamiento, con etiquetas think en la plantilla.
- Entrada de imágenes junto con texto (pipeline image-text-to-text), lo que habilita tareas de descripción y pregunta-respuesta sobre imágenes.
- Decodificación especulativa mediante la cabeza MTP preservada, con verificación por muestreo especulativo estándar desde FastFlowLM 1.0.14.
- Tasa de rechazos reducida: 9/100 medidas por llmfan46 frente a 100/100 del Qwen3.8 stock, con la advertencia de que las cifras se midieron antes de la conversión y con baselines distintos entre builds.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en portátil con NPU: ejecutar un modelo de 27B en un Ryzen AI 300 sin GPU dedicada ni conexión a la nube, usando `flm run` con `--model-dir` y contexto de 8.192 tokens. Adecuado para entornos con requisitos de privacidad donde los datos no pueden salir del dispositivo.
- Servicio de chat local mediante API: levantar el modelo con `flm serve` (identificador `qwen3.8-27b-llmfan46-v2-heretic-npu2:local`) para integrarlo en aplicaciones internas que consuman un endpoint compatible, manteniendo todo el cómputo en la NPU.
- Asistencia en redacción de ficción y guiones: el modelo de origen fue modificado para reducir rechazos en contenido que otros modelos declinan, lo que resulta útil en escritura creativa con temáticas sensibles, siempre con revisión humana y capas de moderación propias.
- Trabajo de seguridad y análisis de contenido: la reducción de rechazos permite analizar y describir material que modelos stock rechazarían, como parte de auditorías, clasificación de contenido o investigación de amenazas, con las salvaguardas adecuadas.
- Procesamiento de documentos con imágenes en local: al aceptar texto e imagen, puede emplearse para extraer información de capturas, formularios escaneados o diagramas en flujos offline sobre el portátil.
- Experimentación con decodificación especulativa: la cabeza MTP preservada permite estudiar el rendimiento de la decodificación especulativa sobre NPU con muestreo verificado, útil para investigación en eficiencia de inferencia.
- Prototipado de asistentes con razonamiento largo: el modo thinking y un contexto de hasta 16.377 tokens (según documentación de FastFlowLM) permiten cadenas de razonamiento extensas en tareas de análisis, aunque con la latencia indicada más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos son de velocidad y de comportamiento de rechazos:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion | 2,4–3,7 tokens/s | Con cabeza MTP como borrador, en Ryzen AI 9 HX 370 |
| Rechazos | 9/100 | Medido por llmfan46 antes de la conversion |
| Rechazos del Qwen3.8 stock | 100/100 | Baseline del autor del modelo de origen |
| Divergencia KL frente al original | 0,0037 | Medida por llmfan46 antes de la conversion |

## Requisitos de hardware

- NPU AMD XDNA 2 exclusivamente (Ryzen AI 300 y posteriores). No funciona en GPU ni CPU.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU. La descarga es de 18,1 GB y el repositorio ocupa 35,2 GB en disco.
- GPU recomendadas: ninguna; el runtime no soporta aceleración por GPU para este artefacto.
- Cabe en hardware de consumo: sí, en portátiles con Ryzen AI 300 (por ejemplo, Ryzen AI 9 HX 370), que es el entorno en el que se probó.
- Despliegue: FastFlowLM 1.0.15 o posterior en Linux (Windows no probado), con `flm run` o `flm serve`. Para versiones anteriores o instalaciones registradas, la herramienta comunitaria `flm-add` copia la lista de modelos, añade la entrada y enlaza los kernels stock. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,4–3,7 tokens/s de decodificación con la cabeza MTP en Ryzen AI 9 HX 370; es una velocidad baja para uso interactivo exigente.
- Contexto: 4.096 tokens por defecto; 8.192 probados; FastFlowLM documenta hasta 16.377 desde 1.0.13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-llmfan46-v2-Heretic-NPU2 (este) | 27B denso + MTP | 4.096 por defecto; hasta 16.377 documentado | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | 9/100 rechazos; 2,4–3,7 tok/s |
| istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 | 27B denso + MTP | no disponible | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | Build Ultra del mismo autor; KL 0,0244; más alejado del stock |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | 27B denso + MTP | no disponible | Pesos originales (no Q4NX) | no disponible | Modelo de origen de esta conversión |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | safetensors / Transformers | no disponible | Modelo stock; 100/100 rechazos según llmfan46 |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad entre estas variantes.

## Limitaciones y advertencias

- El modelo de origen fue modificado deliberadamente para rechazar menos. Puede producir contenido dañino, ofensivo o falso que otros modelos declinan; la responsabilidad de uso y de las capas de moderación recae en el desplegador.
- Los rechazos están reducidos, no eliminados, y las cifras de 9/100 son del autor del modelo de origen, medidas antes de la conversión; la cuantización puede alterarlas en cualquier dirección.
- Las cifras de rechazos de esta build y de la Ultra no son directamente comparables porque llmfan46 las midió contra baselines stock distintos (100/100 y 91/100).
- Los efectos de la ablación sobre la capacidad general del modelo son desconocidos.
- Compatibilidad muy restringida: solo NPU AMD XDNA 2 con FastFlowLM 1.0.15 o posterior en Linux; no carga en Transformers, llama.cpp, Ollama ni vLLM, y Windows no fue probado.
- FastFlowLM advierte que no puede verificar que los archivos del repositorio coincidan con los kernels xclbin de la carpeta `Qwen3.8-27B-NPU2` indicada.
- Throughput bajo (2,4–3,7 tokens/s), poco adecuado para aplicaciones interactivas con alta concurrencia.
- Contexto por defecto de solo 4.096 tokens; ampliarlo requiere pasar `--ctx-len` y consume más recursos.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Conversión no oficial, sin afiliación ni respaldo de Qwen, llmfan46, AMD ni el proyecto FastFlowLM.
- Licencia Apache 2.0 declarada, pero el modelo de origen no especifica licencia en la información disponible; conviene verificar antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-v2-Heretic-NPU2
- Modelo de origen: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversión Ultra de la misma serie: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2
- Colección de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
- FastFlowLM (runtime): https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
