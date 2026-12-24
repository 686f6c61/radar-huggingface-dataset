# artificiallouis/SYNTHSCAN-NO-v4

## Resumen

SYNTHSCAN-NO-v4 es un clasificador de texto orientado a la deteccion de contenido generado por IA, desarrollado por artificiallouis y publicado en Hugging Face bajo el identificador `artificiallouis/SYNTHSCAN-NO-v4`. El modelo deriva de `FacebookAI/xlm-roberta-large` mediante fine-tuning y se distribuye como checkpoint de clasificacion de texto en formato safetensors, con un tamano de repositorio de 0,2 GB y acceso restringido que exige aceptar las condiciones de la licencia en la plataforma.

El ambito declarado de idiomas es noruego (nb) y noruego nynorsk (nn), lo que lo situa como una herramienta especializada para deteccion de texto sintetico en lenguas escandinavas, un nicho con muy pocas alternativas publicadas. La model card lo etiqueta como "flagship" dentro de la familia SYNTHSCAN y como modelo de investigacion, no como un producto listo para produccion.

Su relevancia actual es acotada pero clara: el ecosistema de deteccion de IA esta dominado por modelos en ingles, y disponer de un clasificador afinado sobre un encoder multilingue como XLM-RoBERTa-large cubre un hueco para investigadores que trabajan con corpus noruegos. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta y no publica resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-large) |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa-large tiene ~560 M; no se detalla en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | nb (noruego bokmal), nn (noruego nynorsk) |
| Licencia | synthscan-research (licencia "other", acceso restringido con aceptacion de condiciones) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre un encoder transformer de la familia XLM-RoBERTa-large. La cabecera de clasificacion se anade sobre la representacion del token de sentencia y se entrena para distinguir texto generado por IA frente a texto humano, tal y como indica el tag `ai-text-detection` y el pipeline `text-classification`. La model card lista tambien `intfloat/multilingual-e5-large` como modelo base asociado, aunque no se especifica si se empleo como fuente de embeddings, como referencia comparativa o como componente adicional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO (no aplicables en un clasificador), ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El repo ocupa 0,2 GB, lo que es coherente con un checkpoint de encoder grande en safetensors sin archivos de cuantizacion adicionales.

## Capacidades

- Clasificacion binaria o multiclase de texto para deteccion de contenido generado por IA, segun el pipeline declarado `text-classification`.
- Especializacion en noruego bokmal (nb) y noruego nynorsk (nn).
- Procesamiento de texto de entrada unica; no es un modelo generativo, por lo que no produce texto, codigo ni razonamiento.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni modo de pensamiento (etiquetas think).
- Capacidad multilingue limitada a los dos idiomas declarados, aunque el encoder base XLM-RoBERTa-large es multilingue por construccion.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: el clasificador puede puntuar articulos, comentarios o envios de usuarios para marcar posible texto generado por IA antes de su publicacion, usando la salida de probabilidad de la cabecera de clasificacion.
- Auditoria de corpus academicos en noruego: investigadores que analizan colecciones de textos pueden aplicar el modelo por lotes para estimar la proporcion de contenido sintetico y documentar la fiabilidad de sus fuentes.
- Filtrado de datasets de entrenamiento: antes de entrenar un modelo generativo en noruego, se puede pasar el corpus por SYNTHSCAN-NO-v4 para eliminar ejemplos sospechosos de ser sinteticos y reducir contaminacion.
- Deteccion de resenas falsas en comercio electronico: en mercados noruegos, el modelo puede integrarse en un pipeline de analisis de opiniones para priorizar resenas con alta probabilidad de haber sido generadas automaticamente.
- Investigacion en deteccion de IA multilingue: sirve como linea base para comparar tecnicas de deteccion en lenguas de bajos recursos frente a detectores entrenados solo en ingles.
- Soporte a medios y verificacion periodistica: redacciones noruegas pueden usar el modelo como primera pasada para señalar textos sospechosos que luego revisa un humano, dado que el modelo no ofrece explicabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,2 GB) y la arquitectura de encoder grande, la inferencia en fp32 requeriria del orden de 2-3 GB de memoria, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible; el modelo no especifica requisitos de hardware.
- Cabe en GPU de consumo: previsiblemente si en GPU consumer con 4 GB o mas de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: al ser un checkpoint safetensors de PyTorch con pipeline `text-classification`, deberia poder cargarse con la libreria `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (y al ser un encoder de clasificacion, no aplican motores de generacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4 | no disponible (~560 M base) | no disponible | nb, nn | synthscan-research | Restringido (gated) |
| Detectores de IA basados en XLM-RoBERTa (comunidad) | ~560 M base | no disponible | multilingue | variable | Abierto en la mayoria |
| Detectores especificos de ingles (p. ej. familia RoBERTa) | ~125-355 M | no disponible | en | variable | Abierto |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa; la tabla solo refleja caracteristicas estructurales conocidas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; en detectores de IA es frecuente el sesgo contra textos formales o de hablantes no nativos, pero no consta para este modelo.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion.
- Limitacion de idioma: solo nb y nn; su uso en castellano u otros idiomas no esta validado.
- Licencia restrictiva: la licencia `synthscan-research` y el acceso gated suponen que el uso comercial puede estar limitado y requiere aceptar condiciones explicitas en Hugging Face.
- Modelo de investigacion: la propia etiqueta indica "research", por lo que no se garantiza estabilidad, soporte ni mantenimiento para produccion.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; sin benchmarks publicados ni validacion externa conocida.
- Sin informacion sobre longitud de contexto: textos largos pueden truncarse en el tokenizador base sin que se indique el limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4
- Modelo base XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base asociado multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
