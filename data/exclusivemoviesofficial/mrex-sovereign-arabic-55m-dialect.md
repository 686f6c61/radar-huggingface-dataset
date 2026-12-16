# ExclusiveMoviesOfficial/mrex-sovereign-arabic-55m-dialect

## Resumen

mrex-sovereign-arabic-55m-dialect es un clasificador de dialectos de arabe de 55,5 millones de parametros desarrollado por ExclusiveMoviesOfficial. No es un modelo generativo: su unica funcion es recibir un texto en arabe de hasta 64 tokens y devolver cinco logits correspondientes a las etiquetas msa (arabe estandar moderno), egypt (egipcio), gulf (golfo), levant (levantino) y magreb (magrebi). Fue entrenado desde inicializacion aleatoria sobre las etiquetas de dialecto de ArSarcasm-v2, no es un fine-tune de un encoder preentrenado.

La arquitectura es un transformer de 12 capas, 8 cabezas de atencion, dimension de embedding 512 y vocabulario de 8.738 tokens, con una cabeza de clasificacion lineal (512 a 5). El modelo se publico por una restriccion operativa de la organizacion: el intento de subida privada fue rechazado por limite de almacenamiento privado en Hugging Face y la regla interna obliga a publicar en abierto bajo licencia propia cualquier artefacto rechazado en privado. Su relevancia practica es limitada: los resultados medidos muestran un rendimiento bajo en las clases minoritarias y nulo en levantino y magrebi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 12 capas, 8 cabezas, embedding 512, vocabulario 8.738 |
| Parametros totales | 55.498.513 (medidos construyendo el modelo; la cabeza de clasificacion es Linear 512 a 5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32, checkpoint.pt) |
| Idiomas soportados | arabe (ar) |
| Licencia | Proprietary, EXCLUSIVE MOVIES LTD. (campo license: other, license_name: proprietary-exclusive-movies-ltd) |
| Formato de pesos | checkpoint.pt (PyTorch, state_dict) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con 12 capas, 8 cabezas de atencion, dimension de embedding de 512 y un tokenizador propio con vocabulario de 8.738 tokens. La cabeza de clasificacion original del modulo tenia 32 clases (LayerNorm, Linear 512 a 256 y Linear 256 a 32), pero el entrenamiento sustituyo esa cabeza por una Linear(512, 5) directamente, de ahi que el recuento final sea 138.011 parametros menor que el preset publicado del modulo. El modulo `sovereign_arabic_llm.py` se incluye en el repositorio junto con el script de entrenamiento `train_arabic_dialect.py`.

El entrenamiento se realizo desde inicializacion aleatoria (sin preentrenamiento) sobre las etiquetas de dialecto de ArSarcasm-v2 filtradas a cinco clases. Los splits fueron: 11.294 filas de entrenamiento, 1.254 de validacion (extraccion estratificada del 10% con semilla 13) y 3.000 de test. Se ejecutaron 6 epocas en una Kaggle Tesla T4, con batch 32, learning rate 1e-3 y precision fp32, en 535,7 segundos. No hay datos de RLHF, DPO ni tecnicas de alineacion: es un clasificador supervisado puro. El checkpoint publicado corresponde a los pesos de la epoca 6, no a los de la epoca 5 que obtuvieron mejor metrica en dev (0,5126 frente a 0,5060).

## Capacidades

- Clasificacion de texto en arabe en una de cinco etiquetas de dialecto: msa, egypt, gulf, levant, magreb.
- Entrada de texto de hasta 64 tokens; salida de cinco logits.
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de vision, audio ni modo thinking.
- Capacidad multilingue limitada al arabe exclusivamente.

## Casos de uso

- Enrutado previo de textos en arabe a modelos especializados: dado un texto corto (por ejemplo, un comentario de menos de 64 tokens), el clasificador puede asignar un dialecto para decidir que modelo de generacion o que diccionario de normalizacion aplicar despues. Es adecuado solo para textos cortos y para la clase msa, donde el F1 medido es 0,8060.
- Etiquetado de corpus de redes sociales en arabe para analisis sociolinguistico: el modelo puede procesar lotes de tuits o comentarios y asignar dialecto, siempre que el dominio sea similar a ArSarcasm-v2 y se acepte el bajo rendimiento en clases minoritarias.
- Filtrado de contenido en arabe estandar: con F1 0,8060 en msa, puede usarse como filtro binario "es arabe estandar o no" en pipelines de cura de datos, descartando el resto de etiquetas.
- Clasificacion de resenas o comentarios de producto en plataformas de comercio electronico: el modelo puede separar reseñas en arabe estandar de las escritas en dialectos, aunque con fiabilidad reducida para egipcio (F1 0,3002) y golfo (F1 0,1521).
- Componente de investigacion para comparar arquitecturas: al ser un transformer entrenado desde cero con codigo y script de entrenamiento publicados, sirve como linea base reproducible en experimentos de clasificacion dialectal.
- Preprocesamiento en sistemas de atencion al cliente: puede etiquetar el dialecto de la primera intervencion del usuario para enrutar la conversacion a un agente o modelo con vocabulario adecuado, aunque no debe usarse para decisiones automatizadas sin revision humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| macro-F1 dev, 3 clases (msa/egypt/gulf), init aleatoria | 0,2109 |
| macro-F1 dev, 5 clases, init aleatoria | 0,1335 |
| val loss dev, init aleatoria | 1,6532 |
| macro-F1 dev, 3 clases, mejor epoca (5 de 6) | 0,5126 |
| macro-F1 dev, 5 clases, mejor epoca (5 de 6) | 0,3076 |
| macro-F1 test, 3 clases, epoca 6 | 0,4194 |
| macro-F1 test, 5 clases, epoca 6 | 0,2517 |
| val loss test, epoca 6 | 1,1534 |

Resultados por clase en test: msa F1 0,8060 (n=2.323), egypt F1 0,3002 (n=306), gulf F1 0,1521 (n=322), levant F1 0,0 (n=47), magreb F1 0,0 (n=2). El modelo nunca predice levantino ni magrebi. Como referencia interna del propio autor, un fine-tune completo de asafaya obtiene 0,5383 en el mismo split de tres clases, por encima del 0,4194 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (55,5 millones de parametros, unos 222 MB de pesos mas activaciones de contexto de 64 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se entreno en una Tesla T4 y funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 3060, RTX 4090, etc., y en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y el modulo `sovereign_arabic_llm.py` incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo de 6 epocas sobre 11.294 filas tardo 535,7 segundos en una Tesla T4, lo que da una idea del orden de magnitud, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la misma tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-sovereign-arabic-55m-dialect | 55,5 M | 64 tokens | macro-F1 test 3 clases 0,4194; 5 clases 0,2517 | Proprietary (EXCLUSIVE MOVIES LTD.) | Publico en Hugging Face |
| asafaya full fine-tune (referencia citada por el autor) | no disponible | no disponible | macro-F1 0,5383 en el mismo split de 3 clases | no disponible | no disponible |
| Modelos de dialecto arabe basados en encoders preentrenados (p. ej. variantes de CAMeL-BERT o MARBERT) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es la que aporta el propio autor frente al fine-tune de asafaya, que supera a este modelo en 0,1189 puntos de macro-F1 en el split de tres clases.

## Limitaciones y advertencias

- Rendimiento muy bajo en clases minoritarias: F1 0,3002 en egipcio, 0,1521 en golfo y 0,0 en levantino y magrebi (el modelo nunca predice estas dos ultimas).
- Sesgo de clase severo: con F1 0,8060 en msa y casi nulo en el resto, el modelo tiende a predecir msa ante la duda.
- Ventana de contexto de solo 64 tokens: no puede clasificar documentos largos ni conversaciones multi-turno.
- Entrenado desde inicializacion aleatoria, sin preentrenamiento, lo que explica en parte el bajo rendimiento frente a encoders preentrenados ajustados.
- El checkpoint publicado es el de la epoca 6, no el de mejor validacion (epoca 5); el autor lo reconoce explicitamente.
- Licencia propietaria de EXCLUSIVE MOVIES LTD.: no se conceden permisos de uso comercial en la informacion disponible; hay que contactar con el titular para cualquier uso en produccion.
- El modelo no genera texto ni sigue instrucciones; no debe integrarse en pipelines que esperen un LLM conversacional.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de etiquetado erroneo sistematico en las clases minoritarias.
- Los datos de entrenamiento (ArSarcasm-v2) tienen licencia MIT, pero la licencia del modelo es propietaria; conviene revisar la compatibilidad antes de reutilizar derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-arabic-55m-dialect
- Dataset ArSarcasm-v2 (mencionado en la model card, sin enlace directo en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
