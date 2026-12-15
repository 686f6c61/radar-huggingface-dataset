# kareem-ansari/smolvlm-256m-neu-det-lora

## Resumen

`kareem-ansari/smolvlm-256m-neu-det-lora` es un adaptador LoRA de 5,5 MB que especializa el modelo vision-language SmolVLM-256M-Instruct de Hugging Face para clasificar defectos superficiales en imagenes de acero del dataset NEU-DET. El adaptador ensena al modelo base a responder preguntas de tipo test sobre el tipo de defecto presente (crazing, inclusion, patches, pitted surface, rolled-in scale o scratches), pasando de un 18,5 % de acierto en el modelo base a un 97,0 % en el conjunto de test.

El modelo resuelve un problema acotado de inspeccion visual industrial: dada una imagen de superficie metalica de 200 x 200 pixeles en escala de grises y una pregunta con opciones cerradas, identifica la categoria de defecto. Es relevante porque demuestra que un VLM de 256 millones de parametros puede adaptarse con LoRA de rango 8 y solo 1,36 millones de parametros entrenables (0,53 % del total) en menos de una hora y media sobre un Apple M4, lo que abre la puerta a especializaciones de bajo coste en entornos sin GPU dedicada.

El adaptador se distribuye bajo licencia Apache 2.0 y se integra con PEFT y Transformers, fusionandose con el modelo base mediante `merge_and_unload()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SmolVLM-256M-Instruct (vision-language transformer) |
| Parametros totales | 1,36 M entrenables en el adaptador (0,53 % del base); total del base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (entrenado con preguntas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 5,5 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 y dropout 0,05 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base SmolVLM-256M-Instruct. El modelo base es un vision-language transformer de 256 millones de parametros que procesa imagenes junto con texto; el adaptador no modifica el encoder visual ni el resto de la red, solo las proyecciones de atencion.

El entrenamiento uso 3.780 pares pregunta-respuesta generados a partir de 1.260 imagenes del dataset NEU-DET, durante 2 epocas con AdamW a tasa de aprendizaje 1e-4. El coste computacional fue de 66 minutos en un Apple M4. La pregunta de entrenamiento tiene un formato fijo: "What type of defect is on this steel surface? Answer with one of: crazing, inclusion, patches, pitted surface, rolled-in scale, scratches." El autor no reporta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de tipo de defecto superficial en imagenes de acero (NEU-DET) con un 97,0 % de acierto en test.
- Respuesta a preguntas de opcion cerrada sobre tipo de defecto, con la formulacion exacta de entrenamiento.
- Capacidad limitada de conteo de regiones de defecto (49,6 % de acierto, frente a un 41,9 % de la linea base "siempre la respuesta mas comun").
- Capacidad muy limitada de localizacion del defecto mas grande (27,0 %, por debajo del 38,5 % de la linea base "siempre centro").
- Hereda las capacidades generales de SmolVLM-256M-Instruct (comprension imagen-texto, generacion de texto), aunque el adaptador solo ha sido evaluado en la tarea de defectos.
- No se reporta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion automatica de defectos en lineas de inspeccion: el adaptador responde a la pregunta fija de tipo de defecto con un 97,0 % de acierto sobre NEU-DET, por lo que puede usarse como primer filtro en un pipeline de control de calidad que despues derive a revision humana.
- Prototipado rapido de clasificadores visuales en entornos sin GPU: al entrenarse en 66 minutos sobre un Apple M4 y ocupar 5,5 MB, permite iterar sobre nuevas categorias de defecto con coste minimo antes de invertir en modelos mayores.
- Etiquetado asistido de datasets industriales: el modelo puede pre-anotar imagenes de superficies metalicas para que un operario confirme o corrija, acelerando la construccion de conjuntos de datos propios.
- Integracion en aplicaciones de escritorio o edge con Transformers y PEFT: el par base + adaptador cabe en memoria de un portatil y se carga con unas pocas lineas de codigo, lo que facilita demos y pruebas de concepto.
- Investigacion sobre adaptacion eficiente de VLMs pequenos: el repositorio asociado documenta metodo y resultados completos, sirviendo como referencia reproducible para LoRA en modelos vision-language de menos de 500 millones de parametros.
- Filtro previo en sistemas de vision industrial multi-etapa: combinado con un detector de regiones o un modelo de segmentacion, el adaptador puede clasificar el tipo de defecto de los recortes candidatos antes de aplicar reglas de rechazo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 270 imagenes de test no vistas de NEU-DET:

| Pregunta | Modelo base | Con adaptador | Linea base "respuesta mas comun" |
|---|---|---|---|
| Que tipo de defecto | 18,5 % | 97,0 % | 13,3 % |
| Cuantas regiones de defecto | 13,0 % | 49,6 % | 41,9 % |
| Donde esta el defecto mas grande | 14,8 % | 27,0 % | 38,5 % |

El adaptador supera claramente a las lineas base solo en la tarea de tipo de defecto; en conteo y localizacion queda por debajo o cerca de la linea base trivial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 256 millones de parametros y el adaptador 5,5 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizo en un Apple M4, lo que indica que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores; no se han publicado mediciones concretas.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload()`); no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NEU-DET | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvlm-256m-neu-det-lora | 1,36 M entrenables (base 256 M) | No disponible | 97,0 % en tipo de defecto | Apache 2.0 | Hugging Face, 0 descargas |
| SmolVLM-256M-Instruct (base) | 256 M | No disponible | 18,5 % en tipo de defecto | Apache 2.0 | Hugging Face |
| Otros adaptadores para NEU-DET | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros adaptadores LoRA comparables para NEU-DET sobre modelos vision-language.

## Limitaciones y advertencias

- Entrenado y evaluado en un unico dataset (NEU-DET, imagenes en escala de grises de 200 x 200 pixeles) y con formulaciones de pregunta fijas; no se ha probado con imagenes de otras camaras, plantas o condiciones de iluminacion.
- No aprende a localizar defectos: su rendimiento en la pregunta de localizacion (27,0 %) esta por debajo de la linea base trivial de responder siempre "centro" (38,5 %).
- Aprendizaje muy limitado del conteo de regiones de defecto (49,6 %, solo 7,7 puntos por encima de la linea base).
- No debe usarse para decisiones de inspeccion criticas para la seguridad, segun advierte el propio autor.
- El adaptador solo se ha entrenado para responder a la pregunta de tipo de defecto con opciones cerradas; fuera de ese formato su comportamiento no esta caracterizado.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos; al ser un modelo de 256 M de parametros, la fiabilidad fuera de la tarea entrenada es limitada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en entornos reales desaconseja su despliegue en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/kareem-ansari/smolvlm-256m-neu-det-lora
- Repositorio con codigo, metodo y resultados completos: https://github.com/Kareem-Ansari/smolvlm-defect-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
