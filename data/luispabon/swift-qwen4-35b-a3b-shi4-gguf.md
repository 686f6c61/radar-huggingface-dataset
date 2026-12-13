# luispabon/Swift-Qwen4-35B-A3B-SHI4-GGUF

## Resumen

Swift-Qwen4-35B-A3B-SHI4-GGUF es una cuantizacion no oficial del modelo Swift-Qwen4-35B-A3B, publicada por el usuario luispabon. Se trata de un artefacto GGUF que emplea el esquema propietario Shifter (`shifter-ggml-0.1`) y el perfil `qwen4-mapped-sq`, con un nucleo de expertos MoE enrutado denominado H512 SHI4, una cabeza de salida INT8 por canal y precision mixta en el resto de la red. El modelo base es una variante Swift del Qwen4-35B-A3B de Qwen/Alibaba Cloud, y esta pensado para ejecutarse en el runtime Shifter sobre hosts Linux con Vulkan.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de ejecutar un modelo MoE de gran tamano en hardware de consumo integrado (se probo en una AMD Radeon 780M con RADV PHOENIX), y por otro, introduce un formato de cuantizacion no compatible con llama.cpp estandar, lo que limita su adopcion a entornos que dispongan del runtime Shifter. El repositorio ocupa 44,3 GB e incluye el modelo principal, un sidecar Engram en Q8_0 y un proyector multimodal BF16.

El dato de parametros totales reportado en safetensors es de 21.526.570.889 (aproximadamente 21,5 mil millones), aunque el nombre del modelo hace referencia a "35B-A3B", lo que sugiere una discrepancia entre la nomenclatura comercial y el conteo real de pesos. Esta ficha refleja ambos datos y senala la inconsistencia cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo de expertos enrutado H512 SHI4; incluye capa MTP y sidecar Engram/PLE externo |
| Parametros totales | 21.526.570.889 (dato real en safetensors); la nomenclatura indica "35B-A3B" |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | capacidad configurada de 65536 en el ejemplo de despliegue; no verificada como limite funcional |
| Tipos de cuantizacion | SHI4 en el nucleo de expertos, INT8 por canal en la cabeza de salida, precision mixta en el resto; sidecar Engram en Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con esquema Shifter `shifter-ggml-0.1`, perfil `qwen4-mapped-sq`; no compatible con llama.cpp estandar |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Swift-Qwen4-35B-A3B, que a su vez deriva del Qwen4-35B-A3B. La arquitectura es un transformer con mezcla de expertos (MoE) enrutada, donde el nucleo de expertos se ha cuantizado con el esquema SHI4 (H512), mientras que la cabeza de salida usa INT8 por canal y el resto de capas mantiene precision mixta. El modelo conserva una capa MTP (multi-token prediction) integrada en el GGUF y un sidecar Engram/PLE externo, que se mantiene fuera del artefacto principal y se carga como fichero separado en Q8_0. El proyector multimodal se distribuye como `mmproj-BF16.gguf`.

La conversion se realizo desde los safetensors originales de Swift (no desde un BF16 de terceros) usando llama.cpp en la revision `65c49a2e29a4d87e03e2de4ad4a95141409a17e6` con `--outtype bf16 --no-ple`, y el ajuste y empaquetado se hicieron con shifter-780m en la revision `ae23d2a4ef6f8e790ffd6e0dec1a162313ca4c66`. No se importo ninguna propuesta MTP ajena. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat y configuracion de generacion embebidas del tokenizer Swift original.
- Procesamiento multimodal de imagenes: el proyector BF16 permite entrada de imagenes; en las pruebas de humo se transcribio una imagen de 864 x 352 con un error visible.
- Decodificacion especulativa mediante la capa MTP integrada, con una media de 3,25 tokens por ronda en texto y 3,61 en imagen segun las pruebas del autor.
- Razonamiento de multiples pasos y tool calling: la model card indica que las llamadas a herramientas y las anulaciones de razonamiento no se verificaron por separado.
- Soporte de etiquetas think segun la model card, aunque el runtime Shifter no implementa los campos `reasoning_budget_tokens` ni `thinking_budget_tokens`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware integrado AMD: el modelo esta pensado para ejecutarse en el runtime Shifter sobre Vulkan en GPUs integradas como la Radeon 780M, lo que permite prototipado local sin GPU dedicada. Es adecuado por su cuantizacion agresiva y el uso de decodificacion especulativa.
- Transcripcion y descripcion de imagenes en local: con el proyector BF16 y el sidecar Engram, se puede usar para OCR ligero o descripcion de capturas en entornos sin conectividad, como demuestra la prueba de humo con una imagen de 864 x 352.
- Asistente conversacional con contexto largo: la capacidad configurada de 65536 tokens permite mantener conversaciones extensas o procesar documentos largos, siempre que el runtime y el hardware lo soporten.
- Experimentacion con formatos de cuantizacion no estandar: util para investigadores que quieran evaluar el esquema Shifter frente a GGUF convencional en terminos de calidad y velocidad.
- Evaluacion de decodificacion especulativa con MTP: el modelo permite medir el impacto de la capa MTP en throughput en hardware de gama baja, con datos de referencia de 27,1 tokens/s en texto.
- Pruebas de integracion con Open WebUI: el ejemplo de despliegue usa `--name openwebui-main`, lo que facilita montar una interfaz web local para pruebas de usuario.
- Comparativa de calidad de cuantizacion: al derivar directamente de safetensors BF16 y no de una cuantizacion de terceros, sirve para estudiar la perdida de calidad introducida por SHI4 frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente pruebas de humo (smoke tests) del autor, que no constituyen benchmarks:

| Prueba | Hardware | Resultado |
|---|---|---|
| Texto | AMD Radeon 780M (RADV PHOENIX) | 2.322 tokens de prompt en 4,21 s; 1.904 tokens generados a 27,1 tokens/s; especulacion media de 3,25 tokens por ronda |
| Imagen (864 x 352) | AMD Radeon 780M (RADV PHOENIX) | 297 tokens de imagen en 310 ms; 184 tokens generados a 30,2 tokens/s; especulacion media de 3,61 tokens por ronda |

## Requisitos de hardware

- VRAM estimada: el modelo principal ocupa 21,64 GB en disco; el sidecar Engram Q8_0 ocupa 21,76 GB y el proyector BF16 0,90 GB. En total, aproximadamente 44,3 GB de almacenamiento, y la VRAM necesaria depende de si el runtime mantiene todos los artefactos residentes o los mapea parcialmente.
- GPU recomendadas: el autor solo documento pruebas en una AMD Radeon 780M con RADV (PHOENIX). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la prueba del autor en una GPU integrada AMD, aunque el rendimiento y la viabilidad dependen del runtime Shifter y de la gestion de memoria.
- Opciones de despliegue: exclusivamente el runtime Shifter (`serve.py` del repositorio shifter-780m) sobre Linux con Vulkan. llama.cpp estandar no puede cargar el artefacto principal. vLLM, TGI, Ollama y llama.cpp no son compatibles segun la model card.
- Latencia y throughput: 27,1 tokens/s en texto y 30,2 tokens/s en imagen en la Radeon 780M, con decodificacion especulativa activada (`--spec-k 3`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-SHI4-GGUF (este) | 21,5 B reales (nominal 35B-A3B) | 65536 configurados, no verificados | GGUF Shifter | Apache-2.0 | Solo runtime Shifter |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | safetensors | Apache-2.0 | Ecosistema estandar |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF convencional | Apache-2.0 | llama.cpp y derivados |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | safetensors | Apache-2.0 | Ecosistema estandar |

La comparativa se limita a la cadena de procedencia porque la informacion disponible no incluye especificaciones detalladas de los modelos alternativos. No se dispone de datos de rendimiento comparables entre estas variantes.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor indica explicitamente que la cuantizacion no esta respaldada por los autores upstream.
- Incompatibilidad con llama.cpp estandar: el artefacto principal solo carga en el runtime Shifter; el ecosistema de herramientas habitual (Ollama, vLLM, TGI, LM Studio) no es compatible.
- Contexto no verificado: la capacidad de 65536 configurada en el ejemplo no prueba que esa longitud funcione ni constituye un requisito minimo de hardware.
- Pruebas de humo, no benchmarks: los datos de rendimiento son observaciones puntuales del autor y no garantizan calidad ni throughput en otros entornos.
- Tool calling y razonamiento no verificados: la model card senala que las llamadas a herramientas y las anulaciones de razonamiento no se probaron por separado.
- Campos de presupuesto de razonamiento no implementados: Shifter no soporta `reasoning_budget_tokens` ni `thinking_budget_tokens`.
- Discrepancia de parametros: el nombre indica 35B-A3B pero el conteo real en safetensors es de 21,5 B; conviene verificar el modelo base antes de asumir capacidades.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo conversacional, se aplican los riesgos habituales.
- Idiomas: no disponibles; no se puede confirmar soporte multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero al ser una modificacion no oficial conviene revisar la licencia del modelo base y del Swift original antes de distribuirlo.
- Revision del runtime no establecida: el autor indica que la revision del codigo del runtime probado no se determino, por lo que la reproducibilidad no esta garantizada.
- Verificacion de integridad: se recomienda comprobar los SHA-256 de los tres ficheros antes de usar o redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luispabon/Swift-Qwen4-35B-A3B-SHI4-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Licencia de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/b4be5d497ee6c2ac6312aa32f88fdfead364422e/LICENSE
- Companeros GGUF del publicador: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/660ec6cb76afef682697c24d03c331ee2d9c0d05
- Model card del publicador de companeros: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/blob/660ec6cb76afef682697c24d03c331ee2d9c0d05/README.md
- Runtime Shifter: https://github.com/luispabon/shifter-780m/tree/ae23d2a4ef6f8e790ffd6e0dec1a162313ca4c66
- llama.cpp (revision usada en la conversion): https://github.com/ggml-org/llama.cpp/tree/65c49a2e29a4d87e03e2de4ad4a95141409a17e6
