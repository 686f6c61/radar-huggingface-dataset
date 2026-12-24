# cyttic/hmt-trocrscratchstem-stroke1-s42

## Resumen

`cyttic/hmt-trocrscratchstem-stroke1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR y entrenado con un cabezal CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se compara el efecto de distintas estrategias de *augmentation* sobre el rendimiento de transcripcion; en concreto, esta variante corresponde a la estrategia `stroke1` con semilla 42.

El modelo esta especializado en hebreo (`he`) y se ha entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores del conjunto de desarrollo. Sobre el conjunto de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje, reporta un CER de 0,0790 y un WER de 0,3541. Con unos 24,9 millones de parametros y un repositorio de 0,1 GB, es un modelo ligero orientado a investigacion academica mas que a despliegue comercial.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto experimental de un estudio comparativo, con licencia no comercial y sin pipeline declarado en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder tipo transformer para OCR/HTR) con cabezal CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, una arquitectura encoder-decoder de tipo transformer disenada originalmente para reconocimiento de texto en imagen, adaptada aqui a texto manuscrito y combinada con un cabezal de clasificacion temporal conexionista (CTC) para la decodificacion. El tag `ctc` de la model card confirma el uso de esta funcion de perdida y de decodificacion, mientras que `htr` identifica la tarea.

El entrenamiento se realizo sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo a los escritores presentes en el conjunto de desarrollo para evitar fuga de datos entre particiones. La variante corresponde al estudio de *augmentation* `stroke1` con semilla 42, dentro del proyecto `htr-metrics-transfer`, cuyo objetivo es medir la transferencia de metricas entre configuraciones de aumento de datos. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Decodificacion CTC con estrategia greedy (sin modelo de lenguaje externo en las metricas reportadas).
- Salida de transcripcion a nivel de caracter y palabra, evaluable mediante CER y WER.
- Capacidad multilingue: no disponible; el modelo esta entrenado exclusivamente para hebreo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (*thinking*): no disponible.
- Vision: si, como entrada de imagen para la tarea de HTR (no como modelo multimodal generativo).
- Audio: no disponible.

## Casos de uso

- Digitalizacion de archivos manuscritos en hebreo: el modelo transcribe imagenes de documentos historicos o administrativos escritos a mano, lo que permite indexar y buscar su contenido sin tecleado manual.
- Investigacion en HTR: sirve como punto de comparacion dentro del estudio `htr-metrics-transfer` para medir el impacto de la augmentation `stroke1` frente a otras variantes y semillas.
- Evaluacion de tecnicas de aumento de datos: al ser una variante controlada (semilla 42, misma arquitectura), permite aislar el efecto de la estrategia de augmentation sobre CER y WER.
- Prototipado de pipelines de transcripcion: con 24,9 millones de parametros y 0,1 GB de pesos, puede ejecutarse en entornos de laboratorio con recursos limitados para validar flujos de preprocesado de imagen y decodificacion CTC.
- Analisis de errores por escritor: al haberse excluido los escritores de desarrollo del entrenamiento, es util para estudiar generalizacion a escritores no vistos.
- Docencia y experimentacion academica: adecuado para cursos o trabajos sobre OCR/HTR, transformers encoder-decoder y decodificacion CTC, siempre dentro de los limites de la licencia no comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0790 | Test HHD Option-B, decodificacion greedy, sin LM |
| WER | 0,3541 | Test HHD Option-B, decodificacion greedy, sin LM |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni metricas adicionales fuera de las indicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24,9 millones de parametros en safetensors, el peso en precision completa (fp32) ronda los 100 MB, por lo que la huella de memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: no disponible en la informacion proporcionada; al estar en formato safetensors y ser un modelo de vision-lenguaje tipo TrOCR, seria desplegable con librerias de transformers, aunque no se documentan recetas concretas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchstem-stroke1-s42 | 24,9 M | no disponible | CER 0,0790 / WER 0,3541 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes de `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR base (Microsoft) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas; las filas distintas de la primera se incluyen solo como referencia de categoria y sus valores figuran como no disponibles.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Modelo especializado exclusivamente en hebreo; no debe esperarse rendimiento en otros idiomas.
- Entrenado con un split concreto (`hhd-optionb-split`) y con escritores de desarrollo excluidos; la generalizacion a dominios, caligrafias o formatos distintos no esta garantizada.
- Las metricas reportadas (CER 0,0790, WER 0,3541) se obtuvieron con decodificacion greedy y sin modelo de lenguaje; anadir un LM podria cambiar los resultados y no se documenta.
- Riesgo de alucinacion en transcripcion: como todo modelo generativo de texto, puede producir caracteres o palabras plausibles no presentes en la imagen, especialmente en manuscritos degradados.
- Sesgos conocidos: no disponibles; al ser un dataset pequeno y especifico, puede estar sesgado hacia los estilos de escritura del corpus HHD.
- No se documenta pipeline en el Hub ni recetas de despliegue, por lo que la integracion en produccion requiere trabajo adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-stroke1-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- Resultados del estudio: `results.json` citado en la model card (no se proporciona URL directa en la informacion disponible)
