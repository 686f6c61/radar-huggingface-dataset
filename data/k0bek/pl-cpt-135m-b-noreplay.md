# k0bek/pl-cpt-135m-b-noreplay

## Resumen

`k0bek/pl-cpt-135m-b-noreplay` es un checkpoint de investigación publicado por el usuario k0bek como parte de una ablación sobre *continued pre-training* (CPT) en polaco. Parte del modelo base `HuggingFaceTB/SmolLM2-135M` y se ha entrenado con pre-entrenamiento continuado en polaco **sin ningún replay de inglés**, es decir, eliminando por completo el porcentaje de datos en la lengua original que habitualmente se mezcla (el célebre 10 %) para evitar el olvido catastrófico.

El objetivo no es ofrecer un modelo utilizable en producción, sino medir empíricamente el coste de prescindir del replay: la ficha del autor indica explícitamente que se publica "por completitud del experimento" y que quien quiera el modelo debería usar la variante `b`. El modelo tiene 139.233.600 parámetros, arquitectura Llama (transformer decoder-only) y una ventana de contexto no especificada en la información disponible.

Es relevante ahora únicamente en el contexto de investigación sobre dinámica de entrenamiento y adaptación lingüística en modelos pequeños: todo el pipeline (modelo, bucle de entrenamiento, trabajo de tokenizador y evaluación) está escrito desde cero en PyTorch, sin clases de modelo de `transformers`, y los pesos se exportaron a formato Hugging Face verificando que los logits coinciden exactamente con el checkpoint original (diferencia absoluta máxima de 0.00e+00).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Llama (base: SmolLM2-135M) |
| Parámetros totales | 139.233.600 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos exportados en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | polaco (pl) e inglés (en) según metadatos; el entrenamiento CPT de esta variante no incluye replay en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de `HuggingFaceTB/SmolLM2-135M`: un transformer decoder-only de 135M de parámetros con tokenizador propio. Sobre ese checkpoint se aplicó un proceso de *continued pre-training* (CPT) específico para polaco, realizado íntegramente con código propio en PyTorch para el modelo, el bucle de entrenamiento, el tratamiento del tokenizador y la evaluación; no se emplean clases de modelo de `transformers` salvo en el test de validación frente a dicha librería. Los pesos finales se exportaron al formato Hugging Face y se comprobó que los logits del checkpoint exportado coinciden exactamente con los del original (diferencia absoluta máxima 0.00e+00).

La innovación metodológica de esta variante concreta es la ausencia total de *replay*: en CPT se suele reintegrar una fracción (habitualmente el 10 %) de datos del idioma original de pre-entrenamiento para mitigar el olvido catastrófico, pero el autor señala que ese número se hereda más que se mide. Esta ejecución existe para cuantificar el coste de eliminarlo. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del corpus polaco ni si hubo fases de RLHF/DPO (es un modelo base de CPT, no un modelo instruido).

## Capacidades

- Generación de texto autoregresiva en polaco e inglés (herencia del modelo base; el CPT de esta variante solo introduce polaco).
- Modelado de la forma del lenguaje: el autor indica que el modelo "maneja la forma, no el conocimiento", es decir, produce polaco gramaticalmente correcto con el registro adecuado pero sin fiabilidad factual.
- No consta soporte de *tool calling* ni de *function calling*.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta modo de razonamiento (*thinking*) ni capacidades de visión o audio.
- No consta ajuste por instrucciones: es un checkpoint de pre-entrenamiento continuado, no un modelo instruct.

## Casos de uso

- Estudio de la dinámica de olvido catastrófico: esta variante permite comparar, frente a la variante con replay (`k0bek/pl-cpt-135m-b`), cuánto rendimiento en inglés se pierde cuando no se mezclan datos del idioma original durante el CPT.
- Ablación comparada de hiperparámetros de CPT: sirve como punto de control en una rejilla de experimentos sobre proporción de replay, tamaño del corpus polaco y duración del entrenamiento.
- Investigación sobre tokenización para polaco: dado que el trabajo de tokenizador forma parte del pipeline propio, el modelo permite analizar el efecto de decisiones de tokenización en un corpus polaco pequeño.
- Validación reproducible de exportación de pesos: el autor documenta la verificación exacta de logits entre PyTorch propio y `transformers`, lo que lo convierte en un ejemplo reproducible de pipeline de exportación sin pérdida.
- Docencia de entrenamiento desde cero en PyTorch: el repositorio y la ficha describen un flujo completo (modelo, bucle de entrenamiento, tokenizador, evaluación) de escala 135M, adecuado para demostrar CPT en un entorno con recursos limitados.
- Análisis de sesgos lingüísticos inducidos por corpora sin replay: al no haber mezcla con inglés, permite estudiar cómo el ajuste monolingüe afecta al comportamiento del modelo en la otra lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor únicamente señala, a modo cualitativo, que al preguntar por las tres ciudades más grandes de Polonia un modelo de esta familia bien ajustado para instrucciones responde en polaco correcto y con el registro adecuado, pero puede alucinar entidades ("Paryż (Francia)" repetido tres veces); no se aportan métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 0,28 GB en fp32 (139.233.600 parámetros × 4 bytes); el repositorio total es de 0,6 GB. Fundamentando en el tamaño de parámetros, en fp16/bf16 serían unos 0,28 GB de pesos y en cuantización INT8/INT4 la huella sería aún menor; no obstante, no se documentan cuantizaciones concretas en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente por tamaño de modelo; no se especifican modelos recomendados por el autor.
- Cabe con holgura en GPU de consumo (RTX 4090, RTX 3060, incluso integradas modernas) y en CPU.
- Opciones de despliegue: `transformers` (librería declarada) y `text-generation-inference` (etiqueta `text-generation-inference` en el Hub); no se documentan compatibilidades explícitas con llama.cpp, Ollama o vLLM, aunque el formato Llama/safetensors facilita su conversión.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | NOTABLE |
|---|---|---|---|---|---|
| `k0bek/pl-cpt-135m-b-noreplay` | 139.233.600 | no disponible | pl, en | Apache-2.0 | Variante de ablación sin replay inglés |
| `k0bek/pl-cpt-135m-b` | no disponible en la información dada | no disponible | no disponible | Apache-2.0 (según licencia declarada en la ficha de esta variante) | Variante recomendada por el autor para uso real |
| `HuggingFaceTB/SmolLM2-135M` | ~135M | no disponible | en (multilingüe parcial no documentado aquí) | Apache-2.0 | Modelo base original sobre el que se aplica el CPT |

Las dos comparativas se basan únicamente en la información proporcionada en esta búsqueda; no se dispone de datos de rendimiento de ninguna de las tres.

## Limitaciones y advertencias

- No es un modelo para usar: la propia model card indica que es una ablación publicada por completitud del experimento y recomienda usar la variante `b`.
- Escala muy reducida (135M): "maneja la forma, no el conocimiento"; alta probabilidad de alucinación factual, ilustrada por el autor con la repetición errónea de "Paryż (Francia)".
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no está documentada; probablemente limitada por el modelo base, pero sin confirmación en la información disponible.
- Limitaciones de idioma: al no incluir replay en inglés, es esperable degradación del rendimiento en inglés y un sesgo hacia el polaco, aunque el autor no aporta mediciones concretas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al tratarse de un artefacto de investigación sin garantías de calidad, no debería desplegarse en producción.
- Caveat de producción: es un checkpoint de pre-entrenamiento (no instruct), sin ajuste de instrucciones ni de seguridad; no se documentan filtros de contenido.
- Otros datos no disponibles: volumen de tokens de entrenamiento, composición del corpus y, en general, todas las métricas cuantitativas de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/k0bek/pl-cpt-135m-b-noreplay
- Variante recomendada por el autor: https://huggingface.co/k0bek/pl-cpt-135m-b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
