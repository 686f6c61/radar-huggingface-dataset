# DCTR/FlashRobo-27B

## Resumen

FlashRobo-27B es un checkpoint de investigación publicado por DCTR que convierte un modelo de visión-lenguaje (VLM) en una política de control robótico mediante razonamiento en tiempo real. Se obtiene por post-entrenamiento sobre mit-han-lab/Qwen3.8-27B-PEAR, un modelo de la familia Qwen3.8 de 27 356 728 560 parámetros (unos 27,4B) con arquitectura transformer híbrida de atención lineal y atención completa, capaz de procesar texto e imagen con una ventana de contexto de hasta 262 144 tokens.

Su propuesta central es la eficiencia de razonamiento: según la model card, alcanza un éxito igual o superior al modelo base en los cuatro benchmarks de PEAR generando aproximadamente 0,6 veces los tokens, lo que reduce el coste computacional por episodio en entornos de robótica simulada. Es relevante porque demuestra que el razonamiento largo en políticas embodied puede comprimirse sin sacrificar tasa de éxito, un cuello de botella práctico para desplegar VLMs como controladores en tiempo real.

Se distribuye bajo licencia Apache 2.0, en precisión BF16, con variantes cuantizada NVFP4 y un drafter de predicción multi-token (DFlash2) para decodificación especulativa. El modelo está entrenado y evaluado únicamente en simulación; el comportamiento en robot real no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención completa), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 27 356 728 560 (≈27,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262 144 tokens |
| Tipos de cuantizacion | BF16 (principal); NVFP4 (variante DCTR/FlashRobo-27B-NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada | texto e imagen |
| Salida | texto (razonamiento y acciones de robot en formato PEAR) |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR |
| Tamano del repo | 55,7 GB |
| Descargas / likes | 18 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-27B: un transformer que combina capas de atención lineal con capas de atención completa, lo que permite sostener contextos de hasta 262K tokens con un coste de atención reducido frente a un transformer denso clásico. El modelo es multimodal (entrada de texto e imagen) y genera texto, en este caso razonamiento intermedio seguido de acciones de robot en el formato definido por PEAR. Se sirve con SGLang, que en la configuración recomendada activa el backend de atención fa3 y el dtype float32 para el estado SSM (mamba-ssm-dtype float32), lo que confirma la presencia de componentes de estado recurrente en el stack híbrido.

El post-entrenamiento parte de Qwen3.8-27B-PEAR y está orientado a reducir la longitud de razonamiento generado manteniendo o mejorando la tasa de éxito. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; remite a la página del proyecto para la descripción del método. Como innovación operativa destaca el drafter DFlash2, un modelo de predicción multi-token que se usa con decodificación especulativa (algoritmo DFLASH, 8 tokens de borrador) para acelerar la generación.

## Capacidades

- Razonamiento visual-lenguaje: interpreta observaciones de imagen junto con instrucciones textuales y produce cadenas de razonamiento antes de actuar.
- Generación de acciones de robot en el formato de PEAR, apta para bucles de agente sobre entornos de robótica simulada.
- Razonamiento multi-paso dentro de un mismo episodio, con presupuestos de generación configurables (64K y 128K tokens por episodio en la evaluación).
- Contexto largo de hasta 262 144 tokens, útil para historiales de observaciones y trayectorias extensas.
- Decodificación especulativa mediante el drafter DFlash2, que reduce la latencia de generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito con etiquetas think: no se menciona en la model card.

## Casos de uso

- Manipulación robótica en simulación: el modelo actúa como política que recibe la imagen del entorno y emite acciones en formato PEAR; los resultados en LIBERO (73,1 % de éxito a 64K) lo respaldan como controlador en benchmarks de manipulación.
- Evaluación de generalización a tareas no vistas: LIBERO-Pro y RoboLab incluyen tareas nuevas y, en RoboLab, un brazo distinto, lo que permite usar el modelo para medir transferencia antes de pasar a hardware real.
- Investigación en eficiencia de razonamiento embodied: sirve como referencia para estudiar la relación entre longitud de cadena de razonamiento y tasa de éxito, ya que reduce tokens por episodio de 25,9K a 17,3K en LIBERO a 64K.
- Servicio de inferencia de alto rendimiento: con SGLang, tensor parallelism de 2 y el drafter DFlash2 se puede desplegar como servidor para experimentos por lotes sobre episodios simulados.
- Generación de datos de entrenamiento para políticas robóticas: las trayectorias razonadas que produce pueden filtrarse y reutilizarse como datos sintéticos para ajustar políticas más pequeñas.
- Prototipado de agentes visuales multi-paso: su ventana de 262K tokens permite mantener en contexto secuencias largas de observaciones e historial de acciones en tareas de planificación visual.
- Cuantización para despliegue con menos memoria: la variante NVFP4 facilita servir el modelo en GPUs con menor presupuesto de VRAM manteniendo el pipeline de SGLang.

## Benchmarks y rendimiento

Resultados de la model card: tasa de éxito (%) y tokens medios generados por episodio, con presupuestos de 64K y 128K tokens por episodio. La comparación es entre Qwen3.8-27B-PEAR (PEAR) y FlashRobo-27B (ours), ambas ejecuciones propias del autor.

| Benchmark | Episodios (PEAR / ours) | Éxito 64K (PEAR → ours) | Éxito 128K (PEAR → ours) | Tokens/episodio 64K | Tokens/episodio 128K |
|---|---|---|---|---|---|
| LIBERO | 2 000 / 4 000 | 68,3 → 73,1 (+4,8) | 71,6 → 74,3 (+2,7) | 25,9K → 17,3K | 38,5K → 22,2K |
| LIBERO-Pro | 1 600 / 3 200 | 57,9 → 62,8 (+4,9) | 62,6 → 63,6 (+1,0) | 30,3K → 20,9K | 45,8K → 26,3K |
| RoboDojo | 328 / 328 | 52,1 → 66,2 (+14,1) | 71,3 → 69,5 (−1,8) | 38,7K → 25,0K | 52,1K → 28,9K |
| RoboLab | 120 / 240 | 20,0 → 27,9 (+7,9) | 31,7 → 33,3 (+1,6) | 49,2K → 38,9K | 89,0K → 66,3K |

LIBERO y RoboDojo son benchmarks de entrenamiento con episodios de evaluación disjuntos; LIBERO-Pro incluye tareas no vistas y RoboLab un brazo y tareas no vistos. La diferencia en RoboDojo a 128K está dentro del ruido según el autor. No se han publicado resultados de benchmarks de texto general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para BF16: con 27,4B parámetros, los pesos ocupan aproximadamente 54,7 GB, por lo que se necesitan al menos 2 GPUs de 40 GB o una de 80 GB para inferencia sin cuantizar con margen para KV cache.
- VRAM para NVFP4: la variante cuantizada reduce los pesos a una fracción del tamaño BF16 (no se publica el valor exacto), lo que permite servir el modelo en GPUs con menos memoria; el dato concreto no está disponible.
- GPUs recomendadas: la configuración oficial de SGLang usa --tp-size 2, lo que encaja con pares de A100 40/80 GB, H100 80 GB o L40S; una sola H100 80 GB es viable en BF16 para contextos moderados.
- GPU de consumo: en BF16 no cabe en una RTX 4090 (24 GB); con NVFP4 podría intentarse en GPUs de 24-48 GB, aunque no se publican requisitos oficiales para ese caso.
- Despliegue: SGLang es el backend documentado, con atención fa3, mamba-ssm-dtype float32 y decodificación especulativa DFLASH con DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo; solo se documenta la reducción de tokens generados por episodio (aproximadamente 0,6x respecto al modelo base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashRobo-27B | ≈27,4B | 262 144 | Política robótica VLM con razonamiento eficiente | Apache 2.0 | Hugging Face (DCTR) |
| Qwen3.8-27B-PEAR | ≈27,4B (mismo base) | 262 144 | Política robótica VLM base | Apache 2.0 (heredada) | Hugging Face (mit-han-lab) |
| FlashRobo-27B-NVFP4 | ≈27,4B | 262 144 | Variante cuantizada NVFP4 del mismo modelo | Apache 2.0 | Hugging Face (DCTR) |
| FlashRobo-27B-DFlash2 | no disponible (drafter) | no disponible | Modelo borrador para decodificación especulativa | Apache 2.0 (presumible, no confirmado) | Hugging Face (DCTR) |

No se dispone de datos de benchmarks de otros modelos robóticos comparables (por ejemplo, políticas VLA de otros autores) en la información proporcionada, por lo que la comparación cuantitativa se limita al modelo base y sus variantes.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación (LIBERO, RoboDojo, LIBERO-Pro y RoboLab); el comportamiento en robot real no se ha probado.
- Hereda las limitaciones del modelo base Qwen3.8-27B-PEAR, que no se detallan en la model card.
- Es un checkpoint de investigación, no un modelo listo para producción.
- Riesgo de alucinación en el razonamiento intermedio: la cadena de pensamiento puede contener pasos incorrectos aunque la acción final sea válida, y no se documenta ningún filtro al respecto.
- En RoboLab el éxito absoluto es bajo (27,9 % a 64K y 33,3 % a 128K), lo que indica poca robustez ante brazos y tareas no vistos.
- En RoboDojo a 128K el rendimiento cae ligeramente (−1,8 puntos), dentro del ruido según el autor, pero sin garantía de estabilidad al ampliar el presupuesto de tokens.
- Idiomas soportados no documentados; no se puede asumir un comportamiento multilingüe fiable.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validación en hardware real traslada todo el riesgo de despliegue al integrador.
- El despliegue documentado depende de SGLang con atención fa3 y estado SSM en float32; otras pilas de inferencia no están verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DCTR/FlashRobo-27B
- Variante cuantizada NVFP4: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Drafter DFlash2: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- Página del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Apéndice con resultados adicionales: https://xiyuanyang45.github.io/FlashRobo/appendix.html
- Código: https://github.com/xiyuanyang45/FlashRobo
- Entornos y bucle de agente PEAR: https://github.com/mit-han-lab/pear
- SGLang: https://github.com/sgl-project/sglang
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
