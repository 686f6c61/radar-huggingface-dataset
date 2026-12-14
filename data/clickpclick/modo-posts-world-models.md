# clickpclick/modo-posts-world-models

## Resumen

Modo World Model v0 para `ModoPushTPosts-v0` es un conjunto de modelos de dinámica latente entrenados para predecir la evolucion de un entorno robotico de manipulacion con contacto: una variante del clasico Push-T en la que un bloque con forma de T se desliza y pivota contra cuatro postes fijos. Lo desarrolla Priyanshu Yadav dentro del proyecto Modo, un simulador abierto cuyo objetivo es comprobar si los world models de robots ordenan politicas de la misma forma que la fisica real. El repositorio agrupa cuatro variantes del modelo (dos semillas por dos regimenes de datos) con pesos en PyTorch.

Tecnicamente no es un modelo de lenguaje: se compone de un autoencoder de 2,4 millones de parametros entrenado desde cero sobre fotogramas del entorno durante 20.000 pasos y un modelo de dinamica latente con modulacion FiLM de 1,4 millones de parametros, acompanado de una sonda de estado, entrenado durante 30.000 pasos con batch de 64. La relevancia actual esta en la evaluacion de world models para planificacion y control robotico, un area donde faltan referencias reproducibles y benchmarks de fidelidad frente a simuladores fisicos.

El modelo es de proposito muy especifico: no generaliza a otros entornos ni tareas, y su valor esta en servir de referencia reproducible para el Modo Fidelity Benchmark y para estudiar el efecto de mezclar datos de interaccion aleatoria con episodios de un experto scriptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (codificador/decodificador de imagenes) + modelo de dinamica latente con modulacion FiLM + sonda de estado |
| Parametros totales | 2,4 M (autoencoder) + 1,4 M (dinamica latente y sonda de estado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de dinamica por pasos, no secuencial autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`wm.pt`, `wm_ae.pt`) |
| Entorno | `ModoPushTPosts-v0` (Push-T con cuatro postes fijos) |
| Datos de entrenamiento | 2.500 episodios por carpeta; variantes random y mix20 (2.000 aleatorios + 500 de experto scriptado) |
| Pasos de entrenamiento | 20.000 (autoencoder) y 30.000 (dinamica latente y sonda), batch 64 |
| Semillas | 0 y 1 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El sistema sigue un esquema en dos etapas. Primero se entrena desde cero un autoencoder de 2,4 millones de parametros sobre fotogramas del entorno `ModoPushTPosts-v0` durante 20.000 pasos, lo que produce una representacion latente compacta de las observaciones. Despues se entrena un modelo de dinamica latente de 1,4 millones de parametros con modulacion FiLM, junto con una sonda de estado, durante 30.000 pasos y batch de 64, siguiendo la receta GPU empleada en los modelos Modo Push-L. La modulacion FiLM permite condicionar la dinamica en las acciones sin aumentar excesivamente el numero de parametros.

El entrenamiento se realizo en dos ejecuciones de Kaggle documentadas en el repositorio de GitHub: la semilla 0 en la ejecucion 26b y la semilla 1 en la ejecucion 27. Cada carpeta del repositorio corresponde a una combinacion de regimen de datos y semilla: `posts_random_s0` y `posts_random_s1` usan solo interaccion aleatoria, mientras que `posts_mix20_s0` y `posts_mix20_s1` combinan 2.000 episodios aleatorios con 500 episodios de un experto scriptado. El conjunto de datos asociado es `clickpclick/modo-pusht-posts`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de dinamica y no de lenguaje.

## Capacidades

- Prediccion de la dinamica latente del entorno Push-T con postes a partir de observaciones y acciones.
- Codificacion y reconstruccion de fotogramas del entorno mediante el autoencoder incluido (`wm_ae.pt`).
- Estimacion de variables de estado mediante la sonda de estado entrenada conjuntamente con la dinamica.
- Evaluacion multi-paso con errores en held-out registrados en `wm_eval.json` para cada variante.
- Integracion con el Modo Fidelity Benchmark para puntuar la fidelidad del world model frente a la fisica del simulador.
- Carga sencilla mediante `huggingface_hub` y la clase `ModoWorldModel` del paquete `modo_sim`.
- No soporta tool calling, function calling, agentes de lenguaje, vision general, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en world models roboticos: usar las cuatro variantes como referencia reproducible para comparar arquitecturas de dinamica latente sobre el mismo entorno y los mismos datos.
- Evaluacion de fidelidad fisica: ejecutar `benchmarks/fidelity.py` con `--env-id ModoPushTPosts-v0` y distintos valores de `--expert-eps` (0, 0,25, 0,5) para medir cuanto se desvia el modelo de la simulacion de referencia.
- Estudio del efecto de datos expertos: comparar `posts_random_s0` frente a `posts_mix20_s0` para cuantificar como 500 episodios de experto scriptado sobre 2.000 aleatorios afectan al error multi-paso.
- Analisis de varianza entre semillas: contrastar `posts_random_s0` con `posts_random_s1` para estimar la sensibilidad del entrenamiento a la inicializacion en tareas de contacto.
- Planificacion basada en modelo: emplear el world model como predictor de transiciones dentro de un bucle de optimizacion de acciones o de modelo predictivo de control en el entorno Push-T con postes.
- Docencia y divulgacion: el tamano reducido (3,8 M de parametros en total) y los 0,1 GB del repositorio permiten reproducir el pipeline completo en hardware modesto y en cuadernos de Kaggle.
- Generacion de datos sinteticos de entrenamiento: usar el autoencoder y la dinamica para producir rollouts latentes que augmenten datos de politica en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `wm_eval.json` con errores multi-paso en held-out para cada variante, pero sus valores numericos no aparecen en la model card ni en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo completo (autoencoder de 2,4 M y dinamica de 1,4 M de parametros) ocupa una fraccion minima de memoria.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el entrenamiento se realizo en GPUs de Kaggle.
- Cabe holgadamente en cualquier GPU de consumo e incluso podria ejecutarse en CPU para inferencia puntual.
- Opciones de despliegue: carga directa con PyTorch y el paquete `modo_sim`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entorno | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Modo World Model v0 (posts) | 2,4 M + 1,4 M | ModoPushTPosts-v0 | no aplica | Apache 2.0 | Hugging Face |
| Modo Push-L world models | no disponible | Push-L | no aplica | no disponible | Referenciados en el repositorio Modo |
| Otros world models roboticos | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con los modelos Modo Push-L, de los que se menciona la receta GPU pero no se detallan parametros ni resultados. No se dispone de datos suficientes para establecer comparaciones cuantitativas con alternativas externas.

## Limitaciones y advertencias

- Modelo especifico del entorno `ModoPushTPosts-v0`: no generaliza a otras tareas, morfologias ni entornos sin reentrenamiento.
- No es un modelo de lenguaje ni procesa texto; las filas de idiomas, contexto y cuantizacion no aplican y se marcan como no disponibles.
- Riesgo de deriva en predicciones multi-paso: los errores en held-out se documentan en `wm_eval.json`, pero no se garantiza estabilidad mas alla del horizonte evaluado.
- Dependencia de la fisica del simulador Modo: el modelo aprende la dinamica del simulador, no la del mundo real, por lo que su transferencia a un robot fisico no esta validada.
- Datos limitados a 2.500 episodios por variante y a dos semillas, lo que reduce la confianza estadistica de las conclusiones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado para investigacion y no se ha validado en produccion.
- Sin soporte de tool calling, agentes ni integraciones de servido de alto rendimiento; el despliegue requiere el paquete `modo_sim` y PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/clickpclick/modo-posts-world-models
- Dataset asociado: https://huggingface.co/datasets/clickpclick/modo-pusht-posts
- Repositorio de codigo, resultados y benchmark: https://github.com/CLICKPCLICK/modo-sim
- Informe tecnico citado: Priyanshu Yadav, *Modo: An Open Simulator for Checking Whether Robot World Models Rank Policies Like Physics*, 2026, DOI: 10.5281/zenodo.25065102
