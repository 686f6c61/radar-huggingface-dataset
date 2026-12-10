# Ertugrul1611/AKIL-2.0-107M-GGUF

## Resumen

AKIL 2.0 (107M) es un modelo de lenguaje conversacional en turco entrenado desde cero, desarrollado por Ertugrul1611 (Ertuğrul Akkuş). El repositorio reseñado contiene exclusivamente los pesos cuantizados en formato GGUF del modelo base `Ertugrul1611/AKIL-2.0-107M`, preparados para su uso con llama.cpp y Ollama. Con 106.992.128 parámetros, se posiciona como un modelo extremadamente compacto orientado a experimentación e investigación más que a uso productivo.

El modelo se distribuye en cinco niveles de cuantización (f16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), con un tamaño que va desde los 215 MB del f16 hasta los 73 MB del Q4_K_M. La ventana de contexto es de 2048 tokens y la tokenización SentencePiece es idéntica entre transformers y llama.cpp según las mediciones del autor (sin diferencias en 308 textos de prueba). El autor lo describe explícitamente como un modelo de investigación y no como un asistente.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de modelo lingüístico turco entrenado íntegramente desde cero fuera de los grandes laboratorios; por otro, sirve como referencia de las capacidades y límites reales de un transformer de ~107M parámetros en una lengua de recursos medios como el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 106.992.128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |
| Tokenizador | SentencePiece |
| Tamano del repo | 0,6 GB |
| Plantilla de chat | ChatML (incluida en el GGUF y en el Modelfile) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo transformer decoder-only entrenado desde cero (etiqueta `from-scratch`). No se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion exacta del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. El autor remite a la model card del modelo base para los detalles de medicion, capacidades y limites.

La innovacion tecnica documentada en esta ficha se limita al proceso de cuantizacion y a su validacion: el autor reporta que la version f16 reproduce las mismas respuestas que la version de transformers en 8 de 8 prompts con generacion greedy, mientras que Q8_0 coincide en 7 de 8 prompts con un incremento de perplejidad del 0,14 % respecto a f16. Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M presentan incrementos de perplejidad del 0,49 %, 1,03 % y 2,06 % respectivamente. La perplejidad se midio con `llama-perplexity` sobre 488 parrafos FLORES en turco del benchmark Belebele, con ventana de 512 tokens y ejecucion en CPU.

## Capacidades

- Generacion de texto conversacional en turco con plantilla ChatML.
- Respuesta con citas a contexto proporcionado: si se incluyen parrafos en el mensaje de sistema bajo el encabezado `Bilgiler:` con formato `[1] ...`, `[2] ...`, el modelo responde citando `[n]`. El autor advierte que su conocimiento memorizado es debil.
- Soporte de un formato de herramientas simple (`<arac>hesap: ...</arac>`) con un ejecutor de ejemplo disponible en el repositorio del modelo base.
- Capacidad multilingue: no disponible; el modelo esta entrenado solo para turco.
- No dispone de modo de razonamiento extendido, vision, audio ni otras capacidades multimodales segun la informacion disponible.
- No se documenta soporte nativo de function calling estructurado (JSON schema) mas alla del formato de herramientas mencionado.

## Casos de uso

- Investigacion academica sobre modelos de lenguaje de bajo parametraje en turco: el modelo sirve como linea base reproducible para estudiar el comportamiento de transformers de ~100M parametros en una lengua de recursos medios, con pesos abiertos y licencia permisiva.
- Despliegue en dispositivos con recursos muy limitados: con 73 MB en Q4_K_M y 2048 tokens de contexto, puede ejecutarse en Raspberry Pi, moviles de gama media o navegadores mediante llama.cpp, para tareas de generacion de texto corto offline.
- Generacion aumentada por recuperacion (RAG) muy ligera: el modelo acepta contexto en el mensaje de sistema y responde con citas `[n]`, lo que permite prototipos de respuesta extractiva sobre documentos turcos en entornos sin GPU.
- Experimentos de cuantizacion y evaluacion de perplejidad: el repositorio incluye cinco niveles de cuantizacion con mediciones de perplejidad documentadas, util para estudiar el compromiso tamano-calidad en modelos pequenos.
- Educacion y docencia: sirve para demostrar en clase el funcionamiento de un pipeline completo (tokenizacion SentencePiece, plantilla ChatML, inferencia con llama.cpp u Ollama) sin requerir hardware especializado.
- Pruebas de integracion con Ollama y llama.cpp: el Modelfile y las etiquetas de Ollama (`latest`, `q8_0`, `q6_k`, `q5_k_m`, `q4_k_m`, `f16`) permiten validar rapidamente pipelines de despliegue local.
- Generacion de texto creativo corto en turco (poemas, eslóganes, microrelatos) en entornos de prototipado, asumiendo la necesidad de revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la perplejidad relativa de las cuantizaciones respecto a f16, medida sobre 488 parrafos FLORES turcos de Belebele:

| Cuantizacion | Tamano | Incremento de perplejidad vs f16 | Coincidencia con transformers (8 prompts) |
|---|---|---|---|
| f16 | 215 MB | 0 % (referencia) | 8 de 8 |
| Q8_0 | 115 MB | +0,14 % | 7 de 8 |
| Q6_K | 94 MB | +0,49 % | no disponible |
| Q5_K_M | 82 MB | +1,03 % | no disponible |
| Q4_K_M | 73 MB | +2,06 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; aproximadamente 215 MB en f16 y 73 MB en Q4_K_M, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para este modelo; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de memoria; tambien en iGPU y en dispositivos ARM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (etiquetas `latest`, `q8_0`, `q6_k`, `q5_k_m`, `q4_k_m`, `f16`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible. Las mediciones de perplejidad del autor se realizaron en CPU, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, se puede contrastar con otras familias de modelos pequenos, aunque sin cifras de rendimiento verificables:

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| AKIL 2.0 107M | 107M | 2048 | Apache 2.0 | Turco | GGUF, safetensors |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Multilingue | safetensors, GGUF |
| SmolLM2-135M | 135M | 8192 | Apache 2.0 | Ingles principalmente | safetensors, GGUF |
| Gemma 2 2B | 2,6B | 8192 | Gemma license | Multilingue | safetensors, GGUF |

La comparacion de rendimiento con estas alternativas no esta disponible en la informacion proporcionada; ademas, AKIL 2.0 esta especializado en turco y entrenado desde cero, lo que limita la comparabilidad directa con modelos multilingues de mayor tamano.

## Limitaciones y advertencias

- El autor lo declara explicitamente como modelo de investigacion y no como asistente: inventa informacion y comete errores de calculo.
- No ha recibido entrenamiento de rechazo de peticiones daninas; el autor remite a la seccion de seguridad de la model card del modelo base.
- Conocimiento memorizado debil: para preguntas factuales requiere contexto inyectado en el mensaje de sistema y responde con citas.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta turco; no hay capacidades multilingues documentadas.
- Licencia Apache 2.0, pero los nombres AKIL y AKIL AI y el logotipo son marcas de Ertuğrul Akkuş y quedan excluidos de la licencia (clausula 6): no se puede distribuir un modelo modificado, aplicacion o servicio bajo esos nombres sin permiso escrito. Al redistribuir debe conservarse el archivo `NOTICE`.
- El modelo base y sus datos de entrenamiento no estan documentados en detalle en la informacion disponible, lo que dificulta auditar sesgos o procedencia de datos.
- Riesgo de alucinacion elevado por el reducido numero de parametros; no recomendado para produccion sin supervision humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M-GGUF
- Modelo base: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M
- Perfil del autor: https://huggingface.co/Ertugrul1611
- Ollama (modelo publicado): https://ollama.com/ertugrul001/AKIL2-107M
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Benchmark Belebele (FLORES): https://github.com/facebookresearch/belebele
