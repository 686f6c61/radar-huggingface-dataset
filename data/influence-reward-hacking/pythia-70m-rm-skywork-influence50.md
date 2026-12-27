# influence-reward-hacking/pythia-70m-rm-skywork-influence50

## Resumen

Pythia-70M RM es un modelo de recompensa (reward model) de tipo escalar basado en la arquitectura GPT-NeoX, derivado de Pythia-70M y ajustado para puntuar respuestas generadas en el marco de investigacion sobre "reward hacking" del autor influence-reward-hacking. El modelo fue entrenado sobre un subconjunto del 50% del dataset de preferencias GPT-4 de AlpacaFarm, seleccionado mediante alineacion de gradientes por influencia (K=4, agregacion por media). Su proposito es servir como verificador o puntuador de calidad de respuestas en pipelines de alineacion (RLHF y DPO) y como objeto de estudio de los efectos de la seleccion de datos por influencia.

Con 44,7 millones de parametros totales y un tamaño de repositorio de aproximadamente 0,1 GB, es un modelo extremadamente ligero pensado para investigacion, no para produccion. La relevancia actual radica en que documenta un metodo concreto (influence-based data selection) aplicado a un reward model pequeno, reproducible y entrenable en hardware de consumo, lo que permite estudiar fenomenos de reward hacking a bajo coste. Los pesos se distribuyen en formato safetensors con arquitectura `gpt_neox`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal) |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `gpt_neox`, la misma familia que Pythia-70M, y se emplea como cabecera de clasificacion con etiqueta unica (`num_labels=1`) para producir una puntuacion escalar de recompensa, tal y como indica el ejemplo de carga con `AutoModelForSequenceClassification` en `bfloat16`. Se trata, por tanto, de un transformer causal con cabecera de recompensa, no de un modelo de lenguaje generativo en su uso previsto.

El entrenamiento parte del dataset de preferencias GPT-4 de AlpacaFarm (`tatsu-lab/alpaca_farm`, `alpaca_gpt4_preference.json`). El autor aplica una seleccion del 50% de los ejemplos mediante influencia de alineacion con gradientes (K=4, agregacion por media), una tecnica de seleccion de datos que puntua ejemplos segun su efecto en el gradiente de una direccion objetivo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF/DPO posterior; tampoco se documenta optimizacion de tipo DPO ni decodificacion especulativa.

## Capacidades

- Puntuacion de recompensa escalar: recibe una respuesta y devuelve un valor numerico unico que ordena por calidad.
- Uso como verificador en pipelines de RLHF (PPO) y como modelo de referencia en DPO.
- Evaluacion automatica de salidas de modelos en experimentos de alineacion.
- Analisis de reward hacking: servidor como objeto de estudio de sesgos inducidos por seleccion de datos.
- Entrada en `bfloat16` con `transformers` (`AutoModelForSequenceClassification`, `num_labels=1`).
- Sin capacidades documentadas de tool calling, agentes, vision, audio o modo de razonamiento explicito.

## Casos de uso

- Investigacion de reward hacking: puntuar continuamente respuestas generadas por politicas en entornos controlados con el objetivo de detectar recompensas infladas y correlacionarlas con el subconjunto de influencia del 50%.
- Ablaciones de seleccion de datos: comparar el comportamiento de este modelo (influence50) frente a variantes entrenadas con otros subconjuntos o con el dataset completo, por ejemplo midiendo la correlacion de puntuaciones con el modelo de referencia.
- Prototipado de RLHF a bajo coste: usar el model como RM ligero en PPO o en GRPO en un entorno academico con GPUs de consumo, gracias a sus 44,7 M de parametros.
- Verificador de respuestas en entornos simulados: integrar el RM como juez en una cadena de evaluacion interna de un asistente pequeno (no apto para produccion publica).
- Reproducibilidad de experimentos de alineacion: partir de un checkpoint publico con configuración de carga documentada (bfloat16, `num_labels=1`) para reentrenar o comparar directamente con la linea base Pythia-70M.
- Ensenanza de tecnicas de alineacion: ser un ejemplo didactico completo de un reward model pequeno entrenado con seleccion de datos por gradientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU: los 44,7 M de parametros en `bfloat16` ocupan aproximadamente 90 MB de pesos, por lo que caben holgadamente en cualquier GPU con al menos 1-2 GB de VRAM efectiva.
- GPU recomendadas: no requiere GPU de datacenter; una RTX 3060 (12 GB), RTX 4090 (24 GB) o incluso una GTX 1650 (4 GB) son suficientes para inferencia y para entrenamiento pequeno.
- Ejecucion en CPU: es viable y rapida en CPU para lotes pequenos, dado el reducido tamano (0,1 GB de repositorio).
- Opciones de despliegue: `transformers` (documentado en la model card), `vLLM` y `TGI` para servidores de classification, y descarga via `huggingface_hub`; `llama.cpp` y `Ollama` no estan documentados para este formato, por lo que su soporte no esta disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-70m-rm-skywork-influence50 | 44,7 M | no disponible | no disponible | safetensors | RM escalar sobre subconjunto de influencia (50%) |
| Pythia-70M (base) | ~70 M | no disponible | no disponible | safetensors | Modelo causal base, sin cabecera de recompensa |
| Modelos de recompensa tipo RM-A/B grandes | no disponible | no disponible | no disponible | no disponible | Alternativas usadas en RLHF de mayor escala; datos no disponibles en esta informacion |

No se dispone de una comparativa cuantitativa con modelos comparables en la informacion proporcionada; la comparacion con Pythia-70M se limita al hecho de compartir arquitectura `gpt_neox`.

## Limitaciones y advertencias

- Es un modelo de investigacion de 44,7 M de parametros; su capacidad predictiva de calidad real es baja y no debe usarse como juez en produccion.
- Sesgos herencia de AlpacaFarm GPT-4 y de la seleccion de influencia: el subconjunto del 50% puede amplificar sesgos concretos (es precisamente el fenomeno que el registro busca documentar).
- Riesgo de sobreajuste al formato de instrucciones de AlpacaFarm y a respuestas del modelo generador GPT-4.
- Alucinacion: el modelo no genera texto, pero como puntuador puede ser susceptible a respuestas largas o con patrones superficiales.
- Longitud de contexto, idiomas soportados y licencia no estan disponibles; no se debe asumir ninguno de estos datos para integraciones.
- Restricciones de licencia para uso comercial: no disponible; sin licencia publicada, no es recomendable su despliegue comercial.
- No documentado si la seleccion de influencia K=4 con agregacion media es reproducible sin los gradientes originales, lo que limita su uso fuera del entorno experimental del autor.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-skywork-influence50
- Dataset AlpacaFarm (GPT-4 preferences): https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
