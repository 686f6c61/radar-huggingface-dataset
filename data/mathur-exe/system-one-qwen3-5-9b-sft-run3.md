# mathur-exe/system-one-qwen3.5-9b-sft-run3

## Resumen

System One extractor es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B desarrollado por el usuario mathur-exe, orientado especificamente a la extraccion de JSON guiada por esquema. El modelo parte del backbone de texto de Qwen/Qwen3.5-9B y se ha entrenado con un adaptador LoRA que posteriormente se fusiono en pesos BF16, dando como resultado un checkpoint de 8.953.803.264 parametros que se carga como cualquier modelo de texto de la familia Qwen3.5.

El modelo se creo para participar en el Interfaze System-1 Extraction Challenge, una tarea en la que el sistema recibe un documento y un esquema y debe devolver un unico objeto JSON que lo cumpla. Frente al modelo base, el ajuste busca mejorar la adherencia al esquema, la validez sintactica del JSON y la cobertura de hojas (leaf matching) en documentos largos.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy concreto (extraccion estructurada de esquemas) donde los modelos generalistas suelen fallar; por otro, muestra un ajuste fino ligero (757 filas, 48 actualizaciones) sobre un modelo de ~9B, lo que permite desplegarlo en infraestructura modesta. El contexto de entrenamiento es de 32.768 tokens, con 2.048 reservados para la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto Qwen3.5 (atencion lineal + atencion completa y MLP), adaptador LoRA fusionado en BF16 |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (2.048 reservados para salida) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3.5-9B) |
| Licencia | no disponible; el autor indica que sigue la licencia del modelo base |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de texto de la familia Qwen3.5, que combina capas de atencion lineal (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`) con capas de atencion completa (`q/k/v/o_proj`) y bloques MLP (`gate/up/down_proj`). Sobre esa base se aplico un LoRA de rango 32 y alpha 64 con dropout 0,05 en todas esas proyecciones, que despues se fusiono en los pesos BF16. El resultado se carga con la libreria transformers como un modelo Qwen3.5 de texto convencional.

El entrenamiento uso AdamW con learning rate 1e-4, schedule coseno con 5% de warmup, gradient clipping de 1,0, 16 filas por actualizacion, una epoca y semilla 42, completando 48 de 48 actualizaciones. El dataset consta de 757 filas: 492 registros del split de entrenamiento de `interfaze-ai/system-one-extraction` mas 265 variantes deterministas de pregunta y esquema sobre los mismos documentos; los registros de evaluacion se mantuvieron fuera. La perdida se calcula solo sobre la respuesta JSON y se normaliza por ejemplo (la perdida de tokens de cada fila se divide por la longitud de su respuesta antes de promediar en el batch), de modo que las respuestas largas no dominan la actualizacion. Las filas se barajaron entre longitudes y el contexto de entrenamiento fue de 32.768 tokens.

## Capacidades

- Extraccion de JSON guiada por esquema: devuelve un unico objeto JSON que sigue el esquema indicado en el prompt.
- Salida estructurada valida: en el panel de desarrollo de 10 filas obtuvo 10/10 JSON validos.
- Razonamiento de documento largo: contexto de 32.768 tokens, adecuado para transcritos y documentos extensos.
- Conversacion multi-turno: la model card lo etiqueta como `conversational` y usa la plantilla de chat incluida.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`, pensada para despliegue como endpoint de inferencia.
- Modo thinking: la plantilla admite el parametro `enable_thinking`, pero el autor recomienda desactivarlo para esta tarea.
- Capacidades multilingues: no disponible (no documentadas por el autor).
- Tool calling / function calling: no disponible (no documentado).
- Vision o audio: no, es un modelo solo de texto.

## Casos de uso

- Extraccion de campos de contratos y facturas: se envia el documento junto con un esquema JSON y el modelo devuelve los campos rellenados; el contexto de 32.768 tokens permite procesar contratos completos sin trocear.
- Procesamiento de transcritos de reuniones: extraccion de acuerdos, asistentes, decisiones y acciones a partir de transcripciones largas; el autor senala que es la categoria mas debil, por lo que conviene validar la salida con un esquema estricto.
- Enriquecimiento de datos en pipelines ETL: el modelo actua como paso de normalizacion que convierte texto libre en registros JSON listos para base de datos, con validacion posterior contra el esquema.
- Relleno de formularios y tickets de soporte: a partir de un correo o ticket, extraer categoria, prioridad, producto y datos de contacto en un objeto JSON consumible por el CRM.
- Extraccion de metadatos bibliograficos o de articulos: titulo, autores, ano, DOI y resumen a partir de texto no estructurado, con el esquema como contrato de salida.
- Generacion de datos sinteticos estructurados: usar el modelo para producir JSON de ejemplo que respeten un esquema, util para pruebas de integracion o para aumentar datasets.
- Servicio de extraccion como endpoint: desplegado con vLLM (`--max-model-len 32768 --default-chat-template-kwargs '{"enable_thinking": false}'`) y decodificacion greedy, expuesto como API interna de extraccion.

## Benchmarks y rendimiento

El autor no ha ejecutado el benchmark completo de practica EvalRouter de 28 filas. Sobre un panel fijo de desarrollo de 10 filas (dos por categoria, decodificacion greedy, puntuado con una reimplementacion local de JSON leaf matching) obtuvo:

| Metrica | system-one-qwen3.5-9b-sft-run3 | system-one-qwen3.5-9b-sft (hermano, perdida ponderada por tokens) |
|---|---|---|
| Leaf score medio | 63,7% | 64,1% |
| JSON valido | 10/10 | no disponible |

El propio autor advierte que este panel de 10 filas influyo en las decisiones de diseno y no es un test ciego, por lo que los numeros deben tomarse como indicativos y no como evaluacion definitiva.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 18 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 32.768 tokens se recomienda al menos 24-32 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB para pesos; en 4 bits, en torno a 5-6 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion en BF16; RTX 4090 (24 GB) puede servir en BF16 con contexto reducido o con cuantizacion.
- GPU de consumo: si cabe en RTX 4090 y, con cuantizacion 4 bits, en GPUs de 8-12 GB, siempre que se genere la cuantizacion a partir de los pesos safetensors.
- Despliegue: vLLM es la opcion documentada por el autor; tambien es compatible con TGI y transformers. Para llama.cpp u Ollama habria que convertir previamente los pesos a GGUF.
- Latencia y throughput: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| system-one-qwen3.5-9b-sft-run3 | 8,95B | 32.768 | Extraccion JSON guiada por esquema | Sigue la del base (no detallada) | Hugging Face, 0 descargas |
| system-one-qwen3.5-9b-sft (hermano) | no disponible | no disponible | Extraccion JSON, perdida ponderada por tokens | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | Modelo generalista de texto | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (por ejemplo, modelos especializados en salida estructurada de otros proveedores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste fino muy pequeno (757 filas, 48 actualizaciones); la capacidad de generalizacion fuera del dominio de extraccion es limitada.
- El autor reconoce que los transcritos de reuniones largos siguen siendo la categoria mas debil.
- El panel de evaluacion de 10 filas influyo en el diseno y no es un test ciego; no hay resultados sobre el benchmark completo de 28 filas.
- La licencia no esta detallada y depende del modelo base Qwen3.5-9B; antes de uso comercial hay que verificar los terminos de esa licencia.
- No se documentan idiomas soportados ni sesgos conocidos; al heredar el modelo base, arrastra sus sesgos y limitaciones linguisticas.
- Riesgo de alucinacion en campos no presentes en el documento: conviene validar la salida contra el esquema y aplicar reglas de negocio.
- El autor recomienda decodificacion greedy y thinking desactivado; usar otras configuraciones puede degradar la adherencia al esquema.
- No hay versiones cuantizadas publicadas ni mediciones de latencia o throughput.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mathur-exe/system-one-qwen3.5-9b-sft-run3
- Modelo hermano: https://huggingface.co/mathur-exe/system-one-qwen3.5-9b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Paper, blog o demo: no disponibles en la informacion proporcionada.
