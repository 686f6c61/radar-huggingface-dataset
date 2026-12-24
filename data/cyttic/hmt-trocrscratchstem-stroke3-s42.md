# cyttic/hmt-trocrscratchstem-stroke3-s42

## Resumen

cyttic/hmt-trocrscratchstem-stroke3-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic dentro de un estudio de aumento de datos denominado htr-metrics-transfer. Se basa en una arquitectura TrOCR entrenada desde cero ("scratch") con un esquema de aumento de datos concreto (`stroke3`) y una semilla fija (42), lo que lo convierte en una variante experimental reproducible más que en un modelo de producción generalista.

El modelo tiene 24,9 millones de parámetros y un tamaño de repositorio de apenas 0,1 GB, lo que lo hace muy ligero y apto para despliegue en hardware modesto. Su tarea principal es transcribir texto manuscrito en hebreo (`he`) mediante decodificación CTC, evaluado con las métricas CER (tasa de error de caracteres) y WER (tasa de error de palabras). Su relevancia actual es acotada pero útil: sirve como punto de comparación controlado para medir el efecto de distintas estrategias de aumento de datos en HTR de escritura hebrea.

Según la model card, el modelo se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y obtuvo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje un CER de 0,0772 y un WER de 0,3489.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para HTR, según el nombre del modelo); detalles de capas y configuración no disponibles |
| Parametros totales | 24.928.588 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un transformer encoder-decoder diseñado para reconocimiento de texto en imágenes, aunque la model card no detalla la configuración concreta de capas, dimensiones ocultas ni el tamaño de las imágenes de entrada. La decodificación empleada en evaluación es CTC con decodificación greedy y sin modelo de lenguaje, según se indica en la propia ficha del autor.

El entrenamiento forma parte de un estudio de transferencia de métricas HTR. Se entrenó sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` tras excluir a los escritores del conjunto de desarrollo, aplicando una estrategia de aumento de datos identificada como `stroke3` y con la semilla 42. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (en una tarea de reconocimiento de texto estas técnicas son poco habituales).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en imágenes, orientado a escritura en hebreo.
- Decodificación CTC con decodificación greedy.
- Evaluación optimizada para métricas de transcripción (CER y WER) sin modelo de lenguaje auxiliar.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de documentos históricos en hebreo: el modelo puede transcribir páginas manuscritas escaneadas y servir como base para pipelines de preservación documental, siempre que el uso no sea comercial por la licencia.
- Reproducción de experimentos de aumento de datos: al fijar la semilla 42 y la estrategia `stroke3`, permite replicar exactamente la variante y compararla frente a otras configuraciones del mismo estudio.
- Línea base de referencia en HTR hebreo: con CER 0,0772 y WER 0,3489 sobre HHD Option-B, sirve como punto de partida para medir mejoras de modelos posteriores.
- Prototipado académico de reconocimiento de escritura: su tamaño reducido (24,9 M de parámetros) facilita iterar en entornos de investigación con recursos limitados.
- Evaluación de transferencia de métricas: encaja en estudios que comparan cómo distintas métricas y aumentos afectan a la generalización entre escritores.
- Integración en un pipeline de OCR con postprocesado: al no incluir modelo de lenguaje, puede combinarse con un corrector lingüístico externo para reducir el WER en producción no comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,0772 | HHD Option-B test | Decodificacion greedy, sin LM |
| WER | 0,3489 | HHD Option-B test | Decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) ni comparativas con modelos similares en la información disponible; se trata de un modelo de HTR, por lo que esos benchmarks no son aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 24,9 M de parámetros en safetensors (unos 100 MB en precisión de 32 bits), cabe holgadamente en la mayoría de GPU de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: no se documentan frameworks específicos (vLLM, llama.cpp, Ollama, TGI); al ser un modelo de visión/OCR, los despliegues habituales serían Transformers o exportación a ONNX, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-stroke3-s42 | 24,9 M | no disponible | CER 0,0772 / WER 0,3489 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos TrOCR estándar de Microsoft | no disponible en esta ficha | no disponible | no disponible | licencia MIT (según versión) | Hugging Face |
| Otros modelos del estudio cyttic (otras estrategias de aumento/seed) | ~24,9 M (estimado) | no disponible | no disponible | cc-by-nc-sa-4.0 | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de HTR en hebreo.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso comercial prohibido y obligación de compartir bajo la misma licencia las obras derivadas.
- Entrenado exclusivamente para hebreo; no se ha validado en otros idiomas.
- Al no usar modelo de lenguaje en la decodificación, el WER (0,3489) es notablemente más alto que el CER (0,0772), lo que indica errores a nivel de palabra que un postprocesado lingüístico podría mitigar.
- El conjunto de evaluación HHD Option-B está restringido a los escritores separados del entrenamiento; el rendimiento en escritores o dominios no vistos puede degradarse.
- Riesgo de alucinación en la transcripción de caracteres ambiguos o manuscritos degradados, propio de los modelos encoder-decoder de OCR.
- Al ser un artefacto de un estudio experimental, carece de documentación detallada de arquitectura y entrenamiento, lo que limita su reproducibilidad fuera de los datos publicados.
- No se descubren datos de sesgo ni de validación en producción en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-stroke3-s42
- Dataset asociado (referenciado en la model card): `cyttic/hhd-optionb-split`
- Fichero de resultados citado en la model card: `results.json` (no se proporciona URL directa en la información disponible)
- Repositorio o paper del estudio htr-metrics-transfer: no disponible
