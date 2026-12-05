# John7654321/LFM2.5-230M-QAD-Residual-a571ea7b235c-GGUF

## Resumen

LFM2.5-230M QAD Residual es una variante GGUF derivada del checkpoint QAD de Liquid AI LFM2.5-230M, publicada por el usuario John7654321. El modelo parte de la familia LFM2.5 de Liquid AI (arquitectura hibrida con mezcla de capas convolucionales y de atencion) y aplica una poda estructural agresiva sobre las proyecciones residuales y sobre la matriz de embeddings compartida. El resultado es un fichero de aproximadamente 0,1 GB con pesos Q4_0 en el cuerpo y Q6_K en la matriz de embedding y cabeza de salida.

La modificacion principal consiste en anular las escalas de las proyecciones de salida del mixer en las capas 8 y 11, y de las proyecciones de salida del feed-forward en esas mismas capas, de modo que cada rama residual eliminada pasa su entrada directamente. Ademas, se conserva un subconjunto fijo de 16.384 filas de la matriz de embedding compartida, dejando a cero el resto, lo que implica que los tokens fuera de ese subconjunto pierden su embedding de entrada y producen logits de salida nulos.

El modelo es relevante como ejemplo de tecnica de compresion extrema orientada a inferencia en entornos muy limitados, pero tambien como caso de estudio de los riesgos de la poda de vocabulario: la cobertura lexica queda restringida al subconjunto seleccionado durante el ajuste. El tokenizador y la plantilla de chat se mantienen intactos respecto al modelo padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (capas convolucionales y de atencion) heredada de LFM2.5 de Liquid AI; no se detalla la composicion exacta en la informacion disponible |
| Parametros totales | 229.693.184 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo) y Q6_K (embedding compartido y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (fichero `LFM2.5-230M-QAD-Speed-Q4_0.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint LFM2.5-230M de Liquid AI, que combina capas convolucionales con capas de atencion en un diseno hibrido. Sobre ese checkpoint QAD se aplico un ajuste fino de instrucciones y de eleccion multiple, conservando el tokenizador y la plantilla de chat originales. El cuerpo se cuantiza a Q4_0 y la matriz de embedding compartida con la cabeza de salida a Q6_K.

La innovacion tecnica de esta variante es la poda estructural: las proyecciones de salida del mixer y del feed-forward en las capas 8 y 11 tienen escalas a cero, de forma que un runtime compatible puede omitir esas ramas para cualquier entrada, ya que su salida se reduce a la identidad sobre la entrada. Ademas, de la matriz de embedding compartida se retiene un subconjunto fijo de 16.384 filas seleccionadas con texto de entrenamiento independiente (incluyendo formato de chat y tokens de control); el resto de filas queda a cero. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat heredada del modelo padre.
- Ajuste fino de instrucciones y de eleccion multiple segun la model card.
- Inferencia compatible con runtimes GGUF que puedan omitir las ramas residuales anuladas.
- Cobertura lexica limitada al subconjunto de 16.384 tokens retenido en la matriz de embedding; los tokens fuera de ese subconjunto no tienen embedding de entrada ni logits de salida.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas no se especifican.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con memoria muy limitada: el fichero de 0,1 GB permite desplegar generacion de texto en entornos embebidos o moviles donde un modelo de 230M en precision completa no cabria, aceptando la perdida de cobertura lexica.
- Prototipado rapido de pipelines conversacionales: sirve para validar plantillas de chat y flujos de integracion con llama.cpp antes de pasar a un checkpoint mayor o sin podar.
- Pruebas de robustez frente a vocabulario reducido: util para estudiar como afecta la poda de embeddings a la calidad y a la tasa de tokens fuera de vocabulario en dominios concretos.
- Evaluacion de tecnicas de poda estructural: como referencia reproducible para comparar estrategias de eliminacion de ramas residuales en arquitecturas hibridas.
- Generacion de texto en tareas de formato controlado: si el dominio se restringe a un vocabulario cubierto por el subconjunto retenido (por ejemplo, respuestas cortas con tokens de control), el modelo puede producir salidas validas con un coste computacional minimo.
- Despliegue en entornos de CI o tests automatizados: su tamano reducido permite ejecutarlo en contenedores ligeros para comprobar compatibilidad de runtimes GGUF y de la plantilla de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la configuracion Q4_0/Q6_K publicada (fichero de 0,1 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en placas integradas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; requiere un runtime que soporte la omision de las ramas residuales anuladas para aprovechar la poda.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M QAD Residual (este) | 229,7M | no disponible | LFM Open License v1.0 | GGUF Q4_0/Q6_K | Poda de ramas residuales y de vocabulario a 16.384 tokens |
| LiquidAI/LFM2.5-230M-GGUF (padre) | 229,7M | no disponible | LFM Open License v1.0 | GGUF | Checkpoint completo sin poda de vocabulario ni de ramas |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Cobertura lexica truncada: solo se conservan 16.384 filas de la matriz de embedding; cualquier token fuera de ese subconjunto carece de embedding de entrada y produce logits de salida nulos, lo que puede degradar o bloquear la generacion en dominios no cubiertos.
- Dependencia del runtime: la omision de las ramas residuales anuladas requiere un runtime compatible; sin ese soporte, el comportamiento puede diferir del previsto.
- Riesgo de alucinacion: inherente a un modelo de 230M y agravado por la poda; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifican; la cobertura multilingue no esta garantizada.
- Licencia: LFM Open License v1.0, que impone condiciones propias para uso comercial; es necesario revisar el texto de la licencia antes de un despliegue en produccion.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; no hay validacion comunitaria.
- Procedencia: se trata de una modificacion de terceros sobre el checkpoint de Liquid AI, no de un modelo oficial de Liquid AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-a571ea7b235c-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
