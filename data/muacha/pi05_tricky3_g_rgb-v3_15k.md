# muacha/pi05_tricky3_G_rgb-v3_15k

## Resumen
`muacha/pi05_tricky3_G_rgb-v3_15k` es un checkpoint de investigacion derivado de `pi05_base`, un modelo de politica visuomotora (vision-language-action) para robotica. Lo publica el usuario `muacha` como parte de la tesis PolarBench, centrada en la simulacion del simulador LIBERO. El modelo ha sido afinado durante 15.000 actualizaciones sobre la condicion G ("glass"), en la que los objetos se renderizan como vidrio transparente con un path tracer espectral de polarizacion propio.

La entrada del modelo es unicamente la imagen RGB de la camara frontal (sin camara de muneca) junto con el estado del robot, lo que lo convierte en una variante deliberadamente limitada para estudiar el efecto de la informacion visual. Es el punto intermedio de una ejecucion RGB que continua hasta las 30.000 actualizaciones y sirve como checkpoint inicial del modelo RGB+Pol, que anyade 15.000 actualizaciones mas con una rama de polarizacion.

Su relevancia es metodologica mas que de producto: documenta ablaciones controladas (renderer propio, demos propias, una sola camara) en un escenario de percepcion dificil como es el vidrio transparente. El autor advierte explicitamente de que sus cifras no son comparables con los resultados publicados de LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (`pi05_base`), politica visuomotora para robotica; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en Orbax) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (`params/`), tal como los escribe openpi; normalizacion en `assets/norm_stats.json` |

## Arquitectura y entrenamiento
El modelo parte de `pi05_base` y se afina con la receta `rgb-v3` del codigo privado `polar-pi05` para el dominio LIBERO. El entrenamiento se ejecuto con semilla 42, 4 GPU, FSDP con grado 4 y acumulacion de gradientes de 4, durante 15.000 actualizaciones.

Los datos de entrenamiento son 2.000 demostraciones generadas en el simulador LIBERO (50 por tarea, 40 tareas), con objetos colocados de forma aleatoria y renderizados mediante un path tracer espectral de polarizacion propio. La condicion G corresponde a objetos renderizados como vidrio transparente. La politica consume solo RGB de la camara frontal y el estado del robot. No se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Politica visuomotora en simulacion LIBERO: genera acciones de control a partir de imagen RGB frontal y estado del robot.
- Ejecucion de tareas manipulativas bajo la condicion "glass" (objetos transparentes).
- Carga e inferencia dentro del ecosistema `openpi` (libreria declarada en la model card).
- Uso como checkpoint inicial para el modelo RGB+Pol con rama de polarizacion.
- No hay informacion sobre soporte de tool calling, agentes, modo de razonamiento, vision de proposito general, audio ni capacidades multilingues.

## Casos de uso
- Estudio de percepcion de objetos transparentes: el checkpoint permite evaluar una politica entrenada exclusivamente con RGB frontal en LIBERO bajo renderizado de vidrio, sirviendo de linea base frente a variantes con polarizacion.
- Ablacion de camaras: al usar solo la camara frontal, permite medir la perdida de rendimiento respecto a configuraciones con camara de muneca en tareas de sujecion y colocacion.
- Reproduccion experimental en simulacion: con 2.000 demos y una receta fija (`rgb-v3`, semilla 42, FSDP 4, grad acumulado 4), el checkpoint documenta un punto reproducible de la curva de entrenamiento a 15k actualizaciones.
- Punto de partida de fine-tuning continuado: es el checkpoint inicial declarado del modelo RGB+Pol, util para quienes quieran reanudar el entrenamiento con la rama de polarizacion.
- Investigacion sobre renderizacion fisica en robotica: compara politicas entrenadas con un path tracer espectral frente a renderizado estandar para cuantificar el impacto del modelo de imagen.
- Docencia y validacion de pipelines `openpi`: sirve para verificar el flujo completo de carga de pesos Orbax y `norm_stats.json` en inferencia simulada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que las cifras de este checkpoint no son comparables con los resultados publicados de LIBERO, al emplear demostraciones propias, renderer propio y una sola camara.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (tamano exacto del modelo no publicado; el repositorio ocupa 12,4 GB, lo que incluye pesos en Orbax y estadisticas de normalizacion).
- GPU recomendadas: no disponible como recomendacion del autor; el entrenamiento se hizo con 4 GPU y FSDP grado 4.
- Cabida en GPU de consumo: no disponible; sin datos de parametros ni cuantizaciones no puede determinarse.
- Opciones de despliegue: libreria `openpi` (carga de pesos Orbax); soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.
- Tamano en disco: 12,4 GB de repositorio.

## Comparativa con modelos similares

| Modelo | Base | Camaras | Condicion visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `muacha/pi05_tricky3_G_rgb-v3_15k` | pi05_base | RGB frontal | Vidrio (render propio) | Apache 2.0 | HF, 0 descargas |
| Modelo RGB+Pol del mismo proyecto | pi05_base | RGB frontal + polarizacion | Vidrio (render propio) | no disponible | Referenciado en la model card, sin enlace |
| `pi05_base` (openpi) | - | Multiples segun configuracion | Estandar LIBERO | no disponible | Ecosistema openpi |

No se han encontrado en la informacion proporcionada comparativas numericas con otros modelos de la misma categoria.

## Limitaciones y advertencias
- Checkpoint de investigacion sin ajuste fino final; el autor lo describe como un punto intermedio (15.000 de 30.000 actualizaciones).
- Entrenado con demostraciones generadas por el propio autor y un renderer de polarizacion propio; no es comparable con resultados publicados de LIBERO.
- Entrada limitada a RGB de la camara frontal y estado del robot; sin camara de muneca, lo que restringe tareas que requieren precision local.
- Dominio restringido a simulacion LIBERO en la condicion "glass"; no hay evidencia de transferencia a robot real.
- Riesgo de sobreajuste al renderer y a las 40 tareas del conjunto generado.
- No hay datos de sesgos, idiomas ni comportamiento fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint sin evaluar el uso en produccion no esta recomendado y no existe informacion sobre su rendimiento fiable.
- Descargas y likes a 0: sin validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/muacha/pi05_tricky3_G_rgb-v3_15k
- Model card del autor: https://huggingface.co/muacha/pi05_tricky3_G_rgb-v3_15k (README en el mismo repositorio)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
