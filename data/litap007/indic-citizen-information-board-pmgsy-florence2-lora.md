# Litap007/indic-citizen-information-board-pmgsy-florence2-lora

## Resumen

`indic-citizen-information-board-pmgsy-florence2-lora` es un adaptador LoRA (r=32, alpha=64) sobre el modelo vision-language `microsoft/Florence-2-base`, publicado por el usuario Litap007. Su proposito es la extraccion de texto multilingue y la generacion de salida estructurada a partir de imagenes de carteles y paneles informativos (boards y sign boards) en seis idiomas indicos: hindi, marathi, telugu, kannada, tamil y malayo.

El adaptador aborda un problema concreto de digitalizacion documental: la lectura de rotulos con layouts diversos y escrituras tanto devanagari como dravidicas, con extraccion de pares clave-valor. Se distribuye como pesos PEFT en formato safetensors y requiere cargar el modelo base Florence-2-base con `trust_remote_code=True` y superponer el adaptador mediante `PeftModel`.

Es relevante para proyectos de OCR y DocVQA en contextos administrativos o de informacion ciudadana en la India, donde los modelos genericos tienen cobertura limitada de escrituras dravidicas. El autor indica que los detalles de arquitectura, metricas por idioma y estudios de ablacion se reservan para un articulo de investigacion aun no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Florence-2-base (transformer encoder-decoder) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA r=32, alpha=64; el modelo base Florence-2-base tiene ~0,23B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea `torch.float32`) |
| Idiomas soportados | Hindi (hi), marathi (mr), telugu (te), kannada (kn), tamil (ta), malayo (ml); tags de Hugging Face incluyen tambien en y bn |
| Licencia | MIT |
| Formato de pesos | PEFT / safetensors (adaptador LoRA sobre `microsoft/Florence-2-base`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `microsoft/Florence-2-base`, un modelo vision-language de tipo transformer encoder-decoder con prompts basados en tareas (por ejemplo `<OCR_WITH_REGION>`). La adaptacion se realiza mediante LoRA con rango 32 y alpha 64, lo que permite ajustar el modelo base sin modificar sus pesos originales y mantener un repositorio de tamano reducido (0,0 GB segun Hugging Face).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El autor menciona que el adaptador se entrena sobre imagenes reales y sinteticas de carteles con layouts diversos y escrituras devanagari y dravidicas, y que la evaluacion se centra en Character Error Rate (CER), Normalized Edit Distance / ANLS, Numeric Entity Recall y Structural Adherence. El entorno de pruebas documentado es Apple Silicon (macOS, MPS) con Python 3.11, `transformers==4.46.3`, `tokenizers==0.20.3`, `datasets==3.2.0`, `peft==0.13.2` y `huggingface_hub==0.36.2`.

## Capacidades

- Extraccion de texto (OCR) de imagenes de carteles y paneles informativos en seis idiomas indicos.
- Generacion de salida estructurada con pares clave-valor a partir de imagenes de boards.
- Soporte de prompts de tarea de Florence-2, como `<OCR_WITH_REGION>`.
- Manejo de layouts diversos y de dos familias de escritura: devanagari (hindi, marathi) y dravidica (telugu, kannada, tamil, malayo).
- Pipeline `image-to-text` con integracion via `transformers` y `peft`.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento (etiquetas think), vision adicional, audio ni generacion de codigo.

## Casos de uso

- Digitalizacion de paneles informativos publicos: el adaptador puede procesar fotografias de carteles administrativos o de programas ciudadanos y extraer el texto y los campos clave para alimentar bases de datos o sistemas de gestion documental.
- Extraccion de datos de carteles PMGSY y programas rurales: el nombre del repositorio apunta a paneles de programas de carreteras rurales; el modelo permite convertir esos rotulos en registros estructurados para auditoria o seguimiento.
- OCR multilingue en contextos de gobierno electronico: util para digitalizar avisos y rotulos en hindi, marathi, telugu, kannada, tamil y malayo en un unico pipeline, evitando mantener seis modelos separados.
- Investigacion en DocVQA indico: sirve como punto de partida para experimentos de pregunta-respuesta documental y extraccion estructurada en escrituras con poca cobertura en modelos genericos.
- Procesamiento por lotes de imagenes de campo: al ser un adaptador LoRA ligero sobre Florence-2-base, puede desplegarse en entornos con recursos moderados (incluido Apple Silicon con MPS) para procesar lotes de fotografias de carteles.
- Preprocesamiento para sistemas de trazabilidad: la extraccion de entidades numericas (Numeric Entity Recall) permite recuperar identificadores, importes o codigos de los carteles y pasarlos a un sistema posterior con post-procesado regex.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las metricas por idioma (CER, ANLS, Numeric Entity Recall y Structural Adherence) se reservan para un articulo de investigacion aun no publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre Florence-2-base (~0,23B parametros), la huella es reducida y el ejemplo oficial usa `torch.float32`.
- GPU recomendadas: no se especifican; el autor documenta pruebas en Apple Silicon con MPS.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: `transformers` + `peft` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Florence-2-base + LoRA) | Base ~0,23B + LoRA r=32 | No disponible | OCR y extraccion estructurada en 6 idiomas indicos | MIT | Hugging Face (65 descargas) |
| `microsoft/Florence-2-base` | ~0,23B | No disponible | Vision-language generalista | MIT | Hugging Face |
| `microsoft/Florence-2-large` | ~0,77B | No disponible | Vision-language generalista | MIT | Hugging Face |
| Modelos OCR indicos especializados | No disponible | No disponible | OCR de escrituras indicas | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento puede degradarse en imagenes muy borrosas, ocluidas, de baja resolucion o con inclinacion severa.
- La precision a nivel de caracter varia entre escrituras por la cobertura del tokenizer base; las escrituras dravidicas suelen presentar mayor fragmentacion de subpalabras que el devanagari.
- Para salida JSON estricta se recomienda incluir post-procesado ligero o parseo con regex.
- No hay metricas publicadas ni articulo asociado disponible; la evaluacion no es verificable de forma independiente.
- El modelo esta pensado para investigacion y desarrollo; no se documentan garantias para uso en produccion critica.
- La licencia MIT del adaptador no exime de revisar las condiciones del modelo base `microsoft/Florence-2-base` y de su codigo con `trust_remote_code`.
- No se documentan sesgos conocidos ni cobertura de idiomas fuera de los seis indicos listados (los tags de Hugging Face incluyen en y bn, pero la model card no los detalla).

## Enlaces

- Hugging Face: https://huggingface.co/Litap007/indic-citizen-information-board-pmgsy-florence2-lora
- Modelo base: https://huggingface.co/microsoft/Florence-2-base
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Florence-2 en transformers: https://huggingface.co/docs/transformers/model_doc/florence2
