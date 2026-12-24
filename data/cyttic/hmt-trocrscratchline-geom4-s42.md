# cyttic/hmt-trocrscratchline-geom4-s42

## Resumen

`cyttic/hmt-trocrscratchline-geom4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo parte de la familia TrOCR en su variante entrenada desde cero (`trocrscratchline`) y se ha afinado con la configuración de aumento `geom4` y semilla 42 sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo.

La salida se decodifica con CTC en modo greedy y sin modelo de lenguaje, lo que sitúa el sistema en un escenario de evaluación limpio: CER de 0,1131 y WER de 0,4838 sobre el conjunto de test HHD Option-B. El modelo tiene 22.421.004 parámetros y está orientado exclusivamente al hebreo (`he`), con una licencia CC BY-NC-SA 4.0 que restringe el uso comercial.

Su relevancia es metodológica: sirve como punto de referencia reproducible para medir cuánto aporta una estrategia concreta de aumento geométrico (`geom4`) en tareas de transcripción manuscrita, más que como un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo TrOCR (encoder-descoder estilo ViT + Transformer decoder) con decodificación CTC en la evaluación |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de la familia TrOCR aplicado a líneas de texto manuscrito: un encoder de imagen que procesa la línea manuscrita y un módulo de secuencia que produce la transcripción, evaluada aquí mediante decodificación CTC greedy sin modelo de lenguaje. El peso total asciende a 22,4 millones de parámetros, lo que encaja con una variante compacta de encoder visión-lenguaje entrenada desde cero (`scratch`) en lugar de heredar pesos de un modelo de visión preentrenado.

El entrenamiento se realizó sobre el split `cyttic/hhd-optionb-split`, tomando el conjunto de *train* y eliminando de él los escritores presentes en el conjunto de *dev* para evitar fuga de escritor entre particiones. La configuración experimental es `geom4` con semilla 42, dentro del estudio comparativo `htr-metrics-transfer`, cuyo objetivo es medir el impacto de distintos esquemas de aumento geométrico sobre la métrica final. Los resultados de dicha evaluación se reportan en `results.json` del repositorio. No se detallan en la información disponible el número de tokens de entrenamiento, el tamaño del vocabulario ni si se aplicaron etapas de ajuste fino adicionales.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea, orientado al alfabeto hebreo.
- Decodificación CTC greedy sin modelo de lenguaje, apta para evaluación objetiva de modelos base.
- Entrenamiento desde cero (*scratch*), lo que facilita su uso como línea base experimental.
- Evaluación reproducible mediante CER y WER sobre el conjunto HHD Option-B.
- No dispone de generación de texto libre, razonamiento, código, visión general ni *tool calling*.
- No se documentan capacidades de agentes, modo de razonamiento ni soporte multilingüe más allá del hebreo.

## Casos de uso

- Línea base en estudios de aumento de datos: sirve como referencia cuantitativa (`geom4`, semilla 42) para comparar el efecto de otras configuraciones de aumento geométrico sobre CER y WER en tareas HTR.
- Evaluación reproducible de transcripción manuscrita: permite validar pipelines de HTR en hebreo con un modelo de tamaño reducido (22,4 M de parámetros) y sin dependencias de modelos de lenguaje.
- Prototipado en investigación académica: adecuado para experimentos que requieren ciclos rápidos de entrenamiento y evaluación, dado su reducido tamaño y la disponibilidad de pesos en `safetensors`.
- Digitalización de fondos históricos en hebreo: puede integrarse como componente en un pipeline de transcripción de documentos escaneados, siempre que el uso no sea comercial y se respete la licencia.
- Benchmark interno de escritores: útil para medir degradación del modelo frente a escritores no vistos, gracias a la partición libre de fugas por escritor.
- Reproducción de experimentos: al estar etiquetado con semilla y configuración exactas, permite replicar resultados dentro de un marco comparativo.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1131 | Conjunto HHD Option-B test, decodificación greedy, sin LM |
| WER | 0,4838 | Conjunto HHD Option-B test, decodificación greedy, sin LM |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 1 GB en FP32 para 22,4 M de parámetros, con margen adicional para las activaciones del encoder de imagen. No se ha publicado una estimación oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Compatible con GPU de consumo: sí, ampliamente (incluso en tarjetas de gama de entrada).
- Opciones de despliegue: inferencia mediante PyTorch/Transformers; el formato `safetensors` permite su uso directo con el pipeline de HTR de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-geom4-s42 | 22,4 M | No disponible | CC BY-NC-SA 4.0 | Hugging Face (repositorio público) |
| cyttic/hmt-trocrscratchline-* (otras variantes del estudio) | Similares (no especificados) | No disponible | CC BY-NC-SA 4.0 | Hugging Face (repositorio público) |
| TrOCR (variantes multilenguaje) | No disponible | No disponible | No disponible | Hugging Face |

Los modelos comparables señalados son variantes del mismo estudio de aumento; no se dispone de datos de benchmarks de otros modelos que permitan una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; obliga a atribuir y compartir bajo la misma licencia las obras derivadas.
- Ámbito lingüístico limitado al hebreo; no existe soporte documentado para otros idiomas.
- El rendimiento reportado (CER 0,1131, WER 0,4838) corresponde a un único conjunto de test y a una configuración de decodificación concreta (greedy, sin LM); no debe extrapolarse a otros dominios.
- Es un modelo de investigación: no se documenta estabilidad, gestión de errores ni pruebas en producción.
- Al ser un modelo entrenado desde cero con 22,4 M de parámetros, su capacidad de generalización frente a escritores, estilos o resoluciones no vistos es limitada.
- Riesgo de alucinación: no aplica en el sentido generativo (salida determinista por CTC), pero puede producir transcripciones incorrectas por sobreajuste al conjunto de entrenamiento.
- Sin soporte de *tool calling*, agentes ni modos de razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-geom4-s42
- Conjunto de datos: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Detalles de resultados: `results.json` dentro del repositorio del modelo.
