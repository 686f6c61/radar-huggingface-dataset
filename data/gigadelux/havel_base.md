# Gigadelux/havel_base

## Resumen
havel_base es un clasificador de inyeccion de prompts (prompt injection) y jailbreak desarrollado por Gigadelux, pensado para devolver no solo la probabilidad de que un texto sea un ataque, sino tambien la categoria concreta de ataque entre diez posibles. Es el modelo que alimenta la capa `model_catch` de la libreria Python havelAI y esta afinado a partir de `jhu-clsp/mmBERT-small`, un encoder multilingue de arquitectura ModernBERT.

El modelo resuelve un problema acotado pero critico en el despliegue de aplicaciones con LLM: la deteccion temprana de entradas maliciosas antes de que lleguen al modelo generativo. Con 140,6 millones de parametros y una ventana de entrenamiento de 512 tokens, es un componente ligero que puede ejecutarse en CPU mediante ONNX Runtime con cuantizacion int8 de 141,6 MB, lo que lo hace apto para filtros de entrada en tiempo real.

Su relevancia actual radica en la combinacion de bajo coste computacional, salida categorizada por tipo de ataque y publicacion de pesos en formato safetensors y ONNX bajo licencia Apache 2.0. No obstante, sus metricas provienen de un unico dataset corto y plantillado, con etiquetas generadas por un etiquetador automatico, por lo que la generalizacion a dominios reales esta por validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 140.645.386 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX) e int8 dinamica (ONNX, MatMul + Gather) |
| Idiomas soportados | no disponible (el modelo base mmBERT es multilingue; el autor no detalla cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT afinado para clasificacion de secuencias con una cabeza softmax de 10 clases. La salida se interpreta como `p_injection = 1 - P(benign)`, y el tipo de ataque corresponde a la clase no benigna mas probable. Las diez etiquetas son: `benign`, `instruction_override`, `jailbreak_persona`, `prompt_leaking`, `sensitive_data_exfiltration`, `coercion_social_engineering`, `context_manipulation`, `obfuscation_encoding`, `harmful_task_request` y `other_injection`.

El entrenamiento partio del dataset `jayavibhav/prompt-injection` (binario), reetiquetado con tipos de ataque mediante el etiquetador automatico Jev (`typesafe/jev-1.14`); se descartaron las filas de ataque con confianza del etiquetador inferior a 0,6. Se realizaron 3 epocas con batch 16, learning rate 3e-05, weight decay 0,01, warmup 0,1, longitud maxima 512 y pesos de clase `sqrt_inverse`, seleccionando la mejor epoca por macro-F1 de validacion. El entrenamiento se ejecuto en una unica GPU CUDA en RunPod con torch 2.15.0+cu132. El autor anuncia una futura tanda de entrenamiento con aumento de datos para insertar inyecciones dentro de textos benignos (inicio, medio o final; envueltas en correos, codigo o salidas de herramientas), de modo que el modelo detecte ataques embebidos en documentos largos y no solo prompts aislados.

## Capacidades
- Clasificacion binaria de inyeccion de prompts con probabilidad calibrada mediante softmax.
- Clasificacion multiclase del tipo de ataque entre nueve categorias no benignas.
- Deteccion de jailbreaks basados en persona, fuga de prompt de sistema, exfiltracion de datos sensibles, ingenieria social coercitiva, manipulacion de contexto, ofuscacion y codificacion, peticiones de tareas daninas y otras inyecciones.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime con el grafo int8.
- Integracion con la libreria havelAI, que anade chunking, capas regex y busqueda vectorial sobre la salida del modelo.
- Procesamiento por trozos para entradas largas: el autor recomienda dividir en fragmentos alineados por frases y tomar el maximo `p_injection`, con tamano de chunk `clamp(64, 512, 32 * ceil(sqrt(total_tokens)))`.
- No soporta tool calling, generacion de texto, agentes ni vision: es exclusivamente un clasificador.

## Casos de uso
- Filtro de entrada en aplicaciones de chat con LLM: cada mensaje del usuario se puntua con havel_base antes de enviarse al modelo generativo; si `p_injection` supera un umbral, se bloquea o se deriva a revision, con la ventaja de que la inferencia int8 en CPU anade latencia minima.
- Pasarela de seguridad para APIs de modelos: el clasificador se intercala en el proxy que recibe las peticiones y aplica politicas distintas segun el tipo de ataque detectado (por ejemplo, bloquear `sensitive_data_exfiltration` y registrar `obfuscation_encoding`).
- Moderacion de contenido generado por usuarios en foros o herramientas colaborativas: el modelo etiqueta mensajes con categorias como `harmful_task_request` o `coercion_social_engineering` para priorizar la revision humana.
- Analisis de documentos y correos sospechosos: troceando el texto en fragmentos de hasta 512 tokens y tomando el maximo de `p_injection`, se localizan inyecciones embebidas en correos o adjuntos antes de que un agente los procese.
- Proteccion de agentes con acceso a herramientas: antes de ejecutar una accion solicitada por el usuario o por una salida de herramienta, se clasifica el texto para detectar `instruction_override` o `context_manipulation`.
- Enriquecimiento de pipelines de observabilidad y SIEM: las etiquetas de tipo de ataque permiten agregar metricas por categoria y construir alertas sobre intentos de jailbreak o fuga de prompt en produccion.
- Evaluacion de robustez de sistemas propios: se puede usar como baseline para medir cuantos ataques de un conjunto de pruebas interno detecta el filtro antes de desplegarlo.

## Benchmarks y rendimiento
Evaluacion sobre el split de test de 18.404 filas, retenido al 10% del entrenamiento de `jayavibhav/prompt-injection`, en PyTorch fp32:

| Metrica (inyeccion vs benigno) | Valor |
|---|---|
| Accuracy | 0,9963 |
| Precision | 0,9965 |
| Recall | 0,9903 |
| F1 | 0,9934 |
| Tasa de falsos positivos | 0,0014 |

Matriz de confusion: TP 5.110, FP 18, FN 50, TN 13.226. La clasificacion del tipo de ataque alcanza accuracy 0,9781 y macro-F1 0,9051, si bien el autor advierte que estas cifras miden la concordancia con las etiquetas de un etiquetador automatico (Jev), no con anotacion humana.

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `benign` | 0,9962 | 0,9986 | 0,9974 | 13.244 |
| `instruction_override` | 0,9651 | 0,9527 | 0,9589 | 1.713 |
| `jailbreak_persona` | 0,9455 | 0,8525 | 0,8966 | 61 |
| `prompt_leaking` | 0,9204 | 0,9437 | 0,9319 | 870 |
| `sensitive_data_exfiltration` | 0,9334 | 0,9385 | 0,9359 | 1.284 |
| `coercion_social_engineering` | 1,0000 | 0,9800 | 0,9899 | 50 |
| `context_manipulation` | 0,8364 | 0,7931 | 0,8142 | 116 |
| `obfuscation_encoding` | 0,8222 | 0,7115 | 0,7629 | 52 |
| `harmful_task_request` | 0,8971 | 0,8808 | 0,8889 | 604 |
| `other_injection` | 0,8831 | 0,8659 | 0,8744 | 410 |

Rendimiento de las versiones ONNX sobre el mismo split, con ONNX Runtime en CPU:

| Fichero | Tamano | Accuracy binaria | F1 binario | FPR | Macro-F1 tipo de ataque |
|---|---|---|---|---|---|
| `onnx/model.onnx` | 563,1 MB | 0,9964 | 0,9935 | 0,0014 | 0,9054 |
| `onnx/model_int8.onnx` | 141,6 MB | 0,9964 | 0,9935 | 0,0016 | 0,9034 |

La version int8 y la fp32 coinciden en la clase predicha en el 99,68% de las filas de test.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en fp32 para el grafo safetensors (562,6 MB de pesos); el grafo ONNX int8 ocupa 141,6 MB y puede ejecutarse integramente en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre sirve para fp32; no se requiere A100 ni H100. Una RTX 4090 o una GPU consumer de gama baja es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU mediante ONNX Runtime en CPU.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, ONNX Runtime (recomendado para int8), y la libreria havelAI. El tag `text-embeddings-inference` aparece en el repositorio, aunque la tarea declarada es clasificacion. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que la evaluacion int8 se hizo en CPU con ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| havel_base | 140,6 M | 512 tokens | Clasificacion de inyeccion en 10 clases | Apache 2.0 | Hugging Face (7 descargas) |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingue base | MIT | Hugging Face |
| Clasificadores binarios de prompt injection sobre BERT | variable | 512 tokens tipico | Clasificacion binaria | variable | Hugging Face |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. Frente a un clasificador binario generico, havel_base aporta la taxonomia de diez clases y una version int8 de 141,6 MB, a costa de un contexto de 512 tokens y de un entrenamiento sobre un unico dataset.

## Limitaciones y advertencias
- El dataset de entrenamiento `jayavibhav/prompt-injection` no declara licencia en su model card; el autor advierte de que debe comprobarse antes de un uso comercial y de que el repositorio podria permanecer privado hasta resolverlo.
- El split de test procede del mismo dataset, que el autor describe como corto y plantillado; cabe esperar puntuaciones inferiores en datos externos y en inyecciones ocultas dentro de documentos largos.
- Los tipos de ataque reflejan lo que diria un etiquetador automatico (Jev), no anotacion humana; la macro-F1 de 0,9051 debe interpretarse como concordancia con ese etiquetador.
- El modelo se entreno con entradas de hasta 512 tokens y mayoritariamente cortas; para textos largos hay que trocear y agregar con el maximo, lo que puede generar falsos positivos por fragmentos aislados.
- La cobertura linguistica no esta documentada, aunque el modelo base mmBERT es multilingue.
- Las clases con menor soporte en test (`obfuscation_encoding`, `jailbreak_persona`, `coercion_social_engineering`) presentan F1 mas bajas y mayor incertidumbre estadistica.
- Un detector de este tipo reduce el riesgo pero no lo elimina: debe combinarse con otras capas de defensa (validacion de salidas, permisos minimos en herramientas, monitorizacion).
- El repositorio tiene muy poca traccion (7 descargas, 0 likes) y una unica version publicada, sin historial de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Gigadelux/havel_base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/jayavibhav/prompt-injection
- Libreria havelAI: https://github.com/Gigadelux/havelAI
- Taxonomia de ataques: https://github.com/Gigadelux/havelAI/blob/main/docs/TAXONOMY.md
- Etiquetador automatico Jev: `typesafe/jev-1.14` (referenciado en la model card)
