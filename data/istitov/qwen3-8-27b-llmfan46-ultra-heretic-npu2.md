# istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2

## Resumen

Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 es una conversión comunitaria no oficial del modelo denso Qwen3.8-27B de Alibaba Qwen, en la variante Heretic sin censura publicada por llmfan46, empaquetada en formato Q4NX para ejecutarse exclusivamente sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. El modelo conserva la cabeza de predicción multi-token (MTP) del original, acepta entradas de texto e imagen y no ha sido reentrenado: el trabajo de este repositorio se limita a recuantizar y reempaquetar los pesos del modelo base.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible ejecutar un modelo denso de 27.000 millones de parámetros en local sobre la NPU integrada de un portátil Ryzen AI, sin GPU dedicada ni servicio en la nube. Por otro, ilustra el ecosistema de variantes "abliterated" o "heretic", que modifican los pesos para suprimir rechazos, con el coste de calidad asociado y las advertencias de contenido que ello implica.

El repositorio ocupa 18,1 GB, no es un GGUF y no carga en Transformers, llama.cpp ni Ollama. La decodificación medida es de 1,4 a 2,7 tokens por segundo en un Ryzen AI 9 HX 370, con una ventana de contexto de 4.096 tokens por defecto y un máximo de 8.192.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de prediccion multi-token (MTP); modelo base Qwen3.8-27B |
| Parametros totales | 27.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens por defecto; maximo 8.192 |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM, layout Q4_K); unica variante publicada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no GGUF, no safetensors); tamano del repo 18,1 GB |
| Runtime | FastFlowLM 1.0.7 probado; 1.0.12 solo con prompt corto |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) |
| Modalidad | Texto e imagen (pipeline image-text-to-text) |
| Descargas / likes | 72 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27.000 millones de parametros con una cabeza de prediccion multi-token (MTP) que actua como borrador especulativo de tokens durante la decodificacion. Esta cabeza se conserva intacta en la conversion. El pipeline es image-text-to-text, por lo que el modelo procesa imagenes ademas de texto, aunque la model card no detalla el codificador visual ni la resolucion de entrada.

No se ha realizado ningun entrenamiento en este repositorio: la model card indica explicitamente que "nothing was trained". El proceso aplicado es una recuantizacion a Q4NX y un reempaquetado para registrarlo contra los kernels stock de FastFlowLM. La modificacion de pesos para reducir rechazos (abliteration) es obra de llmfan46 sobre el modelo base, no de este repositorio. La model card no proporciona datos sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno mediante la plantilla de chat Qwen3.8 de FastFlowLM, copiada sin cambios.
- Modo de razonamiento (thinking): el registro de FastFlowLM marca el modelo como modelo de pensamiento; las etiquetas think gestionan el bloque de razonamiento.
- Entrada de imagenes junto con texto (image-text-to-text).
- Decodificacion especulativa nativa mediante la cabeza MTP, que redacta tokens candidatos.
- Reduccion de rechazos: segun cifras del autor del modelo base, 3 rechazos de cada 100 frente a 91 de cada 100 en Qwen3.8 stock.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.

## Casos de uso

- Asistente local en portatil con Ryzen AI: el modelo se ejecuta integramente en la NPU XDNA 2 sin GPU dedicada ni conexion a la nube, lo que permite asistentes conversacionales con contexto de 4.096 tokens en entornos sin conectividad o con requisitos de privacidad estrictos.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer y resumir informacion de capturas, formularios o diagramas en flujos de trabajo offline.
- Investigacion sobre alineacion y rechazos: la variante Heretic permite estudiar el comportamiento de modelos con supresion de negativas, comparando la tasa de rechazo (3/100 frente a 91/100) y la divergencia KL (0,0244) respecto al modelo stock.
- Generacion creativa de ficcion: la reduccion de rechazos resulta util en escritura de narrativa con temas sensibles, donde los modelos stock suelen suavizar o declinar peticiones legitimas.
- Evaluacion de runtimes NPU: sirve como banco de pruebas para medir latencia y throughput de FastFlowLM sobre XDNA 2 con un modelo de 27.000 millones de parametros y decodificacion especulativa MTP.
- Prototipado de asistentes de analisis de imagenes en el borde: con contexto de hasta 8.192 tokens, se puede mantener una conversacion sobre varias imagenes y el texto asociado en un dispositivo de sobremesa.

## Benchmarks y rendimiento

Los unicos datos disponibles son los medidos por el autor del modelo base antes de la conversion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta conversion Q4NX.

| Metrica | Este modelo (Heretic) | Qwen3.8 stock |
|---|---|---|
| MMLU | 82,8 % | 83,4 % |
| Rechazos (de 100 peticiones) | 3 | 91 |
| Divergencia KL frente a stock | 0,0244 | referencia |
| Decodificacion (Ryzen AI 9 HX 370) | 1,4-2,7 tokens/s | no disponible |
| Contexto | 4.096 (hasta 8.192) | no disponible |

## Requisitos de hardware

- NPU obligatoria: AMD XDNA 2 (Ryzen AI 300 y posteriores). El modelo no funciona en GPU ni en CPU.
- Espacio en disco: 18,1 GB para los pesos en Q4NX.
- Memoria: la model card no especifica requisitos de RAM ni de memoria compartida; no disponible.
- GPU dedicadas (A100, H100, RTX 4090): no aplican; el modelo no carga en CUDA ni en ROCm.
- Runtime: FastFlowLM 1.0.7 probado; 1.0.12 funciona solo con prompt corto. OpenFlowLM no lo ejecuta (sin motor para la familia Qwen3.8 MTP y kernels abiertos incompatibles con el layout Q4_K).
- Instalacion: mediante la herramienta comunitaria flm-add (pipx, uv o pip), que registra el modelo en ~/.config/flm/model_list.json y enlaza los kernels stock correspondientes.
- Throughput: 1,4-2,7 tokens/s en Ryzen AI 9 HX 370; la model card lo califica de lento.
- Sistemas operativos: Linux; Windows no fue probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 (este) | 27B denso | 4.096-8.192 | Q4NX / FastFlowLM, solo NPU XDNA 2 | Apache 2.0 | Conversion comunitaria, sin censura, 1,4-2,7 tok/s |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved | 27B denso | no disponible | safetensors / Transformers | Apache 2.0 (heredada) | Modelo base de esta conversion; MMLU 82,8 % |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | safetensors / Transformers | Apache 2.0 | Modelo stock; MMLU 83,4 %, 91/100 rechazos |

No se dispone de datos de benchmarks comparativos adicionales frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido sensible: el modelo base fue modificado para rechazar menos y puede generar material danino, ofensivo o falso. La responsabilidad de uso y de la capa de moderacion recae en el desplegador.
- Los rechazos se reducen, no se eliminan, y la cuantizacion puede alterar la tasa en cualquier direccion respecto a las cifras del autor.
- Perdida de capacidad: la modificacion Heretic reduce el rendimiento (MMLU 82,8 % frente a 83,4 %), con un coste pequeno pero no nulo que varia segun el modelo.
- Contexto limitado: 4.096 tokens por defecto y 8.192 como maximo, insuficiente para documentos largos o conversaciones extensas.
- Throughput bajo: 1,4-2,7 tokens/s, poco adecuado para aplicaciones interactivas exigentes.
- Dependencia de hardware y runtime: solo funciona en NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp, Ollama ni OpenFlowLM.
- Fragilidad del formato: una actualizacion de FastFlowLM que cambie el formato de pesos puede romper el modelo y exigir una nueva conversion.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones de moderacion ni de las advertencias de contenido.
- Conversion no oficial: no esta afiliada ni respaldada por Qwen, llmfan46, AMD ni el proyecto FastFlowLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- FastFlowLM (runtime): https://github.com/ROCm/FastFlowLM
- OpenFlowLM (fork comunitario, no compatible): https://github.com/Atomic-Germ/OpenFlowLM-Next
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Coleccion de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
- Overlay stuff para Gentoo: https://github.com/istitov/stuff
- Guia Fine-tunes on the NPU: https://istitov.github.io/stuff/guides/npu-custom-models/
