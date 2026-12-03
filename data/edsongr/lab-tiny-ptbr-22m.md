# edsongr/lab-tiny-ptbr-22M

## Resumen

lab-tiny-ptbr-22M es un modelo de lenguaje de 22,6 millones de parámetros entrenado desde cero en portugués de Brasil por el desarrollador independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que cubre siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M), todos entrenados con los mismos datos y en el mismo orden para permitir comparaciones controladas entre escalas.

El modelo resuelve un problema acotado: generar historias infantiles cortas y textos divulgativos sobre historia a partir de peticiones estructuradas. Su interés no es la utilidad en producción, sino la investigación sobre el orden en que emergen las capacidades lingüísticas en modelos pequenos: según el autor, la gramática se adquiere antes que la coherencia, un patrón observado también en el TinyStories original pero con una coherencia notablemente inferior.

La arquitectura es un transformer decoder-only de 384 dimensiones, 11 capas y 6 cabezas de atención, con contexto de 1024 tokens y vocabulario BPE propio de 8192 entradas. Se distribuye en dos variantes: `base/` (preentrenamiento, continuación de texto) y `sft/` (ajuste fino supervisado para generar a partir de una petición). No utiliza la librería `transformers`; el código de inferencia es propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada y salida compartidos |
| Parametros totales | 22.618.752 (19.473.024 sin contar embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Dimension del modelo | 384 |
| Capas | 11 |
| Cabezas de atencion | 6 |
| Vocabulario | 8192 (BPE propio) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas con 384 dimensiones ocultas, 6 cabezas de atención, RoPE para codificación posicional, RMSNorm en las normalizaciones, MLP con activación GELU de factor 4x y pesos compartidos entre los embeddings de entrada y la cabeza de salida. El tokenizador es un BPE propio de 8192 entradas entrenado para el corpus. La implementación no depende de `transformers`: el autor incluye `model.py` y un script `gerar.py` para inferencia.

El preentrenamiento cubrió 3 épocas sobre aproximadamente 2,03 mil millones de tokens, procedentes de unos 3 GB de texto (676 millones de tokens únicos) repartidos a partes iguales entre tres fuentes: historias y textos divulgativos generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio consumieron exactamente los mismos datos en el mismo orden. El ajuste fino supervisado (SFT) empleó 30.000 pares petición-respuesta extraídos de los datos generados y excluidos del preentrenamiento, durante 3 épocas y con la pérdida calculada solo sobre la respuesta. Aproximadamente el 1,5% de los datos de preentrenamiento y el 1,4% de los del SFT provinieron de Gemini Flash-Lite y no se redistribuyen. Los logs y la configuración están en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generación de texto en portugués de Brasil dentro del dominio de historias infantiles cortas.
- Continuación de texto libre en la variante `base/` (por ejemplo, a partir de "Era uma vez").
- Generación condicionada por petición estructurada en la variante `sft/`, con campos opcionales como `Tipo`, `Público`, `Palavras`, `Personagens`, `Cenário`, `Tom`, `Estilo`, `Problema`, `Características`, `Final` y `Tamanho`.
- Generación de textos divulgativos sobre historia mediante el tipo de petición `texto sobre história`, con campos `Tema`, `Foco`, `Público`, `Formato`, `Analogia`, `Palavra`, `Tom` y `Tamanho`.
- Adaptación a públicos predefinidos: niños de 3 a 5, 6 a 8 y 9 a 11 años, y adolescentes de 12 a 14 años.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre escalado en modelos pequenos: el estudio entrena siete tamanos con datos idénticos y en el mismo orden, lo que permite aislar el efecto del número de parámetros sobre la perplejidad y la coherencia sin confundidores de corpus.
- Estudio de la emergencia gramatical: con 22M de parámetros y un corpus restringido, el modelo sirve para analizar en qué punto aparece la sintaxis correcta frente a la coherencia semántica, replicando el hallazgo del TinyStories original.
- Generación de cuentos infantiles como material de prueba: la variante `sft/` produce borradores de historias para públicos de 3 a 14 años que pueden usarse como punto de partida en experimentos de escritura asistida, siempre con revisión humana.
- Docencia y divulgación: el modelo es lo bastante pequeno para entrenarse o afinarse en hardware modesto, lo que lo hace adecuado para cursos prácticos sobre tokenización BPE, preentrenamiento y SFT.
- Evaluación de pipelines de datos sintéticos: al mezclar texto generado con Gemma 3, Gemini Flash-Lite y datasets públicos, permite estudiar cómo afecta la composición del corpus sintético a la calidad final.
- Pruebas de herramientas de inferencia: su tamano reducido permite validar scripts propios de carga de safetensors, tokenización y decodificación sin depender de `transformers`.
- Referencia base para comparativas: sirve como línea base de 22M parámetros frente a modelos mayores del mismo estudio (33M) o frente a alternativas multilingües de escala similar.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros). La evaluación disponible es una rúbrica de 1 a 5 aplicada por un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de 70 peticiones.

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento) | 1,742 |
| Perdida (SFT) | 1,631 |
| Nota media (1-5) | 2,97 |
| Coherencia (1-5) | 2,33 |
| Adecuacion al publico (1-5) | 3,37 |
| Nota media de los textos de referencia del generador | 4,51 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,6M de parámetros ocupan unos 90 MB en fp32 y unos 45 MB en fp16), más el overhead del runtime de PyTorch.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 Ti o una iGPU con memoria compartida; también se ejecuta en CPU sin problema.
- GPU recomendadas: cualquiera disponible; el cuello de botella no es el cómputo sino la implementación propia, que no aprovecha kernels optimizados de `transformers`.
- Opciones de despliegue: el autor proporciona `gerar.py` con dependencias `torch`, `tokenizers` y `safetensors`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, y al no usar `transformers` no es directamente compatible con esos servidores sin adaptación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-22M | 22,6M | 1024 | pt-BR | Apache-2.0 | Estudio de replicación de TinyStories; sin benchmarks estandar |
| TinyStories-pt-BR (DominuZ) | No disponible | No disponible | pt-BR | CDLA-Sharing-1.0 | Dataset utilizado como fuente de entrenamiento; no es un modelo comparable directo |
| lab-tiny-ptbr-33M | 33M | 1024 | pt-BR | Apache-2.0 | Mismo estudio, mayor escala; permite comparación controlada de datos y orden |
| TinyStories original (Eldan y Li) | Varios tamanos (1M-33M) | No disponible | en | No disponible | Referencia metodológica; coherencia superior según el autor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor indica que no sirve para uso en producción.
- Coherencia baja: nota media de 2,33 sobre 5 en coherencia, con contradicciones frecuentes y errores en hechos históricos.
- Dominio muy restringido: entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos heredados de los generadores de datos (Gemma 3, GPT-3.5/4 a través de TinyStories y el generador de Historinhas).
- Riesgo alto de alucinación en los textos divulgativos sobre historia, con datos factuales incorrectos.
- Solo portugués de Brasil; no hay soporte de otros idiomas ni de variantes del portugués europeo.
- Licencia Apache-2.0 permisiva para uso comercial, pero los datos generados con Gemini Flash-Lite no se redistribuyen, lo que limita la reproducibilidad exacta del entrenamiento.
- Dependencia de código propio: al no usar `transformers`, la integración con ecosistemas estándar requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-22M
- Repositorio del estudio (código, análisis y informe): https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
