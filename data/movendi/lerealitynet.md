# Movendi/LeRealityNet

## Resumen
LeRealityNet es un banco de pruebas abierto y minimo para modelos de realidad (*reality models*): redes pequenas que mantienen una estimacion persistente del mundo fisico y ejecutan un bucle por fotograma que predice, observa, compara y corrige. Lo desarrolla Movendi (autor de la model card: Luc H. Leroy) y se distribuye bajo licencia Apache 2.0.

El componente central es un filtro de Kalman cuyo modelo de proceso es aprendido: la red emite, por objeto y por paso, la aceleracion media y su incertidumbre, que actuan como entrada de control y ruido de proceso del filtro. Cada objeto mantiene una memoria de 64 numeros actualizada por una celula recurrente. El entrenamiento se realiza dentro del bucle y a traves de oclusiones, exclusivamente en simulacion y en CPU de portatil, con semillas fijas y reconstruccion determinista de los checkpoints.

El repositorio incluye varias generaciones (v1 a v3-actions) con entre 32.4 k y 46.4 k parametros, ademas de modelos de nube de puntos. La version actual, `v3-actions`, lee ademas acciones comandadas (un empujon) y alcanza 4.6 mm de error mediano a 0.5 s en trayectorias simuladas retenidas, frente a 20.2 mm de velocidad constante. Es relevante porque propone un testbed reproducible y de bajo coste para investigar modelos fisicos con memoria, sin depender de grandes infraestructuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Filtro de Kalman con modelo de proceso aprendido (red neuronal) y celula recurrente de memoria por objeto |
| Parametros totales | 32.4 k a 46.4 k segun version (`v3-actions`: 46.4 k; `v3`: 45.4 k; `v1`: 32.4 k) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (bucle por fotograma a 60 Hz; memoria de 64 numeros por objeto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo fisico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`), cargables con `weights_only=True` |

## Arquitectura y entrenamiento
LeRealityNet implementa un bucle de estimacion por fotograma: predecir donde deberian estar los objetos, observar, comparar y corregir. El filtro es un filtro de Kalman cuya estructura, modelo de medida y asociacion estan especificados a mano; lo aprendido son la dinamica (aceleracion media e incertidumbre por objeto y paso, usadas como entrada de control y ruido de proceso) y la memoria por objeto (64 numeros actualizados por una celula recurrente). El entrenamiento se ejecuta dentro del bucle, de modo que la red se optimiza a traves de oclusiones.

Las variantes cubren dos mundos simulados: el mundo v0 (cajas que caen, rebotan y viajan sobre una cinta, cada una con gravedad, velocidad de cinta, restitucion y friccion ocultas) y el mundo v1 (anade esferas rodantes y guias). `DynamicsNet` (v1/v1.1) es un MLP de ventana con residuo sobre una parabola ajustada a los ultimos 32 fotogramas; `LatentNet` (v2 en adelante) incorpora la memoria recurrente. El entrenamiento es de 10 k o 20 k pasos con 3 semillas, en CPU de portatil y con reconstruccion bit a bit desde el repositorio. La version `v3-actions` anade la lectura de acciones comandadas.

## Capacidades
- Seguimiento y prediccion de trayectorias de cuerpos fisicos en simulacion (cajas, esferas, guias).
- Estimacion de estados con incertidumbre calibrada a traves de filtro de Kalman con ruido de proceso aprendido.
- Mantenimiento de identidad y memoria por objeto mediante estado recurrente de 64 numeros.
- Prediccion robusta a oclusiones gracias al entrenamiento dentro del bucle.
- Ejecucion a 60 Hz por fotograma.
- Modelos de nube de puntos sobre vistas estereo simuladas (`pointobs.pt`, `objectnet.pt`, `attend.pt`).
- No dispone de generacion de texto, codigo, vision general, tool calling ni capacidades multilingues.

## Casos de uso
- **Seguimiento en cintas transportadoras industriales**: el modelo predice la posicion de paquetes entre fotogramas y a traves de oclusiones; es adecuado porque el mundo v0/v1 modela explicitamente cinta, friccion y restitucion.
- **Investigacion reproducible en modelos de mundo**: sirve como testbed minimo (menos de 50 k parametros, entrenamiento en CPU de portatil) para comparar dinamicas aprendidas frente a baselines deterministas.
- **Prediccion de contactos y rebotes en robotica**: `v3-actions` lee empujones comandados y mejora en regimenes de aterrizaje y rebote, util para planificacion de manipulacion.
- **Validacion de pipelines de percepcion con datos reales**: la demo procesa tomas reales del dataset `Movendi/conveyor-takes` y las visualiza en Rerun, permitiendo medir la brecha simulacion-real.
- **Ablaciones controladas de informacion previa**: variantes como `v3_shape_blind_s0` (sin forma del cuerpo) o `learned_g_s0` (con gravedad conocida) permiten cuantificar el efecto de cada entrada.
- **Prototipado de filtros con ruido aprendido**: util para estudiar calibracion de incertidumbre en filtros de Kalman sin reentrenar la estructura.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre trayectorias simuladas retenidas (mundo v1, error mediano a 0.5 s):

| Modelo / baseline | Error mediano a 0.5 s |
|---|---|
| `v3-actions` | 4.6 mm |
| Modelo balistico con gravedad verdadera | 14.0 mm |
| Velocidad constante | 20.2 mm |

Por regimenes, `v3-actions` es aproximadamente 15 veces mejor que el mejor baseline en aterrizajes y unas 3 veces mejor en rebotes. En tomas reales de cinta, `v3` transfiere desde simulacion pero no de forma uniforme: en pistas limpias de un solo objeto iguala a velocidad constante y su error real se concentra en cambios abruptos, sobre todo contactos. Las tablas completas estan en el repositorio.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 32.4 k a 46.4 k parametros el checkpoint ocupa del orden de cientos de kilobytes, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no disponible; el entrenamiento documentado se hizo en CPU de portatil.
- Cabe en cualquier GPU consumer y en CPU; no requiere acelerador.
- Opciones de despliegue: inferencia directa con PyTorch (`lrn.model.load`), demo con Rerun (`python -m lrn.demo`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el bucle opera a 60 Hz por fotograma; no se publican cifras de latencia por paso.

## Comparativa con modelos similares
No se han identificado modelos comparables en la informacion disponible. LeRealityNet es un testbed de investigacion de menos de 50 k parametros; sus referencias de comparacion en la model card son baselines analiticos (velocidad constante y modelo balistico), no redes neuronales de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento (error a 0.5 s) | Licencia |
|---|---|---|---|---|
| LeRealityNet `v3-actions` | 46.4 k | no disponible | 4.6 mm | Apache 2.0 |
| Velocidad constante | no aplica | no disponible | 20.2 mm | no aplica |
| Balistico con gravedad verdadera | no aplica | no disponible | 14.0 mm | no aplica |

## Limitaciones y advertencias
- La estructura del filtro, el modelo de medida y la asociacion estan especificados a mano; solo se aprenden la dinamica y la memoria por objeto.
- Los cuerpos no colisionan entre si.
- Entrenamiento exclusivamente en simulacion; la transferencia a datos reales es parcial y el error se concentra en contactos y cambios abruptos.
- El modelo se ejecuta a 60 Hz; no se documenta comportamiento fuera de ese regimen.
- No hay datos de sesgos ni de idiomas porque el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema muy incipiente, sin garantia de mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Movendi/LeRealityNet
- Repositorio GitHub: https://github.com/LeRealityNet/LeRealityNet
- Resultados completos: https://github.com/LeRealityNet/LeRealityNet#results-v3-actions-3-seeds-held-out-test-sets
- Limitaciones: https://github.com/LeRealityNet/LeRealityNet#limits
- Space de demo: https://huggingface.co/spaces/Movendi/LeRealityNet
- Dataset: https://huggingface.co/datasets/Movendi/conveyor-takes
