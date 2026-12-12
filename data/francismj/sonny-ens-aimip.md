# Francismj/Sonny-ENS-AIMIP

## Resumen

Sonny-ENS (version AIMIP Phase 1) es un modelo de atmosfera global basado en aprendizaje profundo, desarrollado por Korea National Open University (KNOU) y publicado por el autor Francismj en Hugging Face. Se trata de un emulador de circulacion atmosferica que predice el estado de la atmosfera en pasos de 12 horas sobre una rejilla latitud-longitud de 1,5 grados (121 x 240), e integra un ensemble mediante dropout activo en inferencia. El modelo se presento en el articulo arXiv:2611.01614 y se contribuyo al marco AIMIP Phase 1 (AI Model Intercomparison Project), orientado a comparar modelos de IA climaticos bajo forzamientos estandarizados.

El modelo resuelve el problema de la simulacion climatica rapida: en lugar de ejecutar un modelo fisico de circulacion general, Sonny-ENS aprende la dinamica atmosferica a partir de reanalisis ERA5 (1979-2014) y genera trayectorias plurianuales con un coste computacional muy reducido. Con aproximadamente 20,8 millones de parametros, es varios ordenes de magnitud mas pequeno que los emuladores climaticos habituales, lo que permite ejecutar 46 anos de simulacion con cinco miembros en unas 3 horas en una sola GPU NVIDIA A40.

Su relevancia actual radica en que forma parte de los experimentos de intercomparacion AIMIP (aimip, aimip-p2k y aimip-p4k), que evaluan la respuesta climatica a forzamientos de temperatura superficial del mar (SST) incrementados en 2 K y 4 K. El modelo no recibe como entrada forzamientos radiativos por CO2, sino que su forzamiento proviene exclusivamente de la SST, el hielo marino, la insolacion en el techo de la atmosfera y campos estaticos de superficie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: stems convolucionales con padding esferico, 12 bloques transformer (6 sobre variables dinamicas y 6 sobre tokens dinamicos y termodinamicos conjuntos), atencion global, RoPE 2D, SwiGLU y adaptive layer normalization; cabeza convolucional que devuelve la tendencia normalizada a 12 h |
| Parametros totales | Aproximadamente 20,8 millones (red principal Sonny-ENS de 79 MB; red de precipitacion U-Net de 23 MB adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; el estado de entrada cubre dos pasos temporales (t - 12 h y t) sobre una rejilla de 121 x 240 con 82 canales |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors y se ejecutan en bfloat16 (autocast) o float32 |
| Idiomas soportados | No aplica (modelo climatico, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (weights/sonny_ens_aimip14.safetensors y weights/precipnet_aimip14.safetensors); estadisticas en NPZ |

## Arquitectura y entrenamiento

La red procesa un estado de 82 canales sobre una rejilla de 1,5 grados con ambos polos incluidos. Los canales incluyen geopotencial, humedad especifica, temperatura, viento hacia el este, viento hacia el norte y velocidad vertical en 13 niveles de presion (50, 100, 150, 200, 250, 300, 400, 500, 600, 700, 850, 925 y 1000 hPa), ademas de temperatura a 2 m, viento a 10 m (componentes este y norte) y presion media a nivel del mar. En cada paso de 12 horas la entrada combina los estados en t - 12 h y t, la SST en t (fijada a 271,35 K donde la fraccion de hielo marino supera 0,15 y a 0 sobre tierra), la mascara tierra-mar, el geopotencial de superficie y la insolacion en el techo de la atmosfera en t, t + 6 h y t + 12 h. No hay entrada de CO2 ni de otros forzamientos radiativos.

El entrenamiento se realizo exclusivamente con ERA5 de 1979 a 2014, en tres etapas: preentrenamiento determinista (entrenamiento 1979-2013, validacion 2014), ajuste fino probabilistico con perdida CRPS fair (mismas particiones) y ajuste fino de rollout con CRPS fair sobre trayectorias de 1 a 3 dias (2002-2013). La red de precipitacion es una U-Net pequena entrenada con 1979-2011 y validacion 2012-2014. El ensemble se genera manteniendo el dropout (tasa 0,1) activo en inferencia, de modo que cada miembro es una extraccion independiente de dropout desde un mismo estado inicial. En tiempo de ejecucion se aplican cuatro estabilizadores tras cada paso: filtro de Fourier en longitud por encima de 45 grados de latitud, esponja que relaja los canales en 50, 100 y 150 hPa hacia la climatologia mensual (tiempos de e-folding de 10, 20 y 40 dias), relajacion global hacia la climatologia mensual con 120 dias de e-folding y cierre del viento a 10 m que elimina la parte lenta (media movil de 5 dias) de la desviacion respecto a su relacion ERA5 con el viento en 850 hPa con escala de 2 dias.

## Capacidades

- Simulacion de la circulacion atmosferica global en pasos de 12 horas sobre una rejilla de 1,5 grados con 82 canales fisicos.
- Generacion de ensembles probabilisticos mediante dropout activo en inferencia (miembros independientes desde un mismo estado inicial).
- Prediccion de precipitacion a 12 horas mediante una red U-Net auxiliar.
- Ejecucion de experimentos de sensibilidad climatica con forzamiento de SST incrementada (aimip-p2k y aimip-p4k, con +2 K y +4 K respectivamente, sin modificar el hielo marino).
- Generacion de salidas en netCDF con medias mensuales y diarias de temperatura, humedad especifica, viento, geopotencial, temperatura a 2 m, viento a 10 m y presion media a nivel del mar.
- Ejecucion en GPU y CPU (bfloat16 autocast en ambos casos), con un paso de 12 h para dos miembros en aproximadamente 2 segundos en CPU de 16 hilos.
- No soporta tool calling, agentes, razonamiento multi-paso linguistico ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Experimentos de intercomparacion climatica AIMIP: el modelo ejecuta los tres experimentos oficiales (aimip, aimip-p2k, aimip-p4k) desde el 1 de octubre de 1978 y genera salidas comparables con las de otros modelos participantes en el marco AIMIP, lo que permite evaluar la respuesta climatica a forzamientos de SST estandarizados.
- Generacion de ensembles climaticos plurianuales de bajo coste: con cinco miembros y 46 anos de simulacion en unas 3 horas en una A40, es adecuado para explorar incertidumbre interna del modelo mediante multiples extracciones de dropout.
- Investigacion sobre sensibilidad climatica: los experimentos con SST incrementada en 2 K y 4 K permiten estudiar la respuesta de la circulacion atmosferica, la precipitacion y la presion media a nivel del mar a perturbaciones termicas, sin coste de un GCM fisico.
- Generacion de climatologias sinteticas y medias mensuales/diarias: la salida en netCDF con variables en 13 niveles de presion facilita la comparacion con reanalisis ERA5 y con otros modelos, util para validacion y downscaling.
- Prototipado rapido de pipelines de evaluacion climatica: al ejecutarse en CPU con 16 hilos y en GPU consumer, sirve para desarrollar y depurar flujos de postprocesado (regrid, calculo de indices, comparacion con observaciones) antes de escalar a modelos mayores.
- Docencia y divulgacion en ciencias de la atmosfera: el reducido tamano (20,8 M de parametros) y el codigo de inferencia minimo incluido permiten reproducir experimentos de cambio climatico en un portatil o en un servidor modesto.
- Estudio del efecto del forzamiento de hielo marino y SST en la circulacion: la posibilidad de fijar la SST a 271,35 K donde el hielo supera 0,15 y de anadir +2 K o +4 K permite aislar el papel de la frontera hielo-oceano en la simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas con otros modelos climaticos ni metricas de error (RMSE, ACC, CRPS) frente a ERA5 u otros emuladores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 20,8 M de parametros en bfloat16 los pesos ocupan aproximadamente 79 MB (red principal) mas 23 MB (red de precipitacion), y las estadisticas y climatologias suman unos 136 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA A40 para las ejecuciones de referencia (cinco miembros, 46 anos en unas 3 horas); cualquier GPU con soporte bfloat16 es suficiente por el reducido tamano.
- Cabe en GPU consumer: si, dado el tamano de parametros; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: el repositorio incluye codigo de inferencia propio (sonny_ens/atmosphere.py, run_aimip.py, prep_forcing.py) con PyTorch y autocast en bfloat16; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: un paso de 12 h para dos miembros tarda aproximadamente 2 segundos en CPU con 16 hilos; en GPU los cinco miembros de 46 anos se completan en unas 3 horas en una A40.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos climaticos de emulacion atmosferica con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo se entreno exclusivamente con ERA5 de 1979 a 2014; su validez fuera de ese periodo y de las condiciones climaticas representadas en el reanalisis no esta garantizada.
- No recibe forzamientos radiativos por CO2 ni otros gases de efecto invernadero; la respuesta climatica solo puede explorarse mediante perturbaciones de SST y hielo marino, lo que limita su uso para escenarios de emisiones.
- La ejecucion en float32 produce un clima distinto al de las ejecuciones de referencia: en una prueba de 15 meses, la presion media a nivel del mar resulto unos 150 Pa mas alta y la precipitacion un 5 % mas alta que en las ejecuciones enviadas a AIMIP. Debe usarse bfloat16 para reproducir los resultados publicados.
- El ensemble depende del dropout en inferencia y de la semilla (--seed); la reproducibilidad exacta requiere fijar la semilla y la precision.
- Los estabilizadores en tiempo de ejecucion (filtro de Fourier, esponja, relajacion hacia climatologia y cierre del viento a 10 m) son parte del modelo y alteran la simulacion; omitirlos o modificarlos cambia el clima simulado.
- La rejilla de 1,5 grados limita la resolucion de fenomenos de mesoescala; no es adecuada para prediccion meteorologica operativa de corto plazo ni para estudios que requieran alta resolucion espacial.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se detallan en la informacion disponible posibles restricciones adicionales del marco AIMIP ni de los datos ERA5 subyacentes.
- Riesgo de alucinacion en el sentido climatico: al ser un emulador estadistico, puede generar estados fisicamente inconsistentes fuera de la distribucion de entrenamiento, especialmente en integraciones largas o con forzamientos extremos.
- No se han publicado metricas de sesgo ni evaluaciones de rendimiento en la informacion disponible, lo que dificulta valorar su fidelidad frente a ERA5 u otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Francismj/Sonny-ENS-AIMIP
- Articulo principal: https://arxiv.org/abs/2611.01614
- Articulos adicionales citados en las etiquetas: https://arxiv.org/abs/2603.21284, https://arxiv.org/abs/2611.11066, https://arxiv.org/abs/2605.06944
- Repositorio AIMIP Phase 1: https://github.com/ai2cm/AIMIP
- Dataset card del autor en DKRZ: https://s3.dkrz.cloud/ai-mip/KNOU/DATASET_CARD.md
- Forzamiento AIMIP-1 (Zenodo): https://doi.org/10.5281/zenodo.17065758
