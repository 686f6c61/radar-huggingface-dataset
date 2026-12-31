# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

hletrd/Qwen3-4B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3-4B, publicado por el usuario hletrd en Hugging Face. El modelo base, Qwen/Qwen3-4B, es un transformer denso de 4.022.468.096 parametros (unos 4.000 millones) desarrollado por Alibaba Qwen, disenado para generacion de texto conversacional y razonamiento. Sobre esa base se ha aplicado una modificacion de tipo "abliterated": se eliminan o neutralizan las direcciones de activacion asociadas al rechazo para reducir las negativas del modelo a peticiones consideradas sensibles, lo que da lugar a la variante "Uncensored" que da nombre al repositorio.

El repositorio no distribuye pesos en formato original, sino ficheros GGUF cuantizados pensados para llama.cpp y cualquier runtime compatible (Ollama, llama.cpp, LM Studio y derivados). El uso de ficheros GGUF con matriz de importancia (imatrix) reduce el tamano en disco y la huella de memoria a costa de una perdida acotada de calidad. El modelo se ofrece bajo licencia Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y exige aceptar las condiciones en Hugging Face. Cuenta con 24.684 descargas y 2 likes en el momento de redactar esta ficha, y la model card declara exclusivamente el idioma ingles.

La relevancia actual radica en la combinacion de tres factores: un modelo de 4.000 millones de parametros de la generacion Qwen3, que fase de niveles de calidad y capacidad de razonamiento muy superiores a los modelos densos de 3-7 mil millones de generaciones anteriores; el formato GGUF, que permite ejecutar el modelo en GPU de consumo; y la variante sin censura, que atrae a desarrolladores que necesitan alinear un modelo a sus propios criterios de politica de contenido o investigar el comportamiento de los clasificadores de rechazo. No obstante, la ausencia de evaluaciones comparativas publicadas en el repositorio y la base mayoritariamente angloparlante deben tenerse en cuenta antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aprox. 4.000 millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; suele ser de 32.768 tokens en Qwen3-4B, pero no consta en el repo) |
| Tipos de cuantizacion | GGUF cuantizado con matriz de importancia (imatrix); se citan llama-cpp, quantized; no se enumeran los niveles concretos (Q4_K_M, Q5_K_M, Q8_0, etc.) en los metadatos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B pertenece a la familia Qwen3 y sigue una arquitectura transformer denso con norma de aplicacion de activaciones QK-norm y se alimenta con un tokenizador BPE multilingue. Qwen3 propone un mecanismo de modo de pensamiento integrado en la decodificacion (etiquetas think), que permite al modelo abrir un bloque de razonamiento interno antes de emitir la respuesta. La generacion Qwen3 se ha entrenado con un pipeline que incluye preentrenamiento masivo, ajuste supervisado, aprendizaje por refuerzo a partir de retroalimentacion humana y por puntuacion de recompensa de razonamiento, y se ha optimizado para integrar razonamiento de multiples pasos y uso de herramientas en el propio modelo. No se proporcionan en el repositorio detalles sobre el numero exacto de tokens de preentrenamiento ni sobre la composicion final del dataset del modelo base; en la informacion publicada en el repositorio del autor estos datos no estan presentes.

La innovacion propia de esta version es de tipo "abliterated": se identifican direcciones en el espacio de activaciones que actuan como clasificadores de rechazo y se proyectan fuera del flujo de inferencia, de forma que el modelo puede responder a instrucciones que el modelo base rechazaria. Este procedimiento, inspirado en la tecnica de ablation descrita en el paper arXiv:2309.00071, no requiere reentrenamiento y es reversible en la practica, ya que solo se aplica una transformacion sobre los pesos. El resultado es un modelo con un comportamiento de rechazo muy reducido, que conserva la mayoria de las capacidades del modelo base pero con un sesgo distinto en materia de politicas de contenido. Adicionalmente, las cuantizaciones GGUF incluyen una matriz de importancia (imatrix) para preservar de forma diferencial los pesos mas sensibles en la cuantizacion de bajo bit.

## Capacidades

- Generacion de texto en ingles y respuesta a conversaciones de multiples turnos con contexto largo (heredado del base Qwen3-4B; longitud exacta no especificada en los metadatos).
- Razonamiento discursivo paso a paso, incluido el modo de pensamiento del base (etiquetas think) si la cuantizacion conserva esa capacidad.
- Generacion de codigo y resolucion de problemas matematicos, capacidades para las que Qwen3-4B se entrena explicitamente.
- Soporte de tool calling / function calling en el modelo base, util para construir agentes y flujos con llamadas a API.
- Reduccion de rechazo en dominios sensibles: el modelo responde a peticiones que el base rechazaria, lo que permite alinear la politica de contenido a la del desarrollador.
- Ejecucion sin GPU en CPU mediante llama.cpp, y en GPU de consumo mediana con ficheros cuantizados de 4-8 bits.
- No hay capacidades multimodales (vision, audio) en este modelo; el pipeline es text-generation y los idiomas declarados son solo ingles.

## Casos de uso

- Entornos de investigacion sobre seguridad y alineacion: un grupo puede usar la variante abliterated como punto de referencia para medir el efecto de la eliminacion de direcciones de rechazo sobre las capacidades del modelo. La disponibilidad de multiples cuantizaciones permite aislar el efecto de la cuantizacion sobre la tasa de rechazo.
- Despliegue en una Raspberry Pi o un portatil con CPU: los ficheros GGUF de bajo bit permiten ejecutar un modelo de 4.000 millones en memoria comprimida con llama.cpp, sin requisitos de GPU. Es adecuado para prototipos rapidos, pruebas internas o asistentes offline en entornos sin acceso a la red.
- Generacion de codigo asistida en el IDE o en pipelines de CI/CD: el modelo soporta tool calling y razonamiento, y el formato GGUF lo hace compatible con servidores locales tipo Ollama o llama.cpp-server. Se puede usar para generar tests, revisar diffs o autocompletar codigo en entornos aislados donde no se permite enviar codigo a un servicio en la nube.
- Asistente de buzón o agente de correo personal: la variante sin censura evita que el asistente se niegue a redactar correos delicados (reclamaciones, cartas legales) que un modelo alineado de forma agresiva rechazaria. La longitud de contexto heredada permite incorporar el historial de correo en el prompt.
- Analisis de documentos y resumen en ingles: el modelo puede procesar contratos, articulos tecnicos o papers en ingles y producir resumenes y extraccion de entidades. La ventana de contexto permite trabajar con articulos largos sin truncar en exceso, dentro de los limites del base.
- Creacion literaria y escritura creativa con menos restricciones: autores y disenadores de juegos pueden usar la variante sin censura para generar dialogos o escenas que un modelo fuertemente alineado rechazaria. Conviene revisar el contenido generado antes de publicarlo, dado el sesgo de un modelo sin filtros.
- Prototipado de clasificadores y anotadores propios: sobre el modelo se puede hacer fine-tuning con QLoRA para tareas de clasificacion, ya que el formato GGUF no impide recargar el modelo original y entrenar sobre el. El modelo base Qwen3-4B tiene adaptadores y herramientas de entrenamiento ampliamente disponibles en el ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio del autor no incluye evaluaciones cuantitativas (MMLU, HumanEval, GSM8K, etc.) para esta variante concreta; los unicos numeros que aparecen en los metadatos son el numero de parametros (4.022.468.096), el tamano del repo (19.1 GB), las descargas (24.684) y los likes (2). Para estimar el rendimiento puede consultarse el informe tecnico de Qwen3 citado en la model card (arXiv:2505.09388), que si incluye tablas comparativas del modelo base Qwen3-4B, aunque no de esta version abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantizacion Q4_K_M, alrededor de 2,5-3 GB; en Q5_K_M, unas 3-3,5 GB; en Q8_0, unas 4,5-5 GB. En fp16 el modelo base requiere unos 8 GB, pero esta version no distribuye pesos en fp16.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar la cuantizacion Q4_K_M o Q5_K_M con comodidad; una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB permiten contextos largos sin desalojar KV cache. En GPUs de centro de datos (A100, H100) el modelo ocupa una fraccion minima de la VMEM y queda sobredimensionado.
- Cabe en GPU de consumo: si, en cualquier GPU moderna de gama media con 6-8 GB o mas (RTX 3060, 4060, 4070, 4080, 4090) y en GPU integradas Apple Silicon con memoria unificada. Tambien cabe en CPU con llama.cpp si se dispone de al menos 4-8 GB de RAM libre.
- Opciones de despliegue: llama.cpp y bindings (llama-cpp-python), Ollama, LM Studio, y servidores OpenAI-compatibles basados en llama.cpp. Las etiquetas endpoints_compatible y llama-cpp del repositorio indican compatibilidad con el endpoint estandar de Hugging Face y con llamacpp.
- Latencia y throughput estimados: no se han publicado medidas en la informacion disponible. Para referencia, una cuantizacion Q4 de 4.000 millones de parametros suele rondar decenas de tokens por segundo en GPU de consumo y un rango de 5-15 tokens por segundo en CPU de gama media-alta, pero estas cifras no estan verificadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-GGUF | 4.022.468.096 | no disponible en el repo | apache-2.0 | GGUF (llama.cpp) | Variante abliterated de Qwen3-4B; acceso gated |
| Qwen/Qwen3-4B (base oficial) | 4.000 millones aprox. | 32.768 tokens (segun documentacion del base) | apache-2.0 | safetensors y GGUF oficiales | Modelo de referencia; alineado con politicas de contenido originales |
| Qwen/Qwen3-8B | 8.000 millones aprox. | 32.768 tokens (segun documentacion del base) | apache-2.0 | safetensors y GGUF | Dobla parametros; mayor calidad a mayor coste de VRAM |
| Llama 3.1-8B | 8.000 millones aprox. | 128.000 tokens | Llama 3.1 Community | safetensors y GGUF | Contexto mayor, licencia mas restrictiva que Apache 2.0 |

La comparativa detallada de rendimiento con otras variantes abliterated (como Dolphin o Hermes sobre bases Qwen o Llama) no esta disponible en la informacion proporcionada, y el repositorio no declara un benchmark propio.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo es una modificacion de pesos y puede haber degradado capacidades del modelo base (razonamiento, precision factual, robustez ante jailbreaks) sin que se hayan publicado evaluaciones que cuantifiquen la perdida.
- El modelo esta declarado exclusivamente en ingles. El rendimiento en castellano u otros idiomas no esta documentado y puede ser deficiente.
- La variante "uncensored" puede producir contenido que viole las politicas de contenido de las plataformas en las que se despliegue y las politicas internas de uso aceptable de la organizacion. Conviene anadir filtros externos en la salida antes de exponer el modelo a usuarios finales.
- Riesgo de alucinacion: como cualquier modelo denso de 4.000 millones, puede inventar hechos, referencias o codigo incorrecto. La ausencia de evaluaciones hace dificil acotar la tasa de alucinacion esperada.
- La licencia Apache 2.0 permite uso comercial y modificacion con atribucion, pero el acceso al repositorio es gated: debe aceptarse el acuerdo en Hugging Face antes de descargar los ficheros. Compruebe si las condiciones del gating imponen restricciones adicionales al uso comercial.
- No se enumeran en los metadatos los niveles de cuantizacion disponibles ni sus tamanos exactos; el tamano del repo (19.1 GB) sugiere que contiene varias cuantizaciones, y conviene revisar los ficheros antes de elegir una.
- Longitud de contexto: no se especifica en la model card. Si se usa un runtime con un valor por defecto menor que el del modelo base, el contexto efectivo se recortara sin aviso; conviene ajustar explicitamente la ventana en llama.cpp u Ollama.
- La fecha de actualizacion del repo (2026-12-29) y los pocos likes (2) indican un proyecto comunitario pequeno, sin el respaldo de un equipo de ingenieria detras; la mantenibilidad a largo plazo es incierta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Informe tecnico de Qwen3 (referencia citada en la model card): https://arxiv.org/abs/2505.09388
- Paper de ablacion de clasificadores de rechazo citado en las etiquetas: https://arxiv.org/abs/2309.00071
- Repositorio de llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Pagina de Ollama (distribucion de modelos GGUF): https://ollama.com/
