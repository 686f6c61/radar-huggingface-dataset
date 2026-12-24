# cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-f0k12p-seed44` es un modelo de reconocimiento de texto manuscrito historico (HWR, por sus siglas en ingles) desarrollado por el usuario `cyttic`. Se trata de un lector CRNN (red neuronal convolucional recurrente) con funcion de perdida CTC, afinado a partir del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44 y 428 lineas reales del conjunto de datos Pinkas, extraidas de 12 paginas adaptadas. El modelo pertenece al piloto experimental "exp42" del autor y esta pensado para leer lineas manuscritas de libros de actas hebreos historicos (Pinkas) del corpus publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El problema que aborda es la transcripcion automatica de documentos manuscritos historicos, un ambito donde los modelos genericos de vision-lenguaje rinden mal por la variabilidad caligrafica, el deterioro del soporte y la ausencia de texto impreso. Un CRNN con CTC ofrece un coste computacional bajo, salida a nivel de caracter y un despliegue sencillo, lo que lo hace adecuado para digitalizacion masiva de archivos. El modelo tiene 5.329.926 parametros, lo que lo situa en la categoria de modelos pequenos aptos para GPU de consumo e incluso CPU.

La relevancia actual es limitada pero concreta: es un artefacto de investigacion reproducible (se publican predicciones de desarrollo, log de entrenamiento y `results.json`) que documenta el efecto de la aumentacion de datos en un dominio muy especifico. No es un modelo de proposito general y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, aptos para cuantizacion posterior) |
| Idiomas soportados | no disponibles (orientado a manuscrito hebreo historico del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con CTC: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea manuscrita, una capa recurrente modela la secuencia temporal y la cabeza CTC produce la transcripcion a nivel de caracter sin necesidad de alineamiento previo. El modelo parte de `cyttic/optionb-crnn-hhdonly-aug-s42` y se afina con 428 lineas reales del corpus Pinkas procedentes de 12 paginas adaptadas, con aumentacion de datos activa en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`) y semilla 44.

La validacion se hace sobre paginas no vistas: Pinkas Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 paginas y 108 lineas, con contraste estirado y decodificacion greedy. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset completo, ni sobre el uso de RLHF o DPO (no aplica a un modelo CTC discriminativo). El corpus de origen se cita explicitamente: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea en imagenes de documentos historicos (pinkasim hebreos).
- Decodificacion CTC con politica greedy (as especificada en la evaluacion de desarrollo).
- Transcripcion de lineas con alta variabilidad caligrafica gracias al afinado sobre lineas reales y aumentacion de datos.
- Salida a nivel de caracter, lo que permite calcular CER y WER directamente.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas: no es un modelo de lenguaje generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Soporte multilingue no documentado; el entrenamiento esta restringido al corpus Pinkas.
- Capacidades especiales: no se documentan modo thinking, vision general ni audio; la vision se limita a la lectura de lineas manuscritas.

## Casos de uso

- Digitalizacion de libros de actas de comunidades historicas (pinkasim): se usa como lector de lineas sobre recortes de pagina para convertir imagenes en transcripciones indexables, aprovechando el bajo coste de un modelo de 5,3M de parametros.
- Procesamiento por lotes en archivos historicos: al ser un CRNN pequeno, puede ejecutarse sobre miles de lineas en una GPU modesta o en CPU, lo que facilita pipelines de digitalizacion masiva con presupuesto limitado.
- Correccion automatica de transcripciones humanas: las salidas a nivel de caracter con puntuaciones CTC permiten marcar lineas dudosas para revision humana, con CER de referencia del 10,64% en el conjunto de desarrollo.
- Investigacion en reconocimiento de escritura historica: sirve como linea base reproducible (semilla, aumentacion y paginas de validacion documentadas) para experimentos con datos Pinkas.
- Control de calidad de OCR comercial en documentos hebreos anticuados: el modelo permite comparar CER/WER frente a soluciones generalistas en un subconjunto de lineas de dominio.
- Integracion en repositorios de patrimonio cultural: los artefactos publicados (`dev_predictions.tsv`, `results.json`, log de entrenamiento) permiten auditar y reproducir resultados antes de desplegar un lector en un portal de archivos.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev, 3 paginas / 108 lineas, contraste estirado, greedy | 0,1064 |
| WER | Dev, 3 paginas / 108 lineas, contraste estirado, greedy | 0,3524 |

No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 por el tamano de pesos (5,3M de parametros), sumando el coste de activaciones de la CRNN sobre recortes de linea.
- GPU recomendadas: cualquier GPU convencional es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada son mas que suficientes.
- Cabe en consumer GPU sin problemas y tambien en CPU para inferencia por lotes.
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.safetensors`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a una CRNN).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-f0k12p-seed44 | 5,3M | no disponible | CER 0,1064 / WER 0,3524 en dev | CC-BY-NC-SA-4.0 | Hugging Face (cyttic) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del finetune) |
| Otros lectores CRNN+CTC para manuscrito historico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia; ademas, hereda la licencia del corpus Pinkas (CC-BY-4.0) y del modelo base, cuyos terminos no se detallan.
- El modelo esta especializado en lineas manuscritas hebreas del corpus Pinkas; no es un OCR general y no debe emplearse en otros dominios sin reentrenamiento.
- Riesgo de alucinacion: en un modelo CTC no hay generacion libre, pero si errores de sustitucion, insercion y borrado; con CER 0,1064 y WER 0,3524 en desarrollo, la salida requiere revision humana en aplicaciones criticas.
- El conjunto de evaluacion es muy pequeno (3 paginas, 108 lineas) y con preprocesado especifico (contraste estirado, greedy); el rendimiento fuera de esas condiciones puede degradarse.
- No hay informacion sobre sesgos, idiomas soportados ni cobertura de otros estilos caligraficos.
- Artefacto experimental de un piloto (exp42) con 0 descargas y 0 likes; estado de mantenimiento incierto.
- El repo indica un tamano de 0.0 GB, lo que puede dificultar la verificacion de artefactos completos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed44
- Modelo base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible en la informacion proporcionada
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada
