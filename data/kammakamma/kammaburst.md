# kammakamma/KammaBurst

## Resumen

KammaBurst (`KAMMA-FRB-01`) es un clasificador tabular desarrollado por KammaKamma que distingue, a partir de los parámetros observados de un estallido de radio rápido (FRB), si el evento procede de una fuente repetidora o de una fuente aparentemente no repetidora. Está entrenado sobre el segundo catálogo de CHIME/FRB (4.539 estallidos, de los cuales 981 provienen de 83 fuentes repetidoras) y se distribuye como un conjunto promediado de ensembles de árboles con gradient boosting, algunos de ellos entrenados sobre copias con entradas ausentes o ruidosas para mejorar la robustez.

No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto de inferencia tabular que se ejecuta en CPU, sin ficheros pickle, y que devuelve una puntuación de probabilidad por evento. Su relevancia radica en que aplica clasificación supervisada a un problema abierto de astrofísica de radio, con métricas de validación cruzada agrupadas por fuente para evitar fuga de información entre estallidos de la misma fuente.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia CC BY 4.0 para pesos y textos, con código MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble promediado de árboles con gradient boosting (modelos tabulares) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada tabular de 14 columnas) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | no disponible (carga mediante `snapshot_download` y el módulo `kamma_models`, sin ficheros pickle) |

## Arquitectura y entrenamiento

El modelo es un promedio de varios ensembles de árboles con gradient boosting entrenados de forma independiente, incluyendo variantes entrenadas sobre copias de los datos con valores ausentes y con ruido añadido. La entrada es un vector de 14 características tomadas del catálogo CHIME/FRB: `width_fitb`, `bc_width`, `scat_time`, `high_freq`, `low_freq`, `peak_freq`, `sp_idx`, `sp_run`, `n_sub_bursts`, `bonsai_snr`, `fluence`, `flux`, `dm_exc_ne2001` y `gb`, en unidades de segundos, MHz, Jy ms, Jy, pc/cm³ y grados según el campo.

El conjunto de entrenamiento son 4.539 estallidos del segundo catálogo CHIME/FRB, 981 de ellos procedentes de 83 fuentes repetidoras. Las cifras publicadas provienen de validación cruzada agrupada por fuente, con todos los pasos de entrenamiento dentro de cada pliegue; el fichero publicado se reentrenó después con todos los objetos. No se documentan número de tokens, composición de dataset más allá del catálogo citado, ni fases de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación binaria tabular de estallidos de radio rápido: distingue estallidos compatibles con fuentes repetidoras frente a no repetidoras.
- Robustez ante entradas parcialmente ausentes o con ruido, gracias al promedio de ensembles entrenados sobre copias degradadas de los datos.
- Inferencia en CPU con dependencias mínimas: `numpy` y `huggingface_hub`.
- API de predicción por lotes: `m.predict([...])` acepta una lista de diccionarios con las columnas del catálogo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni multimodalidad.
- Capacidad multilingüe: no disponible; la documentación y las etiquetas están en inglés.

## Casos de uso

- Priorización de seguimiento observacional: dado un lote de estallidos nuevos caracterizados con parámetros del catálogo CHIME/FRB, el modelo asigna una probabilidad de repetidor que permite ordenar los candidatos y decidir a qué fuentes dedicar tiempo de telescopio.
- Triaje en pipelines de radioastronomía: integrado como paso de clasificación tras la extracción de parámetros (`width_fitb`, `fluence`, `dm_exc_ne2001`, etc.), filtra eventos antes de un análisis más costoso.
- Estudio estadístico de poblaciones de FRB: la salida del modelo permite estimar la fracción de estallidos compatibles con repetidores en una muestra, con la advertencia de que las fuentes muy activas dominan el recuento.
- Validación de catálogos: aplicar el modelo a catálogos existentes para detectar posibles repetidores no identificados previamente y orientar campañas de confirmación.
- Análisis de sensibilidad a datos incompletos: las variantes entrenadas con entradas ausentes o ruidosas permiten evaluar cómo degrada la clasificación cuando faltan columnas o la relación señal-ruido es baja.
- Docencia y reproducción metodológica: ejemplo reproducible de validación cruzada agrupada por fuente en clasificación astronómica, con código MIT y pesos CC BY 4.0.
- Filtrado previo en búsquedas de seguimiento: con umbrales de falsa alarma laxos (por ejemplo, 5 %) se recupera el 63 % de los estallidos de repetidores, útil para generar listas cortas de candidatos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| AUC por estallido | 0,915 | Validación cruzada agrupada por fuente |
| Recuperación de estallidos de repetidores a 5 % de falsas alarmas | 63 % | Validación cruzada agrupada por fuente |
| AUC con entradas parcialmente ausentes o más ruidosas | 0,862 | Versión robusta; la versión simple del mismo modelo obtiene 0,802 |
| AUC por fuente (versión simple) | 0,84 | Cifra considerada más justa por el autor |
| Recuperación de estallidos de repetidores a 1 % de falsas alarmas | 20 % | Límite estricto de falsas alarmas |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas anteriores.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explícitamente que el modelo funciona en CPU sin GPU.
- VRAM estimada: no aplica; no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: sí, aunque no es necesario; el modelo es tabular y de tamaño reducido (repositorio de 0,0 GB).
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` y el módulo `kamma_models` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles; dependen del número de modelos del ensemble y del hardware, no publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Metrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaBurst (KAMMA-FRB-01) | Ensemble de gradient boosting tabular | CHIME/FRB Catalog 2 (4.539 estallidos) | AUC 0,915 por estallido; 0,84 por fuente (versión simple) | CC BY 4.0 (pesos), MIT (código) | Hugging Face y GitHub |
| Versión simple del mismo modelo | Gradient boosting tabular sin aumento de robustez | CHIME/FRB Catalog 2 | AUC 0,802 con entradas ruidosas; 0,84 por fuente | CC BY 4.0 / MIT | Incluida en el mismo proyecto |
| Otros clasificadores de FRB | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con límites estrictos de falsas alarmas el rendimiento cae: solo se recupera el 20 % de los estallidos de repetidores al 1 % de falsas alarmas.
- Unas pocas fuentes repetidoras muy activas dominan el número de estallidos y pueden sesgar las métricas y la distribución de probabilidades.
- Algunas fuentes etiquetadas como no repetidoras en el entrenamiento podrían ser repetidores que aún no han repetido, lo que introduce ruido en las etiquetas.
- El modelo solo acepta las 14 columnas del catálogo CHIME/FRB; no es aplicable sin adaptación a datos de otros instrumentos.
- Riesgo de alucinación no aplica en el sentido habitual, pero las probabilidades de salida no deben interpretarse como evidencia física definitiva: son una estimación estadística basada en parámetros observados.
- Licencia CC BY 4.0: permite uso comercial con atribución; el texto de crédito sugerido por el autor debe incluirse en publicaciones.
- Código bajo MIT; pesos y textos bajo CC BY 4.0, con condiciones distintas según el componente.
- El propio autor declara que el modelo se creó con ayuda de IA (Claude), lo que conviene tener en cuenta al auditar la metodología.
- No se publican detalles del tamaño del ensemble, hiperparámetros ni latencia, lo que dificulta estimar coste en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaBurst
- GitHub del proyecto: https://github.com/KammaKamma/kamma-models
- CHIME/FRB Catalog 2, DOI: https://doi.org/10.11570/25.0066
- CHIME/FRB Catalog 2, arXiv: https://arxiv.org/abs/2601.09399
