# ghostcitadel/audience-attention-hmm

## Resumen

Audience Attention HMM es un modelo probabilistico compacto desarrollado por ghostcitadel que implementa un hidden Markov model (HMM) de cuatro estados con emisiones gaussianas diagonales. Su objetivo es estimar el estado de atencion dominante de una pantalla en reproduccion a partir de telemetria, clasificando cada instante en uno de cuatro estados: activo, parcial, en segundo plano o ausente. El estado se define como el nivel de atencion mas alto entre las personas presentes, no como el numero de espectadores.

El modelo se entrena desde cero sobre el dataset sintetico `ghostcitadel/the-vanishing-audience` (licencia CC BY 4.0) y se distribuye con pesos en formato NPZ, un `feature_spec.json` con la especificacion de caracteristicas y un script `inference.py` para ejecucion local. No es un modelo de lenguaje ni una red neuronal profunda: es un HMM clasico con matrices de transicion, medias, varianzas y un escalador de caracteristicas.

Su relevancia es acotada y experimental. El propio autor lo presenta como una herramienta de investigacion reproducible sobre medicion ficticia de reproduccion y atencion, con resultados de rendimiento muy bajos en el conjunto de prueba (macro-F1 de 0.149), lo que lo situa como una linea base o caso de estudio mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hidden Markov model (HMM) de 4 estados con emisiones gaussianas diagonales |
| Parametros totales | No disponible (checkpoint.npz con matrices de transicion, medias y varianzas; sin recuento publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo secuencial por observaciones, no tiene ventana de contexto) |
| Tipos de cuantizacion | No aplica (pesos en NPZ, sin cuantizacion) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 (pesos y codigo); datos CC BY 4.0 |
| Formato de pesos | NPZ (`checkpoint.npz`) + `feature_spec.json` |

## Arquitectura y entrenamiento

El modelo es un HMM de cuatro estados (activo, parcial, segundo plano y ausente) con distribuciones de emision gaussianas diagonales. El checkpoint incluye las matrices de transicion e inicial, las medias, las varianzas, el centro y la escala del escalador de caracteristicas, y un parametro de temperatura. La especificacion de caracteristicas (`feature_spec.json`) define el orden de las variables, el mapeo de estados, los umbrales de disponibilidad y el preprocesamiento.

El entrenamiento se realizo exclusivamente sobre hogares de desarrollo A/B en los dias 1 a 14 del dataset, reservando los dias 15 a 21 para calibracion y seleccion. La verdad de los hogares de prueba (heldout) nunca se uso para alinear etiquetas. El repositorio incluye el directorio `vanishing/` y `train.py` con la ruta completa de entrenamiento y evaluacion congelada. No se emplean tecnicas como RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion secuencial de estados de atencion en cuatro categorias (activo, parcial, segundo plano, ausente).
- Inferencia en dos modos: filtering (causal, con informacion disponible hasta el instante actual) y smoothing (no causal, con informacion futura).
- Soporte de conjuntos de informacion configurables (A, B, C) mediante el parametro `--information-set`.
- Salida en JSONL local con probabilidades por estado, confianza, marcas temporales, conjunto de informacion y estado de filtering/smoothing.
- Abstencion selectiva (selective classification) mediante umbrales, que reduce la cobertura a cambio de no garantizar precision.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion reproducible sobre medicion de atencion: el modelo permite reproducir experimentos de estimacion de estado de atencion sobre el dataset sintetico con rutas y comandos fijos, facilitando la comparacion entre metodos.
- Linea base para modelos de atencion mas complejos: al ser un HMM clasico con macro-F1 de 0.149, sirve como referencia minima frente a la que evaluar redes neuronales o modelos de atencion alternativos.
- Analisis de filtering frente a smoothing: los dos modos de inferencia permiten estudiar la ganancia de informacion al disponer de observaciones futuras en un problema secuencial.
- Estudio de clasificacion selectiva: los umbrales de abstencion permiten analizar el compromiso entre cobertura y precision en escenarios con telemetria ruidosa.
- Analisis de limites de identificabilidad: el modelo ayuda a documentar casos en los que la atencion no es identificable (perfiles compartidos, salas vacias, co-visionado, telemetria ausente).
- Docencia y formacion en modelos ocultos de Markov: el checkpoint y el codigo de entrenamiento congelados constituyen un ejemplo completo y reproducible de un HMM con emisiones gaussianas diagonales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (heldout-household, A/smoothing) | 0.149 |
| Log loss | 19.520 |
| ECE (Expected Calibration Error) | 0.850 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un HMM en NPZ y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: si, incluidos portatiles y entornos sin acelerador.
- Opciones de despliegue: ejecucion local mediante `python inference.py` con el dataset y el checkpoint descargados; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (HMM de atencion sobre el dataset `the-vanishing-audience`).

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto de prueba: macro-F1 de 0.149, log loss de 19.520 y ECE de 0.850 indican una calibracion pobre y una capacidad de clasificacion limitada.
- Uso previsto restringido a investigacion reproducible sobre reproduccion y atencion ficticias; explicitamente no debe usarse para monitorizacion de personas reales, segmentacion individual, inferencia de satisfaccion o retencion, ni decisiones de producto desatendidas.
- Problemas de no identificabilidad por perfiles compartidos, salas vacias, co-visionado, telemetria ausente y ruido del panel.
- Los resultados de mecanismo C y de solo reproduccion son analisis de estres o de frontera, no resultados principales.
- Los umbrales de abstencion reducen la cobertura y no garantizan precision.
- La verdad del simulador publico no puede servir como test secreto de competicion.
- Licencia Apache 2.0 para pesos y codigo, con atribucion requerida; los datos estan bajo CC BY 4.0 de Ghost Citadel.
- El modelo no procesa lenguaje natural ni imagenes; cualquier aplicacion fuera de la clasificacion de estados de atencion queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/audience-attention-hmm
- Dataset asociado: https://huggingface.co/datasets/ghostcitadel/the-vanishing-audience
- Revision congelada del dataset: https://huggingface.co/datasets/ghostcitadel/the-vanishing-audience/tree/570c744348f620ed049a2a687d88a71e7c300fee
- ML Intern (entorno de construccion): https://hf.co/chat?mode=ml-intern
