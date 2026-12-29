# Lucasgitguy-co/Kev-Improved-0.8B

## Resumen

Kev-Improved-0.8B es un adaptador LoRA publicado por el usuario Lucasgitguy-co sobre el modelo base jaredpalmer/kev-0.8b, orientado a clasificacion de texto y toma de decisiones ("decision model"). El proyecto consistio en un ajuste fino balanceado sobre preguntas de decision especificas y su evaluacion frente al checkpoint original mediante un panel de test bloqueado. El entrenamiento se ejecuto en Modal el 2 de diciembre de 2026.

El resultado principal es que el candidato no supero su puerta de liberacion (release gate): la precision macro cayo 2,17 puntos porcentuales respecto al Kev original (de 48,35% en desarrollo a un cambio negativo en test bloqueado, con IC 95% emparejado de -4,99 a +0,29). Por ello, el autor indica que el checkpoint original de Kev sigue siendo la opcion preferida y publica el adaptador junto con las puntuaciones obtenidas como evidencia del experimento fallido.

El modelo tiene 0,8B parametros en su base, se distribuye como adaptador PEFT (LoRA) en formato safetensors con un repositorio de 0,1 GB, y se publica bajo licencia Apache 2.0. Es relevante ahora como ejemplo documentado de evaluacion rigurosa con splits disjuntos, intervalos de confianza emparejados y criterios de aceptacion explicitos, mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre jaredpalmer/kev-0.8b; incluye cabeza "pointer head" |
| Parametros totales | 0,8B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se mencionan diagnosticos de 8k y 16k con 24 casos de lookup, sin rating general de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT montado sobre el checkpoint base jaredpalmer/kev-0.8b, con una cabeza adicional ("pointer head") para tareas de decision y clasificacion de texto. El repositorio contiene 372 tensores de adaptador esperados, validados en comprobaciones locales en CPU con PyTorch 2.15.

El entrenamiento consistio en una epoca con tasa de aprendizaje 2e-5, mezclando 960 ejemplos nuevos con 960 registros de replay del modelo original. Los datos se dividieron en conjuntos de entrenamiento, calibracion, desarrollo y test con estados normalizados, IDs de registro y grupos disjuntos. Se ajusto la temperatura sobre 300 preguntas separadas y se guardo la seleccion de desarrollo antes de abrir los resultados del test bloqueado. La evaluacion emplea bootstrap emparejado por familia y agrupado por el ID de grupo original. Los criterios de aceptacion exigian mejora en precision macro de desarrollo, al menos 3 puntos en macro bloqueada, limite inferior positivo del IC 95% emparejado, regresion documental menor de 2 puntos y regresion de Brier menor de 0,01. La composicion del dataset de preentrenamiento del modelo base es desconocida.

## Capacidades

- Clasificacion de texto y toma de decisiones sobre preguntas objetivo en cinco familias: routing, fechas, politica, documentos y parafraseo.
- Salidas de eleccion, puntuacion ("score") y "noul" a traves de la ruta System One.
- Comparacion de preguntas combinadas y aisladas con diferencias observadas de cero en el fixture de prueba.
- Soporte de inferencia local en CPU via PyTorch y en GPU via Modal con kernels CUDA.
- Idioma: ingles unicamente.
- No hay evidencia de capacidades de generacion abierta, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino: el repositorio documenta un experimento completo con splits disjuntos, IC emparejados y criterios de gate, util como plantilla metodologica para pilotos de fine-tuning en modelos pequenos.
- Clasificacion de decisiones de routing en ingles: el modelo aborda preguntas de enrutamiento, aunque con precision baja (13,3% en el original y 18,0% en el candidato), por lo que solo seria adecuado como linea base experimental.
- Decisiones documentales: la familia "documents" obtiene 85,1% en el modelo original y 84,6% en el candidato, el mejor rendimiento del panel y el unico ambito con precision alta.
- Investigacion sobre calibracion y cobertura: el modelo reporta Brier score (0,3497 original, 0,3592 candidato) y cobertura al 5% de error observado (44,6% a 44,8%), util para estudiar metricas de calibracion en clasificadores pequenos.
- Pruebas de regresion de modelos: el pipeline de Modal con checks de importacion de kernels, hashes SHA-256 y predicciones por pregunta sirve como base para validar cambios en checkpoints antes de desplegarlos.
- Diagnosticos de recuperacion en contexto: los casos plantados de 8k y 16k (24 casos en tres posiciones de evidencia) permiten medir recuperacion de informacion en ventanas largas, aunque no establecen un rating general de contexto.

## Benchmarks y rendimiento

Resultados del panel de test bloqueado publicado por el autor:

| Familia de test | Kev original | Candidato (Improved-0.8B) |
|---|---:|---:|
| Routing | 13,3% | 18,0% |
| Dates | 40,0% | 35,0% |
| Policy | 54,2% | 47,9% |
| Documents | 85,1% | 84,6% |
| Paraphrase | 67,5% | 63,7% |
| Macro | - | Cambio -2,17 pp (IC 95% emparejado: -4,99 a +0,29) |
| Brier score | 0,3497 | 0,3592 |
| Cobertura al 5% de error | 44,6% | 44,8% |

Linea base en desarrollo (peso igual por familia): 48,35% macro; routing 16,67%, fechas 35,00%, politicas emparejadas 45,83%, decisiones documentales 84,24% y parafraseo 60,00%. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,8B parametros en fp16 el modelo base ocuparia aproximadamente 1,6 GB, pero no se publican mediciones.
- GPU recomendadas: el entrenamiento se ejecuto en una H100 en Modal; no se indican GPU de inferencia recomendadas.
- Cabe en GPU de consumo: previsiblemente si (0,8B), aunque no hay medicion publicada.
- Opciones de despliegue: inferencia local en CPU con PyTorch 2.15 via el codigo del piloto; ejecucion en Modal con推崇 kernels CUDA, Triton 3.7.1 y FLA 0.5.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la primera ejecucion en H100 registro 183,91 segundos y unos 0,24 USD antes de alcanzar el fallo de importacion de kernels. El techo estimado de computo del worker completo es de 24,48 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaredpalmer/kev-0.8b (base original) | 0,8B | No disponible | Macro desarrollo 48,35%; mejor que el candidato en test bloqueado | No disponible | Hugging Face |
| Lucasgitguy-co/Kev-Improved-0.8B (este) | 0,8B (base) + adaptador LoRA | No disponible | Macro -2,17 pp respecto al original en test bloqueado | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otros modelos de 0,8B: no disponible | - | - | - | - | - |

No se proporcionan textos de comparativa frente a otros modelos de la misma categoria distintos del propio checkpoint base.

## Limitaciones y advertencias

- El candidato no supero su puerta de liberacion: la precision macro empeoro 2,17 puntos porcentuales y el limite inferior del IC 95% emparejado es negativo. El autor recomienda usar el Kev original.
- Precisiones muy bajas en routing (18,0%), fechas (35,0%) y politicas (47,9%): no es adecuado para uso en produccion en esas familias.
- Los datos de preentrenamiento del modelo base son desconocidos, por lo que no se pueden evaluar sesgos heredados.
- Solo soporta ingles segun la etiqueta de idioma.
- La ventana de contexto no esta documentada; los diagnosticos de 8k y 16k con 24 casos plantados miden recuperacion y no constituyen un rating general de contexto.
- El panel de test es personalizado y tiene su propia composicion y ponderacion, por lo que las cifras no son comparables con benchmarks publicos.
- El repositorio presenta 0 descargas y 0 likes y actualizaciones recientes; el soporte y mantenimiento comunitario no estan garantizados.
- La cobertura al 5% de error observado es una metrica descriptiva, no un certificado de fiabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Resultados y pionero de reproduccion: directorio `results/balanced-08b-v1-retry1/` del repositorio del proyecto (no se proporciona URL externa)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.
