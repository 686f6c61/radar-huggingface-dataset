# balticml/mmbert-small-support-triage-phone

## Resumen

`balticml/mmbert-small-support-triage-phone` es un clasificador de texto derivado de `jhu-clsp/mmBERT-small` que asigna un mensaje de cliente de comercio electrónico a una de 27 categorías de solicitud repartidas en 11 departamentos, o a la etiqueta `out_of_scope`. Lo publica el usuario balticml y está pensado para ejecutarse en navegador y en dispositivos de baja memoria mediante transformers.js y ONNX en int8.

La variante "phone" recorta el modelo base de 16 capas a 12 y sustituye el tokenizador completo de mmBERT (256.000 tokens) por uno podado a 51.032 tokens con los identificadores sin cambios. El resultado es una descarga de 47 MB y unos 187 MB de memoria en Chrome con WASM y un hilo, frente a 55 MB y 238 MB de la versión de 16 capas.

Es relevante porque demuestra que un clasificador de intenciones multilingüe (diez idiomas) puede triar tráfico de soporte íntegramente en el cliente, sin llamadas a un servidor, manteniendo un 99,1 % de acierto en el test sintético y un 91,9 % en 160 mensajes escritos a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small), 12 capas |
| Parametros totales | no disponible (repo de 0,0 GB; descarga int8 de 44 MB más tokenizador de 3 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX); el ejemplo de uso emplea `dtype: "q8"` |
| Idiomas soportados | en, pl, de, fr, es, it, nl, pt, cs, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (transformers.js); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (mmBERT-small) con 12 de las 22 capas originales de mmBERT-small, recortado a partir de un modelo previo de 16 capas (`balticml/mmbert-small-support-triage`). La cabeza es de clasificación de texto con 28 etiquetas (27 tipos de solicitud de 11 departamentos de tienda online más `out_of_scope`). El tokenizador está podado: conserva los 46.681 tokens presentes en las frases de solicitud y de "no solicitud" de los splits de entrenamiento y validación, más los tokens intermedios que genera BPE, los de byte-fallback y los especiales, hasta 51.032 tokens y 128.416 merges con los ids intactos.

El entrenamiento se apoya en el dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, con normalización previa del texto (minúsculas, eliminación de puntuación salvo apóstrofos, colapso de espacios). La model card no detalla número de tokens de entrenamiento, composición exacta del dataset ni si hubo ajuste fino con DPO o RLHF. La evaluación se hizo con los ficheros ONNX int8 en ONNX Runtime sobre 500 peticiones de test y 500 frases "no solicitud" por idioma (semilla 0).

## Capacidades

- Clasificación de intención de texto en una de 28 etiquetas (27 solicitudes concretas en 11 departamentos más `out_of_scope`).
- Multilingüe en diez idiomas: inglés, polaco, alemán, francés, español, italiano, neerlandés, portugués, checo y sueco.
- Detección de "no solicitud" con recall reportado del 98,3 %.
- Ejecución en cliente con transformers.js y ONNX, también con `device: "wasm"` y `dtype: "q8"`.
- Requiere normalización explícita del texto antes de la inferencia (la función `normalise` del ejemplo).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- No tiene modo "thinking", visión ni audio.

## Casos de uso

- Triaje en la web del comercio electrónico: clasificar el mensaje del usuario directamente en el navegador antes de enviarlo al agente humano correcto, con 47 MB de descarga y sin coste de inferencia en servidor.
- Formularios de contacto y chat de soporte sin conexión fiable: al ejecutarse en WASM local, el clasificador funciona aunque la red se corte tras cargar el modelo.
- Enrutamiento de correos y tickets en back office: usar los 11 departamentos como destino de cola y `out_of_scope` como cola de revisión manual.
- Aplicaciones móviles y PWA: el modelo cabe en 187 MB de memoria de navegador, apto para dispositivos de gama baja donde un modelo de 16 capas (238 MB) resulta ajustado.
- Filtrado previo en centros de contacto multilingües: un único modelo cubre las diez lenguas de la documentación de la tienda sin desplegar diez clasificadores.
- Moderación de entradas fuera de dominio: la etiqueta `out_of_scope` con 98,3 % de recall permite descartar mensajes no relacionados antes de pasar a un LLM generativo.
- Clasificación por lotes en edge: procesar mensajes archivados en un panel de análisis en el cliente, sin enviar datos personales a un servidor.

## Benchmarks y rendimiento

Resultados reportados en la model card (exactitud en %, medidos en ONNX Runtime con int8, 500 peticiones de test y 500 frases "no solicitud" por idioma, semilla 0):

| Modelo | Test split (5.000) | 160 mensajes escritos a mano | Recall "no solicitud" | Descarga | Memoria en navegador |
|---|---|---|---|---|---|
| Este modelo: 12 capas, int8 44 MB, tokenizador podado 3 MB | 99,1 | 91,9 | 98,3 | 47 MB | 187 MB |
| Mismo modelo con tokenizador completo | 99,1 | 93,8 | 98,2 | 78 MB | no disponible |
| 16 capas con tokenizador podado (v1.3.0) | 99,3 | 96,9 | 98,6 | 55 MB | 238 MB |
| 16 capas con tokenizador completo (v1.2.0) | 99,3 | 96,9 | 98,4 | 86 MB | 307 MB |

Nota de la model card: los 160 mensajes escritos a mano los redactó el autor de los mensajes de entrenamiento, por lo que constituyen un techo de rendimiento y no una estimación de una bandeja de entrada real. La versión de 16 capas reporta 96,2 en esos mensajes en PyTorch fp32 y el modelo int8 acierta uno más. La memoria se midió en Chrome con `performance.measureUserAgentSpecificMemory()` tras cargar el modelo, ordenar ocho mensajes y clasificar treinta más, en WASM con un hilo, y no crece con el uso.

La poda del tokenizador se validó sobre 9.819 textos cuya tokenización completa utilizaba solo tokens conocidos (split de test, frases "no solicitud", mensajes escritos a mano y 5.000 cadenas inventadas): la salida fue idéntica en todos. En los mensajes escritos a mano, 116 de 160 contienen alguna palabra fuera del vocabulario y esa poda cuesta 3 aciertos de 160.

## Requisitos de hardware

- Inferencia en navegador con transformers.js y ONNX en WASM: 187 MB de memoria en Chrome con un hilo, según la model card.
- Descarga total de 47 MB (44 MB del modelo int8 más 3 MB del tokenizador podado).
- No necesita GPU: está diseñado para CPU y WASM en dispositivos móviles.
- GPU recomendadas: no aplica al caso principal; cualquier GPU consumer permitiría ejecutar la versión PyTorch del modelo base en fp32.
- Despliegue: transformers.js (`device: "wasm"`, `dtype: "q8"`), ONNX Runtime y PyTorch/transformers sobre el modelo base mmBERT-small.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas | Tokenizador | Test sintético | Mensajes a mano | Descarga | Memoria navegador | Licencia |
|---|---|---|---|---|---|---|---|
| mmbert-small-support-triage-phone (este) | 12 | podado, 51.032 tokens | 99,1 | 91,9 | 47 MB | 187 MB | Apache-2.0 |
| mmbert-small-support-triage (16 capas, v1.3.0) | 16 | podado | 99,3 | 96,9 | 55 MB | 238 MB | Apache-2.0 |
| mmbert-small-support-triage (16 capas, v1.2.0) | 16 | completo, 256.000 tokens | 99,3 | 96,9 | 86 MB | 307 MB | Apache-2.0 |

Las dos búsquedas web realizadas no devolvieron alternativas comparables: una trata sobre métodos de pago de ChatGPT en Vietnam y la otra es la página de comparativa de modelos de GitHub Copilot, sin relación con clasificadores BERT de soporte. Por tanto, la comparativa se limita a las variantes de la misma familia publicadas por el mismo autor.

## Limitaciones y advertencias

- Nueve de los diez idiomas de test son traducciones automáticas; la calidad real en esos idiomas depende de esa traducción.
- Una sola taxonomía de comercio electrónico y una sola etiqueta por mensaje: no modela peticiones con varias intenciones.
- Cinco puntos menos de exactitud en los mensajes escritos a mano frente a la versión de 16 capas (91,9 % frente a 96,9 %), y ese conjunto está sesgado hacia el autor de los datos de entrenamiento, por lo que el rendimiento en una bandeja real será previsiblemente menor.
- El tokenizador podado asigna `[UNK]` a tokens fuera de su vocabulario en el tokenizador completo; las palabras nuevas se parten en piezas conocidas, lo que penaliza con 3 errores de 160 en los mensajes escritos a mano.
- Exige normalizar el texto (minúsculas, quitar puntuación salvo apóstrofos, colapsar espacios) antes de inferir; omitirlo introduce una distribución distinta a la de entrenamiento.
- Licencias de las fuentes: modelo mmBERT Apache-2.0; dataset Bitext CDLA-Sharing-1.0 (no es una licencia permisiva de facto para el uso comercial sin revisar sus condiciones); MADLAD-400 Apache-2.0; FLORES-200 CC BY-SA 4.0; Tatoeba CC BY 2.0.
- El modelo tan solo clasifica: cualquier uso como generador de respuestas o como agente requiere integrarlo con otro componente.
- 54 descargas y 0 "likes" en el momento de redactar esta ficha: ecosistema de validación pequeño y sin soporte comunitario contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balticml/mmbert-small-support-triage-phone
- Variante de 16 capas: https://huggingface.co/balticml/mmbert-small-support-triage
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Código, pipeline de datos y benchmark: https://github.com/balticml/support-triage
- Librería de ejecución: https://www.npmjs.com/package/@huggingface/transformers
- Resultado web sin relación con el modelo (descartado): https://cellphones.com.vn/sforum/cach-thanh-toan-chatgpt
- Resultado web sin relación con el modelo (descartado): https://docs.github.com/en/copilot/reference/ai-models/model-comparison
