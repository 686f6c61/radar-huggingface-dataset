# edsongr/lab-tiny-ptbr-13M

## Resumen

lab-tiny-ptbr-13M es un modelo de lenguaje de 12.457.280 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que cubre siete tamanos: 1M, 3M, 7M, 9M, 13M, 22M y 33M. El modelo se distribuye en dos variantes: una base de preentrenamiento para continuar texto y una variante con ajuste fino supervisado (SFT) que genera historias infantiles a partir de peticiones estructuradas.

La relevancia del modelo es fundamentalmente metodológica: demuestra que con un corpus pequeno y sintetico es posible obtener un modelo que produce gramática correcta en portugués, aunque la coherencia narrativa queda muy por debajo de la del estudio original. No está pensado para producción, sino como material de investigación sobre el aprendizaje de idioma a escala reducida.

Arquitectónicamente es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4 y embeddings de entrada y salida compartidos, con una ventana de contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens. No utiliza la librería `transformers`; el código del modelo vive en un `model.py` propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings compartidos |
| Parametros totales | 12.457.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | portugués de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |
| Dimension del modelo | 320 |
| Numero de capas | 8 |
| Cabezas de atencion | 5 |
| Vocabulario | 8192 (BPE propio) |
| Parametros sin embedding | 9.835.840 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas y dimension 320, con 5 cabezas de atencion y RoPE para la codificacion posicional. Emplea RMSNorm en lugar de LayerNorm y una MLP con activacion GELU de factor de expansion 4. Los embeddings de entrada y salida están compartidos, lo que reduce el recuento de parámetros hasta los 12,46 M totales (9,84 M sin contar el embedding). La implementacion es independiente de `transformers` y se apoya en `torch`, `tokenizers` y `safetensors`.

El preentrenamiento consistió en 3 épocas sobre aproximadamente 2,03 mil millones de tokens, procedentes de unos 3 GB de texto (676 M tokens) divididos en tres fuentes a partes iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden. El ajuste fino supervisado (SFT) usó 30.000 pares petición-respuesta extraidos de los datos generados y excluidos del preentrenamiento, con 3 épocas y perdida calculada solo sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5 % del preentrenamiento y el 1,4 % del SFT) provino de Gemini Flash-Lite y no se redistribuye. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en portugués de Brasil dentro del dominio de historias infantiles cortas.
- Continuacion de texto en la variante `base/` a partir de un inicio como "Era uma vez".
- Generacion de historias a partir de peticiones estructuradas en la variante `sft/`, con campos como tipo, publico, palabras, personajes, escenario, tono, estilo, problema, caracteristicas, final y tamano.
- Generacion de textos sobre historia (meta-texto) con campos propios: tema, foco, publico, formato, analogia, palabra, tono y tamano.
- Adaptacion a cuatro franjas de edad usadas en el entrenamiento: 3 a 5, 6 a 8, 9 a 11 y 12 a 14 anos.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre aprendizaje de idioma a escala reducida: el modelo sirve como punto de comparacion en estudios de escalado tipo TinyStories, permitiendo analizar como evoluciona la gramática y la coherencia entre los siete tamanos del estudio.
- Docencia y divulgacion: permite ilustrar en un aula o taller como se entrena un modelo de lenguaje desde cero con recursos minimos, ya que el código, los logs y la configuracion estan publicados.
- Generacion de cuentos infantiles de relleno: la variante SFT puede producir borradores de historias cortas para publicos de 3 a 14 anos, utiles como material de prueba en prototipos de aplicaciones editoriales, siempre con revision humana.
- Pruebas de pipelines de inferencia: su tamano (0,1 GB) lo hace idoneo para validar infraestructura de despliegue, tokenizacion y formateo de peticiones antes de pasar a modelos mayores.
- Generacion de datos sinteticos de bajo coste: puede emplearse para producir variaciones de texto infantil que luego se filtren y se usen como aumentacion en experimentos controlados.
- Benchmarking de evaluadores automaticos: al tener resultados de evaluacion con un LLM juez (DeepSeek V4 Pro) sobre 210 textos, sirve como caso de prueba para calibrar metricas automaticas de coherencia y adecuacion al publico.
- Estudio de sesgos heredados: permite analizar como se propagan los sesgos de los modelos generadores de datos (Gemma 3, GPT-3.5/4 a traves de TinyStories) en un modelo diminuto entrenado sobre sus salidas.

## Benchmarks y rendimiento

Los resultados publicados no son benchmarks estandar (MMLU, HumanEval, GSM8K), sino una evaluacion con juez LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de 70 peticiones, con notas de 1 a 5.

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, generados) | 1,886 |
| Perdida de validacion (preentrenamiento, Historinhas) | 1,524 |
| Perdida de validacion (preentrenamiento, TinyStories-pt-BR) | 1,458 |
| Perdida (SFT) | 1,767 |
| Nota media (juez LLM) | 2,74 |
| Coherencia | 2,09 |
| Adecuacion al publico | 3,14 |
| Nota media de los textos de referencia del generador | 4,51 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (12,46 M parametros, unos 50 MB de pesos) y muy por debajo de 100 MB en fp16; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; el modelo cabe incluso en CPU. GPU de datacenter como A100 o H100 no aportan ventaja practica por el tamano.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en la mayoria de CPUs y dispositivos embebidos.
- Opciones de despliegue: al no usar `transformers`, el despliegue se realiza con el script `gerar.py` incluido en el repositorio, que requiere `torch`, `tokenizers` y `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en cualquier hardware moderno, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-13M | 12,46 M | 1024 | pt-BR | Apache-2.0 | Replicacion TinyStories, variantes base y SFT |
| TinyStories-pt-BR (DominuZ) | no disponible | no disponible | pt-BR | CDLA-Sharing-1.0 (dataset) | Fuente de datos del preentrenamiento; no es un modelo comparable directo |
| Modelos del estudio original TinyStories (Eldan y Li) | 1M a 33M (rango) | no disponible | ingles | no disponible | Referencia metodologica; coherencia superior segun el autor |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada. El autor indica que ninguno de los modelos de su estudio alcanza la coherencia del TinyStories original.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor declara que no sirve para uso en produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y errores en hechos historicos.
- Dominio muy restringido: entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Unico idioma soportado: portugués de Brasil; no hay capacidades multilingues.
- Sesgos heredados de los modelos que generaron los datos (Gemma 3, GPT-3.5/4 via TinyStories y el generador de Historinhas).
- Licencia Apache-2.0 para el modelo, pero los datos generados con Gemma 3 no se redistribuyen y una parte provino de Gemini Flash-Lite; conviene revisar los terminos de las fuentes de datos (TinyStories-pt-BR con CDLA-Sharing-1.0, Historinhas con Apache-2.0) antes de reutilizar derivados.
- Sin soporte para `transformers`, lo que complica la integracion con ecosistemas estandar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-13M
- Repositorio del estudio (codigo, analisis y informe): https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
