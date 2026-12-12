# LibreYOLO/LibreDFINEs-sem

## Resumen

LibreDFINEs-sem es un modelo de segmentación semántica derivado de D-FINE-seg (variante Small) y reempaquetado por el proyecto LibreYOLO para su uso dentro de su librería homónima. Resuelve la tarea de segmentación semántica densa sobre 19 clases del dataset Cityscapes, es decir, la asignación de una etiqueta de clase a cada píxel de una imagen de escena urbana. El modelo original lo desarrollan los autores de D-FINE-seg, que extienden la arquitectura de detección D-FINE con una cabeza de segmentación semántica sin consultas (query-free).

Se trata de un modelo compacto, de unos 7,99 millones de parámetros, entrenado a una resolución de 1024x2048, lo que lo hace adecuado para inferencia en hardware modesto. Su relevancia radica en ofrecer un detector-segmentador de la familia D-FINE con licencia de código Apache 2.0 y pesos derivados de Cityscapes, lo que restringe el uso comercial de los pesos. El reempaquetado añade metadatos de esquema LibreYOLO v1.0 y una API de predicción unificada, aunque requiere la rama `dev` o la versión 1.8.0 de la librería.

La información disponible es escasa: no hay datos sobre composición del dataset de entrenamiento más allá de Cityscapes, ni sobre procesos de RLHF, ni benchmarks comparativos medidos por el reempaquetador. Las cifras de rendimiento que se citan provienen del release original y no han sido revalidadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (detector D-FINE con cabeza de segmentación semántica query-free) |
| Parametros totales | 7,99 M (variante Small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1024x2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Código Apache-2.0; pesos derivados de Cityscapes con términos no comerciales |
| Formato de pesos | `.pt` (checkpoint PyTorch con metadatos de esquema LibreYOLO v1.0) |

## Arquitectura y entrenamiento

D-FINE-seg parte de la arquitectura D-FINE, un detector basado en transformers con refinamiento iterativo de cajas (D-FINE original, Authors 2024, Apache-2.0). La extensión de segmentación añade una cabeza semántica sin consultas que produce un mapa denso de logits por clase. El modelo aquí presentado corresponde a la variante Small, con 7,99 M de parámetros, y se entrenó sobre Cityscapes (19 clases) a una resolución de 1024x2048. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al ser un modelo de visión, estos procesos no aplican en el sentido habitual.

La innovación destacable del reempaquetado es la integración en el esquema LibreYOLO v1.0: se conservan las claves del state dict y los parámetros aprendidos, y solo se añaden metadatos (`model_family="dfine"`, `size="s"`, `task="semantic"`, `nc=19`, nombres de clase Cityscapes y canvas 1024x2048). La validación reportada indica paridad de logits en CPU con el código upstream (diferencia absoluta máxima 0,0) y diferencias inferiores al 1 % de píxeles en frames de tamaño distinto, debido a que LibreYOLO redimensiona los logits al frame antes del argmax, mientras que upstream redimensiona el mapa de etiquetas.

## Capacidades

- Segmentación semántica densa de 19 clases de Cityscapes (carretera, acera, edificio, vegetación, cielo, persona, vehículo, etc.).
- Predicción de máscara semántica a resolución completa del frame de entrada mediante redimensionado de logits.
- Inferencia sobre imágenes de escena urbana a 1024x2048, con soporte para frames de otros tamaños.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión multimodal ni audio.

## Casos de uso

- Segmentación de escenas urbanas para conducción autónoma: el modelo etiqueta píxeles de carretera, acera, vehículos y peatones en frames de 1024x2048, lo que permite construir mapas de ocupación y máscaras de free space para planificación de trayectorias.
- Análisis de vídeo de tráfico: al procesar frames de cámaras de vigilancia, se obtienen máscaras por clase que alimentan conteo de vehículos y peatones, análisis de flujo y detección de ocupación de carriles.
- Preprocesado para modelos de percepción aguas abajo: las máscaras semánticas pueden usarse para enmascarar regiones de interés (por ejemplo, recortar cielo o vegetación) antes de pasos de detección o depth estimation.
- Etiquetado asistido de datasets: el modelo genera máscaras preliminares sobre imágenes nuevas que un humano revisa y corrige, reduciendo el coste de anotación en proyectos de segmentación urbana.
- Investigación académica en segmentación semántica: al ser un checkpoint compacto (7,99 M) con paridad verificada frente al código upstream, sirve como baseline reproducible para experimentos de destilación o comparación de cabezas de segmentación.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite ejecutar inferencia en CPU o en GPUs de gama baja para demos y pruebas de concepto, aunque la latencia no se ha medido en esta ficha.
- Integración en pipelines de robótica móvil: la máscara semántica por clase puede alimentar módulos de navegación que distingan superficies transitables de obstáculos en entornos urbanos.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del release original y no han sido revalidados por LibreYOLO:

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| Cityscapes val | mIoU | 81,12 | 1024x2048, 7,99 M parametros |
| Cityscapes val | Pixel accuracy | 96,47 | 1024x2048, 7,99 M parametros |

No se han publicado resultados de benchmarks comparativos ni mediciones de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 7,99 M de parámetros, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque la resolución de entrada 1024x2048 incrementa el uso de memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para la resolución nativa; no se han publicado mediciones.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: librería LibreYOLO (rama `dev` o versión 1.8.0 en adelante); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no medidos; el autor indica explícitamente que la latencia en GPU no se ha revalidado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU Cityscapes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDFINEs-sem | 7,99 M | 1024x2048 | 81,12 (reportado upstream) | Codigo Apache-2.0; pesos no comerciales | Hugging Face (LibreYOLO) |
| D-FINE-seg Small (upstream) | 7,99 M | 1024x2048 | 81,12 | Codigo Apache-2.0; pesos no comerciales | Hugging Face (ArgoSA) |
| SegFormer B2 (LibreSegformerb2-sem) | no disponible | no disponible | no disponible | no disponible | LibreYOLO |
| PIDNet Small (LibrePIDNets-sem) | no disponible | no disponible | no disponible | no disponible | LibreYOLO |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas; las filas de SegFormer y PIDNet se incluyen solo como referencia de familia disponible en el mismo ecosistema, sin cifras verificadas.

## Limitaciones y advertencias

- Los pesos son obras derivadas de Cityscapes y heredan sus términos de uso: distribución permitida solo para fines no comerciales (investigación, docencia, publicaciones, experimentación personal). El uso comercial de los pesos no está permitido.
- El código subyacente es Apache-2.0, pero la licencia de los pesos es distinta; hay que revisar ambos documentos antes de desplegar.
- El modelo solo reconoce 19 clases de Cityscapes; no generaliza a otras taxonomías sin reentrenamiento.
- No se han revalidado el mIoU, la paridad en CUDA ni la latencia en GPU; las cifras citadas proceden del release upstream.
- En frames de tamaño distinto a 1024x2048, la estrategia de redimensionado difiere de upstream y puede producir diferencias de hasta el 1 % de píxeles.
- Requiere la rama `dev` o la versión 1.8.0 de LibreYOLO; versiones anteriores de PyPI no pueden cargar el archivo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de errores de segmentación en clases poco representadas o condiciones de iluminación adversas.
- No hay información sobre sesgos demográficos o geográficos del dataset Cityscapes más allá de su origen (ciudades alemanas principalmente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreDFINEs-sem
- Repositorio de código D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg/tree/87169a0170aefc81f26d06251759692cc84daee2
- Checkpoint upstream publicado: https://huggingface.co/ArgoSA/D-FINE-seg/blob/79572c466448db97aa2b2f029c907d8e6b2a42fc/dfine_sem_s_cityscapes.pt
- Repositorio D-FINE original: https://github.com/Peterande/D-FINE
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Documentación LibreYOLO v1.4.0: https://www.libreyolo.com/docs/v1.4.0
- Documentación LibreYOLO v1.3.0: https://www.libreyolo.com/docs/v1.3.0
- Guía de licencias YOLO de LibreYOLO: https://www.libreyolo.com/pt/articles/yolo-licenses-explained
- Términos de uso de Cityscapes: https://www.cityscapes-dataset.com/license/
