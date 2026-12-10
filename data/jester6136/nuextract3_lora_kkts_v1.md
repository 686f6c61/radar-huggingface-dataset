# jester6136/nuextract3_lora_kkts_v1

## Resumen

NuExtract3 LoRA: Bản kê khai tài sản, thu nhập (v1) es un adaptador LoRA publicado por el usuario jester6136 sobre el modelo base numind/NuExtract3, orientado a la extraccion estructurada de datos a partir de documentos escaneados. En concreto, el adaptador convierte declaraciones de bienes e ingresos vietnamitas (PDF escaneados) en JSON siguiendo una plantilla predefinida que se envia en cada peticion. El modelo esta pensado para un caso de uso muy acotado dentro de un flujo de digitalizacion documental administrativa.

Tecnicamente se trata de un adaptador PEFT con rango 16 y alpha 16, entrenado durante una epoca (checkpoint epoch 1) sobre el modelo base multimodal NuExtract3, que acepta imagenes de las paginas del documento como entrada. El adaptador se sirve con vLLM mediante `--enable-lora` y se invoca como un modelo independiente (`kkts-lora`). El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo base.

Su relevancia es limitada y experimental: el propio autor indica que solo lo ha probado con una declaracion de 6 paginas (25,7k tokens de entrada y 2,2k de salida) y documenta errores en la lectura de cantidades monetarias escritas al estilo vietnamita. No obstante, ilustra un patron util: adaptar un extractor de documentos multimodal a un formulario administrativo concreto mediante LoRA de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base multimodal numind/NuExtract3 |
| Parametros totales | no disponible (el adaptador LoRA con r=16 no publica recuento; el modelo base no se detalla en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de servicio con `--max-model-len=65536`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 entrenado con PEFT 0.20 sobre numind/NuExtract3, un modelo base orientado a extraccion de documentos que procesa imagenes de paginas completas. El entrenamiento se detuvo en el checkpoint de la primera epoca. La entrada no es solo la primera pagina: el flujo previsto envia una imagen por cada pagina del documento (hasta 16 imagenes por prompt segun la configuracion de vLLM mostrada), y la salida es un JSON que sigue una plantilla especifica del formulario.

La innovacion principal no esta en la arquitectura sino en el flujo de uso: la plantilla de extraccion (`ke_khai_tai_san_lora_v1.nuextract-template.json`) no forma parte del prompt de texto, sino que se inyecta mediante `chat_template_kwargs` junto con `enable_thinking: False`. El preprocesado de imagenes tambien esta fijado: cada pagina se renderiza a 1654 px de ancho y se redimensiona a 1654x2339 (A4 a 200 DPI) en PNG. El autor menciona un adaptador hermano (CTTT) servido en el mismo repositorio `cttt-module` con vLLM, lo que sugiere un pipeline de varios adaptadores especializados sobre la misma base.

## Capacidades

- Extraccion estructurada de documentos: convierte declaraciones de bienes e ingresos escaneadas en JSON conforme a una plantilla.
- Procesamiento multimodal de multiples paginas: acepta una imagen por pagina (hasta 16 imagenes por prompt en la configuracion de ejemplo).
- Salida JSON guiada por plantilla inyectada via `chat_template_kwargs`.
- Manejo de contexto largo: ventana configurada de 65.536 tokens, suficiente para documentos de varias decenas de paginas.
- Modo sin razonamiento explicito (`enable_thinking: False`) para reducir latencia y tokens de salida.
- Servido como adaptador LoRA en vLLM, lo que permite compartir el modelo base con otros adaptadores.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de declaraciones de bienes e ingresos: el modelo recibe las imagenes de todas las paginas de una declaracion vietnamita y devuelve un JSON con los campos del formulario (informacion general, tierras, viviendas, ingresos), listo para cargar en un sistema de gestion administrativa.
- Migracion de expedientes en papel a base de datos: un pipeline por lotes puede renderizar cada PDF a 200 DPI, enviar las paginas al adaptador servido en vLLM y almacenar el JSON resultante, con validacion posterior de los campos monetarios.
- Verificacion y auditoria documental: al devolver una estructura fija, permite comparar declaraciones de distintos ejercicios y detectar campos vacios o inconsistentes de forma automatica.
- Integracion en back-office publico: el formato JSON estandarizado facilita la revision por parte de funcionarios sobre un visor que resalta los campos extraidos.
- Prototipado de extractores especializados: sirve como plantilla para crear adaptadores LoRA equivalentes sobre NuExtract3 para otros formularios administrativos, reutilizando el mismo modelo base y servidor vLLM.
- Despliegue multi-adaptador en una sola GPU: gracias al servido LoRA de vLLM, se puede mantener NuExtract3 cargado una vez y alternar entre este adaptador y otros (como el CTTT) segun el tipo de documento.
- Extraccion con contexto largo: documentos de hasta decenas de paginas caben en la ventana de 65.536 tokens configurada, evitando dividir el expediente en fragmentos que perderian coherencia entre paginas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba cualitativa sobre una declaracion de 6 paginas (25,7k tokens de entrada, 2,2k tokens de salida), en la que los campos de informacion general, tierras, viviendas e ingresos se extrajeron correctamente, con errores documentados en las cantidades monetarias.

## Requisitos de hardware

- VRAM: no disponible de forma exacta; depende del modelo base NuExtract3 y de la cuantizacion elegida, no del adaptador (0,1 GB). Con contexto de 65.536 tokens y hasta 16 imagenes por prompt, la memoria de activaciones y cache KV es el factor dominante.
- GPU recomendadas: no disponible en la informacion proporcionada; por el contexto largo y la carga multimodal, se requiere una GPU con memoria amplia (gama profesional tipo A100/H100 o equivalentes), aunque no se confirma en la model card.
- GPU de consumo: no confirmado. El contexto de 65.536 tokens y multiples imagenes hacen improbable un despliegue comodo en GPUs de consumo con poca VRAM, pero no hay datos oficiales.
- Despliegue: vLLM con `--enable-lora --max-lora-rank=16 --lora-modules kkts-lora=jester6136/nuextract3_lora_kkts_v1 --trust-remote-code --max-model-len=65536 --limit-mm-per-prompt '{"image":16,"video":0}' --chat-template-content-format=openai`.
- Otros motores (llama.cpp, Ollama, TGI): no documentados para este adaptador.
- Latencia y throughput: no disponibles; solo se conoce el volumen de una prueba (25,7k tokens de entrada, 2,2k de salida).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jester6136/nuextract3_lora_kkts_v1 | LoRA sobre NuExtract3 (multimodal) | 65.536 (configurado) | vi | Apache 2.0 | Especializado en un formulario concreto; sin benchmarks publicos |
| numind/NuExtract3 (modelo base) | Modelo multimodal de extraccion de documentos | no disponible | no disponible | no disponible en la informacion | Base generica; el adaptador hereda sus capacidades y limitaciones |
| Otros adaptadores del mismo autor (CTTT, repo cttt-module) | LoRA sobre la misma base | 65.536 (mismo servidor) | vi | no disponible | Mismo pipeline de preprocesado y servido conjunto en vLLM |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas no es posible.

## Limitaciones y advertencias

- Errores documentados en cantidades monetarias: el modelo confunde el formato vietnamita de miles y millones (por ejemplo, `36.900.000` se lee como `369000000`, y `71,9 millones` como `719000000`). Es obligatorio validar y corregir los campos de importe antes de usarlos.
- Validacion empirica minima: solo se ha probado con una declaracion de 6 paginas; no hay evidencia sobre otros formatos, calidades de escaneo o ejercicios distintos.
- Alcance restringido: el adaptador esta entrenado para un unico tipo de formulario (declaracion de bienes e ingresos vietnamita); fuera de ese dominio su comportamiento no esta garantizado.
- Idioma: solo se declara vietnamita; no hay soporte multilingue documentado.
- Dependencia de la plantilla: el JSON de salida depende de que se envie correctamente la plantilla via `chat_template_kwargs`; sin ella el resultado puede no ajustarse al esquema esperado.
- Dependencia del preprocesado: el pipeline exige renderizar cada pagina a 1654x2339 (A4, 200 DPI); desviarse de esa preparacion puede degradar la extraccion.
- Riesgo de alucinacion: como cualquier modelo generativo, puede rellenar campos ausentes o inventar valores; se recomienda marcar campos no encontrados como nulos y revisar manualmente.
- Sesgos: no documentados, pero pueden heredarse del modelo base y de los datos de entrenamiento, no descritos en la model card.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia del modelo base NuExtract3 antes de un uso comercial en produccion.
- Madurez: repositorio con 0 descargas y 0 likes, publicado y actualizado el mismo dia; tratar como prototipo experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jester6136/nuextract3_lora_kkts_v1
- Modelo base: https://huggingface.co/numind/NuExtract3
- Repositorio del autor con el servidor de adaptadores: https://github.com/Jester6136/cttt-module
- Plantilla de extraccion (dentro del repo del modelo): `templates/ke_khai_tai_san_lora_v1.nuextract-template.json`
