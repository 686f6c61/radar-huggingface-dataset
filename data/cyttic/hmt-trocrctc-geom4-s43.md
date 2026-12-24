# cyttic/hmt-trocrctc-geom4-s43

## Resumen

`cyttic/hmt-trocrctc-geom4-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) publicado por el usuario `cyttic`. Se trata de un experimento de aumento de datos dentro del estudio denominado `htr-metrics-transfer`: variante `trocrctc` con estrategia de *augmentation* `geom4` y semilla 43. El modelo trabaja sobre hebreo (`he`) y emite secuencias mediante decodificacion CTC.

El modelo cuenta con 87.279.756 parametros almacenados en formato `safetensors` y un repositorio de 0,3 GB. Se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` (split de entrenamiento menos los escritores de desarrollo) y se evalua sobre el test HHD Option-B con decodificacion voraz y sin modelo de lenguaje adicional, obteniendo CER 0,0733 y WER 0,3245.

Su relevancia es acotada: no es un modelo de proposito general, sino un punto de control experimental para comparar el efecto de transformaciones geometricas en el rendimiento de HTR sobre escritura manuscrita hebrea. La licencia CC BY-NC-SA 4.0 impide su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decodificador con cabeza CTC (familia TrOCR / trocrctc) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia TrOCR en su variante con salida CTC (`trocrctc`): un codificador de vision procesa la imagen de la linea o palabra manuscrita y un decodificador transformer genera la secuencia de caracteres, con entrenamiento guiado por la funcion de perdida CTC en lugar de decodificacion autoregresiva con LM. El identificador `geom4` indica que el entrenamiento aplico un esquema de aumento de datos geometrico concreto (no detallado en la model card), y `s43` fija la semilla aleatoria de la ejecucion.

El entrenamiento se realizo sobre `cyttic/hhd-optionb-split`, excluyendo los escritores asignados al split de desarrollo para evitar fuga de datos. No se especifica el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO; en un modelo HTR con objetivo CTC estas etapas no son habituales. La evaluacion reportada utiliza decodificacion voraz sin modelo de lenguaje, lo que permite aislar el rendimiento del modelo acustico-visual frente a sistemas con post-procesado linguistico.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Salida directa de secuencias de caracteres mediante decodificacion CTC voraz.
- Entrenado y evaluado especificamente sobre el corpus HHD Option-B, orientado a escritura manuscrita hebrea.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de capacidades de audio o vision general mas alla de la lectura de texto.
- Multilinguismo limitado al hebreo segun el campo `language` de la model card.

## Casos de uso

- Digitalizacion de archivos manuscritos hebreos: el modelo transcribe lineas de escritura hebrea a texto plano, adecuado para fondos historicos o administrativos siempre que el uso sea no comercial por la licencia.
- Investigacion en reconocimiento de escritura manuscrita: sirve como punto de control reproducible (semilla 43, aumento `geom4`) para medir la transferencia de metricas CER/WER entre configuraciones de entrenamiento.
- Evaluacion comparativa de tecnicas de aumento de datos: al pertenecer a una serie de experimentos con distintos esquemas de augmentation, permite aislar el efecto de las transformaciones geometricas en la tasa de error.
- Etiquetado asistido de corpus HTR: las transcripciones generadas con CER 0,0733 pueden usarse como pre-anotacion para revision humana en la construccion de nuevos conjuntos de datos.
- Procesamiento por lotes de documentos escaneados en pipelines de investigacion: el modelo puede integrarse en scripts de inferencia para transcribir imagenes ya segmentadas en lineas.
- Validacion de pipelines de OCR/HTR en hebreo: util para comprobar la sensibilidad de un sistema frente a un modelo sin post-procesado linguistico, ya que la evaluacion oficial prescinde de LM.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la model card, sobre el test HHD Option-B con decodificacion voraz y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,0733 |
| WER | 0,3245 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision completa (fp32): aproximadamente 0,35 GB para 87,3 M de parametros, mas el estado de activaciones, lo que situa la inferencia por debajo de 1 GB en la practica.
- VRAM estimada en fp16/bf16: aproximadamente 0,18 GB de pesos mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en tarjetas de consumo como GTX 1650, RTX 3060 o superiores, y tambien en entornos de CPU.
- Cabe holgadamente en GPU de consumo y en dispositivos con poca memoria.
- Opciones de despliegue: al publicarse solo en `safetensors` sin variantes GGUF ni cuantizaciones, el despliegue natural es mediante `transformers` en Python; para servidores con soporte de modelos vision-language/OCR, vLLM o TGI requeririan comprobar compatibilidad de la tarea HTR, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-geom4-s43 | 87,3 M | no disponible | CER 0,0733 / WER 0,3245 (HHD Option-B test) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas TrOCR generales | no disponible | no disponible | no disponible para HTR hebreo | no disponible | no disponible |
| Otros experimentos de la serie `cyttic` | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con resultados publicados sobre el mismo benchmark HHD Option-B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el rendimiento depende del dominio del corpus HHD y puede degradarse con otras caligrafias, resoluciones o condiciones de escaneo.
- Riesgo de alucinacion: especialmente en entradas ambiguas o de baja calidad, donde la decodificacion CTC puede insertar o sustituir caracteres; el WER de 0,3245 indica un margen notable de error a nivel de palabra.
- Limitacion de idioma: el modelo solo esta documentado para hebreo (`he`); no se garantiza comportamiento en otros idiomas.
- Restriccion de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y obliga a compartir las obras derivadas bajo la misma licencia.
- Caveat de produccion: la evaluacion se realiza sin modelo de lenguaje, por lo que las cifras no representan el rendimiento de un sistema completo con post-procesado; el modelo procede de un estudio experimental con una semilla concreta, no de un entrenamiento optimizado para produccion.
- No se documentan cuantizaciones ni formatos de despliegue ligeros, lo que limita su integracion en stacks basados en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-geom4-s43
- Dataset de entrenamiento (referenciado en la model card): `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- `results.json` (referenciado en la model card, no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
