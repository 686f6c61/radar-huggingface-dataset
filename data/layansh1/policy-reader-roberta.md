# LayanSh1/policy-reader-roberta

## Resumen

Policy Reader Roberta es un modelo de clasificacion de texto basado en `FacebookAI/roberta-base` y ajustado por Layan Alshedokhi (Tuwaiq Academy) para detectar clausulas potencialmente abusivas en terminos de servicio en ingles. Clasifica oraciones de forma individual en ocho categorias legales (limitacion de responsabilidad, terminacion unilateral, cambio unilateral, eliminacion de contenido, contrato por uso, ley aplicable, jurisdiccion y arbitraje) mediante clasificacion multilabel, de modo que una misma oracion puede recibir varias etiquetas o ninguna.

El modelo resuelve un problema concreto de analisis de contratos de consumo: revisar automaticamente condiciones de servicio extensas y senalar los fragmentos con riesgo legal. Con 124,6 millones de parametros y una arquitectura transformer encoder (RoBERTa-base), su ventana de contexto queda limitada por el propio tokenizador de RoBERTa y trabaja oracion a oracion: no esta pensado para documentos completos de una sola pasada. La ficha tecnica y la model card indican que los datos de entrenamiento provienen de UNFAIR-ToS (subconjunto de LexGLUE), con unos 11 % de oraciones abusivas en el conjunto.

Su relevancia practica radica en que es pequeno, ligero y desplegable en navegador mediante ONNX y Transformers.js, con licencia MIT y un micro-F1 de 0,755 en el conjunto de test. El autor lo presenta como una alternativa más ligera que un Legal-BERT ajustado, que obtuvo 0,810 de macro-F1 en test. A fecha de consulta el repositorio acumula 5 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), clasificacion de secuencias multilabel |
| Parametros totales | 124.651.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; limitada por RoBERTa-base (512 tokens de entrada) y por uso oracion a oracion |
| Tipos de cuantizacion | ONNX 8-bit (126 MB) publicado; versiones PyTorch en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch), ONNX, compatible con Transformers.js |

## Arquitectura y entrenamiento

Es un RoBERTa-base de 124,6 millones de parametros con una cabeza de clasificacion multicapa multilabel sobre ocho clases. Se parte de `FacebookAI/roberta-base`, que actua como base preentrenada, y se obtiene un modelo de clasificacion de oraciones con probabilidades independientes por etiqueta. Las etiquetas no son excluyentes: por eso la lectura de logits es por sigmoide en lugar de softmax.

El entrenamiento usa UNFAIR-ToS de LexGLUE con 5.532 oraciones de entrenamiento, 2.275 de validacion y 1.607 de test. Se entreno hasta 5 epocas con early stopping, tasa de aprendizaje 2e-5, tamano de lote 16, weight decay 0.01 y perdida de entropia cruzada binaria. El texto de entrenamiento esta normalizado en minusculas y con espacios alrededor de la puntuacion. El autor reporta que la seleccion se hizo por macro-F1 en validacion y que un umbral independiente por etiqueta fue ajustado en validacion (archivo `thresholds.json`).

## Capacidades

- Deteccion multilabel de ocho tipos de clausula en terminos de servicio: limitacion de responsabilidad, terminacion unilateral, cambio unilateral, eliminacion de contenido, contrato por uso, ley aplicable, jurisdiccion y arbitraje.
- Clasificacion de una oracion cada vez, con probabilidad independiente por etiqueta.
- Inferencia en navegador mediante ONNX y Transformers.js (la demo del autor funciona full-client).
- Ejecucion con libreria `transformers` de Hugging Face y despliegue via Text Embeddings Inference y endpoints compatibles.
- Soporte de umbrales ajustables por etiqueta para modular precision y recall.
- No hay soporte nativo de generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente clasificacion de texto.

## Casos de uso

- Revision automatizada de condiciones de servicio: recorrer un documento dividido en oraciones, ejecutar el modelo sobre cada una y marcar las que superen umbrales como clausulas de riesgo para revision humana.
- Filtrado previo en procesos legales internos: preclasificar miles de contratos de consumo en ingles y priorizar los casos con limitacion de responsabilidad o arbitraje.
- Analisis comparativo de terminos de servicio de competidores: agregar la proporcion de oraciones con cambio unilateral o terminacion unilateral para construir indicadores de riesgo.
- Demo o herramienta interactiva en navegador para usuarios finales: el formato ONNX 8-bit (126 MB) y Transformers.js permiten la inferencia en el cliente sin enviar contratos a un servidor.
- Integracion en pipelines de scraping y monitorizacion: al descargar o actualizar terminos de servicio, el detector identifica cambios en categorias sensibles con un coste computacional modesto.
- Generacion de alertas sobre cambios regulatorios: revisar lotes historicos de tos de una empresa y comparar etiquetas antes y despues de una fecha para localizar modificaciones en ley aplicable o jurisdiccion.
- Investigacion en NLP legal: punto de partida y baseline reproducible (licencia MIT, codigo y analisis de errores publicados) para probar mejoras en clasificacion multilabel sobre LexGLUE.

## Benchmarks y rendimiento

Test set de UNFAIR-ToS (1.607 oraciones):

| Version | Micro-F1 | Macro-F1 | Precision (micro) | Recall (micro) |
|---|---|---|---|---|
| TF-IDF + regresion logistica (baseline) | 0,720 | 0,743 | 0,64 | 0,82 |
| Policy Reader Roberta (PyTorch) | 0,755 | 0,775 | 0,741 | 0,769 |
| Policy Reader Roberta (ONNX 8-bit, 126 MB) | 0,751 | 0,762 | 0,749 | 0,753 |

En validacion, el modelo quedo practicamente empatado con un Legal-BERT ajustado (0,770 frente a 0,778 de macro-F1), aunque en test Legal-BERT obtuvo 0,810 de macro-F1. Los umbrales por etiqueta se ajustaron en validacion; la aplicacion de demo usa `app_thresholds.json`, que baja el corte de "Contract by using" de 0,90 a 0,50.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para pesos (124,6 M parametros), alrededor de 0,13-0,5 GB con precision reducida; depende del lote y de la longitud de las oraciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, incluidas RTX 3060, RTX 4090, T4, A100 y H100; el cuello de botella no es memoria.
- Cabe en GPUs de consumo y tambien en CPU, en portatiles y en el navegador mediante ONNX 8-bit.
- Opciones de despliegue: `transformers` en Python/PyTorch, ONNX Runtime, Transformers.js, Text Embeddings Inference y endpoints compatibles del Hub.
- Latencia y throughput: no se han publicado medidas concretas; por el tamano del modelo se esperan decenas de milisegundos por oracion en CPU y valores inferiores en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en UNFAIR-ToS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Policy Reader Roberta | 124,6 M | No disponible (base RoBERTa 512) | Macro-F1 0,775; Micro-F1 0,755 en test | MIT | Hugging Face + ONNX |
| Legal-BERT ajustado (referencia del autor) | No disponible | No disponible | Macro-F1 0,810 en test | No disponible | No disponible |
| TF-IDF + regresion logistica (baseline del autor) | No aplica | No aplica | Macro-F1 0,743; Micro-F1 0,720 en test | No disponible | No disponible |

No se han localizado en la informacion disponible otras alternativas evaluadas con la misma particion y el mismo protocolo de umbrales.

## Limitaciones y advertencias

- El modelo reconoce formulaciones tipicas, no razonamiento legal; una clausula con justificacion legitima puede seguir marcandose como abusiva.
- Recall micro de 0,769: se le escapan aproximadamente 1 de cada 4 clausulas abusivas del conjunto de test.
- Etiquetas poco representadas: arbitraje solo tiene 7 oraciones en el conjunto de test, por lo que su metrica es incierta.
- Entrenado sobre terminos de servicio de consumo en ingles y categorias basadas en derecho de consumo de la UE; no debe extrapolarse a otros idiomas o sistemas juridicos sin validacion.
- Requiere un preprocesado especifico (minusculas y espacios alrededor de la puntuacion) para funcionar como fue entrenado.
- Los umbrales ajustados en validacion no estan calibrados fuera de ese dominio; en la demo se modifica el umbral de "Contract by using" y conviene revisar los corte por etiqueta segun el uso.
- No es asesoramiento legal.
- El proyecto tiene un volumen de adopcion muy bajo (5 descargas y 0 likes a fecha de 26 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LayanSh1/policy-reader-roberta
- Aplicacion en directo (navegador): https://layanalshedokhi.github.io/policy-reader-NLP/
- Codigo, experimentos y analisis de errores: https://github.com/layanalshedokhi/policy-reader-NLP
- Dataset de referencia: coastalcph/lex_glue (UNFAIR-ToS)
