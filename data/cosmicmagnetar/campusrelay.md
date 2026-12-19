# CosmicMagnetar/CampusRelay

## Resumen

CampusRelay es un adaptador LoRA publicado por CosmicMagnetar sobre el modelo base togethercomputer/Qwen3.5-4B, orientado a la clasificacion y enrutado de incidencias de mantenimiento en un entorno universitario (facilities triage). El adaptador se entreno con Adaption AutoScientist sobre informes sinteticos de mantenimiento de campus en ingles, hindi y hinglish, y su tarea consiste en sugerir una de cinco categorias (Electrical, Plumbing, Campus IT, Access and keys, Cleaning) o solicitar aclaracion cuando la informacion es insuficiente.

El repositorio contiene unicamente los pesos LoRA y la configuracion PEFT original (0,2 GB), no un modelo autonomo ni los pesos del modelo base. Se trata de una publicacion de prototipo para docencia y hackatones, con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks independientes publicados. Su relevancia es limitada pero ilustrativa: muestra un caso de adaptacion ligera (PEFT/LoRA) de un modelo de 4B a una tarea de clasificacion multilingue muy especifica, con un flujo de trabajo que exige revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre togethercomputer/Qwen3.5-4B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repo; el modelo base Qwen3.5-4B tiene 4B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador son safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en), hindi (hi) y hinglish (mezcla en-hi) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) con configuracion PEFT; no incluye pesos del modelo base |
| Libreria | peft |
| Modelo base | togethercomputer/Qwen3.5-4B (revision no fijada) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) sobre el modelo base togethercomputer/Qwen3.5-4B, un transformer de 4.000 millones de parametros segun la nomenclatura del checkpoint base. El entrenamiento se realizo con Adaption AutoScientist sobre un conjunto de datos sintetico de informes de mantenimiento de campus en ingles, hindi y hinglish. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal del release no es arquitectonica sino de alcance: un adaptador de bajo rango que especializa un modelo generalista de 4B en una taxonomia cerrada de cinco categorias mas una clase de aclaracion. La model card advierte explicitamente de que la exportacion nombra el modelo base sin fijar su revision y de que la compatibilidad con el checkpoint publico de Qwen no se ha verificado de forma independiente. La aplicacion local CampusRelay utiliza una linea base separada de similitud textual, y no se reclama ninguna puntuacion independiente para el adaptador.

## Capacidades

- Clasificacion de informes de mantenimiento en cinco categorias: Electrical, Plumbing, Campus IT, Access and keys y Cleaning.
- Generacion de una solicitud de aclaracion cuando el informe es ambiguo o incompleto.
- Procesamiento multilingue de texto en ingles, hindi y hinglish (registro coloquial mezclado).
- Salida orientada a enrutado: sugiere una asignacion, no ejecuta acciones ni despachos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- No se documenta soporte de generacion de codigo ni de matematicas como capacidades objetivo.

## Casos de uso

- Triage de incidencias no urgentes en campus: el adaptador recibe el texto de un informe de mantenimiento y devuelve una de las cinco categorias, lo que permite preclasificar tickets antes de que un operario los revise. Es adecuado porque la taxonomia es cerrada y el dominio esta acotado.
- Enrutado previo en mesas de ayuda universitarias: integrado en un formulario web, el adaptador sugiere el equipo destinatario (por ejemplo, Plumbing frente a Campus IT) y reduce el tiempo de asignacion manual, siempre con confirmacion de un revisor.
- Atencion en hinglish para personal y estudiantes: al cubrir ingles, hindi y hinglish, permite que los informes redactados en registro coloquial se clasifiquen sin traduccion previa.
- Deteccion de informes incompletos: la clase de aclaracion permite devolver al usuario una peticion de mas detalle cuando el texto no contiene suficiente informacion para asignar categoria, evitando enrutados erroneos.
- Prototipo docente y de hackaton: sirve como ejemplo reproducible de adaptacion LoRA con PEFT sobre un modelo de 4B, util para ensenar tecnicas de ajuste eficiente de parametros.
- Experimentacion con datos sinteticos: el adaptador puede emplearse como linea base en estudios sobre calidad de datasets sinteticos multilingues en tareas de clasificacion de dominio especifico.
- Evaluacion comparativa de adaptadores: al ser un release ligero (0,2 GB), es facil de versionar y comparar frente a otras adaptaciones del mismo modelo base en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna puntuacion independiente del adaptador y que la aplicacion local emplea una linea base separada de similitud textual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base togethercomputer/Qwen3.5-4B (4B parametros). Como referencia general, un modelo de 4B en precision completa (FP16/BF16) requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB, mas el pequeno sobrecoste del adaptador LoRA.
- GPU recomendadas: no especificadas en la informacion disponible. Para el modelo base de 4B, GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes en FP16; GPU de datacenter como A100 o H100 no son necesarias pero son compatibles.
- Cabe en GPU de consumo: previsiblemente si, en GPU con 8 GB o mas en cuantizacion de 4 bits, y con 12-16 GB o mas en FP16, segun el modelo base. No confirmado por el autor.
- Opciones de despliegue: la libreria declarada es peft; el adaptador debe cargarse sobre el modelo base con la libreria PEFT de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de la misma categoria (clasificacion de tickets de dominio especifico sobre modelos de ~4B).

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CampusRelay (adaptador LoRA sobre Qwen3.5-4B) | 4B en el base; adaptador de 0,2 GB | No disponible | LoRA especializado en facilities triage, en/hi/hinglish | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-4B (modelo base) | 4B | No disponible en la informacion proporcionada | Modelo generalista | No disponible | Hugging Face (togethercomputer) |
| Clasificadores clasicos (TF-IDF + regresion logistica o SVM) | No aplica | No aplica | Clasificacion supervisada de texto | Depende del dataset | Ampliamente disponible |
| Modelos encoder tipo BERT multilingues ajustados | ~100-300M | 512 tokens tipicos | Clasificacion de texto | Variable segun checkpoint | Ampliamente disponible |

La ventaja de CampusRelay frente a clasificadores clasicos es su capacidad de generar una solicitud de aclaracion y de manejar hinglish sin preprocesado; su desventaja es la ausencia de metricas publicadas y la dependencia de un modelo base cuya revision no esta fijada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base togethercomputer/Qwen3.5-4B, cuya revision no esta fijada en la exportacion.
- La compatibilidad con el checkpoint publico de Qwen no ha sido verificada de forma independiente por el autor.
- No se han publicado benchmarks ni puntuaciones del adaptador; no hay evidencia cuantitativa de su precision.
- Uso previsto limitado a triage de texto no urgente: no debe emplearse para enrutado de emergencias ni para despacho automatico.
- Requiere revision humana: un miembro del personal debe confirmar cualquier asignacion sugerida.
- Riesgo de alucinacion y de clasificacion erronea en informes ambiguos, especialmente fuera del dominio sintetico de entrenamiento.
- No introducir informacion privada o identificativa; el release excluye registros de entrenamiento, logs y tickets de usuario, pero no se documentan garantias de privacidad en inferencia.
- Cobertura linguistica limitada a ingles, hindi y hinglish; no se documenta soporte de castellano ni de otras lenguas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Estado de prototipo docente/hackaton con 0 descargas y 0 likes; no hay evidencia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/CosmicMagnetar/CampusRelay
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
