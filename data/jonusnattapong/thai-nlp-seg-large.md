# JonusNattapong/thai-nlp-seg-large

## Resumen

thai-nlp-seg-large es un modelo de segmentación de palabras en tailandés (word segmentation) desarrollado por JonusNattapong como parte de thai-nlp, un motor de PLN para tailandés escrito en Rust puro. El modelo resuelve el problema clásico del tailandés: la ausencia de espacios entre palabras en la escritura, lo que hace imprescindible un segmentador fiable antes de cualquier tarea posterior de tokenización, análisis morfológico o búsqueda.

Se construye a partir de intfloat/multilingual-e5-large mediante un ajuste fino con una cabeza específica: los estados ocultos de cada subword se proyectan a sus caracteres, se suman embeddings de carácter y de posición dentro de la pieza, y una BiLSTM de una capa emite logits de frontera según distintas convenciones de segmentación (tud, vistec, ws, khm). El resultado es un modelo de token-classification de aproximadamente 650 MB en pesos de 8 bits que se ejecuta en CPU sin necesidad de Python.

Su relevancia práctica reside en la combinación de precisión competitiva (Word F1 de 85,78 en la media de 7 conjuntos del benchmark OpenThai2.0-WordSeg) con un despliegue ligero y reproducible en Rust, lo que lo hace adecuado para integrarse en pipelines de producción donde no se quiere depender de un stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base intfloat/multilingual-e5-large) + proyección de subwords a caracteres + BiLSTM de una capa + cabeza de clasificación de fronteras |
| Parametros totales | no disponible (repo de 0,7 GB; pesos de 8 bits de unos 650 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; los textos se cortan en piezas de como máximo 700 caracteres |
| Tipos de cuantizacion | pesos de 8 bits incluidos en el repositorio; pesos PyTorch (f32) usados como referencia |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 (el modelo base es MIT) |
| Formato de pesos | pesos de 8 bits propios (`.q8.model`) para thai-nlp; pesos PyTorch para referencia |

## Arquitectura y entrenamiento

El modelo parte del encoder de intfloat/multilingual-e5-large. Sobre él se aplica una adaptación orientada a caracteres: el estado oculto de cada subword se reparte entre los caracteres que lo componen, se le suma un embedding de carácter y un embedding de posición dentro de la pieza, y una BiLSTM de una sola capa recorre la secuencia de caracteres. La salida es un logit de frontera por cada convención de segmentación soportada (`tud`, `vistec`, `ws`, `khm`), lo que permite elegir la convención en tiempo de inferencia sin recargar el modelo.

El entrenamiento se limita a datos con licencia que permite uso comercial: el conjunto de entrenamiento de UD Thai-TUD (CC BY-SA 4.0), el de VISTEC-TP-TH-2021 (CC BY-SA 3.0), Wisesight-1000 (CC0) y las filas con licencia CC BY-SA 4.0 de khammoon. No se emplearon BEST, ORCHID ni LST20, ni ningún fichero de test para entrenar, por lo que los conjuntos de test de BEST y ORCHID quedan fuera de dominio. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni el uso de RLHF o DPO (no aplicable a una tarea de etiquetado). El código de entrenamiento y exportación está en el directorio `bench/joint` del repositorio thai-nlp.

## Capacidades

- Segmentación de palabras en tailandés a nivel de carácter, devolviendo fronteras de palabra con offsets `start` y `end` en caracteres.
- Soporte de múltiples convenciones de segmentación en un mismo modelo: `tud`, `vistec`, `ws`, `khm`, además de modos agregados como `short` (por defecto, `tud` 0,6 + `ws` 0,4), `long`, `minimal` y combinaciones ponderadas personalizadas (`a:w,b:w`).
- Salida en JSON por línea (`{"text","start","end"}`) para integración en pipelines.
- Ejecución en CPU sin Python mediante el binario `thai-nlp seg-bert`.
- Procesamiento por lotes de ficheros de líneas (`--file lines.txt`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de etiquetado secuencial.
- Capacidad multilingüe limitada al tailandés, aunque el encoder base sea multilingüe.

## Casos de uso

- Preprocesado de corpus tailandeses: antes de indexar documentos en un motor de búsqueda o en un sistema RAG, el modelo inserta fronteras de palabra para que el tokenizador posterior y el índice trabajen sobre unidades lingüísticas correctas.
- Análisis morfológico y etiquetado POS: la segmentación es el paso previo obligatorio para cualquier pipeline de NLP en tailandés; el modelo entrega offsets de carácter que se propagan directamente a las anotaciones posteriores.
- Normalización y limpieza de datos en ETL: integrado en el binario Rust, permite segmentar ficheros de líneas completos por lotes con salida JSON, sin dependencias de Python en el servidor.
- Búsqueda y coincidencia de términos: con fronteras de palabra fiables se pueden construir índices invertidos y reglas de coincidencia exacta sobre texto tailandés, algo inviable con tokenización por subwords.
- Sistemas de atención al cliente en tailandés: la segmentación previa mejora la detección de intenciones y la extracción de entidades en conversaciones, y el modelo cabe en CPU junto al resto del stack.
- Investigación lingüística y evaluación de convenciones: al soportar `tud`, `vistec`, `ws` y `khm` en un solo modelo, permite comparar convenciones de anotación sobre el mismo texto sin cambiar de modelo.
- Despliegue en entornos sin GPU: con unos 650 MB en 8 bits y ejecución en CPU, es viable en contenedores pequeños o dispositivos de borde para procesamiento de texto tailandés.

## Benchmarks y rendimiento

Word F1 en OpenThai2.0-WordSeg-Benchmark con la convención fija `short` para todos los conjuntos (datos declarados por el autor; el valor de F1 no está verificado de forma independiente):

| Sistema | Media de 7 | tud | pud | ws160 | vistec | bestdd | orchidndd | khm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| thai-nlp-seg-large (pesos PyTorch) | **85,78** | 88,70 | **86,18** | **88,58** | 86,46 | 86,65 | 77,51 | **86,40** |
| OpenThai2.0-NLP-Core-Lite (`short`, publicado) | 85,65 | **90,3** | 84,7 | 88,3 | **87,9** | **87,0** | **79,1** | 82,3 |

Los valores de Core-Lite se copian de su tabla publicada y no se reejecutaron.

Verificación de la cuantización a 8 bits frente a los pesos PyTorch:

| Pesos | Líneas idénticas a PyTorch (305 de desarrollo) |
|---|---|
| f32 | 305 de 305 |
| 8 bits | 299 de 305 (Word F1 de 99,90 frente a PyTorch) |

Diferencias por conjunto en la cuantización a 8 bits (cuatro conjuntos de test):

| Conjunto | PyTorch | 8 bits |
|---|---:|---:|
| tud | 88,70 | 88,65 |
| ws160 | 88,58 | 88,47 |
| orchidndd | 77,51 | 77,55 |
| pud | 86,18 | 86,21 |

Los conjuntos de test se puntuaron en dos pasadas; ambas y los ajustes elegidos en desarrollo están documentados en `RESULTS.md` del repositorio. Este modelo corresponde al sistema de la primera pasada.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. Los pesos de 8 bits ocupan unos 650 MB en memoria.
- GPU recomendadas: no aplica; cualquier GPU con suficiente memoria podría ejecutar los pesos PyTorch, pero no es el objetivo del despliegue.
- Cabe en cualquier equipo de consumo: el requisito es CPU con al menos unos pocos núcleos; el rendimiento documentado es de unas 290 caracteres tailandeses por segundo en 4 núcleos de CPU.
- Opciones de despliegue: binario `thai-nlp seg-bert` del repositorio thai-nlp (Rust, sin Python), con soporte de entrada por argumento, por fichero de líneas y salida JSON. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta tarea de etiquetado.
- Latencia y throughput: aproximadamente 290 caracteres por segundo en 4 núcleos; los textos se cortan en piezas de como máximo 700 caracteres, preferentemente tras un espacio.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Word F1 (media de 7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| thai-nlp-seg-large | Transformer + BiLSTM, token-classification | no disponible (650 MB en 8 bits) | piezas de hasta 700 caracteres | 85,78 | CC BY-SA 4.0 | Hugging Face y repositorio thai-nlp |
| OpenThai2.0-NLP-Core-Lite | Modelo de NLP tailandés (referencia del benchmark) | no disponible | no disponible | 85,65 | no disponible en la información proporcionada | publicado con tabla de resultados propia |
| Segmentador por diccionario de thai-nlp | Basado en diccionario | no aplica | no disponible | no disponible | la del proyecto thai-nlp | incluido en thai-nlp |

No se dispone de datos de otros segmentadores tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- Velocidad limitada: unos 290 caracteres por segundo en 4 núcleos de CPU; para aplicaciones donde la velocidad prima sobre la precisión, el autor recomienda el segmentador por diccionario de thai-nlp.
- Los textos se truncan en piezas de como máximo 700 caracteres, lo que puede partir unidades en textos largos sin espacios.
- Los conjuntos de test de BEST y ORCHID están fuera de dominio porque no se usaron en entrenamiento; el rendimiento en esos dominios puede ser inferior al de la media publicada.
- El resultado de F1 de 85,78 no está verificado de forma independiente (`verified: false` en el model-index).
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar las implicaciones para uso comercial en productos propietarios.
- Riesgo de errores en fronteras de palabra en texto informal, neologismos, nombres propios y préstamos, habitual en segmentadores entrenados con corpus limitados.
- Solo soporta tailandés; no debe esperarse un comportamiento correcto en otros idiomas aunque el encoder base sea multilingüe.
- La cuantización a 8 bits introduce pequeñas diferencias frente a PyTorch (299 de 305 líneas idénticas en desarrollo), aceptables pero no nulas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonusNattapong/thai-nlp-seg-large
- Repositorio thai-nlp: https://github.com/dek1billiontoken/thai-nlp
- Código de entrenamiento y exportación: https://github.com/dek1billiontoken/thai-nlp/tree/main/bench/joint
- Documentación de resultados y pasadas de evaluación: https://github.com/dek1billiontoken/thai-nlp/blob/main/bench/joint/RESULTS.md
- Dataset de evaluación: https://huggingface.co/datasets/iapp/OpenThai2.0-WordSeg-Benchmark
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
