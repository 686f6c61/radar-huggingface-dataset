# lorn666/offrl_noIS_grpo_forward_inkling2mini_search_r1_policy

## Resumen

Este repositorio contiene una coleccion de adaptadores LoRA (formato PEFT) obtenidos mediante un experimento de aprendizaje por refuerzo offline (offline RL) sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El autor, `lorn666`, reutiliza las trayectorias almacenadas de una ejecucion previa de GRPO con Search-R1 (busqueda multi-turno en Wikipedia) y las reaplica como actualizaciones supervisadas sin muestreo por importancia, fijando el ratio de importancia a 1.

El interes tecnico reside en que se trata de un estudio metodologico: compara el entrenamiento online (GRPO con importance sampling) frente a una variante offline que reutiliza los mismos rollouts con ventajas centradas por grupo y descarta las trayectorias con ventaja nula. El resultado son instantaneas de politica cada 25 actualizaciones (hasta el paso 125), exportadas desde Tinker con `save_weights_external`.

No es un modelo listo para produccion: es un artefacto de investigacion que requiere cargar el adaptador sobre el modelo base y carece de licencia, idiomas y datos de rendimiento publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador LoRA de rango 32; parametros del modelo base no disponibles) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Adaptadores PEFT LoRA en fp32 (`adapter_model.safetensors` implicito en el formato PEFT) mas `export_info.json` |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 32 sobre `thinkingmachines/Inkling-2-Mini`, partiendo de pesos frescos (no de un checkpoint previo). El procedimiento es un offline RL sin importance sampling: para cada paso `t` de la ejecucion RL original (1 a 125), se toma el conjunto de trayectorias almacenadas de ese paso (128 preguntas x 8 rollouts, correctas o incorrectas) y se realiza una pasada en el mismo orden que la ejecucion RL. La funcion de perdida es `-sum A log pi`, es decir, cross-entropy ponderada por la ventaja `A` centrada por grupo, con el ratio de importancia fijado a 1. Las trayectorias con ventaja cero se descartan.

El optimizador es AdamW con betas (0.9, 0.95) y learning rate constante de 1.6e-4, replicando la configuracion de la ejecucion RL original. Se exportan instantaneas cada 25 actualizaciones (`step-0025/`, `step-0050/`, ...), cada una con el adaptador PEFT y un `export_info.json` que registra el paso, las rutas de checkpoint en Tinker y los ajustes de la ejecucion. El campo `base_model_name_or_path` del adaptador esta vacio, por lo que debe cargarse explicitamente sobre `thinkingmachines/Inkling-2-Mini`.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base `Inkling-2-Mini`.
- Busqueda multi-turno en Wikipedia, heredada del entrenamiento con Search-R1 (el adaptador se ajusta sobre trayectorias de busqueda).
- Razonamiento multi-paso con llamadas a herramientas de busqueda, segun el dominio de entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: comparar la curva de aprendizaje de esta variante sin importance sampling frente a la ejecucion GRPO online original, usando las instantaneas cada 25 pasos para analizar estabilidad y deriva de la politica.
- Estudio de ablation sobre importance sampling: evaluar el efecto de fijar el ratio a 1 en actualizaciones de politica con datos almacenados, un experimento reproducible con los mismos rollouts y ventajas.
- Analisis de trayectorias de busqueda: inspeccionar como cambia la politica de busqueda multi-turno en Wikipedia a lo largo de los pasos de entrenamiento.
- Reproducibilidad de experimentos Tinker: los `export_info.json` permiten rastrear rutas de checkpoint y ajustes de ejecucion para replicar el pipeline.
- Validacion de tecnicas de descarte de trayectorias: estudiar el efecto de eliminar trayectorias con ventaja cero en el ajuste offline.
- Punto de partida para fine-tuning posterior: los adaptadores LoRA pueden servir como inicializacion para experimentos adicionales sobre `Inkling-2-Mini`.
- Evaluacion comparativa de checkpoints intermedios: usar las instantaneas `step-0025` a `step-0125` para seleccionar el mejor punto segun una metrica externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `Inkling-2-Mini`, cuyos parametros no se indican).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `peft` sobre `thinkingmachines/Inkling-2-Mini`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lorn666/offrl_noIS_grpo_forward_inkling2mini_search_r1_policy` | No disponible (LoRA r=32 sobre Inkling-2-Mini) | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| `lorn666/grpo_inkling2mini_search_r1_bs128_policy` (politica RL online del mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: no es un modelo autonomo, requiere cargar el adaptador sobre `thinkingmachines/Inkling-2-Mini` y dejar `base_model_name_or_path` vacio en la configuracion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sin datos de idiomas ni de contexto: no se puede garantizar el comportamiento multilingue ni la ventana efectiva.
- Entrenado exclusivamente sobre trayectorias de busqueda en Wikipedia (Search-R1), por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente a la politica RL online ni frente al modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- Las instantaneas son adaptadores fp32; el coste de memoria y el rendimiento en inferencia no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lorn666/offrl_noIS_grpo_forward_inkling2mini_search_r1_policy
- Dataset de rollouts: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Politica RL online (mismos pasos): https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
