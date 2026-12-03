# gatilin/flora-captioner-vision-delta

## Resumen

Flora-Captioner vision delta es un paquete de pesos publicado por el usuario gatilin que contiene siete tensores visuales en FP32 extraidos de nvidia/Flora-Captioner, un modelo multimodal orientado a robotica. No se trata de un modelo independiente: es un delta de pesos que debe aplicarse sobre la torre visual materializada de Qwen/Qwen3.5-27B para reconstruir el componente visual del modelo original. El repositorio ocupa 0,2 GB y declara 47.492.864 parametros en safetensors, correspondientes a los tensores exportados.

La relevancia de este artefacto es acotada y muy tecnica. Segun la model card, 326 de los 333 tensores visuales de Flora-Captioner son identicos a los del modelo base Qwen3.5-27B tras representar el base en FP32, de modo que el delta aislado permite reproducir la torre visual con un parche minimo. El autor documenta validaciones de carga estricta, comprobaciones de forma y nombre, y estudios de atencion comparativos sobre imagenes COCO, aunque no se ha verificado equivalencia de salida de extremo a extremo ni rendimiento en tareas de robotica.

La licencia declarada es Apache-2.0, heredada del modelo fuente, y el paquete incluye las licencias de NVIDIA y de Qwen. Es un recurso pensado para investigadores que ya dispongan de la infraestructura para materializar Qwen3.5-27B y quieran inspeccionar o reutilizar el componente visual de Flora-Captioner sin descargar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Delta de pesos de torre visual (transformer visual de Qwen3.5) sobre modelo base multimodal |
| Parametros totales | 47.492.864 (solo los tensores del delta; el modelo base Qwen3.5-27B tiene 27.000 millones aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los tensores se distribuyen en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El paquete contiene el merger visual completo de seis tensores mas el position embedding de nvidia/Flora-Captioner, en FP32 y con el prefijo `model.visual.` eliminado. Segun la model card, el resto de la torre visual (324 tensores de bloques transformer y dos de patch embedding) coincide exactamente con los valores del modelo base Qwen3.5-27B tras convertir el base de BF16 a FP32. La funcion `component.apply_delta(base_vision_model, root)` verifica nombres y formas, convierte la torre base a FP32 y aplica los siete tensores; el llamante debe garantizar que el base procede de la revision indicada (`fc05daec18b0a78c049392ed2e771dde82bdf654`).

No hay informacion sobre el entrenamiento del modelo fuente en la informacion proporcionada: no se detallan tokens, composicion del dataset ni si hubo RLHF o DPO. La validacion descrita incluye carga estricta en la arquitectura Qwen3.5 original, un forward sintetico en CPU FP32 con comprobacion de formula independiente, y una prueba sobre dos imagenes COCO a 224 × 224 con atencion explicita que coincide con SDPA en las capas 0, 13 y 26. El autor advierte que no se ha ejecutado un forward completo del Captioner original ni una tarea de robotica downstream, por lo que la equivalencia de salida y el rendimiento no estan establecidos.

## Capacidades

- No es un modelo generativo autonomo: es un componente de pesos que debe combinarse con la torre visual de Qwen3.5-27B.
- Reconstruccion del componente visual de Flora-Captioner (merger y position embedding) para inspeccion o reutilizacion.
- Soporte de comparacion de pesos y de atencion entre torres visuales (base Qwen, Captioner y Rewarder).
- Capacidades multimodales heredadas del modelo fuente, no verificadas en este paquete.
- No incluye generacion de texto, tool calling, agentes ni capacidades multilingues propias.
- No incluye el runtime de robotica ni el pipeline de generacion de captions.

## Casos de uso

- Investigacion de diferencias de pesos en modelos multimodales: permite aislar los siete tensores que distinguen la torre visual de Flora-Captioner de la de Qwen3.5-27B y estudiar su efecto con un coste de descarga de 0,2 GB en lugar del modelo completo.
- Reproduccion controlada de experimentos: un equipo que ya tenga Qwen3.5-27B materializado puede aplicar el delta con la funcion incluida y verificar la carga estricta antes de lanzar sus propios analisis.
- Auditoria de procedencia de pesos: los ficheros de validacion (`extraction.json`, `validation.json`, `full_vision_comparison.json`) permiten trazar la correspondencia byte a byte con el shard original de Hugging Face.
- Analisis de atencion visual: los estudios de divergencia Jensen-Shannon sobre 32 imagenes COCO sirven como referencia metodologica para comparar torres visuales con posiciones y mergers distintos.
- Desarrollo de pipelines de robotica que necesiten el componente visual de Flora sin cargar el modelo completo en memoria, siempre que se disponga de la infraestructura para el base.
- Formacion y docencia: el paquete ilustra como se descompone un modelo multimodal en componentes y como se valida un delta de pesos con comprobaciones de forma, nombre y forward sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye estudios descriptivos de atencion, no metricas de tarea:

| Estudio | Capa 0 (bits) | Capa 13 (bits) | Capa 26 (bits) |
|---|---|---|---|
| Divergencia JS Captioner vs otra torre Flora (32 imagenes) | 0,000235 | 0,011600 | 0,033820 |
| Intervalo bootstrap 95% | [0,000201, 0,000273] | [0,008614, 0,014991] | [0,027186, 0,041119] |
| Base Qwen vs Captioner | 0,00000263 | 0,000306 | 0,001758 |
| Base Qwen vs Rewarder | 0,000236 | 0,011309 | 0,032433 |

## Requisitos de hardware

- El delta en si ocupa 0,2 GB, pero la aplicacion requiere materializar la torre visual de Qwen3.5-27B y convertirla a FP32, lo que puede exigir memoria sustancial (el autor lo advierte explicitamente).
- VRAM estimada para inferencia: no disponible; depende del modelo base completo y de la cuantizacion elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada; la validacion se hizo en CPU FP32.
- Cabe en GPU consumer: no confirmado; el delta solo no es suficiente para inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor remite al proyecto oficial Flora (github.com/NVlabs/Flora) para el modelo completo y el runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/flora-captioner-vision-delta | 47,5 M (delta) | no disponible | Apache-2.0 | Hugging Face, 44 descargas | Componente, no modelo autonomo |
| nvidia/Flora-Captioner | no disponible | no disponible | Apache-2.0 | Hugging Face y ModelScope | Modelo fuente completo |
| Qwen/Qwen3.5-27B | ~27.000 M | no disponible | Apache-2.0 (segun el paquete) | Hugging Face | Modelo base de la torre visual |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es una torre visual independiente ni un modelo utilizable por si solo; requiere el base Qwen3.5-27B en la revision exacta indicada.
- La equivalencia de salida de extremo a extremo con Flora-Captioner no esta establecida: no se probo un forward completo ni una tarea de robotica downstream.
- Los estudios de atencion usan imagenes a 224 × 224, por debajo del minimo del procesador original, y solo tres capas seleccionadas; el autor advierte que no demuestran causalidad ni rendimiento.
- La conversion a FP32 puede consumir mucha memoria y no es apta para entornos con recursos limitados.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma del modelo fuente en los datos disponibles.
- La licencia Apache-2.0 se hereda del modelo fuente, pero el uso previsto original es investigacion y desarrollo en robotica; conviene revisar las licencias incluidas antes de un uso comercial.
- El paquete no incluye el runtime de robotica ni el pipeline de generacion de captions.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/flora-captioner-vision-delta
- Modelo base: https://huggingface.co/nvidia/Flora-Captioner
- Modelo base de la torre visual: https://huggingface.co/Qwen/Qwen3.5-27B
- Proyecto oficial Flora: https://github.com/NVlabs/Flora
- Mirror en ModelScope: nv-community/Flora-Captioner (referenciado en la model card)
