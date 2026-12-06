# amyrmahdy/decima-pii

## Resumen

decima-pii es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto. Lo desarrolla amyrmahdy y se construye sobre el modelo base jhu-clsp/mmBERT-small, un encoder de arquitectura ModernBERT multilingüe. Con 140,6 millones de parámetros, resuelve el problema de la redacción automática de datos personales en árabe, persa, urdu, turco e inglés, incluyendo variantes como finglish y arabizi, y números escritos en dígitos árabe-índicos o persas.

El modelo es relevante porque las herramientas existentes tratan estos idiomas como un caso secundario. Según las pruebas del autor, las configuraciones por defecto de Presidio fallan cerca de la mitad de los valores escritos en dígitos persas o árabe-índicos, y el filtro de privacidad de OpenAI obtiene resultados muy inferiores a su nivel en inglés en árabe, persa y turco. decima-pii es pequeño (148 MB en int8), funciona sin conexión y procesa un mensaje en unos 13 ms con seis hilos de CPU, lo que permite desplegarlo localmente sin enviar datos a terceros.

La versión actual es la 0.2.1 (preview), con la misma arquitectura y velocidad que la 0.1 pero mejoras en la mayoría de pruebas externas. Está pensado para integrarse en pipelines de redacción en local, navegador o servidor, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), basado en jhu-clsp/mmBERT-small |
| Parametros totales | 140.649.621 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (148 MB); pesos safetensors y ONNX |
| Idiomas soportados | ar, fa, ur, tr, en, multilingual (incluye finglish y arabizi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

decima-pii es un modelo de clasificación de tokens construido sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT optimizado para multilingüismo. La tarea es etiquetado de secuencias (token classification) para identificar spans de PII: nombres, teléfonos, correos electrónicos, identificadores nacionales, IBAN, números de tarjeta, pasaportes, direcciones, fechas de nacimiento y direcciones IP. El modelo se distribuye también en formato ONNX e int8 para inferencia en CPU y en navegador.

El autor no detalla en la model card el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque sí menciona que añadió texto de entrenamiento con estilo de cartas clínicas tras analizar los errores de una versión anterior (pii1) en el conjunto MultiGraSCCo. No se documenta el uso de RLHF ni DPO; se trata de un modelo supervisado de etiquetado. La innovación destacable es la regla de decodificación `v2.1` (por defecto): un número que sigue a una palabra de teléfono (جوالي, موبايل, شماره موبایلم, cep) y que tiene forma de número real se marca como teléfono cuando el modelo no lo detecta. Según el autor, esta regla elevó el recall en teléfonos de dialecto del Golfo de 0,83 a 0,96 en su propia prueba.

## Capacidades

- Detección de PII en texto: nombres, teléfonos, correos, identificadores nacionales, IBAN, tarjetas, pasaportes, direcciones, fechas de nacimiento e IP.
- Soporte de dígitos árabe-índicos (٠٥٥…) y persas (۰۹۱۲…) además de dígitos latinos.
- Cobertura multilingüe: árabe, persa, urdu, turco e inglés, con variantes finglish y arabizi.
- Etiquetado a nivel de token con spans tipados, adecuado para redacción selectiva.
- Inferencia en CPU (unos 13 ms por mensaje con 6 hilos) y en navegador mediante ONNX int8.
- Funcionamiento local-first: no requiere enviar datos a servicios externos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente de clasificación.

## Casos de uso

- Redacción de datos en atención al cliente: el modelo detecta y enmascara teléfonos, correos e identificadores en conversaciones multi-turno en árabe, persa, urdu o turco antes de almacenarlas o enviarlas a un sistema externo, gracias a su inferencia local y rápida.
- Cumplimiento de privacidad en pipelines de datos: integrado como paso previo al entrenamiento o al análisis, elimina PII de corpus multilingües para cumplir con normativas como el RGPD.
- Procesamiento de documentos clínicos: redacta nombres, direcciones y fechas de nacimiento en cartas clínicas traducidas, un escenario evaluado en MultiGraSCCo con F1 relajado de 0,910 en las cuatro lenguas.
- Filtrado en navegador: al distribuirse en ONNX int8 (148 MB), puede ejecutarse en el cliente para redactar formularios o mensajes antes de que salgan del dispositivo.
- Moderación y anonimización de foros: detecta identificadores nacionales y números de tarjeta en publicaciones de usuarios en árabe y turco para evitar su exposición pública.
- Preprocesado para sistemas RAG: limpia de PII los documentos indexados antes de construir un índice vectorial, reduciendo el riesgo de filtración en las respuestas.
- Anonimización de registros de soporte: procesa tickets y correos en lote en CPU, sin GPU, lo que abarata el despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en MultiGraSCCo (conjunto externo, F1 tipado relajado y permisivo; 1.814 spans de cinco tipos):

| Modelo | Todos (4) | Inglés | Árabe | Persa | Turco | Recall |
|---|---:|---:|---:|---:|---:|---:|
| decima-pii v0.2 | 0,910 | 0,957 | 0,913 | 0,849 | 0,928 | 0,98 |
| decima-pii v0.1 | 0,870 | 0,957 | 0,843 | 0,805 | 0,889 | 0,96 |
| openai/privacy-filter | 0,647 | 0,901 | 0,581 | 0,508 | 0,626 | 0,66 |
| Presidio (defaults en inglés) | 0,117 | 0,357 | 0,048 | 0,060 | 0,110 | 0,47 |

Con puntuación estricta: v0.2 0,871; v0.1 0,814; privacy filter 0,415; Presidio 0,099.

Resultados en Sitr (conjunto árabe externo, 1.793 mensajes, 8 tipos sin nombres):

| Métrica | v0.2 | v0.1 |
|---|---:|---:|
| F1 tipado relajado, permisivo (pre-registrado) | 0,875 | 0,856 |
| F1 tipado relajado, estricto | 0,796 | 0,782 |
| Span y tipo exactos | 0,767 | 0,763 |
| Mensajes sin PII marcados erróneamente | 4 de 380 | 9 de 380 |

Las ganancias en Sitr provienen de identificadores nacionales (0,780 → 0,815), teléfonos (0,892 → 0,922) y tarjetas (0,948 → 0,966); direcciones (0,607 → 0,576) y pasaportes (0,956 → 0,932) empeoraron ligeramente. La model card menciona además resultados en Bayanat Labs arabic-pii-eval, pero el texto proporcionado está truncado y no permite reproducir la cifra completa.

## Requisitos de hardware

- VRAM estimada: no requiere GPU para inferencia en int8; el modelo ocupa 148 MB en esa cuantización.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 4090, A100, H100) puede acelerar el procesado por lotes, pero el diseño está orientado a CPU.
- Cabe en cualquier equipo de consumo: CPU de portátil, navegador o dispositivos de gama baja.
- Opciones de despliegue: transformers, ONNX Runtime, ejecución en navegador mediante ONNX int8; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas para modelos generativos, no para este encoder).
- Latencia: aproximadamente 13 ms por mensaje con 6 hilos de CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decima-pii v0.2.1 | 140,6 M | no disponible | Token classification multilingüe (ar, fa, ur, tr, en) | Apache 2.0 | Hugging Face, ONNX, int8 |
| openai/privacy-filter | no disponible | no disponible | Filtro de privacidad, mejor rendimiento en inglés | no disponible | Servicio/API de OpenAI |
| Presidio (defaults) | no disponible | no disponible | Reglas y NER, configuración por defecto en inglés | MIT (herramienta) | Open source |

En MultiGraSCCo, decima-pii supera a openai/privacy-filter en árabe (0,913 frente a 0,581), persa (0,849 frente a 0,508) y turco (0,928 frente a 0,626), y a Presidio en todas las lenguas. Los modelos propios del conjunto MultiGraSCCo obtienen puntuaciones superiores, pero fueron entrenados con ese conjunto y evaluados en todos sus tipos, por lo que no son comparables directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el rendimiento varía por lengua y dialecto (peor en persa que en inglés o turco en MultiGraSCCo).
- Riesgo de falsos positivos: números que parecen teléfonos pero no lo son (números de pedido, series, códigos junto a una palabra de teléfono) siguen siendo un punto débil del modelo.
- Cobertura desigual: direcciones (0,576 en Sitr) y pasaportes (0,932) empeoraron en v0.2; el conjunto Sitr no incluye nombres, por lo que no dice nada sobre su detección.
- Evaluación no completamente ciega: el autor ha examinado MultiGraSCCo en varias ocasiones; la versión totalmente ciega (pii1) obtuvo 0,652, muy por debajo del 0,910 actual.
- Limitaciones de contexto e idioma: no se especifica la longitud máxima de contexto; la cobertura se limita a los idiomas indicados y no se documentan otros.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre exactitud en producción.
- Es un modelo de etiquetado, no generativo: no debe esperarse razonamiento, generación ni tool calling.
- La regla de decodificación v2.1 se diseñó tras observar los resultados de las pruebas, por lo que debe tratarse como una corrección y no como una validación limpia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amyrmahdy/decima-pii
- Playground en navegador: https://amyrmahdy-decima-playground.static.hf.space/pii.html
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Conjunto MultiGraSCCo: https://zenodo.org/records/18847836
- Conjunto Sitr: https://huggingface.co/datasets/mabahboh/sitr-arabic-pii
- Conjunto Bayanat Labs arabic-pii-eval: https://huggingface.co/datasets/Bayanat-Labs/arabic-pii-eval
