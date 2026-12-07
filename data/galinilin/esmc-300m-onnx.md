# galinilin/ESMC-300M-onnx

## Resumen

ESMC-300M-onnx es la exportación a ONNX Runtime del modelo de lenguaje de proteínas ESM C 300M, desarrollado originalmente por Chan Zuckerberg Biohub (Biohub) y publicado con licencia MIT. El autor de esta conversión es el usuario galinilin, que distribuye tres variantes de precisión (fp32, fp16 e int8) listas para ejecutarse sin PyTorch y sin GPU, ya sea en CPU, en servidor o en navegador mediante onnxruntime-web. El modelo base es biohub/ESMC-300M-hf, un transformer de 300 millones de parámetros especializado en representaciones de proteínas.

El problema que resuelve es el despliegue ligero de un modelo biológico de tamaño medio: la conversión elimina la dependencia de PyTorch y permite inferencia en hardware modesto con un coste de precisión prácticamente nulo. Las variantes fp16 (667 MB) e int8 (376 MB) mantienen la precisión de predicción de residuos enmascarados del modelo original (59,1 % y 59,0 % frente al 59,1 % de referencia), con una similitud coseno de embeddings de 1,000 en ambos casos.

Es relevante porque demuestra que la cuantización weight-only int8 con bloques de 32 (MatMulNBits) preserva la calidad del modelo en una tarea sensible como la predicción de residuos, mientras que alternativas más agresivas (int4 o int8 dinámico de ORT) degradan entre 3 y 8 puntos porcentuales. El repositorio ocupa 2,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ESM C, protein language model) |
| Parametros totales | 300 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con proteinas de 60-300 residuos) |
| Tipos de cuantizacion | fp32, fp16, int8 weight-only simetrico con bloques de 32 (MatMulNBits) |
| Idiomas soportados | no aplica (secuencias de aminoacidos, alfabeto de 64 tokens) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime); tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo base ESM C 300M es un transformer encoder de tipo protein language model desarrollado por Chan Zuckerberg Biohub. Procesa secuencias de aminoacidos con tokens especiales `<cls>`, `<eos>` y `<pad>`, y produce dos salidas: logits de prediccion de residuos enmascarados (batch, L+2, 64) y estados ocultos de 960 dimensiones (batch, L+2, 960) que sirven como embeddings por residuo. La entrada tiene forma (batch, L+2) en int64.

Esta ficha corresponde a la exportacion ONNX, no al entrenamiento original; los detalles sobre numero de tokens de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta conversion es el uso de cuantizacion weight-only int8 simetrica con bloques de 32 (MatMulNBits), que mantiene las activaciones en fp32 y evita la dependencia del batch que afecta al int8 dinamico de onnxruntime. La model card reporta que el int8 dinamico de ORT cambia la salida de una proteina segun el lote con el que se procesa, mientras que la variante weight-only no presenta ese problema.

## Capacidades

- Generacion de embeddings de proteinas: produce representaciones por residuo (960 dimensiones) y permite calcular un embedding por proteina mediante la media de los residuos.
- Prediccion de residuos enmascarados: logits sobre un alfabeto de 64 tokens para tareas de masked language modeling sobre secuencias proteicas.
- Inferencia sin PyTorch: ejecutable con onnxruntime en CPU, servidor o navegador (onnxruntime-web).
- Ejecucion sin GPU: disenado explicitamente para funcionar en CPU y en entornos con recursos limitados.
- Tres niveles de precision intercambiables: fp32, fp16 e int8 con calidad practicamente identica.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; el modelo es un encoder de proteinas, no un LLM generativo de proposito general.

## Casos de uso

- Prediccion de propiedades de proteinas: usar el embedding medio por proteina (media de los estados ocultos de los residuos) como features de entrada para modelos downstream de clasificacion o regresion, por ejemplo prediccion de estabilidad o solubilidad. La ventana de 960 dimensiones y la calidad del embedding lo hacen adecuado para este fin.
- Anotacion funcional de secuencias: emplear los logits de residuos enmascarados para identificar posiciones criticas o mutaciones probables, enmascarando residuos de interes y observando la distribucion de probabilidad.
- Busqueda de proteinas similares: calcular embeddings con la variante int8 (376 MB) y comparar mediante similitud coseno en un indice vectorial, con un coste de memoria bajo y precision practicamente identica al modelo completo.
- Despliegue en navegador: servir la variante int8 con onnxruntime-web para herramientas educativas o demos interactivas de analisis de secuencias sin backend.
- Analisis por lotes en servidores sin GPU: procesar grandes conjuntos de proteinas en CPU con la variante fp16 o int8, con tiempos medidos de 2,32 s y 3,56 s por proteina en una CPU de 2 nucleos de Colab (frente a 2,60 s del modelo PyTorch fp32).
- Ensenanza e investigacion reproducible: usar la variante fp32 como referencia exacta (diferencia 0,0 puntos frente a PyTorch) en experimentos docentes o de validacion.
- Pipelines de bioinformatica ligeros: integrar el modelo en contenedores sin dependencias de CUDA ni PyTorch, reduciendo el tamano de la imagen de despliegue.

## Benchmarks y rendimiento

Los datos de la model card comparan las precisiones frente al modelo PyTorch fp32 sobre 100 proteinas de cadena unica del PDB publicadas a partir de 2022 (60-300 residuos, organismos modelo no patogenos), con el 15 % de residuos enmascarados y las mismas posiciones para cada precision. Las diferencias estan emparejadas por proteina con intervalo bootstrap del 95 % en puntos porcentuales. El tiempo de CPU se midio con onnxruntime en una CPU de 2 nucleos de Colab y solo es comparable dentro de la tabla.

| Variante | Tamano | Precision en residuos enmascarados | Diferencia vs PyTorch | Peor coseno de embedding | Tiempo CPU |
|---|---|---|---|---|---|
| PyTorch fp32 (referencia) | no disponible | 59,1 % | no aplica | no aplica | 2,60 s |
| onnx/fp32.onnx | 1,33 GB | 59,1 % | [+0,0, +0,0] | 1,000 | 2,19 s |
| onnx/fp16.onnx | 667 MB | 59,1 % | [-0,2, +0,1] | 1,000 | 2,32 s |
| onnx/int8.onnx | 376 MB | 59,0 % | [-0,5, +0,2] | 1,000 | 3,56 s |
| int4 weight-only (no incluido) | 210 MB | 54,7 % | [-5,6, -3,0] | 0,785 | 2,21 s |
| int8 dinamico ORT (no incluido) | 335 MB | 51,5 % | [-8,4, -4,7] | 0,875 | 1,56 s |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo fp32 ocupa aproximadamente 1,33 GB de pesos, el fp16 unos 667 MB y el int8 unos 376 MB, mas el overhead de activaciones y runtime.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse sin GPU. Cualquier GPU con al menos 2 GB de memoria libre podria alojar la variante int8, pero no se documentan pruebas en GPU.
- Cabe en CPU consumer: si, es el objetivo principal del repositorio. Los tiempos reportados usan una CPU de 2 nucleos de Colab.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador), integracion con transformers para el tokenizer (se requiere transformers >= 5.22 para el tokenizer de ESM C).
- Latencia y throughput: 2,19 s (fp32), 2,32 s (fp16) y 3,56 s (int8) por proteina en CPU de 2 nucleos de Colab. El int8 pesa menos pero es mas lento en CPU que fp32 en esta medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision residuos enmascarados | Licencia | Formato |
|---|---|---|---|---|---|
| ESMC-300M-onnx (esta ficha) | 300M | no disponible | 59,0-59,1 % | MIT | ONNX |
| ESMC-300M-hf (original) | 300M | no disponible | 59,1 % (referencia) | MIT | safetensors (PyTorch) |
| ESMC-600M (mencionado en la model card) | 600M | no disponible | no disponible (int4 pierde 2,9 puntos) | MIT | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio ESM C citadas en la model card.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion: la model card indica que no se ha evaluado para otros fines y que no es apto para uso clinico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones de residuos enmascarados son probabilisticas y pueden ser incorrectas; la precision reportada es del 59 % en la tarea de enmascarado.
- Sesgo de evaluacion: los benchmarks se midieron sobre 100 proteinas de organismos modelo no patogenos de 60-300 residuos; el comportamiento fuera de ese rango no esta documentado.
- Limitacion de idioma: no aplica; el modelo trabaja con secuencias de aminoacidos, no con lenguaje natural.
- Restricciones de licencia: MIT permite uso comercial, pero la model card pide citar la publicacion original de ESM C al utilizarlo.
- La cuantizacion int8 weight-only es mas lenta en CPU que fp32 en la medicion reportada; si la latencia es critica, conviene evaluar fp32 o fp16.
- El int8 dinamico de onnxruntime no se incluye por su perdida de precision y su dependencia del lote; no debe sustituirse por el sin validar.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/galinilin/ESMC-300M-onnx
- Modelo base: https://huggingface.co/biohub/ESMC-300M-hf
- Repositorio de ESM C (Chan Zuckerberg Biohub): no disponible en la informacion proporcionada
- Paper de ESM C: no disponible en la informacion proporcionada
- Documentacion de onnxruntime: no disponible en la informacion proporcionada
