# mark000071/World_model_ship_traj_pred_Framework

## Resumen

MARIS-Sim v1 es un repositorio de pesos y resultados asociado a un benchmark de simulación multi-buque en bucle cerrado de estilo WOSAC, construido sobre datos AIS de cuatro jurisdicciones (DMA, NOAA, Noruega y El Pireo). No es un modelo generativo de propósito general, sino un conjunto de checkpoints de investigación para predecir trayectorias marítimas y evaluar agentes simulados de forma cerrada. Lo desarrolla el autor de GitHub mark000071 y se publica bajo licencia Apache 2.0.

El núcleo del repositorio son los modelos SMART-ship, un world model autorregresivo de siguiente token con tres escalas de parámetros (1,3 M, 6,5 M y 27,5 M) entrenados por imitación de comportamiento sobre datos de DMA, NOAA y Noruega. Se acompañan de 14 modelos de predicción de trayectorias envueltos como agentes de simulación (LSTM, GRU, TCN, Transformer no autorregresivo, Social-Pool, Social-Attn, Env-SDF, EqMotion-ship, EnvShip-DR, HELM, TrAISformer, entre otros) y de todos los ficheros JSON de resultados que sustentan las tablas del paper.

Su relevancia es metodológica: ofrece un marco reproducible de evaluación en bucle cerrado para predicción de trayectorias de buques, con controles de fuga de datos, ablaciones de tamaño de datos y particiones por región. El repositorio ocupa 1,1 GB y no incluye los tensores de escenas AIS procesadas por restricciones de redistribución de las licencias de DMA y El Pireo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model autorregresivo de siguiente token (SMART-ship) sobre vocabulario de tokens de movimiento k-disk; agentes de predicción envolventes con arquitecturas LSTM, GRU, TCN, Transformer-NAR, Social-Pool, Social-Attn, Env-SDF, EqMotion-ship, EnvShip-DR, HELM, HELM-MoG y TrAISformer |
| Parametros totales | 1,3 M / 6,5 M / 27,5 M (SMART-ship s1m, s7m, s26m); resto de agentes no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `model.pt` sin cuantización publicada) |
| Idiomas soportados | No disponible (dominio marítimo, datos AIS numéricos) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, pesos sin estado del optimizador), vocabularios `vocab_*.pt`, `mode_prior.npy`, `anchors.npz` |

## Arquitectura y entrenamiento

SMART-ship es un world model de predicción de siguiente token que discretiza el movimiento de los buques en tokens mediante vocabularios k-disk (`vocab_*.pt`) y genera la trayectoria de forma autorregresiva. Se entrena por imitación de comportamiento sobre escenas AIS de DMA, NOAA y Noruega, con variantes de supervisión: la versión base (`s7m`), una ajustada con supervisión en bucle cerrado CAT-K (`s7m_catk`, 12k escenas; `s7m_catk_full`, partición completa de entrenamiento) y un control de atención marginal (`s7m_marg`) en el que cada buque solo se atiende a sí mismo. Existen además controles de tamaño de datos (`s7m_main14k`) y de partición por región (`s7m_region`) y un modelo de referencia en dominio entrenado solo con El Pireo (`pi_1m`).

El benchmark evalúa 14 predictores de trayectoria envueltos como agentes de simulación, comparando el enfoque de world model con baselines clásicos y neuronales. La innovación metodológica principal es la evaluación en bucle cerrado estilo WOSAC con controles explícitos de fuga de datos (resultados de leakage en `results/`) y ablaciones de tamaño de datos, semillas y región. Se publican semillas adicionales para los modelos de 1,3 M y 6,5 M (`s1m_seed{1,2}`, `s7m_seed{1,2}`) para medir varianza de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Predicción de trayectorias de múltiples buques en escenarios marítimos a partir de datos AIS.
- Simulación en bucle cerrado multi-buque de estilo WOSAC (los agentes reaccionan a las predicciones de los demás).
- World modeling autorregresivo por tokens de movimiento con vocabularios k-disk.
- Evaluación comparativa de 14 arquitecturas de predicción de trayectorias bajo un protocolo común.
- Controles experimentales: atención marginal, supervisión CAT-K, ablación de tamaño de datos y de región.
- Verificación de integridad de artefactos mediante `SHA256SUMS`.
- No soporta tool calling, function calling, agentes de propósito general ni capacidades multilingües; no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en predicción de trayectorias marítimas: usar `s7m` o `s26m` como referencia para comparar nuevos predictores bajo el protocolo de simulación en bucle cerrado de MARIS-Sim.
- Evaluación de sistemas de conciencia situacional marítima: simular escenarios multi-buque y medir el error de trayectoria de un agente candidato antes de desplegarlo en un sistema de vigilancia.
- Estudios de seguridad de navegación: reproducir escenarios de conflicto entre buques con los agentes de forecast y analizar colisiones o aproximaciones peligrosas simuladas.
- Benchmarking de arquitecturas: comparar LSTM, GRU, TCN, Transformer-NAR, Social-Attn, EnvShip-DR o TrAISformer con los mismos datos y métricas usando los checkpoints ya entrenados.
- Análisis de robustez y varianza: emplear las semillas adicionales (`s1m_seed1/2`, `s7m_seed1/2`) para estimar la variabilidad de resultados y no solo un punto único.
- Detección de fuga de datos en pipelines propios: usar los JSON de `results/leakage` como plantilla para auditar si un modelo de trayectorias está aprovechando información futura.
- Reproducción de resultados de paper: descargar `results/` y los checkpoints para replicar las tablas de los tracks S, C y D y las ablaciones del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye los ficheros JSON con las tablas del paper en `results/` (tracks S/C/D, ladder, sensibilidad, leakage y resumen de forecasters), pero los valores numéricos no se detallan en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: los modelos SMART-ship (1,3 M a 27,5 M de parámetros) caben holgadamente en cualquier GPU consumer; los pesos en FP32 de 27,5 M ocupan aproximadamente 110 MB, por lo que la inferencia requiere menos de 1 GB de VRAM en la práctica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; para barrer los 14 agentes de forecast en paralelo se recomienda una RTX 3090/4090 o superior.
- Cabe en GPU consumer: sí, en todas las GPU modernas (GTX 1060 en adelante) e incluso en CPU para los modelos más pequeños.
- Opciones de despliegue: el repositorio proporciona `run.sh` y el paquete `marissim.eval` para evaluación; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARIS-Sim v1 (SMART-ship) | 1,3 M / 6,5 M / 27,5 M | No disponible | World model autorregresivo + benchmark bucle cerrado | Apache 2.0 | Pesos y resultados en HF; datos AIS no redistribuidos |
| TrAISformer | No disponible | No disponible | Transformer autorregresivo sobre AIS | No disponible en esta ficha | Incluido como agente en este repositorio |
| EnvShip-DR / HELM | No disponible | No disponible | Predictores de trayectoria con entorno | No disponible en esta ficha | Incluidos como agentes en este repositorio |

La comparación con alternativas externas no está disponible en la información proporcionada; los únicos modelos comparables documentados son los propios baselines incluidos en el repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes de propósito general; su uso está restringido a predicción y simulación de trayectorias marítimas.
- Los tensores de escenas AIS procesadas (`data/processed/`) no se distribuyen por restricciones de licencia de DMA y El Pireo; es necesario reconstruirlos desde las fuentes AIS originales con el pipeline del repositorio.
- Los resultados de v1 solo son válidos para `config_v1`; MARIS-Sim v2 (mapas por región, conjuntos dinámicos de buques, track corto de 10 a 10 min y particiones mayores) está en construcción y puede cambiar el protocolo.
- Riesgo de sobreajuste a las regiones de entrenamiento (DMA, NOAA, Noruega); el modelo de El Pireo (`pi_1m`) se ofrece solo como referencia en dominio.
- Posible fuga de datos si se reutilizan escenas solapadas entre particiones; el repositorio incluye controles de leakage, pero el usuario debe verificar su propio pipeline.
- No se documentan sesgos específicos, pero los datos AIS reflejan patrones de tráfico y cobertura de las cuatro jurisdicciones, lo que puede introducir sesgo geográfico.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero no de los datos AIS subyacentes, sujetos a sus propias licencias.
- La fecha de creación del repositorio (2026-11-04) y la de actualización (2026-12-05) indican un proyecto muy reciente, con 0 descargas y 0 likes; no hay validación externa publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mark000071/World_model_ship_traj_pred_Framework
- Código, documentación y papers: https://github.com/mark000071/World_model_ship_traj_pred_Framework (snapshot `v1`, commit `52a9399`)
