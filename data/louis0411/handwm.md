# Louis0411/HandWM

## Resumen

HandWM es un conjunto de checkpoints para modelos de observacion de un modelo del mundo de video interactivo con dinamica explicita de mano y objeto, descrito en el articulo "HandWM: Interactive Video World Models with Explicit Hand-Object Dynamics" de Chan Yan Ki, Wenzhao Zheng, Zhenyan Zhu, Yu Zheng, Yunpeng Zhang, Yi Wu, Lei Chen y Jiwen Lu. Lo publica el usuario Louis0411 en Hugging Face y se distribuye como pesos en formato safetensors para la libreria diffusers.

El modelo parte del backbone CogVideoX-5B-I2V de zai-org, cuyos pesos permanecen congelados durante el entrenamiento. Unicamente se entrena una rama de control, por lo que los cinco directorios publicados comparten los dos primeros shards y difieren en los pesos de la rama de control tras 8.000 pasos de entrenamiento. El resultado se orienta a la generacion de video imagen-a-video condicionada por la interaccion entre mano y objeto, con evaluacion sobre los conjuntos DexYCB y OakInk2.

La relevancia es metodologica: los checkpoints permiten reproducir las variantes comparadas en las tablas 1, 2 y 3 del articulo (bidireccional frente a unidireccional, y con o sin enmascarado de la puerta de control), con metricas FVD y MPJPE publicadas para cada configuracion. El repositorio tiene 34,6 GB y ningun registro de descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video derivado de CogVideoX-5b-I2V con rama de control entrenada sobre backbone congelado |
| Parametros totales | 5.000 millones (backbone CogVideoX-5B-I2V; parametros de la rama de control no disponibles) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CogVideoX License (otra licencia con nombre, no OSI) |
| Formato de pesos | safetensors; carga mediante codigo de HandWM, no como pipeline estandar de diffusers |

## Arquitectura y entrenamiento

HandWM reutiliza el backbone de difusion de video CogVideoX-5B-I2V (VAE, codificador de texto y planificador incluidos) y anade una rama de control que se entrena mientras el backbone permanece congelado. Los cinco checkpoints publicados corresponden a 8.000 pasos de entrenamiento y se distinguen por la configuracion de la rama de control: variantes bidireccionales y unidireccionales, con y sin enmascarado de la puerta de control ("maskgate"). Como el backbone no se actualiza, los dos primeros shards son identicos en los cinco directorios.

El entrenamiento se realiza sobre datos de interaccion mano-objeto de DexYCB (modelo principal y comparativas de la tabla 3) y OakInk2 (tabla 2). No se detalla en la informacion disponible el numero de tokens o fotogramas de entrenamiento, la composicion exacta del conjunto de datos, ni si se empleo RLHF o DPO. La evaluacion publicada usa dos metricas: FVD (Fréchet Video Distance) y MPJPE (error de posicion articular medio, en milimetros).

## Capacidades

- Generacion de video imagen-a-video condicionada por interacciones explicitas entre mano y objeto, tarea etiquetada como `image-to-video`.
- Modelado explicito de dinamica mano-objeto en calidad de "world model", segun la etiqueta `hand-object-interaction` y `world-model`.
- Operacion correcta con instrucciones en ingles (unico idioma declarado).
- Reproduccion de cinco configuraciones experimentales distintas (bidireccional, unidireccional, con y sin enmascarado de puerta de control, y la variante especifica entrenada sobre OakInk2).
- No se dispone de informacion sobre soporte de tool calling, funcion calling, comportamiento de agente o razonamiento multietapa; estos checkpoints son modelos de difusion de video, no modelos de lenguaje conversacionales.

## Casos de uso

- Reproduccion de resultados academicos: cargar cada directorio en `handwm/exps/<carpeta>/checkpoint-8000/transformer/` y verificar las metricas FVD y MPJPE publicadas en las tablas 1, 2 y 3 del articulo, utilizando FVD 16,9 y MPJPE 21,5 mm como referencia para el modelo principal en DexYCB.
- Investigacion en dinamica de mano y objeto: utilizar la variante con mejor FVD (16,9) para generar videos que mantengan coherencia de contacto y trayectorias de mano en objetos manipulados, comparando con la variante one-way masked (FVD 17,1) en estudios ablativos.
- Estudio de puertas de control: la comparativa entre `nomaskgate_orig` (FVD 103 y MPJPE 23,5) y el modelo principal (FVD 16,9) sirve para analizar el efecto del enmascarado sobre la calidad visual frente al error de pose.
- Generalizacion entre conjuntos de datos: la variante entrenada sobre OakInk2 (FVD 31,9 y MPJPE 19,3 mm) permite evaluar la transferibilidad del enfoque a un corpus distinto de interacciones mano-objeto.
- Generacion de datos sinteticos para vision por computador: los videos condicionados por intervencion de mano pueden emplearse como refuerzo en el entrenamiento de detectores o estimadores de pose, siempre que las condiciones de la licencia CogVideoX y las de DexYCB y OakInk2 lo permitan.
- Integracion en pipelines de investigacion con diffusers y pesetas safetensors: los pesos se verifican con `sha256sum -c SHA256SUMS` y se combinan con el VAE, codificador de texto y planificador de CogVideoX-5B-I2V para levantar inferencia reproducible.

## Benchmarks y rendimiento

| Directorio | Conjunto | FVD ↓ | MPJPE ↓ (mm) | Referencia en el articulo |
|---|---|---|---|---|
| `20260915_160126_dexycb_correspondence_orig` | DexYCB | 16,9 | 21,5 | Tablas 1 y 3, modelo principal |
| `20260915_160128_dexycb_correspondence_oneway_orig` | DexYCB | 98,2 | 29,0 | Tabla 3, unidireccional completa |
| `20261013_165246_dexycb_correspondence_nomaskgate_orig` | DexYCB | 103 | 23,5 | Tabla 3, bidireccional completa |
| `20261013_165258_dexycb_correspondence_oneway_masked_orig` | DexYCB | 17,1 | 27,2 | Tabla 3, unidireccional enmascarada |
| `20261026_105320_oakink2_correspondence` | OakInk2 | 31,9 | 19,3 | Tabla 2, HandWM sobre OakInk2 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K ni otras tareas) porque el modelo es de generacion de video. No consta comparativa numerica frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,6 GB y el backbone es CogVideoX-5B-I2V de 5.000 millones de parametros; no consta una medicion oficial de VRAM en la informacion disponible.
- GPU recomendadas: se espera una GPU de centro de datos (A100 o H100) por el tamano del backbone y del video generado; el dato no esta confirmado en la model card.
- Encaje en GPU de consumo: no disponible; no se documenta ejecucion en tarjetas como RTX 4090.
- Opciones de despliegue: los checkpoints no se cargan como pipeline estandar de diffusers; requieren el codigo de HandWM y los componentes de CogVideoX-5B-I2V (VAE, codificador de texto y planificador). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HandWM (estos checkpoints) | 5.000 millones de backbone congelado | No disponible | FVD 16,9 y MPJPE 21,5 mm en DexYCB; FVD 31,9 y MPJPE 19,3 mm en OakInk2 | CogVideoX License | Hugging Face, 34,6 GB, 0 descargas |
| CogVideoX-5B-I2V (base) | 5.000 millones | No disponible | No disponible en esta ficha | CogVideoX License | Hugging Face (zai-org/CogVideoX-5b-I2V) |
| Otras alternativas de generacion imagen-a-video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada para comparar con modelos equivalentes de mundo interactivo o de generacion de video condicionada por mano.

## Limitaciones y advertencias

- Los checkpoints no son un pipeline de diffusers autocontenido: requieren el codigo de HandWM; cargarlos como pipeline estandar no funciona.
- Todos los idiomas declarados se reducen a ingles; no consta soporte multilingue.
- Los cinco directorios contienen los mismos dos primeros shards; copiar los cinco completos ocupa 34,6 GB, aunque en disco pueden deduplicarse.
- La licencia CogVideoX ("other") impone condiciones especificas distintas de una licencia OSI; los conjuntos DexYCB y OakInk2 tienen ademas sus propios terminos de uso, lo que afecta a cualquier reproduccion o publicacion de resultados derivados.
- Las metricas de la tabla de checkpoints corresponden a evaluaciones propias del articulo; no hay validacion independiente publicada en la informacion disponible.
- El repositorio no registra descargas ni valoraciones y el autor es un usuario individual, por lo que no hay garantia de mantenimiento del codigo otorgado u original.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni comportamiento fuera de los conjuntos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Louis0411/HandWM
- Modelo base: https://huggingface.co/zai-org/CogVideoX-5b-I2V
- Licencia CogVideoX: https://huggingface.co/zai-org/CogVideoX-5b-I2V/blob/main/LICENSE
- Articulo citado: "HandWM: Interactive Video World Models with Explicit Hand-Object Dynamics", Chan Yan Ki, Wenzhao Zheng, Zhenyan Zhu, Yu Zheng, Yunpeng Zhang, Yi Wu, Lei Chen y Jiwen Lu (referencia sin enlace en la informacion disponible)
- Repositorio de codigo de HandWM: mencionado en la model card, URL no disponible
