# amanim71/UGG

## Resumen

UGG (Unified Generative Geometry Model) es un modelo de difusion de video desarrollado por el autor amanim71 que genera de forma conjunta RGB, rayos de camara por fotograma y mapas de profundidad. Se construye sobre Wan2.2-TI2V-5B, el modelo de generacion de video texto-imagen de Wan-AI, y lo extiende a una mezcla de transformers con expertos separados para cada una de las tres modalidades, sumando 12.6B parametros en total. El resultado es un unico checkpoint capaz de resolver seis tareas distintas de reconstruccion y generacion 4D segun que subconjunto de modalidades se le proporcione como entrada.

La propuesta central es la unificacion: en lugar de encadenar modelos especializados de profundidad, estimacion de pose de camara y generacion de video, UGG rellena las modalidades que faltan de forma condicional sobre las que se le dan. Esto cubre desde la conversion de video a 4D (anadir profundidad y camaras a un clip existente) hasta la sintesis de novel view, pasando por texto a 4D o profundidad a 4D.

El modelo se presenta junto al paper "UGG: Unified Generative Geometry Model" (arXiv:2611.14440) y un repositorio de codigo publico. Los pesos se distribuyen bajo licencia MIT, aunque los componentes base de Wan2.2 (VAE y codificador de texto UMT5-XXL) se obtienen por separado del repositorio original de Wan-AI bajo su propia licencia. Es relevante para investigacion en generacion de video, comprension de escena 4D y world models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de transformers (MoE) sobre Wan2.2-TI2V-5B, con expertos para RGB, rayos de camara y profundidad |
| Parametros totales | 12.6B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (clip de video; `num_frames % 4 == 2`, p. ej. 10, 26 o 50 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos UGG); componentes Wan2.2 bajo licencia de Wan-AI |
| Formato de pesos | safetensors (`ugg_release.safetensors`, bf16) |

## Arquitectura y entrenamiento

UGG parte de Wan2.2-TI2V-5B y lo extiende a una mezcla de transformers con expertos dedicados a tres modalidades: RGB, rayos de camara (representacion de pose por pixel) y profundidad. El modelo aprende la distribucion conjunta de las tres, de modo que cualquier subconjunto de modalidades puede actuar como condicion y el resto se genera de forma condicional. La generacion es de tipo difusion sobre video, con resolucion de salida fija de 288×384 y clips cuya longitud debe cumplir `num_frames % 4 == 2`.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, receta exacta) no estan disponibles en la informacion proporcionada; la model card remite a la receta de entrenamiento publicada en el repositorio de GitHub. El checkpoint publicado incluye el transformer completo en bf16 junto con las estadisticas de normalizacion del espacio latente del VAE. El VAE y el codificador de texto UMT5-XXL no se duplican en el repositorio y se descargan desde `Wan-AI/Wan2.2-TI2V-5B`.

## Capacidades

- Generacion conjunta de video RGB, profundidad por fotograma y rayos de camara por fotograma.
- Conversion de video a 4D: a partir de todos los fotogramas de un clip, estima profundidad y camaras.
- Imagen + trayectoria de camara a 4D: genera video y profundidad condicionado por el primer fotograma y la trayectoria.
- Primer y ultimo fotograma + trayectoria a 4D: interpolacion condicionada por camara.
- Texto a 4D: genera video, profundidad y camaras a partir de un prompt.
- Camara a 4D: genera video y profundidad a partir de una trayectoria (y opcionalmente un prompt).
- Profundidad a 4D: genera video y camaras a partir de mapas de profundidad (con prompt y fotogramas opcionales).
- Sintesis de novel view y modelado de escena 4D.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconstruccion 4D de video existente: dado un clip, UGG anade profundidad y poses de camara por fotograma, lo que permite obtener una representacion 4D de la escena para investigacion en vision por computador sin pipeline separado de depth y SLAM.
- Sintesis de novel view: con una imagen y una trayectoria de camara, genera video y profundidad desde puntos de vista nuevos, util para realidad aumentada, previsualizacion y generacion de datos sinteticos.
- Generacion de video condicionada por camara: a partir de una trayectoria (y opcionalmente un prompt) produce video y profundidad, adecuado para prototipado de planos con control de camara en preproduccion.
- Interpolacion entre fotogramas clave: con primer y ultimo fotograma mas trayectoria, genera el video intermedio y su profundidad, util para completar animaciones o generar transiciones con geometria coherente.
- Generacion texto a 4D: a partir de un prompt genera video, profundidad y camaras, lo que sirve para crear escenas sinteticas con geometria asociada para entrenamiento de modelos de vision.
- World models para investigacion en robotica y simulacion: la salida conjunta de RGB, profundidad y camara permite construir representaciones de escena 4D que alimenten entornos simulados o estudios de percepcion.
- Generacion de datasets de profundidad y pose: usar profundidad como entrada para generar video y camaras, invirtiendo el flujo habitual y produciendo pares de datos etiquetados geometricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que la inferencia requiere una GPU de 80 GB (p. ej. A100 80 GB o H100 80 GB). No se dispone de estimaciones para cuantizaciones inferiores.
- GPU recomendadas: A100 80 GB, H100 80 GB. No hay datos sobre ejecucion en GPU de consumo.
- Cabe en GPU de consumo: no disponible; con 12.6B parametros en bf16 y los componentes base, no se espera que quepa en GPUs de consumo sin cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: el codigo oficial (`infer.py` y la API Python `ugg`) esta pensado para PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Resolucion de salida fija: 288×384; longitud de clip condicionada a `num_frames % 4 == 2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGG | 12.6B (MoE, 3 expertos) | Clip de video, imagen, trayectoria, texto o profundidad | RGB + profundidad + camaras | MIT (pesos); base Wan2.2 con su licencia | Hugging Face y GitHub |
| Wan2.2-TI2V-5B | 5B (modelo base) | Texto e imagen | Video RGB | Licencia de Wan-AI | Hugging Face |
| Modelos especializados de depth/pose (p. ej. pipelines separados) | Variable | Video o imagen | Profundidad o pose por separado | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre UGG y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que las salidas pueden contener geometria inexacta o contenido sintetico; no debe usarse en aplicaciones criticas para la seguridad sin validacion independiente.
- Riesgo de alucinacion geometrica: profundidad y poses de camara generadas pueden ser inconsistentes con la escena real.
- Resolucion de salida fija y baja (288×384), lo que limita su uso en produccion de alta calidad sin postproceso.
- Restriccion de longitud de clip (`num_frames % 4 == 2`), que condiciona la integracion en pipelines con clips arbitrarios.
- Requiere una GPU de 80 GB para inferencia, lo que limita su despliegue a entornos de investigacion con hardware dedicado.
- Los pesos UGG son MIT, pero los componentes base de Wan2.2 se rigen por la licencia de Wan-AI; es necesario revisar ambas para uso comercial.
- No hay informacion sobre sesgos, cobertura idiomatica ni comportamiento multilingue.
- Uso previsto exclusivamente de investigacion en generacion de video y comprension de escena 4D; el autor pide divulgar el contenido generado y evitar usos enganosos o invasivos de la privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amanim71/UGG
- Paper (arXiv): https://huggingface.co/papers/2611.14440
- Project page: https://ugg-model.github.io/
- Codigo y receta de entrenamiento: https://github.com/amanikiruga/UGG
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
