# edsongr/lab-tiny-ptbr-13M

## Resumen

lab-tiny-ptbr-13M es un modelo de lenguaje minúsculo de 12.457.280 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que abarca siete tamanos: 1M, 3M, 7M, 9M, 13M, 22M y 33M. El objetivo no es competir con modelos de gran escala, sino estudiar hasta que punto un transformer diminuto puede producir texto gramatical y coherente cuando se entrena exclusivamente con cuentos infantiles.

El modelo se distribuye en dos variantes: una base de preentrenamiento, que continúa un texto a partir de un prefijo, y una variante con ajuste fino supervisado (SFT) que genera historias o textos sobre historia a partir de una peticion estructurada con campos como tipo, publico, personajes, tono o final. La arquitectura es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con 320 dimensiones, 8 capas, 5 cabezas de atencion, contexto de 1024 tokens y vocabulario BPE propio de 8192 tokens.

Su relevancia es fundamentalmente metodologica: documenta con detalle el proceso de entrenamiento (datos, epocas, perdidas, evaluacion con juez LLM) y publica codigo, configuracion y analisis en un repositorio de GitHub. No usa la libreria `transformers`, sino codigo propio en PyTorch con pesos en safetensors. Es, por tanto, una pieza de investigacion reproducible sobre el aprendizaje de gramatica frente a coherencia en modelos muy pequenos y en un idioma distinto del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 12.457.280 (9.835.840 sin contar embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpetas `base/` y `sft/`) |
| Dimension del modelo | 320 |
| Numero de capas | 8 |
| Cabezas de atencion | 5 |
| Vocabulario | 8192 tokens (BPE propio) |
| Libreria | PyTorch (codigo propio, sin `transformers`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con representaciones de 320 dimensiones y 5 cabezas de atencion, con normalizacion RMSNorm, embeddings rotatorios posicionales (RoPE), un MLP con activacion GELU de factor de expansion 4x y pesos de embedding compartidos entre entrada y salida. El vocabulario es un BPE propio de 8192 tokens entrenado para el corpus. La implementacion vive en `model.py` y no depende de la libreria `transformers`.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens, a partir de unos 3 GB de texto (676 millones de tokens) repartidos en tres fuentes a partes iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden para permitir comparaciones controladas. El ajuste fino supervisado uso 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, con 3 epocas y calculo de perdida solo sobre la respuesta. Una fraccion pequena de los datos generados (alrededor del 1,5 % del preentrenamiento y del 1,4 % del SFT) provino de Gemini Flash-Lite y no se redistribuye. Los logs y la configuracion estan en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de cuentos infantiles y textos divulgativos sobre historia.
- Continuacion de texto en la variante base a partir de un prefijo como "Era uma vez".
- Generacion condicionada en la variante SFT mediante campos estructurados: tipo, publico, palabras, personajes, escenario, tono, estilo, problema, caracteristicas, final y tamano.
- Generacion de textos sobre historia con campos propios: tema, foco, publico, formato, analogia, palabra, tono y tamano.
- Adaptacion a publicos concretos: ninos de 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No es multilingue: solo portugues.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre el aprendizaje de gramatica y coherencia en modelos pequenos: el modelo sirve como punto de comparacion controlado dentro de una escala de siete tamanos entrenados con los mismos datos y orden, util para estudiar curvas de escalado en un idioma no ingles.
- Docencia y divulgacion: permite ilustrar en un taller o asignatura como se entrena un modelo desde cero, con codigo propio, configuracion y logs publicados, sin depender de infraestructura de gran escala.
- Generacion de cuentos infantiles para prototipos: la variante SFT acepta campos de publico, personajes y final, lo que permite experimentar con generacion condicionada de relatos cortos en portugues.
- Pruebas de pipelines de generacion de bajo coste: al ocupar decimas de GB, se puede integrar en tests automatizados de servidores de inferencia o de formateo de prompts sin consumo relevante de GPU.
- Generacion de material didactico de historia para ninos: la variante SFT admite el tipo "texto sobre historia" con tema, foco y formato, orientada a textos divulgativos breves, siempre con revision humana por la baja coherencia del modelo.
- Creacion de datasets sinteticos de cuentos en portugues: el modelo puede usarse como generador de borradores o de variaciones que despues se filtran y corrigen, aprovechando su coste computacional minimo.
- Estudio de sesgos heredados: al derivar de datos generados por Gemma 3, GPT-3.5/4 y otros generadores, sirve para analizar como se propagan sesgos a traves de cadenas de destilacion sintetica.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. La evaluacion disponible es interna: un juez LLM (DeepSeek V4 Pro) puntuo de 1 a 5 un total de 210 textos generados por la variante SFT a partir de 70 peticiones.

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento) | 1,886 |
| Perdida (SFT) | 1,767 |
| Nota media (juez LLM, escala 1-5) | 2,74 |
| Coherencia | 2,09 |
| Adecuacion al publico | 3,14 |
| Nota media de los textos de referencia del generador | 4,51 |

El propio autor senala que ningun modelo del estudio escribe textos coherentes de forma consistente: la gramatica se adquiere antes que la coherencia, como en el TinyStories original, pero la coherencia queda muy por debajo de la del estudio de referencia. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 12,46 millones de parametros (el repositorio completo ocupa 0,1 GB); en fp16 o bf16 baja a decenas de MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo y tambien en CPU: la inferencia en CPU es viable para generacion de textos cortos.
- Opciones de despliegue: el autor proporciona `gerar.py` sobre PyTorch, `tokenizers` y `safetensors`. Al no usar `transformers` ni publicar pesos en GGUF, no hay soporte directo documentado para vLLM, llama.cpp, Ollama o TGI; seria necesario convertir los pesos o adaptar el codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia muy baja en GPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-13M | 12,46 M | 1024 | Portugues (pt-BR) | Apache-2.0 | Replicacion de TinyStories; nota media 2,74 con juez LLM |
| Otros tamanos del mismo estudio (1M, 3M, 7M, 9M, 22M, 33M) | 1 M - 33 M | 1024 | Portugues (pt-BR) | Apache-2.0 | Mismos datos y orden; permiten comparacion de escala |
| TinyStories original (Eldan y Li, 2023) | Varios tamanos pequenos | No disponible | Ingles | No disponible | Estudio de referencia; coherencia superior segun el autor |
| TinyStories-pt-BR (DominuZ) | No disponible | No disponible | Portugues (pt-BR) | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento, no un modelo comparable directo |

No se dispone de datos de benchmarks estandar para establecer comparaciones cuantitativas con modelos de la misma categoria mas alla de las notas internas del estudio.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para uso en produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y errores en hechos historicos.
- Dominio muy restringido: entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo portugues de Brasil; no hay capacidades multilingues.
- Sesgos heredados de los generadores de datos (Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador de Historinhas).
- Riesgo alto de alucinacion, especialmente en los textos sobre historia, donde el propio autor advierte de errores factuales.
- Licencia Apache-2.0 permisiva para uso comercial, pero los datos generados con Gemini Flash-Lite no se redistribuyen y las fuentes de datos tienen sus propias licencias (CDLA-Sharing-1.0 y Apache-2.0).
- Sin soporte nativo en frameworks de inferencia estandar; requiere el codigo del autor o una conversion manual de pesos.
- No dispone de tool calling, agentes ni modo de razonamiento, lo que descarta su uso en automatizaciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-13M
- Codigo, analisis y informe del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
