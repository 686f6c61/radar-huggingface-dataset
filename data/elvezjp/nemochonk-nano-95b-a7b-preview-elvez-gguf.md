# elvezjp/NemoChonk-Nano-95B-A7B-Preview-ELVEZ-gguf

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ELVEZ-gguf es una cuantizacion en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario elvezjp en Hugging Face. El modelo base es un modelo de Mistral AI de la familia Mistral 5, con arquitectura de mezcla de expertos (MoE) segun se deduce de la nomenclatura A7B (aproximadamente 7.000 millones de parametros activos sobre un total de unos 98.500 millones), y con capacidad de procesamiento image-text-to-text, es decir, acepta imagenes y texto como entrada.

La ficha corresponde a una cuantizacion comunitaria con etiquetas que mencionan mxfp4, metal e ixv, orientada a ejecucion en hardware Apple Silicon y en entornos compatibles con GGUF. El repositorio tiene un tamano de 121,7 GB, lo que es coherente con un modelo MoE de ~98.500 millones de parametros cuantizado. La licencia es la mistral-5-ecosystem-open-weight-license y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano con solo ~7.000 millones de parametros activos en hardware de consumo o estaciones de trabajo con memoria unificada, algo especialmente relevante para desarrolladores que quieren probar modelos de Mistral 5 de forma local sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (inferido de la nomenclatura A7B) |
| Parametros totales | 98.492.739.295 (~98,5 B) |
| Parametros activos | ~7 B (inferido de la nomenclatura A7B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (etiquetas: mxfp4, metal, ixv) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 121,7 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de lo inferible de su nomenclatura: se trata de un modelo de mezcla de expertos (MoE) de la familia Mistral 5, con aproximadamente 98,5 mil millones de parametros totales y unos 7 mil millones activos por token. El pipeline image-text-to-text indica que el modelo integra un codificador de vision para aceptar entradas multimodales (imagen y texto).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF publicada por elvezjp emplea etiquetas que sugieren formatos mxfp4 y optimizaciones para Metal (Apple Silicon) e ixv, pero no se proporcionan detalles tecnicos del proceso de cuantizacion ni de las perdidas de precision asociadas.

## Capacidades

- Generacion de texto en japones e ingles.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento y generacion de codigo (capacidades esperables en un modelo Mistral 5, aunque no confirmadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a japones e ingles segun los metadatos.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion.

## Casos de uso

- Asistente multimodal local en estaciones de trabajo Apple Silicon: gracias a la cuantizacion GGUF con soporte Metal, el modelo puede ejecutarse en Mac con memoria unificada suficiente, permitiendo consultas sobre imagenes y texto sin enviar datos a la nube.
- Analisis de documentos con imagenes en ingles y japones: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en ambos idiomas.
- Prototipado de aplicaciones de vision-lenguaje: desarrolladores que necesitan evaluar un modelo MoE de ~98,5 B con ~7 B activos pueden desplegarlo localmente para validar casos de uso antes de pasar a infraestructura mayor.
- Generacion de codigo y asistencia tecnica en entornos con requisitos de privacidad: al ejecutarse localmente, evita el envio de codigo propietario a servicios externos.
- Investigacion sobre cuantizacion y eficiencia de modelos MoE: el repositorio sirve como referencia para estudiar el impacto de cuantizaciones GGUF (mxfp4, Metal) en modelos de gran tamano con pocos parametros activos.
- Evaluacion comparativa de modelos Mistral 5 en japones: permite probar el rendimiento del modelo en tareas en japones, un idioma menos cubierto por la mayoria de modelos open weight.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 121,7 GB, por lo que se requiere al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos en la cuantizacion publicada; cuantizaciones mas agresivas no estan documentadas en la informacion disponible.
- GPU recomendadas: no disponible. Las etiquetas metal sugieren soporte para Apple Silicon (Mac Studio, MacBook Pro con memoria unificada de 128 GB o superior).
- GPU de consumo: no cabe en GPUs consumer tipicas (RTX 4090 con 24 GB) en la cuantizacion publicada de 121,7 GB; requeriria cuantizaciones adicionales no documentadas.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ELVEZ-gguf | ~98,5 B | ~7 B (inferido) | no disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~98,5 B | ~7 B (inferido) | no disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos concretos de la misma categoria (MoE de ~100 B con ~7 B activos y capacidad multimodal). La unica comparacion posible es con el modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia en Hugging Face antes de descargar el modelo.
- Licencia mistral-5-ecosystem-open-weight-license: no es una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Idiomas limitados a japones e ingles: el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos: no disponible.
- La cuantizacion GGUF puede introducir perdidas de precision respecto al modelo base; no se documentan metricas de degradacion.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- No se documentan requisitos de contexto maximo ni limitaciones de ventana.
- El soporte de tool calling y agentes no esta confirmado, lo que limita su uso en pipelines automatizados sin validacion previa.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/elvezjp/NemoChonk-Nano-95B-A7B-Preview-ELVEZ-gguf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: mistral-5-ecosystem-open-weight-license (referenciada en los metadatos del repositorio)
