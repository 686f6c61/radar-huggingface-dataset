# chenxiaoyang893/Loop-CoT-Qwen3-4B-LoopRes-Growth

## Resumen
Loop-CoT-Qwen3-4B-LoopRes-Growth es un checkpoint de investigacion publicado por Xiaoyang Chen y colaboradores (grupo asociado al dataset SII-GAIR-NLP/801) como parte de un conjunto de 16 modelos de SFT controlados con cadenas de razonamiento largas (long-CoT). El modelo parte de Qwen3-4B-Base y aplica una variante de arquitectura con capas repetidas (looped transformer) denominada LoopRes Retrofit en su variante Untied Growth, que expande la red hasta 72 capas efectivas y 7,66B de parametros manteniendo equivalencia exacta de logits con el modelo base en el paso 0. El problema que aborda es la evaluacion controlada de si el "looping" reduce realmente la longitud de las cadenas de razonamiento en modelos LLM de razonamiento, bajo una restriccion estricta de iso-FLOPs. Es relevante ahora porque el paper asociado (arXiv:2612.45939) cuestiona empiricamente la promesa de eficiencia de las arquitecturas con bucles aplicadas a razonamiento, un tema de interes para investigadores que disenan modelos de razonamiento mas baratos en tokens. El checkpoint esta afinado con SFT sobre el subconjunto de matematicas de SII-GAIR-NLP/801 y evaluado en seis benchmarks de razonamiento con 8.720 trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (LoopRes Retrofit, variante Untied Growth): 9 capas + 18x3 capas no compartidas + 9 capas = 72 capas efectivas |
| Parametros totales | 7.656.847.872 (7,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con L <= 32.768 tokens; longitud de contexto maxima no especificada de forma independiente |
| Tipos de cuantizacion | bfloat16 (pesos en safetensors); no se documentan cuantizaciones GGUF/int4/int8 |
| Idiomas soportados | Ingles (tag `en`); capacidades multilingues heredadas de Qwen3-4B-Base no evaluadas en la ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repositorio | 15,3 GB |
| Base checkpoint | Qwen3-4B-Base |
| Metodo de entrenamiento | Method 2 (LoopRes Retrofit · Untied Growth, Strict Iso-FLOPs) |
| Dataset | Subconjunto de matematicas de SII-GAIR-NLP/801 (13.324 train / 656 val / 1.304 test, split disjunto por problema) |
| Epocas / batch / LR | 5 epocas, batch global 128, AdamW cosine LR 4e-5 -> 4e-6 (10 pasos de warmup), semilla 42 |

## Arquitectura y entrenamiento
El modelo se construye como una variante "looped" de Qwen3-4B-Base: en lugar de las 36 capas estandar del transformer base, LoopRes Retrofit reorganiza el bloque en 9 capas de entrada, un nucleo de 18 capas que se repite 3 veces (sin pesos compartidos entre iteraciones, de ahi "Untied"), y 9 capas de salida, sumando 72 capas efectivas y 7,66B de parametros. El autoreporta equivalencia exacta de logits en el paso 0 respecto al original (Delta = 0.0), lo que permite un "retrofit" controlado sin romper el comportamiento inicial del modelo base. El objetivo del diseno es fijar exactamente los FLOPs de entrenamiento e inferencia (estricto iso-FLOPs) para aislar el efecto del bucle sobre la longitud de la cadena de razonamiento.

El entrenamiento es puramente SFT de cadenas de razonamiento largas (long-CoT SFT) sobre el subconjunto de matematicas de SII-GAIR-NLP/801, filtrado a problemas con longitud L <= 32.768, con split disjunto por problema (13.324 ejemplos de entrenamiento, 656 de validacion y 1.304 de test) durante 5 epocas con batch global 128, AdamW con LR coseno 4e-5 a 4e-6 y 10 pasos de warmup, semilla 42. No se documenta uso de RLHF, DPO u otras etapas de alineamiento en la informacion disponible. La decodificacion de las evaluaciones usa temperatura 1.0, top_p 0.7 y max_tokens 32.768, y las respuestas se corrigen con math-verify 0.8.0.

## Capacidades
- Generacion de cadenas de razonamiento long-CoT: el modelo esta afinado especificamente para producir cadenas de pensamiento extensas orientadas a problemas matematicos y cientificos complejos.
- Razonamiento matematico avanzado: evaluado en AIME26, HMMT 25F, HMMT 25N, HMMT 26F e IMO-Ans, con respuestas de hasta 32.768 tokens.
- Razonamiento cientifico de opcion multiple: evaluado en GPQA-D (nivel doctorado en fisica, quimica y biologia) en su modalidad de respuesta a opcion multiple.
- Modo de evaluacion multi-muestra: la model card reporta precisiones con avg@32 y avg@8, lo que documenta un uso orientado a verificar consistencia de razonamiento a traves de multiples trayectorias.
- Uso como modelo de investigacion controlado: sirve como contrapunto empirico (variante LoopRes Untied) frente a otros checkpoints del paper para medir el efecto del bucle sobre longitud de CoT con FLOPs igualados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades agenticas en la informacion disponible.

## Casos de uso
- Investigacion sobre eficiencia de arquitecturas looped: comparar este checkpoint con la variante Shared del mismo paper y con el Qwen3-4B-Base afinado para medir, con FLOPs igualados, si el bucle reduce realmente la longitud de la cadena de razonamiento.
- Evaluacion de tecnicas de reduccion de tokens de razonamiento: usar el modelo como linea base controlada al probar tecnicas de prompting, truncado o recompensa por concision, dado que su receta de entrenamiento esta estrictamente documentada (5 epocas, LR, batch, seed 42).
- Reproduccion de resultados de paper: el checkpoint es una de las 16 instancias liberadas junto a arXiv:2612.45939 y su codigo de evaluacion, lo que permite reproducir exactamente las metricas de las Tablas 1 y 2.
- Estudio de modelos de razonamiento en matematicas competitivas: generar trayectorias long-CoT sobre problemas tipo AIME/HMMT/IMO con protocolos de muestreo documentados (temperatura 1.0, top_p 0.7, 32.768 tokens) para analisis de calidad de paso a paso.
- Analisis de coste por trayectoria: con una longitud media medida de 23.881 tokens por respuesta, el modelo sirve para cuantificar el coste real de inferencia de un enfoque looped frente a modelos densos equivalentes en FLOPs.
- Base para adaptaciones posteriores: al ser Apache-2.0 y provenir de Qwen3-4B-Base, puede ser punto de partida para experimentos de destilacion, RLH F o ajuste fino por dominio, previa adaptacion del codigo de carga LoopRes.

## Benchmarks y rendimiento
Resultados reportados en el paper (Tablas 1 y 2), evaluados con temperature=1.0, top_p=0.7, max_tokens=32.768, 8.720 trayectorias y math-verify 0.8.0:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6-bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 51,98 | 36,98 | 42,50 | 31,82 | 22,94 | 38,13 | 37,39 |
| Longitud media (tokens) | 20.152 | 25.072 | 23.284 | 25.513 | 28.710 | 20.553 | 23.881 |

No se proporcionan en la informacion disponible los resultados de los modelos de comparacion del paper (variante Shared, Qwen3-4B-Base afinado u otros de los 16 checkpoints), por lo que no es posible presentar una tabla comparativa con cifras.

## Requisitos de hardware
- VRAM estimada en bfloat16: aproximadamente 15,3 GB solo de pesos (7,66B x 2 bytes); con KV cache y activaciones para 32.768 tokens de contexto la huella real supera ese valor y dependera de la implementacion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para ejecutar el modelo en bfloat16 con contexto largo sin recurrir a cuantizacion.
- GPU de consumo: encaja conceptualmente en tarjetas de 24 GB (RTX 4090/3090) solo con cuantizacion o con secuencias cortas; la informacion disponible no documenta procedimientos de cuantizacion, por lo que no se puede garantizar el despliegue.
- Opciones de despliegue: la model card exige clonar el repositorio `Lankshdj/Loop` y registrar la clase de modelo LoopRes antes de la carga; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La longitud media de respuesta de 23.881 tokens implica tiempos de generacion elevados en cualquier caso, pero no se aportan medidas de latencia ni tokens por segundo.
- Entrenamiento: no se documentan requisitos de hardware para reproducir el SFT (5 epocas, batch 128 sobre 13.324 ejemplos).

## Comparativa con modelos similares
La informacion disponible no incluye cifras de los modelos de comparacion del paper, por lo que la comparativa cuantitativa no esta disponible. Se puede senalar lo siguiente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loop-CoT-Qwen3-4B-LoopRes-Growth | 7,66B (72 capas efectivas) | Entrenado a L <= 32.768 | Apache-2.0 | Hugging Face + codigo en GitHub |
| Qwen3-4B-Base (modelo base) | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | Hugging Face |
| LoopRes Shared (variante hermana, 9 + 18x3 compartidas + 9) | no disponible en la ficha | no disponible en la ficha | Apache-2.0 segun el paper | Referenciado en el paper y repo `Lankshdj/Loop` |
| Otros checkpoints de la serie (16 en total) | no disponibles en la ficha | no disponibles en la ficha | no disponible | Repositorio `Lankshdj/Loop` y Hugging Face |

## Limitaciones y advertencias
- Modelo de investigacion, no de produccion: el propio README lo describe como un checkpoint controlado de un estudio empirico; no hay garantias de robustez fuera de los benchmarks evaluados.
- Requiere codigo externo no estandar: la carga necesita clonar `Lankshdj/Loop` y registrar la clase LoopRes; no funciona con los cargadores estandar de transformers ni con servidores de inferencia convencionales sin adaptacion.
- Evaluacion restringida: los benchmarks reportados son matematicos (AIME26, HMMT 25F/25N/26F, IMO-Ans) y GPQA-D; no hay evaluaciones de codigo, tareas de agente, tool calling ni generacion abierta.
- Idioma: solo se declara ingles (`en`); aunque Qwen3-4B-Base es multilingue, el SFT ha sido unicamente en ingles y no se evalua rendimiento en espanol ni otros idiomas.
- Longitud de respuesta muy alta: la media de 23.881 tokens por respuesta hace que la inferencia sea costosa y lenta, especialmente con los 32.768 tokens de contexto admitidos; no se reportan medidas de rendimiento de servidor.
- Riesgo de alucinacion: modelo de razonamiento matematico sin etapa documentada de alineamiento (RLHF/DPO); no se reportan tasas de alucinacion en tareas genericas.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial bajo los terminos de la licencia, pero es responsabilidad del usuario respetar las atribuciones y verificar el cumplimiento de la licencia del modelo base Qwen3-4B-Base, cuya licencia no aparece en la ficha.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el checkpoint es muy reciente (creado el 2026-12-31) y no ha sido validado por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3-4B-LoopRes-Growth
- Paper (arXiv): https://arxiv.org/abs/2612.45939
- Codigo (GitHub): https://github.com/Lankshdj/Loop
- Dataset: SII-GAIR-NLP/801 (referenciado en la model card, sin URL directa en la informacion disponible)
- Demo, post de blog o pagina de proyecto: no disponibles en la informacion proporcionada.
