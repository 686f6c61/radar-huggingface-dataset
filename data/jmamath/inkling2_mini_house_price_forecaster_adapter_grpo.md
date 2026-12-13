# jmamath/inkling2_mini_house_price_forecaster_adapter_grpo

## Resumen

Inkling 2 Mini house-price forecaster es un adaptador LoRA para el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario jmamath para la competicion White Circle Halo, en la pista `ft-inkling`. No se trata de un modelo completo, sino de un ajuste fino especializado en una unica funcion dentro de un agente de investigacion: predecir el RMSE de validacion de propuestas de experimentos sobre el dataset Kaggle House Prices, ejecutados en el entorno MLGym con un presupuesto de 0,06 dolares.

El adaptador se entrena con GRPO offline (Halo 1.3.0) sobre el dataset `jmamath/inkling2-mini-forecast-grpo`, recompensando la capacidad de ordenar correctamente pares de propuestas segun su RMSE medido. El resto de llamadas del agente (planificacion, escritura de codigo, ejecucion) siguen recayendo en el modelo base sin modificar, de modo que el adaptador solo interviene en la llamada de pronostico.

Es relevante como ejemplo de especializacion quirurgica de un modelo mediante RL: 115 pasos de entrenamiento en una sola GPU H200 durante 38 minutos bastan para producir un adaptador de rango 16 que se sirve junto al modelo base en vLLM. La licencia Apache 2.0 facilita su reutilizacion, aunque el alcance funcional es muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre el transformer del modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (solo se publica el adaptador; el modelo base no detalla su conteo en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` y `adapter_config.json`), mas checkpoint nativo de Halo en `halo_checkpoint/` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre las capas de atencion del modelo base Inkling-2-Mini, con rango maximo 16 segun el comando de servicio en vLLM (`--max-lora-rank 16`). El escalado LoRA esta plegado en los pesos y los nombres de tensor siguen la convencion de vLLM, de forma que el adaptador se puede cargar directamente como modulo LoRA en ese servidor de inferencia. Se incluye ademas el checkpoint original de Halo (`halo_checkpoint/`), convertible al formato vLLM mediante `convert_adapter.py` del fork de MLGym.

El entrenamiento emplea GRPO offline con la receta `offline-grpo-inkling2-mini-1gpu-lora-mlgym-forecast.yaml` de Halo 1.3.0 (imagen `hopper-1.3.0`): una GPU H200, learning rate 2e-5 con schedule coseno, una epoca sobre 116 grupos de 8 respuestas (Halo conservo 115 grupos), sin penalizacion KL y semilla 42. El entrenamiento completo duro 38 minutos. La recompensa mide la proporcion de pares de propuestas cuyo orden de RMSE pronosticado coincide con el orden de los RMSE medidos, es decir, se optimiza la capacidad de ranking del pronostico, no su calibracion absoluta. El dataset de entrenamiento es `jmamath/inkling2-mini-forecast-grpo`.

## Capacidades

- Pronostico de RMSE de validacion para propuestas de experimentos sobre Kaggle House Prices dentro de un agente MLGym.
- Ranking de propuestas: ordena pares de propuestas segun el RMSE esperado, que es exactamente la senal optimizada durante el entrenamiento.
- Integracion como modulo LoRA en vLLM junto al modelo base, con enrutamiento selectivo: solo la llamada de pronostico se dirige al adaptador `grpo-final`.
- No sustituye al modelo base en el resto de capacidades (generacion de codigo, planificacion, ejecucion de experimentos); esas llamadas permanecen en Inkling-2-Mini.
- Soporte de tool calling, agentes multi-paso o capacidades multilingues: no disponible como capacidad propia del adaptador; dependen integramente del modelo base.

## Casos de uso

- Agente de AutoML con presupuesto limitado: el adaptador estima el RMSE esperado de cada propuesta antes de gastar presupuesto en ejecutarla, lo que permite priorizar experimentos en entornos tipo MLGym con coste por llamada acotado (0,06 dolares en el escenario de la competicion).
- Seleccion de hiperparametros bajo restricciones: dado un conjunto de configuraciones candidatas, el adaptador las ordena por RMSE pronosticado para que el agente ejecute primero las mas prometedoras.
- Reproduccion de la competicion Halo: el comando `bash competition/jm62_eval.sh --seed <seed> --adapter jmamath/inkling2_mini_house_price_forecaster_adapter_grpo` del fork de Halo descarga y sirve el adaptador para evaluar la submission con distintas semillas.
- Investigacion sobre RL aplicado a agentes: sirve como caso de estudio de GRPO offline con recompensa basada en ranking, util para replicar el pipeline en otros dominios de forecasting de metricas.
- Enrutamiento selectivo de llamadas en produccion: el patron de servir el modelo base con `--enable-lora` y dirigir solo la llamada de pronostico al adaptador es reutilizable para especializar funciones concretas de un agente sin reentrenar el modelo completo.
- Prototipado rapido de especializaciones: con 38 minutos en una H200 y 115 pasos, el flujo sirve de plantilla para producir adaptadores de bajo coste sobre modelos base ya desplegados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la metrica de recompensa (proporcion de pares de propuestas ordenados correctamente segun RMSE) sin reportar su valor final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan en la informacion proporcionada. El adaptador LoRA en si es de rango 16 y su huella es minima frente a los pesos del modelo base.
- GPU de entrenamiento: una H200, segun la receta documentada.
- GPU recomendadas para servicio: no disponible; vLLM es el unico backend documentado en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules grpo-final=<repositorio>` y `--reasoning-parser inkling`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo se cifra en 38 minutos sobre una H200.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de forecasting para agentes MLGym) en la informacion disponible.

## Limitaciones y advertencias

- Alcance funcional muy restringido: el adaptador solo responde a la llamada de pronostico de RMSE sobre Kaggle House Prices; fuera de ese dominio su comportamiento no esta validado.
- Optimiza ranking, no calibracion: la recompensa premia ordenar bien pares de propuestas, por lo que los valores absolutos de RMSE pronosticado pueden no ser fiables.
- Entrenamiento muy corto (115 pasos, una epoca, 116 grupos de 8 respuestas): riesgo de sobreajuste al dataset `jmamath/inkling2-mini-forecast-grpo` y de escasa generalizacion a otras tareas o datasets.
- Dependencia estricta del modelo base `thinkingmachines/Inkling-2-Mini`: cualquier cambio de version del base puede invalidar el adaptador.
- Los pesos se publican con nombres de tensor y escalado propios de vLLM; su uso fuera de vLLM requiere conversion.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; heredables del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmamath/inkling2_mini_house_price_forecaster_adapter_grpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/jmamath/inkling2-mini-forecast-grpo
- Repositorio Halo (fork de MLGym con `convert_adapter.py` y `competition/jm62_eval.sh`): no disponible como URL en la informacion proporcionada
