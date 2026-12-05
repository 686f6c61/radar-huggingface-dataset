# John7654321/LFM2.5-230M-QAD-Residual-2494c826cec3-GGUF

## Resumen

LFM2.5-230M-QAD-Residual es una variante GGUF derivada del checkpoint oficial LFM2.5-230M de Liquid AI, publicada por el usuario John7654321. No se trata de un modelo nuevo entrenado desde cero, sino de una compresion agresiva del modelo original que combina cuantizacion Q4_0 en el cuerpo, Q6_K en la matriz de embedding y cabeza de salida, poda de ramas residuales completas y recorte del vocabulario efectivo a 32.768 filas de la matriz de embeddings. El resultado es un artefacto de 0,1 GB que conserva el tokenizer y la plantilla de chat originales.

El modelo base, LFM2.5-230M, es un transformer pequeno de Liquid AI orientado a generacion de texto y conversacion, con 229.693.184 parametros totales. Esta variante busca reducir drasticamente el coste de inferencia eliminando ramas residuales que el autor considera prescindibles y recortando el vocabulario a los tokens mas frecuentes, manteniendo la compatibilidad con runtimes GGUF que sepan saltarse las ramas podadas.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de compresion poco habitual (poda estructural de ramas residuales combinada con cuantizacion mixta y recorte de vocabulario); por otro, advierte de que el artefacto solo es utilizable con un runtime especifico que implemente el salto de ramas, y de que los tokens fuera del subconjunto de 32.768 pierden su embedding de entrada y producen logits nulos. Es, por tanto, un modelo de nicho para experimentacion en entornos controlados, no un sustituto directo del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5 de Liquid AI), pesos GGUF con cuantizacion mixta |
| Parametros totales | 229.693.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 en el cuerpo, Q6_K en embedding y cabeza de salida (matriz atada) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM2.5-230M es un transformer pequeno de Liquid AI. Esta variante no entrena un modelo nuevo: parte del checkpoint QAD de Liquid AI, aplica un fine-tune de instrucciones y eleccion multiple, y despues realiza una transformacion estructural sobre los pesos. El cuerpo se cuantiza a Q4_0 y la matriz de embedding atada a la cabeza de salida se mantiene en Q6_K para preservar algo mas de fidelidad en la representacion de tokens.

La innovacion tecnica principal es la poda de ramas residuales: las proyecciones de salida del mixer en las capas 8, 9 y 11 (indexacion desde cero) y las proyecciones de salida del feed-forward en las capas 8 y 11 tienen escalas nulas. Cada rama residual eliminada pasa su entrada directamente, de modo que un runtime compatible puede saltarse esas ramas para cualquier entrada. Ademas, se aplica un adaptador de recuperacion fusionado que ajusta las proyecciones de las capas retenidas. Por ultimo, se conserva un subconjunto fijo de 32.768 filas de la matriz de embedding/salida atada en Q6_K y el resto se pone a cero; la seleccion se hizo con texto de entrenamiento independiente que incluye formato de chat y tokens de control. El tokenizer y los IDs de token no cambian, pero los tokens raros fuera del subconjunto pierden su embedding de entrada y producen logits nulos.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base LFM2.5-230M y de su plantilla de chat original.
- Fine-tune de instrucciones y de eleccion multiple segun la model card del autor.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Tokenizer y chat template originales preservados, lo que facilita la integracion con pipelines existentes del modelo base.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con tecnicas de compresion: el modelo sirve como banco de pruebas para validar runtimes que implementen el salto de ramas residuales podadas y el recorte de vocabulario, comparando la salida frente al checkpoint QAD original.
- Despliegue en entornos con memoria muy limitada: con un repo de 0,1 GB, encaja en dispositivos embebidos o contenedores con restricciones severas de almacenamiento, siempre que el runtime soporte la estructura podada.
- Pruebas de regresion de tokenizers: al conservar el tokenizer y los IDs originales, permite verificar que un pipeline de preprocesado sigue funcionando aunque el modelo subyacente haya sido transformado.
- Investigacion sobre degradacion por poda: util para medir como afecta la eliminacion de ramas residuales en capas concretas (8, 9 y 11) a la perplejidad y a la coherencia en tareas de chat.
- Generacion de texto de baja latencia en prototipos: el tamano reducido y la cuantizacion Q4_0 permiten iterar rapidamente en demos locales, aceptando la perdida de calidad frente al modelo completo.
- Evaluacion de robustez ante vocabulario truncado: sirve para estudiar el comportamiento del modelo cuando aparecen tokens fuera de las 32.768 filas retenidas, un escenario relevante para sistemas que reciben texto con caracteres o idiomas poco frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_0/Q6_K mixto, dado el tamano del repo (0,1 GB) y los 229,7 M de parametros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien cabe en iGPU y en CPU.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer actuales, e incluso en dispositivos de gama baja.
- Opciones de despliegue: llama.cpp y runtimes GGUF compatibles que implementen el salto de ramas residuales podadas; Ollama y vLLM solo si aceptan la estructura transformada (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-Residual (este) | 229,7 M | no disponible | lfm1.0 | GGUF (Q4_0/Q6_K mixto) | Poda de ramas residuales y vocabulario recortado a 32.768 filas |
| LiquidAI/LFM2.5-230M-GGUF (original) | 229,7 M | no disponible | lfm1.0 | GGUF | Checkpoint de referencia sin poda; requiere runtime estandar |
| Otros modelos ~200-300 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El artefacto solo es plenamente funcional con un runtime que sepa saltarse las ramas residuales podadas; un runtime GGUF estandar puede producir resultados incorrectos o errores.
- Los tokens fuera del subconjunto de 32.768 filas pierden su embedding de entrada y generan logits nulos, lo que degrada o anula la generacion con vocabulario poco frecuente, caracteres especiales o idiomas no cubiertos.
- La poda de ramas residuales en capas concretas (8, 9 y 11) puede afectar a la coherencia y a la calidad del texto; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas para esta variante.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: se distribuye bajo LFM Open License v1.0 (lfm1.0); es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El autor del artefacto es un usuario independiente (John7654321), no Liquid AI; la calidad y el soporte no estan garantizados por el desarrollador original.

## Enlaces

- Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-2494c826cec3-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: incluida en el repositorio como LICENSE
