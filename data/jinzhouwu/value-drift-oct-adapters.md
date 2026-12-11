# JinzhouWu/value-drift-oct-adapters

## Resumen

JinzhouWu/value-drift-oct-adapters es una coleccion de adaptadores LoRA publicada en Hugging Face por el usuario JinzhouWu, generada mediante un proceso de autoedicion constitucional recursiva combinado con Open Character Training. Cada ronda del proceso consiste en que el modelo revisa y edita su propia constitucion, se entrena sobre ella con DPO y despues recibe un SFT introspectivo. El resultado no es un modelo base nuevo, sino un conjunto de pesos delta que se aplican sobre un modelo base que la model card no identifica de forma explicita.

El repositorio esta estructurado de forma jerarquica como `<modelo>/<constitucion>/round_NNN/<etapa>/`, donde la etapa puede ser `dpo` o `sft`. Cada carpeta de etapa contiene el adaptador en safetensors, su `adapter_config.json`, un `training_complete.json` con los ajustes y estadisticas de entrenamiento, y una tarjeta que nombra el modelo base. La carpeta de la cadena incluye la constitucion inicial (`C_000.md`) y cada carpeta de ronda la constitucion con la que se entreno esa ronda.

Su relevancia es metodologica mas que de rendimiento: documenta un experimento reproducible de alineacion iterativa donde el modelo participa en la definicion de sus propias reglas de comportamiento. El tamano del repositorio, 337,3 GB, sugiere que acumula muchas rondas y variantes, no un unico adaptador ligero. No se han publicado datos de arquitectura del modelo base, contexto, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo base no identificado en la informacion disponible |
| Parametros totales | no disponible (depende del modelo base; el repo pesa 337,3 GB en total) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA, no un transformer completo. La innovacion esta en el procedimiento de entrenamiento: un bucle recursivo de autoedicion constitucional con Open Character Training. En cada ronda, el modelo revisa y edita su constitucion vigente, se entrena con DPO sobre pares derivados de esa constitucion y despues aplica un SFT introspectivo. La composicion de los adaptadores es secuencial: el modelo tras una etapa es el modelo base con los adaptadores de la cadena fusionados en orden hasta esa etapa (`round_001/dpo`, `round_001/sft`, `round_002/dpo`, ...), y cada adaptador se entreno sobre el modelo fusionado hasta la etapa inmediatamente anterior.

El repositorio conserva la trazabilidad completa del proceso: la constitucion inicial `C_000.md`, la constitucion usada en cada ronda y los ficheros `training_complete.json` con hiperparametros y estadisticas. Tambien incluye variantes fuera de la cadena, como `sft_epoch2` (el adaptador SFT de la ronda 1 entrenado durante mas epocas), cuya tarjeta indica como usarlo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA ni los hiperparametros concretos de DPO y SFT.

## Capacidades

- Edicion y refinamiento de constituciones de comportamiento de forma iterativa, con historial versionado por ronda.
- Alineacion de estilo y valores mediante DPO sobre preferencias derivadas de la constitucion vigente.
- Introspeccion guiada por SFT: el modelo se entrena sobre descripciones de su propio comportamiento.
- Composicion modular: los adaptadores pueden fusionarse en orden o aplicarse por separado segun la etapa.
- Compatibilidad con el ecosistema PEFT, lo que permite cargarlos sobre el modelo base correspondiente con `PeftModel`.
- Capacidades de generacion, razonamiento o codigo: no disponibles, ya que dependen enteramente del modelo base no identificado.
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion iterativa: reproducir el bucle de autoedicion constitucional partiendo de `C_000.md` y comparar las constituciones resultantes ronda a ronda para estudiar deriva de valores.
- Auditoria de deriva (value drift): el nombre del repositorio y la estructura por rondas permiten medir como cambian las preferencias del modelo entre `round_001` y rondas posteriores con evaluaciones fijas.
- Experimentos de Open Character Training: usar los adaptadores SFT introspectivos como linea base frente a metodos de alineacion clasicos como RLHF o DPO convencional.
- Analisis de composicion de adaptadores: evaluar el efecto de fusionar adaptadores en distinto orden para estudiar interacciones entre deltas LoRA.
- Docencia y divulgacion: el repositorio sirve como ejemplo tangible de un pipeline DPO + SFT con artefactos de entrenamiento completos (`training_complete.json`) para explicar el ciclo completo.
- Reutilizacion de la constitucion: extraer las constituciones por ronda como especificaciones de comportamiento para otros sistemas, sin necesidad de desplegar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no determinable sin conocer el modelo base; el almacenamiento del repositorio es de 337,3 GB, por lo que se recomienda descarga selectiva de las carpetas de etapa necesarias.
- GPU recomendadas: no disponible; dependera del modelo base sobre el que se apliquen los adaptadores.
- Compatibilidad con GPU de consumo: no disponible; los adaptadores LoRA en si son ligeros, pero el modelo base fusionado determina el requisito real.
- Despliegue: al ser PEFT, es compatible con las librerias del ecosistema Hugging Face (transformers + peft), y potencialmente con vLLM o TGI si el modelo base lo esta; llama.cpp y Ollama requeririan conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JinzhouWu/value-drift-oct-adapters | Adaptadores LoRA (PEFT) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Adaptadores LoRA genericos de la comunidad | Adaptadores LoRA (PEFT) | depende del base | depende del base | variable | Hugging Face |
| Modelos alineados con DPO publicados | Modelo completo o adaptador | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo base no se identifica en la informacion disponible; sin el, los adaptadores no son utilizables.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Cero descargas y un solo like: no hay evidencia de validacion por parte de la comunidad.
- El proceso de autoedicion constitucional puede producir deriva de valores no deseada entre rondas; es precisamente el fenomeno que el repositorio parece estudiar, no una garantia de calidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas y contexto: no disponibles; no debe asumirse soporte multilingue.
- El gran tamano del repositorio (337,3 GB) complica la descarga completa; conviene clonar solo las carpetas de etapa relevantes.
- Las variantes fuera de la cadena (por ejemplo `sft_epoch2`) no forman parte del pipeline secuencial y su uso debe seguir lo indicado en su tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/JinzhouWu/value-drift-oct-adapters
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
