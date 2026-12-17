# mhdi-kr/sysone-qwen3.5-2b-head

## Resumen

SysOne Qwen3.5-2B Head es un adaptador de decision multi-tarea construido sobre el backbone de texto de Qwen/Qwen3.5-2B, publicado por el usuario mhdi-kr. No es un modelo generativo completo: se trata de una cabeza de clasificacion calibrada (head.safetensors) mas un adaptador LoRA que se acopla al backbone con el lm_head eliminado, orientado a inferencia de "sistema 1" (respuestas rapidas y calibradas) en lugar de generacion autoregresiva.

El modelo resuelve tareas de eleccion multiple, puntuacion ordinal y decision binaria (primitivas choice, score y noul) mediante destilacion desde un profesor mayor, Qwen4-35B-A3B. Entrena sobre cinco benchmarks de Hugging Face (ag_news, boolq, arc, mnli y stsb) y anade calibracion de temperatura por primitiva, lo que permite umbrales de confianza y cobertura selectiva.

Su relevancia radica en que demuestra una via de bajo coste (0,88 % de parametros entrenables sobre un backbone de 1,90B) para convertir un modelo de lenguaje pequeno en un clasificador calibrado con invarianza al orden de opciones (tasa de flip del 0,0 %) y con metricas de calibracion (KL, Brier) reportadas de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5TextModel) + cabeza de fusion de 4 capas + LoRA (DeltaNet, Attention y MLP) |
| Parametros totales | 1,90B en el backbone; 16.685.257 parametros entrenables (0,88 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (head.safetensors + lora_adapter/) |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 0,1 GB |
| Configuracion LoRA | r=16, alpha=32 |
| Profesor de destilacion | Qwen4-35B-A3B (qwen4:latest) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3_5TextModel de Qwen/Qwen3.5-2B, al que se le retira el lm_head. Sobre ese backbone se anade una cabeza de decision con fusion de caracteristicas de 4 capas y un adaptador LoRA (r=16, alpha=32) aplicado a las diez proyecciones DeltaNet, Attention y MLP. El resultado es un cabezal de clasificacion que produce distribuciones sobre opciones (choice), puntuaciones ordinales (score) o decisiones binarias (noul), en lugar de texto libre.

El entrenamiento se realiza por destilacion desde Qwen4-35B-A3B usando logprobs promediados sobre permutaciones comparativas, con 1.000 ejemplos de entrenamiento filtrados por entropia (H <= 1,2). La funcion de perdida combina 0,75·(KL + 0,25·Brier + 0,25·OrdinalEMD) + 0,25·HardCE + 0,05·L2PriorAnchor, con 2 epocas, optimizador AdamW (lr=1,5e-4) y early stopping por KL de validacion. Tras el entrenamiento se aplica calibracion de temperatura con L-BFGS por cada primitiva (choice, score, noul). La invarianza al orden de las opciones se reporta con una tasa de flip del 0,0 % en los cinco benchmarks.

## Capacidades

- Clasificacion de texto por eleccion multiple (primitiva choice) con distribucion calibrada sobre opciones.
- Puntuacion ordinal en escala 0-5 (primitiva score), evaluada en STS-B.
- Decision binaria si/no (primitiva noul), evaluada en BoolQ.
- Calibracion de confianza por primitiva mediante temperatura ajustada con L-BFGS, con metricas KL y Brier reportadas.
- Prediccion selectiva con cobertura configurable (accuracy @ 70 % y @ 50 % de cobertura).
- Invarianza al orden de presentacion de las opciones (flip rate 0,0 %).
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso en el sentido habitual.
- Capacidades multilingues: no disponible.

## Casos de uso

- Moderacion y enrutado de noticias: clasificar titulares o textos breves en categorias (ag_news) con umbral de confianza calibrado, derivando a revision humana las predicciones de baja confianza gracias a la cobertura selectiva reportada.
- Verificacion de afirmaciones contra contexto: usar la primitiva noul para responder si/no a preguntas tipo BoolQ sobre un pasaje, con puntuacion de confianza para descartar casos ambiguos.
- Filtrado de preguntas de opcion multiple en pipelines educativos: evaluar items tipo ARC con la primitiva choice, aprovechando la invarianza al orden de opciones para evitar sesgos de posicion.
- Clasificacion de pares de frases (NLI): aplicar la primitiva choice a tareas tipo MNLI para etiquetar implicacion, contradiccion o neutralidad en pipelines de deduplicacion o control de calidad de datos.
- Puntuacion de similitud semantica: emplear la primitiva score (escala 0-5) para ordenar o filtrar pares de frases en tareas de recuperacion o deduplicacion, con la calibracion ordinal disponible.
- Enrutado rapido en sistemas de agentes: como clasificador de bajo coste (16,7M parametros entrenables sobre un backbone de 1,90B) para decidir si una consulta requiere una respuesta directa o debe escalarse a un modelo generativo mayor.
- Deteccion de incertidumbre en produccion: usar las metricas de calibracion (KL, Brier) y la cobertura selectiva para construir un mecanismo de abstención antes de pasar la decision a un modelo de mayor tamano.

## Benchmarks y rendimiento

Evaluacion multi-tarea con 150 preguntas retenidas sobre 5 benchmarks (datos de la model card):

| Benchmark (primitiva) | Zero-shot 2B | SysOne 2B | Ganancia | Acuerdo con profesor | KL | Brier | Acc @ 70 % cobertura |
|---|---|---|---|---|---|---|---|
| ag_news (choice) | 83,3 % | 86,7 % | +3,4 % | 100,0 % | 0,597 → 0,058 (-90 %) | 0,418 → 0,269 | 90,5 % |
| boolq (noul) | 80,0 % | 76,7 % | -3,3 % | 66,7 % | 0,672 → 0,679 | 0,203 → 0,165 | 76,2 % (86,7 % @ 50 %) |
| arc (choice) | 60,0 % | 70,0 % | +10,0 % | 63,3 % → 80,0 % | 0,655 → 0,473 | 0,642 → 0,510 | 71,4 % (73,1 % @ 85 %) |
| mnli (choice) | 30,0 % | 60,0 % | +30,0 % | 53,3 % → 56,7 % | 0,305 → 0,326 | 0,678 → 0,459 | 81,0 % |
| stsb 0-5 (score) | 20,0 % | 36,7 % | +16,7 % | 26,7 % → 50,0 % | 0,815 → 0,702 | 0,798 → 0,726 | 52,4 % (60,0 % @ 50 %) |
| Media 4 tareas (sin STS-B) | 63,3 % | 73,4 % | +10,1 % | — | — | — | 79,8 % |
| Media 5 tareas (150) | 54,7 % | 66,0 % | +11,3 % | 62,0 % → 70,7 % | 0,609 → 0,447 (-27 %) | 0,548 → 0,426 (-22 %) | 74,3 % |

Tasa de flip por invarianza al orden de opciones: 0,0 % en los cinco benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 0,1 GB (cabeza y adaptador LoRA), pero la inferencia requiere cargar el backbone Qwen/Qwen3.5-2B completo (1,90B parametros), lo que implica varios GB de VRAM segun la precision.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el backbone de 1,90B es de tamano reducido, pero no se documentan requisitos concretos.
- Opciones de despliegue: la model card muestra uso via transformers y huggingface_hub (snapshot_download + AutoTokenizer + SysOneForDecision.from_pretrained_qwen). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo es una cabeza de decision especializada sobre Qwen3.5-2B, por lo que sus alternativas naturales serian clasificadores supervisados o cabezales de destilacion sobre el mismo backbone, para los que no se aportan datos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; su uso esta restringido a las tres primitivas (choice, score, noul).
- En boolq la precision empeora respecto al zero-shot del backbone (-3,3 %), aunque mejora el Brier (0,203 → 0,165); el acuerdo con el profesor en esta tarea es el mas bajo (66,7 %).
- En stsb la precision absoluta es baja (36,7 %) y la cobertura selectiva al 70 % cae a 52,4 %, lo que limita su uso en tareas de similitud semantica sin umbrales conservadores.
- El acuerdo con el profesor es moderado en varias tareas (56,7 % en mnli, 80,0 % en arc), lo que sugiere que la destilacion no reproduce completamente el comportamiento del modelo docente.
- La evaluacion se realiza sobre 150 preguntas retenidas, una muestra pequena que introduce varianza en las metricas.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al ser un clasificador, el riesgo principal es la sobreconfianza en predicciones erroneas, mitigado parcialmente por la calibracion.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta definido; no hay evidencia de uso en produccion.
- El codigo de uso depende del paquete sysone (SysOneForDecision), cuya disponibilidad y mantenimiento no se documentan.

## Enlaces

- Hugging Face: https://huggingface.co/mhdi-kr/sysone-qwen3.5-2b-head
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Informe de evaluacion: eval_report.md (referenciado en la model card, dentro del repositorio)
- Datasets citados: https://huggingface.co/datasets/fancyzhx/ag_news, https://huggingface.co/datasets/nyu-mll/glue, https://huggingface.co/datasets/google/boolq, https://huggingface.co/datasets/allenai/ai2_arc
