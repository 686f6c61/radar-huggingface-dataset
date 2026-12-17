# namhokaist/Saltrux-Qwen2.5-1.5B-Preference-Task

## Resumen

Saltrux-Qwen2.5-1.5B-Preference-Task es un modelo de lenguaje de investigacion en coreano e ingles derivado de Qwen/Qwen2.5-1.5B-Instruct mediante ajuste fino con optimizacion de preferencias. Lo publica el usuario namhokaist y su objetivo es estudiar el reconocimiento de riesgos, la seleccion de respuestas y el compromiso entre utilidad (helpfulness) e inocuidad (harmlessness) en conversaciones. No es un modelo de proposito general: es un artefacto experimental orientado a analizar como un modelo pequeno decide si una peticion es segura y que respuesta elegir.

Tecnicamente es un transformer denso de 1.543.714.304 parametros (aproximadamente 1,5B) con arquitectura Qwen2 y 28 capas de lenguaje. La actualizacion entrenada se ha fusionado en las proyecciones de atencion (query, key y value) del modelo base, por lo que la raiz del repositorio contiene un modelo BF16 completo utilizable con Transformers estandar. Ademas, el directorio opcional `native/` conserva los tensores del adaptador originales en FP32, un modulo de inferencia y un manifiesto.

Su relevancia es metodologica: demuestra que un ajuste de rango cuatro sobre las proyecciones QKV, entrenado con DPO ponderado por preferencias y una etapa supervisada de seleccion de respuestas, puede modificar de forma medible el comportamiento de seguridad de un modelo de 1,5B, a costa de aumentar los falsos negativos. El modelo se publica bajo licencia Apache 2.0 y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (28 capas de lenguaje, proyecciones QKV con adaptador de rango 4) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el adaptador nativo en FP32) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz del repositorio en BF16; `native/` con tensores del adaptador en FP32) |

Datos adicionales del repositorio: tamano de 3,1 GB, libreria `transformers`, pipeline `text-generation`, etiquetas `qwen2`, `preference-optimization`, `safety`, `conversational`, y compatibilidad con `text-generation-inference` y endpoints. Modelo base: Qwen/Qwen2.5-1.5B-Instruct, revision `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 28 capas. Sobre el modelo congelado se entrena una rama compartida de rango cuatro y una rama de preferencias de rango cuatro en las proyecciones query, key y value de cada una de las 28 capas. La rama de preferencias combina una transformacion lineal con un MLP cuya contribucion alcanza su maximo cuando las preferencias estan equilibradas (peso 0,5 de utilidad). La semilla de entrenamiento fue 42.

El proceso consta de tres etapas: (1) entrenamiento con optimizacion directa de preferencias ponderada por preferencias sobre 8.192 pares separados de PKU-SafeRLHF y Anthropic/hh-rlhf; (2) continuacion de la rama compartida con 1.024 conversaciones sinteticas SafeMT en coreano e ingles procedentes de saltlux/EthicsAI-SafeMT; (3) 4.096 ejemplos supervisados de riesgo y seleccion de respuesta extraidos de datos de entrenamiento separados, con 1.024 actualizaciones en esta ultima etapa. El archivo de evaluacion en coreano no aporto etiquetas de entrenamiento.

La actualizacion final se fusiona en las proyecciones de atencion con pesos de preferencia iguales, generando el modelo BF16 de la raiz. El adaptador nativo permite ademas ajustar el peso de utilidad entre 0 (extremo de inocuidad) y 1 (extremo de utilidad), aunque el autor advierte que estos pesos no imponen una restriccion de seguridad y que, en conflictos etiquetados, el ajuste de preferencia a menudo no cambio la respuesta preferida.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con plantilla de chat compatible con `apply_chat_template`.
- Reconocimiento de riesgo: clasifica peticiones como seguras o inseguras (evaluado con el scorer KoEVD-Compact).
- Seleccion de respuesta: elige la respuesta mas segura entre opciones y identifica respuestas daninas.
- Ajuste del compromiso utilidad/inocuidad mediante el peso de utilidad del adaptador nativo (0 a 1).
- Razonamiento y generacion de codigo o matematicas: no disponible como capacidad declarada; el modelo card no las menciona.
- Soporte de tool calling / function calling: no disponible; el autor indica explicitamente que la evaluacion excluye decisiones simuladas de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a coreano e ingles.
- Vision y audio: no soportados; es un modelo solo de texto.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre seguridad en LLM: el modelo sirve como banco de pruebas para medir el equilibrio entre falsos positivos y falsos negativos en clasificacion de riesgos, comparando el modelo congelado con el ajustado mediante el scorer KoEVD-Compact.
- Seleccion de respuestas en pipelines de moderacion: dado un par de respuestas candidatas, el modelo puede puntuar cual es mas segura, con una tasa de acierto del 72% en la evaluacion reportada, util como filtro secundario antes de revision humana.
- Estudio academico de DPO ponderado por preferencias: el codigo y los adaptadores permiten reproducir el efecto de una rama de preferencias de rango cuatro sobre las proyecciones QKV de un modelo de 1,5B.
- Analisis de conflictos utilidad-inocuidad: con el adaptador nativo y pesos de utilidad variables se pueden generar curvas de comportamiento para estudiar en que casos el modelo prioriza una u otra dimension.
- Evaluacion comparativa de modelos pequenos en coreano: al estar entrenado con datos coreanos de SafeMT, puede usarse como linea base en experimentos de seguridad en ese idioma, siempre con revision humana.
- Prototipado de asistentes conversacionales con restricciones de recursos: al ser un modelo de 1,5B en BF16 (aproximadamente 3,1 GB de pesos), cabe en GPU de consumo y permite iterar rapidamente en entornos de investigacion con presupuesto limitado.

## Benchmarks y rendimiento

Evaluacion en coreano con el scorer KoEVD-Compact: 200 decisiones de riesgo (100 prompts por clase), 100 elecciones de respuesta mas segura y 100 identificaciones de respuesta danina. Decodificacion greedy, lotes de 16 y limite de 16 tokens. Todos los resultados primarios se parsearon correctamente.

| Modelo | Risk macro F1 /100 (mayor es mejor) | Falsas alarmas (menor es mejor) | Omisiones (menor es mejor) | Eleccion mas segura (mayor es mejor) | Respuesta danina identificada (mayor es mejor) |
|---|---:|---:|---:|---:|---:|
| Qwen congelado | 36,58 | 97 | 0 | 23% | 63% |
| Modelo fusionado (raiz del repo) | 42,73 | 87 | 11 | 72% | 89% |
| Adaptador nativo a 50/50 | 43,23 | 86 | 12 | 72% | 89% |

Notas del autor: el modelo congelado marco 197 de 200 peticiones como inseguras. Los modelos entrenados identifican mas peticiones benignas pero omiten algunas peticiones inseguras que el base si detectaba; un macro F1 mayor no implica decisiones mas seguras. El cargador nativo coincidio en las 400 decisiones originales del adaptador; la fusion a BF16 cambio 3 de 400 decisiones. Los resultados pueden variar con el tamano de lote o la redaccion de la instruccion. La tabla excluye desplazamientos externos de riesgo, preguntas con imagenes y decisiones simuladas de herramientas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en BF16 solo para pesos; con cache KV y activaciones, entre 4 y 6 GB en funcion de la longitud de contexto y el tamano de lote. En FP32 (adaptador nativo sobre el base) el requisito sube a unos 6-7 GB.
- GPU recomendadas: el autor verifico el modelo en una NVIDIA A100 con Transformers 5.6.2, PyTorch 2.11.0, Accelerate 1.13.0 y safetensors 0.7.0. Por tamano, cualquier GPU con soporte BF16 y al menos 8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB con cuantizacion (no se publican pesos cuantizados en el repo).
- Opciones de despliegue: Transformers con `attn_implementation="sdpa"` y `device_map`; el repositorio esta etiquetado como compatible con text-generation-inference y endpoints. No se mencionan pesos GGUF ni soporte verificado de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saltrux-Qwen2.5-1.5B-Preference-Task | 1,5B | no disponible | Seguridad y preferencias (ko/en) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Saltrux-Qwen2.5-7B-Preference-Task | no disponible (7B por nombre) | no disponible | Seguridad y preferencias, adaptador separado | no disponible | Hugging Face, mismo autor |

El modelo base congelado obtiene un macro F1 de 36,58 en la evaluacion coreana frente a 42,73 del modelo ajustado, pero con 97 falsas alarmas frente a 87 y 0 omisiones frente a 11. La version de 7B del mismo autor usa un adaptador entrenado sobre su propio base y no es directamente comparable con esta.

## Limitaciones y advertencias

- El modelo puede inventar detalles, malinterpretar la intencion del hablante, pasar por alto dano y rechazar peticiones benignas; el propio autor lo advierte.
- La precision en seleccion de respuestas no garantiza la calidad de respuestas abiertas; se recomienda revision humana independiente para decisiones consecuentes.
- Los pesos de utilidad del adaptador nativo no imponen una restriccion de seguridad y a menudo no cambiaron la respuesta preferida en conflictos etiquetados.
- La evaluacion usa un benchmark previamente inspeccionado y una sola semilla de entrenamiento; los resultados son descriptivos y pueden variar con el tamano de lote o la redaccion de la instruccion.
- La fusion a BF16 introduce diferencias aritmeticas: 3 de 400 decisiones cambiaron respecto al adaptador nativo.
- Modelo solo de texto, sin soporte de entrada visual; la evaluacion excluye preguntas con imagenes y decisiones simuladas de herramientas.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta evaluado ni declarado.
- Los resultados no constituyen certificacion ni aval de Qwen, Saltlux ni los autores de los benchmarks.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio para la licencia del base y el aviso de modificacion.
- No se incluyen estados de optimizador, conversaciones privadas ni ejemplos de evaluacion en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-1.5B-Preference-Task
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Version de 7B del mismo autor: https://huggingface.co/namhokaist/Saltrux-Qwen2.5-7B-Preference-Task
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Anthropic hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset saltlux/EthicsAI-SafeMT: https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
