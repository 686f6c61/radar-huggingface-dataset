# larsbackup/wam_ext_wm

## Resumen

`larsbackup/wam_ext_wm` no es un modelo entrenado, sino un repositorio de artefactos de investigación del proyecto "wam" sobre el sesgo de supervivencia en los world models aplicados a conducción autónoma. El autor parte de la hipótesis de que los modelos generativos de vídeo entrenados mayoritariamente con conducción segura rara vez predicen una colisión; para medirlo, ha ejecutado siete world models públicos sobre ventanas de vídeos reales de accidentes del dataset MM-AU (CAP-DATA y DADA-2000) y ha publicado las futures generadas, los latentes y las especificaciones de cada ventana.

El repositorio contiene 893.603 archivos (156,7 GB empaquetados en 45 tar de unos 4,5 GiB) con las continuaciones generadas por Vista, GEM, ReSim, Terra, Epona, DrivingWorld y Cosmos3, además de los latentes de sus codificadores y los resultados de un ajuste fino de Vista y ReSim. No se distribuyen los fotogramas originales de MM-AU ni los pesos de los modelos de terceros, que deben obtenerse por separado.

Es relevante ahora porque ofrece un banco de pruebas reproducible y a gran escala para auditar la fiabilidad de los world models en escenarios de riesgo, un aspecto crítico para cualquier sistema de conducción autónoma que dependa de la predicción del entorno. La licencia es "other" con términos CC BY-NC 4.0 heredados de MM-AU, lo que restringe el uso a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de artefactos; los modelos subyacentes son world models de vídeo de terceros: Vista, GEM, ReSim, Terra, Epona, DrivingWorld, Cosmos3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de contexto definidas por fichero de especificaciones; futuros generados de 0,5 a 3 s tras el último fotograma de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos CC BY-NC 4.0 heredados de MM-AU; solo investigación no comercial) |
| Formato de pesos | no disponible (artefactos en `.jpg`, `.npy`, `.npz`, `.mp4`, `.jsonl`, `.tsv.gz`, empaquetados en tar) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: este repositorio no contiene pesos ni código de entrenamiento, sino las salidas de inferencia de siete world models públicos sobre ventanas de vídeo de accidentes. Cada modelo recibió los fotogramas pasados de una ventana de MM-AU y se le pidió continuarla bajo distintas condiciones de acción del ego: velocidad constante (`*_constant`), acción ejecutada (`*_executed`), frenado (`*_brake`), reconstrucción del futuro real a través del tokenizador o autoencoder del modelo (`*_recon`) y codificación del contexto (`*_context`).

El repositorio incluye además los latentes de los codificadores propios de cada modelo (ficheros `.npz` por ventana) sobre ventanas de test, entrenamiento y validación, así como los resultados de un ajuste fino de Vista (`e6c_*`) y ReSim (`e6r_*`) sobre los mismos conjuntos. Los futuros generados se almacenan como fotogramas `g05.jpg` a `g30.jpg`, correspondientes a 0,5–3 s después del último fotograma de contexto. Los identificadores de ventana siguen el patrón `CAP_<categoria>_<video>@<frame>` y `DADA_<categoria>_<video>@<frame>`.

## Capacidades

- Generación de vídeo futuro condicionada a contexto: los modelos subyacentes producen continuaciones de 0,5 a 3 s a partir de fotogramas pasados.
- Condicionamiento por acción del ego: soporta velocidad constante, acción ejecutada y frenado.
- Reconstrucción mediante tokenizador/autoencoder: permite comparar el futuro real reconstruido frente al generado.
- Extracción de latentes: los `.npz` permiten análisis cuantitativos del espacio latente de cada modelo.
- Evaluación comparativa entre siete world models bajo un protocolo común.
- Diagnósticos de acción para Cosmos3 y Terra (giros, parada, desplazamiento lateral).
- Verificación de robustez de DrivingWorld con contexto nativo frente a contexto repetido.
- No incluye tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Auditoría de sesgo de supervivencia: comparar las continuaciones de siete world models sobre los mismos vídeos de accidentes para cuantificar con qué frecuencia predicen una colisión frente a una trayectoria segura.
- Investigación en seguridad de conducción autónoma: usar las ventanas de MM-AU y las futures generadas como banco de pruebas para estudiar la fiabilidad de los modelos predictivos en escenarios de riesgo real.
- Evaluación de codificadores latentes: analizar los `.npz` de contexto, futuro reconstruido y futuro generado para medir la coherencia del espacio latente entre modelos.
- Estudio de condicionamiento por acción: comparar las salidas bajo `*_constant`, `*_executed` y `*_brake` para determinar si el modelo responde de forma consistente a la acción del ego.
- Reproducción de experimentos: el `manifest.tsv.gz` y `SHA256SUMS.txt` permiten verificar la integridad de los artefactos y reproducir los análisis del proyecto.
- Análisis de ajuste fino: los conjuntos `e6c_*` y `e6r_*` permiten evaluar si el fine-tuning de Vista y ReSim mejora la predicción de accidentes.
- Docencia y divulgación: material listo para ilustrar las limitaciones de los world models en escenarios de riesgo sin necesidad de reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene los artefactos necesarios para calcular métricas, pero la model card no incluye tablas de resultados numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos; depende del modelo de terceros que se ejecute).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible para los world models; para consumir los artefactos basta con `hf download` y `tar -xf` (sin GPU).
- Latencia y throughput: no disponible.
- Espacio en disco: unos 157 GB para el repositorio completo; se recomienda descargar y descomprimir por carpetas.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo comparable a otros world models, sino un conjunto de artefactos de evaluación. Los modelos subyacentes (Vista, GEM, ReSim, Terra, Epona, DrivingWorld, Cosmos3) son de terceros y no se distribuyen aquí.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: no contiene pesos ni código; solo salidas generadas y latentes.
- Licencia "other" con términos CC BY-NC 4.0: uso restringido a investigación no comercial; los outputs heredan las condiciones de MM-AU.
- Los fotogramas originales de MM-AU no se incluyen; deben descargarse del dataset público `JeffreyChou/MM-AU` y ajustar las rutas absolutas del servidor antiguo que aparecen en algunos ficheros de especificaciones y JSON.
- Los modelos de terceros que produjeron las salidas tienen sus propias licencias y no se incluyen.
- Riesgo de sesgo: el propio proyecto mide el sesgo de supervivencia de los world models; las salidas no deben interpretarse como predicciones fiables de seguridad.
- Riesgo de alucinación visual: las futures generadas pueden contener artefactos o trayectorias plausibles pero incorrectas.
- Cobertura limitada a las ventanas de MM-AU (CAP-DATA y DADA-2000) y a las condiciones definidas en `specs/`.
- Se han excluido ficheros de log, marcadores de finalización y el vídeo de demostración de DrivingWorld.
- Los ficheros de especificaciones y algunos JSON contienen rutas absolutas del servidor antiguo; hay que reemplazar el prefijo antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/wam_ext_wm
- Repositorio de salidas adicionales: https://huggingface.co/larsbackup/wam_extra_outputs
- Repositorio de pesos entrenados: https://huggingface.co/larsbackup/wam_weights
- Dataset MM-AU: https://huggingface.co/datasets/JeffreyChou/MM-AU
