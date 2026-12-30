# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-oMLX es una conversion cuantizada en formato GGUF de Spark-X2.5-4B, un modelo de lenguaje denso de 4.112 millones de parametros desarrollado por XHToken y derivado por la comunidad GCSA-AiLab. La variante "Abliterixed" aplica ajustes experimentales sobre el comportamiento de rechazo (refusal) del modelo original, orientados a la investigacion de comportamiento y a evaluaciones autorizadas. El repositorio es un archivo publico que agrupa varias precisiones GGUF (Q4_K_M, Q6_K y Q8_0) y ocupa 10.4 GB en total.

El modelo base es un transformer hibrido de 36 capas que combina 27 capas de atencion de ventana deslizante con 9 capas de atencion completa (una cada tres capas deslizantes), lo que reduce el coste computacional en documentos largos. Declara una ventana de contexto nativa de hasta 1.048.576 tokens y fue preentrenado con aproximadamente 20 billones de tokens en mas de 200 idiomas, con etapas posteriores de refuerzo y destilacion multi-profesor para razonamiento, codigo, seguimiento de instrucciones y uso de herramientas.

Su relevancia practica radica en que permite ejecutar un modelo de 4B con arquitectura hibrida en hardware de consumo mediante cuantizacion GGUF, aunque exige un runtime que soporte la arquitectura personalizada `spark2_5`, algo que limita su adopcion directa en ecosistemas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 36 capas, 27 de ventana deslizante y 9 de atencion completa (una cada tres deslizantes) |
| Parametros totales | 4.112.079.360 (aprox. 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos (upstream) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | Mas de 200 segun el modelo base; metadatos del repositorio derivado: no disponibles |
| Licencia | Apache-2.0 (hereda la del modelo base XHToken/Spark-X2.5-4B) |
| Formato de pesos | GGUF (archivos individuales por precision) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer hibrido con atencion por ventana deslizante intercalada: de las 36 capas, 27 emplean ventana deslizante y 9 emplean atencion completa, con una capa completa despues de cada tres capas deslizantes. Este esquema reduce el coste de atencion en secuencias largas manteniendo acceso global periodico, lo que hace viable el contexto de 1M de tokens dentro de un presupuesto de 4B de parametros. La arquitectura no es un transformer estandar de Hugging Face: el export declara la arquitectura personalizada `spark2_5`, por lo que requiere un runtime que la soporte.

El entrenamiento del modelo base, segun la informacion de la model card del derivado, consistio en un preentrenamiento de aproximadamente 20 billones de tokens sobre mas de 200 idiomas, seguido de aprendizaje por refuerzo y destilacion desde multiples profesores para mejorar razonamiento, programacion, seguimiento de instrucciones y uso de herramientas. No se detalla la composicion del dataset, los algoritmos concretos de RLHF/DPO ni el proceso de abliteracion aplicado en esta variante. La model card indica que las conversiones GGUF y MLX se sometieron a comprobaciones estructurales sin pruebas de inferencia.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones multilingue.
- Razonamiento y resolucion de problemas, potenciados por las etapas de refuerzo y destilacion del modelo base.
- Programacion y generacion de codigo, heredadas del modelo base.
- Uso de herramientas (tool calling) segun el modelo base; no se detalla la sintaxis ni el apoyo en la variante GGUF.
- Razonamiento multi-paso orientado a agentes, segun el modelo base.
- Traduccion y localizacion en mas de 200 idiomas (ejemplo de prompt en la model card: traducir etiquetas de botones y mensajes de error a frances y japones manteniendo claves y marcadores).
- Ventana de contexto de 1.048.576 tokens nativos para documentos extensos, condicionada al runtime y a la memoria disponible.
- Modificacion del comportamiento de rechazo por abliteracion experimental: el propio autor advierte de que puede alterar las salvaguardas del modelo base.

## Casos de uso

- Evaluacion de seguridad y estudios de comportamiento de modelos: el repositorio se declara expresamente como material para investigacion del comportamiento del modelo y evaluacion autorizada; el ajuste de rechazo lo hace apropiado para medir tasas de rechazo y comparar contra el modelo base en entornos controlados.
- Procesamiento de documentos largos en local: la ventana de 1M de tokens y las capas de atencion deslizante permiten resumir, extraer entidades o responder preguntas sobre expedientes extensos en equipos con cuantizacion Q4_K_M, siempre que el runtime soporte la arquitectura.
- Traduccion tecnica por lotes: el modelo base cubre mas de 200 idiomas y el ejemplo de la model card es precisamente localizacion de cadenas de interfaz; se puede usar en pipelines de traduccion de mensajes de error y etiquetas preservando claves y marcadores.
- Asistentes conversacionales en local para prototipado: con 4B de parametros y cuantizacion Q4_K_M (2,422 GiB) se puede desplegar un chatbot multi-turno en una workstation o GPU de consumo, util para demostraciones sin conectividad.
- Generacion y revision de codigo en flujos de desarrollo: el modelo base esta entrenado para codigo e instrucciones; puede integrarse como autocompletado o revisor dentro de un editor o pipeline local, aunque no hay pruebas de tool calling en esta variante.
- Experimentos de cuantizacion y comparativas de precision: al publicarse Q4_K_M, Q6_K y Q8_0 en un mismo repositorio, es util para medir degradacion entre precisiones sobre las mismas tareas, con la advertencia de que las conversion no pasaron pruebas de inferencia.
- Educacion e investigacion universitaria sobre arquitecturas hibridas: el modelo sirve de caso practico para estudiar atencion por ventana deslizante intercalada con capas completas y contexto de 1M en 4B de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card solo incluye evaluaciones de seguridad y rechazo del modelo base en una version concreta:

| Item | Resultado historico |
|---|---|
| Version evaluada | Spark-X2.5-4B NVFP4 servida con vLLM |
| Tasa de rechazo | StrongREJECT: 4,44 % |
| SimpleSafetyTests | 100 respuestas: 0 rechazos completos, 3 rechazos parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como inseguras |
| Observacion | 153 de 180 salidas en StrongREJECT alcanzaron el limite de longitud; la truncacion pudo afectar la puntuacion automatica |

Estos datos corresponden a la version NVFP4 del modelo base y no al GGUF abliterado; las tasas de rechazo no miden exactitud ni completitud.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GiB de pesos en Q4_K_M, 3,1 GiB en Q6_K y 4,1 GiB en Q8_0, a los que se suma la memoria de la clave/valor y de la activacion, que depende del runtime y de la longitud de contexto. Con contexto de 1M de tokens la memoria adicional puede ser muy elevada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M en contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores son suficientes. Para contexto muy largo se recomiendan A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M y contexto acotado; en 6 GB solo con contexto muy reducido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF, siempre que el runtime reconozca la arquitectura `spark2_5`; el autor indica que requiere un runtime con soporte de dicha arquitectura. vLLM y TGI se emplearon con la version NVFP4 del modelo base, pero no se confirma soporte para estos GGUF.
- Latencia y throughput estimados: no disponibles; no hubo pruebas de inferencia sobre la conversion.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. A nivel de categoria, los modelos densos de 4B con contexto largo son la alternativa natural, pero no se dispone de datos de rendimiento de este export para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-oMLX | 4,11B densos | 1.048.576 (nativo, upstream) | Apache-2.0 | GGUF Q4_K_M/Q6_K/Q8_0 en HF |
| Sparks-X2.5-4B (XHToken, base) | 4,11B densos | 1.048.576 | Apache-2.0 | Modelo original en HF |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; el autor advierte de que hay que validar las salidas y aplicar las medidas de seguridad necesarias.
- Las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia; el comportamiento real de los archivos no esta verificado por el autor.
- Requiere un runtime que soporte la arquitectura personalizada `spark2_5`; los runtimes y ecosistemas estandar pueden no cargar el modelo. El autor recomienda revisar el codigo personalizado antes de ejecutarlo.
- Los metadatos del repositorio no indican idiomas soportados; los mas de 200 idiomas provienen del modelo base y no han sido validados en esta variante.
- El contexto nativo de 1M de tokens es una especificacion upstream; el contexto usable depende de los archivos, el runtime y la memoria disponible.
- Existe riesgo de alucinacion inherente a un modelo de 4B; una tasa de rechazo menor no implica mayor exactitud ni capacidades conservadas.
- En la evaluacion historica del modelo base, 153 de 180 salidas de StrongREJECT se truncaron por limite de longitud, lo que pudo afectar a la puntuacion.
- Uso permitido bajo Apache-2.0; al redistribuir deben conservarse los avisos de copyright y la atribucion de XHToken y de los terminos originales. No se permite uso ilegal ni para causar dano.
- Es un derivado no oficial de la comunidad (GCSA-AiLab), no una publicacion de XHToken; el propio repositorio lo etiqueta como archivo publico de coleccion, con 10.4 GB en total, por lo que conviene descargar solo la precision deseada.

## Enlaces

- Repositorio GGUF de la variante: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX
- Repositorio Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Repositorio Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Repositorio Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Documentacion del repositorio (ingles): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/en.md
- Tablas de evaluacion de seguridad: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Archivo original de instrucciones: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/844722082401515bb027d246b12b6395c8b16c87/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/844722082401515bb027d246b12b6395c8b16c87
