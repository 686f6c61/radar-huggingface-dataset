# flowxai/cee-pii-v3

## Resumen

cee-pii-v3 es un modelo de deteccion de informacion personal identificable (PII) y reconocimiento de entidades nombradas (NER) desarrollado por flowxai. Se trata de un fine-tune de flowxai/cee-pii, construido a su vez sobre la arquitectura GLiNER (Generalist and Lightweight Named Entity Recognition), un modelo de etiquetado de tokens de tipo zero-shot que permite especificar las categorias de entidades mediante prompts textuales en lugar de depender de un conjunto fijo de clases entrenadas.

La version v3 se centra en mejorar la recuperacion de nombres de personas en texto real, manteniendo la misma arquitectura, los mismos 34 tipos de entidad y los mismos prompts de etiqueta que la version anterior, por lo que es intercambiable sin cambios en el codigo de inferencia. El modelo cubre seis idiomas (ingles, rumano, hungaro, esloveno, polaco y uzbeko) con enfasis en Europa Central y Oriental (CEE), un nicho habitualmente poco cubierto por los detectores de PII comerciales.

Es relevante porque demuestra que un ajuste fino ligero (400 pasos) sobre datos publicos reales (RONEC y Nemotron-PII) puede elevar el F1 de deteccion de nombres de 0,76 a 0,90 en rumano y de 0,81 a 0,98 en ingles, con licencia Apache-2.0 y un tamano de repositorio de 1,2 GB que permite despliegue en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer con cabeza de etiquetado de spans guiada por prompts de etiqueta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se proporciona exportacion ONNX en esta version) |
| Idiomas soportados | en, ro, hu, sl, pl, uz |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos PyTorch (libreria gliner); no disponible en GGUF ni ONNX en esta version |
| Tipos de entidad | 34 tipos de PII/NER |
| Modelo base | flowxai/cee-pii (fine-tune de urchade/gliner_multi-v2.1) |
| Tamano del repositorio | 1,2 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

cee-pii-v3 emplea la arquitectura GLiNER, un modelo de reconocimiento de entidades de proposito general que combina un encoder transformer bidireccional con una cabeza que proyecta tanto los tokens de entrada como las representaciones de las etiquetas solicitadas en un espacio comun. Esto permite detectar entidades zero-shot: el usuario pasa una lista de etiquetas ("person name", "address", "tax id", etc.) y el modelo localiza los spans correspondientes sin necesidad de reentrenar. El modelo hereda la arquitectura y los prompts de etiqueta de flowxai/cee-pii, que a su vez parte de urchade/gliner_multi-v2.1.

El entrenamiento consistio en 400 pasos de fine-tune sobre flowxai/cee-pii, con batch size 8, learning rate de 5e-6 para el encoder y 1e-5 para el resto de capas. Los datos de entrenamiento fueron RONEC (split de train, con copias en mayusculas, sin diacriticos y con ruido OCR) para nombres rumanos, y 2.500 documentos de entrenamiento de Nemotron-PII de NVIDIA para ingles y 10 tipos de PII. Se aplicaron dos transformaciones: reducir las etiquetas de persona de RONEC a nombres propios y extender las direcciones de Nemotron hasta el codigo postal de la misma linea. A diferencia de cee-pii, entrenado solo con datos sinteticos, v3 incorpora texto periodistico rumano publico con nombres de personas reales; no se uso ningun dato de clientes.

## Capacidades

- Deteccion de PII en texto multilingue con 34 tipos de entidad, incluyendo nombres de persona, direcciones, identificadores nacionales, identificadores fiscales, tarjetas, matriculas de vehiculo, fechas de nacimiento y cuentas bancarias.
- Etiquetado de entidades zero-shot mediante prompts de etiqueta en lenguaje natural (GLiNER), sin necesidad de reentrenar para nuevas categorias.
- Deteccion de nombres de persona robusta ante mayusculas completas, ausencia de diacriticos y ruido OCR.
- Soporte de los seis idiomas declarados: ingles, rumano, hungaro, esloveno, polaco y uzbeko (aunque el esloveno no es idioma de entrenamiento y el uzbeko no se evaluo).
- Capacidad de aislar categorias: pedir nombres en una llamada propia mejora la recuperacion frente a pedirlos junto con direcciones.
- No dispone de modo de razonamiento, vision, audio ni tool calling; es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Redaccion de documentos legales y contractuales en rumano: el modelo detecta nombres de personas y otros identificadores en contratos antes de compartirlos con terceros, aprovechando su F1 de 0,90 en nombres sobre RONEC y su capacidad de procesar texto con mayusculas y sin diacriticos.
- Anonimizacion de historiales y expedientes en entornos sanitarios o administrativos de Europa Central y Oriental: permite localizar identificadores nacionales, direcciones y fechas de nacimiento en documentos multilingues, con la advertencia de validar el formato de los resultados no-nombre.
- Cumplimiento de RGPD en pipelines de datos: como paso previo a la ingesta de documentos en un data lake, se usa para marcar spans de PII y aplicar redaccion o enmascarado antes del almacenamiento.
- Procesamiento de noticias y corpus periodisticos: el modelo esta especialmente ajustado para nombres de personas en texto de noticias (RONEC), lo que lo hace adecuado para anonimizar archivos de prensa o construir datasets de investigacion sin exponer identidades.
- Enriquecimiento de sistemas de gestion documental: integrado como servicio de token-classification, extrae entidades de contratos y formularios para poblar indices de busqueda o bases de datos estructuradas.
- Filtrado de contenido en plataformas de atencion al cliente: detecta tarjetas, cuentas bancarias y documentos de identidad en conversaciones o tickets antes de que se almacenen o se envien a sistemas externos.
- Evaluacion comparativa de detectores de PII: el modelo y su benchmark flowxai/cee-pii-bench sirven como referencia para medir recall y precision de otras soluciones en idiomas CEE.

## Benchmarks y rendimiento

Resultados del modelo solo, umbral 0,5, coincidencia exacta de span. Cada celda es recall / precision / F1.

### Nombres de persona

| Conjunto de test | cee-pii | cee-pii-v3 |
|---|---|---|
| RONEC, noticias en rumano (1) | 0,64 / 0,93 / 0,76 | 0,88 / 0,93 / 0,90 |
| RONEC, MAYUSCULAS (1) | 0,58 / 0,91 / 0,71 | 0,82 / 0,90 / 0,86 |
| Nemotron-PII, ingles (1) | 0,69 / 0,98 / 0,81 | 0,97 / 0,99 / 0,98 |
| ssj500k, esloveno | 0,64 / 0,94 / 0,76 | 0,93 / 0,87 / 0,90 |
| ssj500k, MAYUSCULAS | 0,45 / 0,92 / 0,60 | 0,75 / 0,92 / 0,83 |
| WikiANN hungaro | 0,81 / 0,95 / 0,88 | 0,89 / 0,89 / 0,89 |
| WikiANN polaco | 0,88 / 0,96 / 0,92 | 0,93 / 0,92 / 0,92 |
| WikiANN esloveno | 0,89 / 0,92 / 0,91 | 0,91 / 0,86 / 0,88 |
| WikiANN rumano | 0,83 / 0,96 / 0,89 | 0,81 / 0,88 / 0,85 |

(1) Se uso un split distinto del mismo corpus en entrenamiento, por lo que estas puntuaciones son probablemente optimistas para texto nuevo.

### Todos los tipos, cee-pii-bench (documentos en rumano, hungaro e ingles)

Recall / precision. Este conjunto se uso para diagnosticar iteraciones anteriores, por lo que no es un test independiente.

| Tipo | cee-pii | cee-pii-v3 |
|---|---|---|
| Person | 0,96 / 0,95 | 0,97 / 0,84 |
| Address | 0,84 / 1,00 | 0,84 / 1,00 |
| National ID | 0,71 / 0,92 | 0,85 / 0,82 |
| Tax ID | 0,89 / 0,79 | 0,93 / 0,89 |
| Card | 0,92 / 1,00 | 0,98 / 0,98 |
| Plate | 0,91 / 0,98 | 0,90 / 0,98 |
| Date of birth | 0,97 / 0,99 | 0,95 / 0,99 |
| Bank account | 0,98 / 0,36 | 0,98 / 0,63 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con un repositorio de 1,2 GB en pesos PyTorch y arquitectura GLiNER basada en encoder, la inferencia en fp32 requiere del orden de 2-3 GB de VRAM; en fp16 aproximadamente la mitad.
- GPU recomendadas: no se especifican. Por tamano, cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para procesamiento por lotes de alto rendimiento.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: libreria gliner (PyTorch) para inferencia directa; al ser un modelo de token-classification, puede servirse mediante frameworks estandar de Hugging Face. No se proporciona exportacion ONNX en esta version, lo que limita el despliegue en runtimes ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowxai/cee-pii-v3 | no disponible | no disponible | GLiNER zero-shot, 34 tipos PII, 6 idiomas | Apache-2.0 | Hugging Face (gliner) |
| flowxai/cee-pii | no disponible | no disponible | GLiNER zero-shot, 34 tipos PII, 6 idiomas | Apache-2.0 | Hugging Face (gliner) |
| urchade/gliner_multi-v2.1 | no disponible | no disponible | GLiNER multilingue generico | Apache-2.0 | Hugging Face (gliner) |

cee-pii-v3 mejora a cee-pii en recall de nombres en la mayoria de conjuntos (rumano, esloveno, ingles, hungaro, polaco) a costa de cierta perdida de precision en algunos casos, y mantiene la compatibilidad total de interfaz. Frente a gliner_multi-v2.1, del que desciende, incorpora prompts y datos especificos de PII para idiomas CEE. No se dispone de datos de benchmarks de gliner_multi-v2.1 en la informacion proporcionada para una comparacion numerica directa.

## Limitaciones y advertencias

- Los numeros de identificacion de tarjeta de identidad rumana (ci_ro) no se reconocen como ese tipo cuando se solicitan junto con todos los demas tipos.
- El modelo puntua con alta confianza formatos incorrectos, por ejemplo una direccion IP como direccion postal o un CVV como numero de tarjeta. Es necesario validar el formato de los resultados no-nombre; subir el umbral no elimina estos falsos positivos.
- El esloveno no es idioma de entrenamiento de ninguno de los dos modelos, pese a aparecer en la lista de idiomas.
- Los nombres en uzbeko no se evaluaron.
- No se proporciona exportacion ONNX en esta version.
- Para textos enciclopedicos en rumano, cee-pii es mejor (WikiANN rumano); v3 sigue a RONEC y excluye titulos de los nombres ("Principe Ernst von Hohenberg" pasa a "Ernst von Hohenberg").
- Si la precision importa mas que el recall, conviene seguir usando cee-pii: v3 marca mas palabras comunes como nombres en varios conjuntos.
- Es una ayuda de deteccion: no encuentra toda la PII y no garantiza cumplimiento del RGPD.
- Riesgo de alucinacion de entidades y sesgos: no se documentan sesgos especificos, pero al entrenar con noticias rumanas reales puede heredar la distribucion de nombres de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowxai/cee-pii-v3
- Modelo base: https://huggingface.co/flowxai/cee-pii
- Modelo original GLiNER: https://huggingface.co/urchade/gliner_multi-v2.1
- Dataset RONEC: https://huggingface.co/datasets/community-datasets/ronec
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Benchmark cee-pii-bench: https://huggingface.co/datasets/flowxai/cee-pii-bench
