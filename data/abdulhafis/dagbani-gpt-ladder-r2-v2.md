# abdulhafis/dagbani-gpt-ladder-r2-v2

## Resumen

DagbaniGPT ladder-r2-v2 es un archivo versionado de un run de entrenamiento de un modelo de lenguaje en dagbani (código ISO 639-3 `dag`), una lengua de Ghana con muy pocos recursos digitales. Lo desarrolla el usuario de Hugging Face `abdulhafis` dentro del proyecto Dagbani-NLP_V2 y se distribuye bajo licencia MIT. El modelo cuenta con 41.755.136 parámetros (unos 42 millones) y un tokenizador SentencePiece unigram de 16.000 piezas (`dag_unigram_16k`) con byte fallback, pensado para texto dagbani real con grafías irregulares.

El objetivo es doble: por un lado, ofrecer una línea base lingüística para dagbani en un ecosistema donde la mayoría de los modelos multilingües están dominados por lenguas de alta disponibilidad; por otro, servir como demostración reproducible de un proceso de entrenamiento con puerta de calidad (`LM-v0`) y registro de versiones. Este run concreto **no supera la puerta de evaluación** y se conserva únicamente como archivo histórico, no como el mejor modelo de la serie.

Su relevancia ahora es metodológica más que de rendimiento: ilustra cómo se documenta, versiona y compara un modelo de baja disponibilidad de recursos con métricas coherentes (perplejidad, bits por token, bits por carácter) frente a referencias n-gram, y advierte explícitamente de sus limitaciones, incluida la imposibilidad de recuperar los tonos del dagbani a partir de texto sin marcar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo GPT (según el nombre del proyecto y el código de referencia); detalles internos no disponibles |
| Parametros totales | 41.755.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluación trunca el contexto, sin especificar el límite) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch fp32/fp16 sin cuantizaciones publicadas) |
| Idiomas soportados | dagbani (`dag`) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model_best.pt`) más fichero de configuración; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de unos 42 millones de parámetros, con tokenizador SentencePiece unigram de 16.000 tokens y byte fallback. El repositorio contiene únicamente pesos, tokenizador y métricas: no se redistribuye el corpus de entrenamiento. La construcción del modelo y la carga se documentan en `src/lm/train_lm.py` del repositorio de código fuente, donde se define la clase `DagbaniGPT`.

Los datos proceden de texto público en dagbani (Wikipedia con licencia CC BY-SA, corpus de la comunidad GhanaNLP y el diccionario Naden), más texto con licencia exclusiva de investigación que no se redistribuye. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de ajuste (RLHF, DPO u otras); ninguno de esos datos está disponible. La evaluación se realiza con alineación por línea, EOS como BOS, EOS puntuado y contexto truncado, lo que permite comparar de forma consistente entre versiones.

## Capacidades

- Generación de texto en dagbani con un vocabulario subword adaptado a la ortografía local mediante byte fallback.
- Modelado de lenguaje y cálculo de perplejidad y bits por token/carácter sobre corpus dagbani.
- Evaluación de referencias y comparación entre versiones dentro del registro del proyecto.
- No hay información disponible sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües fuera de dagbani.
- No se documentan modos especiales (por ejemplo, etiquetas think) ni decodificación especulativa.

## Casos de uso

- Evaluación comparativa de modelos dagbani: el propio proyecto lo usa como punto de referencia archivado para medir si un nuevo run mejora en perplejidad o bits por carácter respecto a los n-gram de Kneser-Ney.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible en trabajos sobre tokenización, preentrenamiento y evaluación en lenguas africanas de baja disponibilidad.
- Generación de borradores de texto en dagbani para revisión humana por hablantes nativos, dado que el modelo está entrenado exclusivamente en esa lengua.
- Complemento de correctores o autocompletado lingüístico en herramientas de escritura para la comunidad dagbaniphone, siempre con salida supervisada.
- Docencia y experimentación en NLP: el tamaño (42 M de parámetros) y el script de entrenamiento permiten reproducir el flujo completo en medios modestos.
- Generación de datos sintéticos o augmentación controlada para entrenar clasificadores de texto dagbani, validando manualmente la calidad de las muestras.
- Estudio de la relación entre tokens y caracteres en lenguas aglutinantes y con ortografía no marcada tonalmente, usando las métricas de bits/token y bits/carácter publicadas.

## Benchmarks y rendimiento

| Split | Perplejidad | Bits/token | Bits/char | Tokens |
|---|---:|---:|---:|---:|
| Held-out (split por documento) | 61.59 | 5.9447 | 1.6599 | 231928 |
| General OOD | 101.82 | 6.6698 | 2.1279 | 5245 |

Referencia en el split held-out: Kneser-Ney token 3-gram con perplejidad 53.48; Kneser-Ney char 5-gram con 2.0803 bits/carácter. En todos los casos, un valor más bajo es mejor. El modelo es peor que la referencia n-gram en el split held-out, por lo que el autor lo marca como `FAIL` en la puerta `LM-v0` y lo archiva sin promocionarlo.

## Requisitos de hardware

- Inferencia en CPU: viable por tamaño (42 M de parámetros, aproximadamente 167 MB en fp32 y unos 84 MB en fp16); no hay cifras de latencia publicadas.
- GPU consumer: cabe con holgura en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4090), aunque no se han medido tiempos.
- GPU de datacenter: A100, H100 y similares no son necesarias para inferencia; el tamaño del repositorio (0,2 GB) indica que el artefacto completo cabe en memoria sin repartir.
- Formatos de despliegue: el checkpoint es un `model_best.pt` de PyTorch con configuración; no se han publicado versiones GGUF, ni compatibilidad declarada con vLLM, Ollama o TGI. Para Ollama o llama.cpp habría que convertir manualmente o reexportar.
- Throughput y latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abdulhafis/dagbani-gpt-ladder-r2-v2 | 41.755.136 | no disponible | PPL 61,59 en held-out; 101,82 en OOD | MIT | Archivo versionado; no promocionado como mejor |
| abdulhafis/dagbani-gpt (puntero "best so far") | no disponible | no disponible | No disponible en la información proporcionada | MIT (según proyecto) | Modelo activo del proyecto |
| Referencia KN token 3-gram | no es un modelo neuronal | no aplica | PPL 53,48 en held-out | no disponible | Referencia interna del autor |
| Modelos multilingües masivos (p. ej. mBERT o familias similares) | millones/billones | cientos de tokens | No evaluados frente a esta serie | varias | No comparables con datos aquí |

No se dispone de comparativas frente a modelos similares de dagbani fuera del propio registro del autor.

## Limitaciones y advertencias

- No supera la puerta `LM-v0` (`FAIL`): es un archivo histórico, no debe usarse como modelo base por defecto.
- El dagbani se escribe sin marcas de tono, de modo que un modelo solo de texto no puede recuperar la información tonal; esto limita tareas fonológicas o de síntesis.
- El corpus incluye texto con licencia exclusiva de investigación, no redistribuido; conviene revisar antes de usar comercialmente el modelo resultante de cara a posibles restricciones indirectas.
- No hay datos publicados sobre sesgos, tasa de alucinación ni comportamiento fuera de dominio más allá del número de perplejidad OOD.
- No se especifica la longitud máxima de contexto empleada, ni documentación técnica sobre arquitectura interna (capas, dimensión, cabezas), lo que dificulta su integración en pipelines avanzados.
- El tokenizador tiene byte fallback, pero el tamaño de 16k puede fragmentar términos especializados; no hay estudios de cobertura publicados.
- El formato de pesos es solo PyTorch; los entornos que requieran GGUF, safetensors o compatibilidad con servidores LLM estánndar deberán convertir el checkpoint.
- Estado del repo pequeño (0,2 GB) y 0 descargas/me gusta en el momento de la ficha: proyecto incipiente, sin comunidad ni soporte establecida.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v2)
- [Registro y leaderboard del proyecto](https://huggingface.co/abdulhafis/dagbani-gpt-registry)
- [Puntero al mejor modelo actual](https://huggingface.co/abdulhafis/dagbani-gpt)
- [Código fuente Dagbani-NLP_V2](https://github.com/pious2847/Dagbani-NLP_V2)
