# balticml/mmbert-small-support-triage-extra-light

## Resumen

`balticml/mmbert-small-support-triage-extra-light` es un clasificador de texto multilingüe para triaje de atención al cliente en comercio electrónico, desarrollado por balticml y publicado en Hugging Face dentro del espacio de modelos derivados de mmBERT. Toma un mensaje de cliente normalizado y lo asigna a una de las 27 categorías de solicitud repartidas en 11 departamentos de una tienda online, o a la clase `out_of_scope` si el mensaje no es una petición. Está pensado para ejecutarse en dispositivos con poca memoria, incluidos navegadores móviles.

El modelo es una versión reducida del trabajo previo `balticml/mmbert-small-support-triage`: mantiene clasificador, etiquetas, receta de entrenamiento y tokenizador, pero recorta la red base `jhu-clsp/mmBERT-small` de sus 22 capas originales a 12 capas activas. El resultado declarado son 47 MB de descarga (44 MB en int8 ONNX más 3 MB de tokenizador podado) y unos 187 MB de memoria en el navegador, frente a los 55 MB y 238 MB del modelo de 16 capas.

Su relevancia práctica está en el despliegue: es un modelo de infraestructura, no generativo, con amplia cobertura lingüística (once idiomas), licencia Apache-2.0 y distribución en ONNX para `transformers.js`, lo que permite introducir comprensión de intención con acentos de conversación en entornos donde no es viable un LLM completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), base `jhu-clsp/mmBERT-small` con 12 capas de 22 |
| Parámetros totales | No disponible |
| Parámetros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende de la ventana de mmBERT-small) |
| Tipos de cuantización | ONNX int8 (archivo de 44 MB); otros tipos no detallados |
| Idiomas soportados | en, pl, de, fr, es, it, nl, pt, cs, sv (el etiquetado declara 11 idiomas, la lista enumerada contiene 10) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (para `transformers.js`) |

| Otros datos | Valor |
|---|---|
| Modelo base | `jhu-clsp/mmBERT-small` |
| Pipeline | `text-classification` |
| Tarea | Clasificación de intención / enrutamiento en atención al cliente |
| Etiquetas de salida | 27 tipos de solicitud en 11 departamentos más `out_of_scope` |
| Tokenizador | Podado a 51.032 tokens y 128.416 merges, con ids sin cambios respecto al tokenizador completo de 256.000 tokens |
| Dataset de entrenamiento | `bitext/Bitext-customer-support-llm-chatbot-training-dataset` |
| Librería declarada | transformers.js |
| Fuente de pesos | Hugging Face (repo `balticml/mmbert-small-support-triage-extra-light`) |

## Arquitectura y entrenamiento

La red es un encoder de tipo transformer basado en ModernBERT a través de la serie mmBERT (`jhu-clsp/mmBERT-small`). El modelo original declara 22 capas; esta variante `extra-light` conserva 12 capas tras el recorte. No se especifica en la información disponible el número de dimensiones ocultas, el número de cabezas de atención ni la ventana máxima de contexto.

El entrenamiento combina el dataset Bitext de atención al cliente (27 intenciones en 11 departamentos) y exclusivamente el dataset indicado en la model card. El modelo está entrenado para clasificación de etiqueta única, no discriminatoria. No hay datos sobre el número de tokens de entrenamiento en la información disponible.

La innovación técnica más destacada es el tokenizador podado. El tokenizador completo de mmBERT tiene 256.000 tokens y 580.604 merges y ocupa unos 90 MB en navegador; el modelo solo aprende los 46.681 tokens que aparecen en las oraciones de petición y no-petición de los splits de entrenamiento y validación. La poda conserva esos tokens, los tokens intermedios en la construcción BPE, los tokens de respaldo byte y los especiales, con 51.032 tokens y 128.416 merges. Para cualquier texto cuya tokenización completa use solo tokens conocidos, el resultado es idéntico; el autor lo verificó en 9.819 textos (split de test, oraciones no-petición, mensajes escritos a mano y 5.000 cadenas inventadas). En textos con palabras nunca vistas, se fragmentan en piezas conocidas en vez de degradar a `[UNK]`.

## Capacidades

- Clasificación de mensajes de cliente en 27 tipos de solicitud y 11 departamentos de comercio electrónico.
- Detección de mensajes que no son una petición mediante la clase `out_of_scope`.
- Operación multilingüe en en, pl, de, fr, es, it, nl, pt, cs y sv (el header declara 11, la lista contiene 10).
- Inferencia en navegador con `transformers.js` y ONNX Runtime, con cuantización int8.
- Ejecución con `wasm` y un hilo; sin necesidad de servidor ni GPU.
- Normalización de texto requerida antes de la clasificación: minúsculas, eliminación de signos de puntuación (salvo apóstrofo), colapso de espacios y recorte.
- No gestiona tool calling, agentes, generación de texto, matemáticas, código ni visión.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Enrutamiento de tickets en un helpdesk: el modelo clasifica un mensaje entrante en uno de los 11 departamentos y 27 tipos de solicitud, y el sistema lo asigna a la cola correspondiente. Es adecuado porque el coste de inferencia es mínimo (47 MB en navegador) y el dominio coincide exactamente con el dataset de entrenamiento.
- Triaje en el propio navegador del cliente: una tienda puede etiquetar el motivo de la consulta antes de abrir un chat, con 187 MB de memoria y sin enviar datos a servidor, reduciendo latencia y exposición de información personal.
- Pre-clasificación a escala: filtrar los mensajes que no son peticiones (`out_of_scope`) antes de pasar el resto a un componente más caro (búsqueda, LLM o operador humano), reduciendo costes de cuota en el resto del pipeline.
- Atención al cliente multilingüe sin modelos por idioma: una tienda europea recibe mensajes en diez lenguas y necesita una única etiqueta de intención; el modelo da la misma taxonomía sin cambiar de clasificador.
- Analítica de motivos de contacto: clasificar millones de mensajes históricos en lote para cuantificar la distribución de causas de soporte y priorizar productos o flujos problemáticos.
- Demo o prototipo embebible en páginas estáticas: un formulario que sugiere el departamento mientras el usuario escribe, usando `transformers.js` y el archivo int8 sin backend.
- Filtro de derivación en un asistente: detectar peticiones o no-peticiones y enrutar al módulo adecuado dentro de un flujo de chat híbrido, antes de invocar a un modelo generativo.

## Benchmarks y rendimiento

Datos публиados por el autor, todos medidos con los archivos int8 ONNX en ONNX Runtime, sobre 500 peticiones de test y 500 oraciones no-petición por idioma (seed 0). Los datos están en porcentaje.

| Modelo | Test split (5.000) | 160 mensajes escritos a mano | Recall no-petición | Descarga | Memoria en navegador |
|---|---|---|---|---|---|
| Este modelo: 12 capas, int8 44 MB, tokenizador podado 3 MB | 99,1 | 91,9 | 98,3 | 47 MB | 187 MB |
| Mismo modelo con tokenizador completo | 99,1 | 93,8 | 98,2 | 78 MB | No disponible |
| Modelo de 16 capas, tokenizador podado (v1.3.0) | 99,3 | 96,9 | 98,6 | 55 MB | 238 MB |
| Modelo de 16 capas, tokenizador completo (v1.2.0) | 99,3 | 96,9 | 98,4 | 86 MB | 307 MB |

Notas de medición: la memoria se midió en Chrome con `performance.measureUserAgentSpecificMemory()` tras cargar el modelo, ordenar ocho mensajes y clasificar treinta más, con WASM y un hilo. El modelo de 16 capas declara 96,2 % en los mensajes escritos a mano en PyTorch fp32; el autor indica que int8 acierta un mensaje más. Los 160 mensajes escritos a mano los compuso el propio autor de los mensajes de entrenamiento, por lo que el resultado es un techo optimista para una bandeja de entrada real.

No hay datos publicados de MMLU, GSM8K ni HumanEval porque el modelo no es generativo; los benchmarks disponibles son los de clasificación anteriores.

## Requisitos de hardware

- Inferencia en navegador: unos 187 MB de memoria con WASM y un hilo; 187 MB no crece con el uso.
- Inferencia en servidor: no se han publicado mediciones de VRAM; por el tamaño de los archivos (44 MB int8) es compatible con CPU sin GPU.
- Dirección de desplegabilidad: CPU y aceleradores de borde; no se recomienda servir con vLLM o TGI (no es un modelo generativo).
- Opciones de despliegue: `transformers.js` con `dtype: "q8"` y `device: "wasm"`; ONNX Runtime para ejecución nativa. llama.cpp, Ollama y vLLM no son rutas de despliegue adecuadas para este tipo de modelo.
- Throughput y latencia: no disponibles en la información proporcionada.
- Cabe en cualquier portátil o dispositivo móvil; no requiere GPU dedicada, por lo que la clasificación de RTX 4090, A100 o H100 no aplica.

## Comparativa con modelos similares

| Modelo | Capas | Descarga | Memoria en navegador | Accuracy test (5.000) | Mensajes escritos a mano | Licencia |
|---|---|---|---|---|---|---|
| mmbert-small-support-triage-extra-light (este) | 12 de 22 | 47 MB (tokenizador podado) | 187 MB | 99,1 | 91,9 | Apache-2.0 |
| mmbert-small-support-triage (16 capas, podado) | 16 de 22 | 55 MB | 238 MB | 99,3 | 96,9 | No disponible en esta ficha |
| mmbert-small-support-triage (16 capas, tokenizador completo) | 16 de 22 | 86 MB | 307 MB | 99,3 | 96,9 | No disponible en esta ficha |

No se han identificado en la información disponible alternativas externas de clasificación de intención de soporte multilingüe comparables en la misma taxonomía. La comparación natural es con las variantes del propio proyecto, donde la reducción de capas y el tokenizador podado cuestan 5 puntos en mensajes escritos a mano y 0,2 puntos en el test estándar a cambio de un 20-40 % menos de descarga y memoria.

## Limitaciones y advertencias

- Nueve de los diez idiomas del test son traducciones automáticas, lo que puede sesgar la evaluación real en esos idiomas.
- El autor declara que la precisión en mensajes reales puede ser hasta cinco puntos inferior a la de test; los 160 mensajes escritos a mano son un techo optimista.
- Taxonomía única de un e-commerce concreto: si la tienda tiene una taxonomía distinta, las etiquetas no se corresponden sin reentrenar.
- Una etiqueta por mensaje: no admite mensajes con dos intenciones ni discriminación multietiqueta.
- Los mensajes con vocabulario desconocido se fragmentan en piezas conocidas; en los 160 mensajes escritos a mano, 116 contenían alguna palabra desconocida y el tokenizador podado perdió 3 mensajes frente al completo.
- La normalización previa del texto (minúsculas, eliminación de signos y espacios) es obligatoria; omitirla puede degradar la clasificación.
- Riesgo de alucinación reducido por ser un clasificador, pero existe riesgo de clasificación errónea en mensajes ambiguos o fuera de distribución.
- Requiere validar el comportamiento en distribución real antes de uso en producción: no hay validación externa publicada.
- Licencia Apache-2.0: uso comercial permitido. El dataset Bitext origina con licencia CDLA-Sharing-1.0, cuyas condiciones conviene revisar si se redistribuye el modelo o su entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balticml/mmbert-small-support-triage-extra-light
- Modelo de referencia de 16 capas: https://huggingface.co/balticml/mmbert-small-support-triage
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Código, pipeline de datos y benchmark: https://github.com/balticml/support-triage
- Dataset Bitext: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
