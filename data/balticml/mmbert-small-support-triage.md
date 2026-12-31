# balticml/mmbert-small-support-triage

## Resumen

mmbert-small-support-triage es un modelo de clasificación de texto desarrollado por balticml que enruta mensajes de atención al cliente hacia una de 27 categorías de solicitud, repartidas en 11 departamentos de una tienda online, o hacia la etiqueta `out_of_scope` cuando el mensaje no es una solicitud de soporte. El modelo deriva de jhu-clsp/mmBERT-small, un transformer de arquitectura ModernBERT de 22 capas, del que se han ajustado las 16 primeras capas, con un total de 49 millones de parámetros.

Su relevancia práctica está en el triaje de bandejas de entrada multilingües a coste muy bajo: un modelo de 52 MB en int8 que clasifica en unos 5,7 ms por mensaje en CPU con ONNX Runtime (4 hilos), frente a los 91 ms y el coste por petición de un LLM de 7B como Qwen 2.5. Cubre diez idiomas europeos (inglés, polaco, alemán, francés, español, italiano, neerlandés, portugués, checo y sueco) y se distribuye listo para transformers.js, por lo que puede ejecutarse íntegramente en navegador o en dispositivos de baja memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 22 capas en el modelo base; 16 capas ajustadas en este modelo |
| Parametros totales | 49 millones |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la ficha no declara la ventana máxima; el modelo base ModernBERT soporta contexto largo, pero no se especifica aquí) |
| Tipos de cuantizacion | ONNX weight-only int8 |
| Idiomas soportados | en, pl, de, fr, es, it, nl, pt, cs, sv (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (transformers.js); 52 MB de pesos int8 y 3 MB de tokenizador, 55 MB de descarga total |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT de 22 capas. balticml ajusta las 16 primeras capas para una tarea de clasificación en 28 clases (27 tipos de solicitud más `out_of_scope`). El tokenizador está prunado: conserva solo los 46.681 tokens que aparecen en las frases de solicitud y de no-solicitud de los splits de entrenamiento y validación, junto con los tokens BPE intermedios necesarios, los tokens de fallback de bytes, los especiales y los merges relevantes: 51.032 de 256.000 tokens y 128.416 de 580.604 merges (3 MB en lugar de 34 MB), manteniendo los ids intactos. El vocabulario resultante hace que las palabras nunca vistas se descompongan en piezas conocidas en lugar de convertirse en `[UNK]`.

El entrenamiento usa Bitext customer support (inglés, CDLA-Sharing-1.0) traducido automáticamente con MADLAD-400 3B a nueve idiomas, frases de FLORES-200 y Tatoeba como ejemplos de `out_of_scope`, y 1.465 mensajes escritos a mano. Se aplica aumento de datos: el 70 % de las filas se envuelven en un mensaje (saludo, número de pedido o nombre, despedida), al 40 % de las peticiones se les adjunta una frase no relacionada y al 30 % se les introduce una errata o una palabra intercambiada. Hiperparámetros: 4 épocas, learning rate 5e-5, batch 64, label smoothing 0.1, dropout 0.1, peso de pérdida para `out_of_scope` de 0.3 y semilla 42. La receta está en `configs/mmbert-small.yaml` del repositorio de código. El modelo se entrenó sobre texto normalizado (minúsculas, sin puntuación salvo apóstrofos, espacios simples), por lo que esa normalización debe aplicarse antes de la inferencia.

## Capacidades

- Clasificación de texto multietiqueta única: enruta un mensaje a uno de 27 tipos de solicitud en 11 departamentos de una tienda online, o a `out_of_scope`.
- Detección de mensajes fuera de ámbito (no solicitud de soporte) con una recall de 98,9 y una tasa de falso rechazo de 0,10 en el test split multilingüe.
- Soporte multilingüe en diez idiomas con un único modelo y una sola cabeza de clasificación.
- Clasificación tolerante a ruido: el entrenamiento incluye saludos, números de pedido, despedidas, frases irrelevantes, erratas y palabras intercambiadas.
- Inferencia en navegador mediante transformers.js y ONNX Runtime (WASM); el tokenizador prunado reduce el peso descargado a 55 MB.
- Variante extra-light disponible para móviles y dispositivos de baja memoria (mmbert-small-support-triage-extra-light).
- No es un modelo generativo: no produce texto ni razonamiento, solo etiquetas de clase.

## Casos de uso

- Triaje de buzon de atención al cliente: clasificar cada correo o chat entrante en la categoría y el departamento correctos antes de asignarlo a un agente, con latencia de 5,7 ms en CPU y un coste despreciable por mensaje.
- Enrutamiento en tiempo real en el frontend web: cargar el modelo de 55 MB con transformers.js en el navegador (unos 240 MB de memoria de página en WASM, un hilo) y clasificar el mensaje del usuario antes de enviarlo al backend, sin exponer datos a un servicio externo.
- Filtrado de spam y peticiones fuera de ámbito: usar la clase `out_of_scope` para descartar automáticamente mensajes que no son solicitudes de soporte antes de que lleguen a un agente humano.
- Priorización de bandejas multicanal en tiendas europeas: procesar mensajes en diez idiomas con un solo modelo, evitando mantener diez clasificadores específicos por idioma.
- Clasificación on-device en aplicaciones móviles de atención al cliente: desplegar la variante extra-light o el modelo int8 en dispositivos con menos de 100 MB de RAM disponible.
- Etiquetado y enriquecimiento de tickets históricos para analítica: clasificar grandes volúmenes de tickets existentes (millones de mensajes) a coste marginal de CPU, mucho más barato que una pasada con un LLM.
- Filtro previo en pipelines multi-agente: como primera etapa de un sistema con LLM, clasificar el mensaje con el modelo pequeño y dirigir solo los casos ambiguos o de mayor complejidad al modelo grande.

## Benchmarks y rendimiento

Resultados declarados en la model card (precisión en %, medida en PyTorch fp32 salvo indicación):

| Modelo | Test split, media de 10 locales | 160 mensajes escritos a mano | Recall de no-solicitud (falso rechazo) | Latencia en CPU |
|---|---|---|---|---|
| este modelo, 16 capas, 49M parámetros, int8 52 MB | 99.4 | 96.2 | 98.9 (0.10) | 5.7 ms (ONNX Runtime, 4 hilos) |
| mmBERT-base, misma receta sin los mensajes escritos a mano en entrenamiento | 99.4 | 75.6 | 99.6 (0.14) | 31.7 ms (PyTorch fp32) |
| Qwen 2.5 7B instruct (int4, Ollama), zero-shot con la lista de etiquetas | 73.0 | 86.9 | — | 91 ms (GPU, 25 por solicitud) |

Notas sobre la medición: el int8 obtiene 96.9 en los mensajes escritos a mano en ONNX Runtime (un mensaje más de error que fp32) y coincide con fp32 en 400 de 400 mensajes de paridad. El test split se compone de 2.569 solicitudes Bitext en inglés más 1.080 solicitudes traducidas automáticamente por cada otro idioma. Los 160 mensajes escritos a mano los redactó el mismo autor que los mensajes de entrenamiento (escenarios disjuntos), por lo que 96.2 es un límite superior para una bandeja real.

Con el tokenizador prunado, medido con el modelo int8 sobre 500 solicitudes de test y 500 frases de no-solicitud por localización: test 99.26 (99.28 con tokenizador completo), escritos a mano 96.9 (96.9) y recall de no-solicitud 98.6 (98.4).

Estimación de coste: un LLM alojado a precio de lista costaría unos 35 dólares por millón de mensajes de la longitud de los mensajes escritos a mano.

## Requisitos de hardware

- VRAM estimada: unos 55 MB de disco para descargar (52 MB de pesos int8 y 3 MB de tokenizador); en WebAssembly (Chrome, un hilo) la página con el modelo cargado ocupa unos 240 MB de memoria, sin crecimiento con el uso (unos 310 MB con el tokenizador completo de la etiqueta v1.2.0).
- GPU recomendadas: no aplica; es un modelo diseñado para CPU y ejecución en navegador. Cualquier GPU puede ejecutarlo, pero no aporta ventaja significativa frente a la inferencia en CPU.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU, incluidos móviles (con la variante extra-light).
- Opciones de despliegue: transformers.js con ONNX Runtime (WASM o Node), descarga directa del artefacto ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas para modelos generativos, no aplicables aquí).
- Latencia y throughput: 5,7 ms por mensaje en CPU con ONNX Runtime y 4 hilos. No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test multilingüe / escritos a mano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmbert-small-support-triage | 49M (16 capas ajustadas) | no disponible | 99.4 / 96.2 | Apache-2.0 | Hugging Face, transformers.js, ONNX int8 |
| mmBERT-base (misma receta) | base de 22 capas, no se indica el total exacto en la información | no disponible | 99.4 / 75.6 | Apache-2.0 | Hugging Face |
| Qwen 2.5 7B instruct (int4, Ollama) | 7.000M | no disponible | 73.0 / 86.9 | no disponible en la información | Ollama / Hugging Face |
| mmbert-small-support-triage-extra-light | no disponible | no disponible | no disponible | Apache-2.0 (según el modelo base y la ficha) | Hugging Face |

La comparativa se limita a los tres sistemas medidos por el autor; no hay datos de otros clasificadores de intención o de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Nueve de los diez idiomas de test son traducciones automáticas (MADLAD-400 3B); los 160 mensajes escritos a mano son la única medición sobre texto humano real, y provienen del mismo autor que los datos de entrenamiento, por lo que 96.2 es un límite superior.
- Una sola taxonomía de comercio electrónico: preguntas sobre productos, garantías o temas B2B no tienen clase asignada y caerán en otras etiquetas o en `out_of_scope`.
- Una sola etiqueta por mensaje: no soporta clasificación multietiqueta ni mensajes que pertenezcan a varios departamentos.
- Vocabulario prunado: las palabras nunca vistas en entrenamiento se leen como piezas conocidas más pequeñas, lo que puede degradar la clasificación de terminología nueva o de jerga específica.
- El modelo exige texto normalizado (minúsculas, sin puntuación salvo apóstrofos, espacios simples); no normalizar antes de la inferencia degrada la precisión.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en mensajes ambiguos o fuera de la distribución de entrenamiento.
- Licencia: el modelo es Apache-2.0; el dataset Bitext es CDLA-Sharing-1.0, MADLAD-400 es Apache-2.0, FLORES-200 es CC BY-SA 4.0 y Tatoeba es CC BY 2.0. Revisar las obligaciones de atribución y compartir-al-igual de los datasets si se redistribuye el modelo o datos derivados.
- El tokenizador prunado de la versión por defecto reduce el tamaño pero cambia el comportamiento en palabras no vistas; la etiqueta v1.2.0 conserva el tokenizador completo si se necesita fidelidad total.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balticml/mmbert-small-support-triage
- Variante extra-light: https://huggingface.co/balticml/mmbert-small-support-triage-extra-light
- Código, pipeline de datos y benchmark: https://github.com/balticml/support-triage
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Bitext customer support: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
