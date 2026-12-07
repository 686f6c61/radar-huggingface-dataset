# 20eddibae/CLEST-TCRdist

## Resumen

CLEST-TCRdist es un codificador de receptores de células T (TCR) de cadena αβ emparejada desarrollado por el usuario 20eddibae. El modelo transforma un TCR en un vector de 128 dimensiones en el que receptores que reconocen el mismo péptido quedan próximos entre sí, de modo que la recuperación y el agrupamiento de grupos de especificidad se reducen a una búsqueda de vecinos más cercanos. El modelo lee únicamente el receptor, nunca el epítopo.

El nombre proviene de "Contrastive LEarning with Soft Targets from TCRdist" y el checkpoint concreto es `SCEPTR6L_AC_soft_800k_20ep_bs1024`. Se apoya en la librería `sceptr` (versión 1.2.0) y expone la misma API que los modelos SCEPTR, por lo que cualquier código escrito contra esa interfaz funciona sin cambios. El repositorio ocupa 0.0 GB y la descarga del checkpoint ronda los 5 MB.

Es relevante porque aborda un problema clásico en inmunología computacional: predecir la especificidad de un TCR sin conocer el epítopo. Frente a métodos basados en distancia como TCRdist o GIANA, el modelo aprende una representación continua que permite recuperación few-shot, agrupamiento y comparación a escala de repertorio, con una licencia MIT que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de proteínas basado en transformer (familia SCEPTR), con entrenamiento contrastivo y objetivos suaves derivados de TCRdist |
| Parametros totales | no disponible (checkpoint de ~5 MB, tamaño de parámetros no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada estructurada por regiones CDR, no secuencia lineal arbitraria) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de secuencias de aminoácidos de TCR) |
| Licencia | MIT |
| Formato de pesos | no disponible (cargado mediante la librería `sceptr`; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un codificador de TCR de cadena αβ emparejada que procesa las regiones variables y las uniones CDR3 en formato IMGT (TRAV, CDR3A, TRAJ, TRBV, CDR3B, TRBJ). Genera un vector de 128 dimensiones por receptor. La arquitectura subyacente pertenece a la familia SCEPTR, un codificador de proteínas tipo transformer, y el objeto devuelto es un `sceptr.model.Sceptr`, lo que garantiza compatibilidad con la API existente.

El entrenamiento emplea aprendizaje contrastivo con objetivos suaves ("soft targets") derivados de TCRdist, de ahí el nombre CLEST-TCRdist. El checkpoint corresponde a la configuración `SCEPTR6L_AC_soft_800k_20ep_bs1024`, es decir, 800k pasos, 20 épocas y batch size de 1024. Durante el preentrenamiento se descartaron cadenas completas de forma aleatoria, lo que permite que el modelo acepte entrada de cadena única (beta) sin necesidad de un segundo checkpoint. La innovación principal es el uso de etiquetas suaves procedentes de TCRdist como objetivo contrastivo, comparado contra un control autocontrastivo emparejado.

## Capacidades

- Generación de representaciones vectoriales de TCR: produce vectores de 128 dimensiones a partir de un receptor αβ emparejado o de cadena beta única.
- Recuperación few-shot: dado un conjunto de semillas (binders conocidos de un epítopo), ordena un repertorio por proximidad al epítopo.
- Agrupamiento de especificidad: agrupa TCR mediante componentes conexas con radio calibrado, al estilo de GIANA y TCRdist.
- Cálculo de matrices de distancia: `calc_cdist_matrix` devuelve una matriz N×N de distancias entre receptores.
- Entrada de cadena única: acepta modo beta-only (`chain="beta"` / `--chain beta`) con los mismos pesos.
- Entrada parcial: una cadena o gen ausente puede dejarse vacío; se acepta entrada de cadena única.
- Compatibilidad de API: cualquier código escrito contra `sceptr.model.Sceptr` funciona sin cambios.
- Interfaz de línea de comandos: módulos `clest_tcrdist.retrieve` y `clest_tcrdist.cluster` para recuperación y agrupamiento desde shell.
- No soporta tool calling, agentes, visión ni audio; es un extractor de características de proteínas.

## Casos de uso

- Recuperación de especificidad en repertorios: dado un conjunto de binders conocidos de un epítopo, ordenar un repertorio de TCR de paciente mediante `retrieve` y priorizar candidatos para validación experimental. El modelo es adecuado porque la distancia en el espacio de 128 dimensiones aproxima la similitud de especificidad.
- Agrupamiento de clonotipos por especificidad: ejecutar `cluster` sobre un repertorio para agrupar TCR que probablemente reconocen el mismo antígeno, con control del compromiso pureza-retención mediante `--threshold` o `--sweep`.
- Análisis de repertorios bulk TCRβ: usar el modo `--chain beta` para procesar datos de secuenciación de repertorio en los que solo se dispone de la cadena beta, comparando de forma justa contra métodos beta-only como GIANA o TCRdist.
- Filtrado previo a experimentos de tetrámero: reducir el espacio de candidatos antes de ensayos de unión, empleando la recuperación few-shot para priorizar los TCR con mayor puntuación.
- Estudio de reactividad cruzada: calcular matrices de distancia entre TCR de distintos epítopos para identificar grupos próximos que sugieran reconocimiento compartido.
- Integración en pipelines de inmunología computacional: al ser compatible con la API de SCEPTR y distribuirse con licencia MIT, puede incorporarse a flujos existentes de análisis de TCR sin reescritura.
- Comparación metodológica: usar el modelo como referencia en estudios que comparen métodos de agrupamiento de TCR a retención igualada, dado que su radio se calibra a partir de los datos.

## Benchmarks y rendimiento

Recuperación few-shot sobre el backtest VDJdb de seis epítopos del artículo de SCEPTR, 100 remuestreos del conjunto de referencia, AUROC medio sobre epítopos con puntuación de vecino más cercano:

| TCR de referencia | CLEST-TCRdist | TCRdist | SCEPTR (publicado) | CDR3 Levenshtein |
|---|---|---|---|---|
| 1 | 0.701 | 0.684 | 0.643 | 0.621 |
| 10 | 0.765 | 0.756 | 0.710 | 0.687 |
| 50 | 0.794 | 0.779 | 0.737 | 0.699 |
| 200 | 0.814 | 0.802 | 0.754 | 0.708 |

Backtest beta-only sobre seis epítopos de VDJdb (AUROC@50): CLEST-TCRdist 0.843 emparejado y 0.706 beta-only, frente a GIANA 0.679, iSMART 0.687 y TCRdist restringido a beta 0.668. El control autocontrastivo simple puntúa 0.732 en modo beta-only.

El autor advierte que estas ponderaciones corresponden a una única ejecución de entrenamiento, no a una media. Cinco réplicas con semilla de la misma configuración promedian 0.7750 ± 0.0076 con vecino más cercano y 0.8104 ± 0.0053 con distancia media, frente a 0.7945 y 0.8423 de este checkpoint, que queda por encima de las cinco réplicas en todas las celdas. El objetivo de etiquetas suaves aporta +0.039 AUROC@50 con vecino más cercano sobre el control autocontrastivo emparejado (p = 0.043) y +0.048 con promediado (p = 0.119). El modelo no supera de forma fiable a TCRdist: el margen no sobrevive a dos controles (reselección de hiperparámetros en epítopos retenidos, ~0.013, y la regla de lectura propia de TCRdist).

## Requisitos de hardware

- VRAM estimada: muy baja; el checkpoint ronda los 5 MB, por lo que la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU moderna (RTX 3060 o superior) acelera el cálculo, pero el modelo es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y en CPU.
- Opciones de despliegue: la librería `sceptr` (versión 1.2.0 instalada con `--no-deps`) y el paquete `clest_tcrdist` desde el repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto | AUROC@50 (1 ref) | AUROC@50 (50 ref) | Licencia |
|---|---|---|---|---|---|---|
| CLEST-TCRdist | Codificador contrastivo con etiquetas suaves de TCRdist | Vector 128 dim | no disponible | 0.701 | 0.794 | MIT |
| SCEPTR (publicado) | Codificador SCEPTR | Vector | no disponible | 0.643 | 0.737 | no disponible |
| TCRdist | Distancia basada en motivos CDR | Distancia | no aplica | 0.684 | 0.779 | no disponible |
| GIANA | Agrupamiento por distancia | Distancia | no aplica | no disponible | no disponible (0.679 beta-only) | no disponible |
| iSMART | Método de agrupamiento | Distancia | no aplica | no disponible | no disponible (0.687 beta-only) | no disponible |

## Limitaciones y advertencias

- Las ponderaciones son una única ejecución de entrenamiento, no una media de réplicas; el autor recomienda tratar las medias de las réplicas como lo que produce la receta y este checkpoint como una extracción afortunada.
- No supera de forma fiable a TCRdist; el margen de la tabla no sobrevive a la reselección de hiperparámetros ni a la regla de lectura propia de TCRdist.
- En modo beta-only, la ventaja del objetivo de etiquetas suaves no se mantiene: el control autocontrastivo puntúa 0.732 frente a 0.706 del modelo, probablemente porque el profesor TCRdist se calcula sobre los seis bucles CDR. Para trabajo beta-only deben tratarse como comparables.
- El modelo lee solo el receptor y nunca el epítopo; no predice la unión a un antígeno desconocido sin semillas de referencia.
- El agrupamiento depende de un radio calibrado; las comparaciones entre métodos deben hacerse a retención igualada, nunca a radio igualado.
- La pureza del agrupamiento cae con la retención: en 120 TCR de cuatro epítopos, pureza 1.00 hasta el 20 % de retención, 0.88 al 30 % y 0.74 al 40 %.
- La instalación requiere `sceptr==1.2.0` con `--no-deps` porque su metadata exige numpy 2 mientras tcrdist3 necesita 1.26.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación en el sentido de modelos generativos; el modelo no genera texto.
- Licencia MIT, sin restricciones documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/20eddibae/CLEST-TCRdist
- Repositorio del paquete: https://github.com/20eddibae/CLEST-TCRDist
- Librería SCEPTR (dependencia): https://github.com/20eddibae/CLEST-TCRDist (instalación vía `pip install --no-deps sceptr==1.2.0`)
