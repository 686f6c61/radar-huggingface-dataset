# cyttic/exp42-ctc-b1-pinkasreal-k6p-seed43

## Resumen

exp42-ctc-b1-pinkasreal-k6p-seed43 es un modelo de reconocimiento optico de caracteres (OCR) basado en un transformer tipo Vision Transformer (ViT) con cabeza CTC, desarrollado por el autor cyttic dentro de una serie experimental denominada "exp42" o "Pinkas pilot". El modelo se ha entrenado desde cero (sin inicializacion desde pesos preentrenados) sobre 136 lineas reales del conjunto de datos Pinkas, un corpus de manuscritos hebreos historicos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019) bajo licencia CC-BY-4.0.

El objetivo del modelo es la transcripcion automatica de texto manuscrito hebreo en documentos historicos, un problema de alta dificultad por la variabilidad caligrafica, el deterioro del soporte y la ausencia de separacion clara entre palabras. La variante `b1_k6_s43` corresponde a una ejecucion concreta con semilla 43 y una configuracion de 6 paginas de adaptacion, segun la nomenclatura del autor.

Se trata de un modelo de investigacion con un rendimiento limitado: sobre el conjunto de desarrollo (3 paginas, 108 lineas) reporta un CER de 0,5367 y un WER de 1,0396 en decodificacion greedy, lo que indica que la transcripcion es aun muy imperfecta y que el modelo no esta listo para uso en produccion. Con 87,3 millones de parametros y un tamano de repositorio de 0,3 GB, es un modelo ligero pensado para experimentacion academica y como linea base en tareas de OCR de manuscritos hebreos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer (ViT) acoplada a una cabeza de Connectionist Temporal Classification (CTC), un diseno habitual en OCR de lineas de texto: la imagen de la linea se divide en parches, el ViT extrae una secuencia de representaciones y la capa CTC alinea la salida con la secuencia de caracteres sin necesidad de segmentacion previa. El entrenamiento se realizo desde cero (finetune from scratch), sin partir de un backbone preentrenado, lo que explica en parte el rendimiento modesto alcanzado con un volumen de datos reducido.

Los datos de entrenamiento consisten en 136 lineas reales del corpus Pinkas, distribuidas en 6 paginas de adaptacion. El conjunto de desarrollo empleado para la evaluacion consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla del corpus Pinkas, ni si se aplicaron tecnicas de RLHF, DPO o aumento de datos. El repositorio incluye el fichero `results.json`, las predicciones de desarrollo (`dev_predictions.tsv`) y el log de entrenamiento, que permiten reproducir y auditar el experimento.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre lineas de manuscritos hebreos historicos.
- Transcripcion de texto a nivel de caracter con alineamiento CTC (sin segmentacion explicita de palabras).
- Trabajo con imagenes de lineas de texto; no se documenta soporte para paginas completas ni para deteccion de layout.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo esta entrenado exclusivamente sobre el corpus Pinkas en hebreo.
- No se documentan modos especiales (thinking mode, vision adicional, audio).

## Casos de uso

- Linea base academica para OCR de manuscritos hebreos: sirve como referencia experimental para comparar nuevas tecnicas de reconocimiento sobre el corpus Pinkas, dado que el autor publica predicciones y log de entrenamiento.
- Reproduccion de experimentos: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que permite verificar el CER y el WER reportados y reutilizar el pipeline en nuevos experimentos con semillas o configuraciones distintas.
- Estudio de arquitecturas ViT-CTC en dominios de bajos recursos: con solo 136 lineas de entrenamiento, el modelo es un caso de estudio util sobre el comportamiento de ViT+CTC con datos escasos.
- Prototipado de digitalizacion de archivos historicos: puede emplearse en fases exploratorias para estimar el esfuerzo manual de correccion necesario antes de adoptar un sistema comercial de OCR.
- Investigacion en preservacion documental: util para equipos que trabajen con el corpus Pinkas y quieran integrar un lector automatico en flujos de indexacion o busqueda.
- Docencia y formacion: ejemplo didactico de entrenamiento desde cero de un modelo OCR con cabeza CTC y evaluacion mediante CER y WER.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del conjunto de desarrollo del propio autor:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (Character Error Rate) | 0,5367 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER (Word Error Rate) | 1,0396 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (87,3 M de parametros, aproximadamente 0,35 GB en fp32); en fp16 o bf16, en torno a 0,18 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria pueden ejecutar el modelo.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: el formato de pesos es safetensors, por lo que puede cargarse con `transformers` o `safetensors` en PyTorch; no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI (orientados a modelos de lenguaje, no a OCR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de OCR de manuscritos hebreos ni con alternativas ViT-CTC de la misma categoria.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,5367 y WER de 1,0396 en el conjunto de desarrollo indican que mas de la mitad de los caracteres se transcriben incorrectamente; no es apto para produccion sin un postprocesado o correccion humana sustancial.
- Entrenamiento desde cero con solo 136 lineas: alta probabilidad de sobreajuste y escasa generalizacion a otras paginas, caligrafias o condiciones de imagen distintas de las del corpus Pinkas.
- Sesgos conocidos: no documentados, pero el corpus Pinkas esta limitado a un tipo concreto de documento historico hebreo, lo que restringe su aplicabilidad a otros dominios.
- Riesgo de alucinacion a nivel de caracter: la decodificacion CTC puede producir secuencias plausibles pero incorrectas, especialmente en zonas de bajo contraste.
- Limitaciones de idioma: no se documenta soporte para otros idiomas distintos del hebreo del corpus.
- Restricciones de licencia: el modelo se publica bajo licencia MIT, lo que permite uso comercial; sin embargo, el corpus Pinkas subyacente esta bajo CC-BY-4.0, por lo que conviene revisar las obligaciones de atribucion si se redistribuyen datos derivados.
- Caveat para produccion: el modelo es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion externa ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k6p-seed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
