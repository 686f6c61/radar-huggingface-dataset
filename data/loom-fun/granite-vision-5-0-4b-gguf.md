# loom-fun/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo multimodal de tipo image-text-to-text desarrollado por IBM, publicado en su repositorio `ibm-granite/granite-vision-5.0-4b`. La ficha que nos ocupa, `loom-fun/granite-vision-5.0-4b-GGUF`, es una conversion a formato GGUF realizada por el usuario loom-fun para servir como checkpoint de origen del paquete Loom de este modelo. No se trata, por tanto, de un modelo nuevo, sino de una distribucion cuantizada del checkpoint oficial de IBM en BF16.

El modelo resuelve tareas de comprension conjunta de imagen y texto: descripcion de imagenes, respuesta a preguntas visuales y conversacion multi-turno con soporte de imagenes. Su relevancia actual radica en que permite ejecutar un modelo de vision-lenguaje de 3.400 millones de parametros en hardware de consumo mediante cuantizacion Q4_K_M, manteniendo el torre de vision en F16 para preservar la fidelidad del codificador visual.

La arquitectura es la definida por IBM en la familia Granite 4 Vision, con un proyector identificado como `granite4_vision` y un mecanismo de mapeo deepstack. El contexto y los idiomas soportados no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), familia Granite 4 Vision, proyector `granite4_vision` con mapeo deepstack |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de texto) + F16 (torre de vision y proyector); el checkpoint original es BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de IBM que combina un modelo de lenguaje con una torre de vision y un proyector que alinea ambos espacios. En la conversion GGUF, el modelo de texto se cuantiza a Q4_K_M (tipo de fichero 15 en la nomenclatura de llama.cpp) y la torre de vision mas el proyector se mantienen en F16, lo que evita degradar la codificacion visual. El proyector se identifica como `granite4_vision` y emplea mapeo deepstack, una innovacion que inyecta caracteristicas visuales en multiples capas del modelo de lenguaje en lugar de solo en la entrada.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se recogen en la informacion proporcionada. La conversion se realizo con `convert_hf_to_gguf.py` y `llama-quantize` sobre la revision `3f336654d2c97e104c69039dbaa86aad50754069` del repositorio de IBM, sin aplicar imatrix. El autor valido la conversion frente a la implementacion de referencia en Hugging Face transformers 5.24 con `Granite4Vision` en float32 y decodificacion greedy: 119/119 tokens identicos en texto (4 prompts) y 107/107 tokens identicos en vision (4 imagenes de ejemplo), con una diferencia maxima de logprob de 0,147 sobre los cinco candidatos principales.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y razonamiento sobre el contenido de una imagen.
- Pipeline `image-text-to-text`, apto para entradas que combinan imagen y texto.
- Conversacion con imagenes intercaladas (el autor documenta el tratamiento del marcador de imagen y el salto de linea que anade mtmd).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de plantillas Jinja en llama.cpp mediante el flag `--jinja`.
- Tool calling, agentes, modo thinking, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo puede recibir una fotografia y generar texto descriptivo estructurado; su tamano de 3,4 B permite desplegarlo en una GPU de consumo con la cuantizacion Q4_K_M.
- Respuesta a preguntas sobre documentos escaneados: al combinar vision y texto, puede extraer informacion de capturas, formularios o diagramas en un flujo de conversacion con el usuario.
- Asistencia en accesibilidad: generacion de descripciones alternativas para imagenes en sitios web o aplicaciones, ejecutandose localmente para evitar enviar contenido sensible a servicios externos.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios dentro de un pipeline que use el modelo como primer filtro antes de la revision humana.
- Prototipado de asistentes multimodales en local: con llama.cpp y el fichero `mmproj` en F16, un desarrollador puede levantar un servidor compatible con la API de chat y probar interacciones imagen-texto sin depender de la nube.
- Analisis de capturas de pantalla en herramientas de soporte tecnico: el modelo puede interpretar una captura enviada por el usuario y describir el error visible, integrandose en un flujo conversacional multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento recogido es la validacion de equivalencia numerica frente a la implementacion de referencia de Hugging Face: 119/119 tokens identicos en texto y 107/107 en vision, con diferencias maximas de logprob de 0,139 y 0,147 respectivamente.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,3 GB; el fichero Q4_K_M del modelo de texto mas el `mmproj` F16 caben en torno a 3-4 GB de VRAM, aunque la cifra exacta no esta publicada.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090).
- GPU profesionales: A100, H100 y similares son compatibles pero sobredimensionadas para este tamano.
- Despliegue: llama.cpp con soporte de Granite 4 Vision (proyector `granite4_vision` y mapeo deepstack). El autor indica que la conversion de texto de este checkpoint requiere la version de llama.cpp con el PR ggml-org/llama.cpp#32237, fusionado el 2026-11-13. Comando de ejemplo: `llama-server -m granite-vision-5.0-4b-Q4_K_M.gguf --mmproj mmproj-granite-vision-5.0-4b-F16.gguf --jinja`.
- vLLM, TGI, Ollama: no se documenta compatibilidad en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, este modelo se situa en la categoria de vision-lenguaje de ~3-4 B de parametros con licencia Apache 2.0 y distribucion en GGUF, lo que lo hace comparable en formato de despliegue a otras conversiones GGUF de modelos multimodales de ese rango, pero no se aportan cifras para contrastar.

## Limitaciones y advertencias

- La ficha corresponde a una conversion de terceros (loom-fun), no al modelo oficial de IBM; la responsabilidad de la cuantizacion recae en el autor de la conversion.
- El modelo de texto se distribuye en Q4_K_M, una cuantizacion con perdida; para maxima fidelidad debe usarse el checkpoint BF16 original de IBM.
- La torre de vision se mantiene en F16, por lo que el consumo de VRAM del `mmproj` no se reduce con la cuantizacion.
- Requiere una version de llama.cpp con soporte de Granite 4 Vision y del PR #32237 para la conversion de texto; versiones anteriores pueden fallar al cargar el modelo.
- Diferencia de prompt documentada: llama.cpp anade `\n` tras los embeddings de imagen, por lo que un prompt en bruto usa el marcador de media sin el salto de linea que escribe la plantilla de Hugging Face.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar cobertura multilingue ni contextos largos.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; como todo modelo generativo, puede producir descripciones inexactas de imagenes.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion del modelo base de IBM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/loom-fun/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- PR de llama.cpp para la conversion de texto: https://github.com/ggml-org/llama.cpp/pull/32237
