# FluidInference/jeff-coreml

## Resumen

Jeff-coreml es una conversión a Core ML del modelo de clasificación de texto GLiFormer Large (knowledgator/gliformer-large-v1), empaquetada para inferencia local en dispositivos Apple. La publica FluidInference y está pensada como el motor de decisión del proyecto Jeff, un sistema de enrutamiento y clasificación de peticiones. El paquete incluye el encoder DeBERTa de 24 capas, los embeddings de marcadores de prompt entrenados y la cabeza de clasificación lineal, todo en un único programa ML Program de FP16.

El modelo resuelve una tarea concreta: puntuar un grupo de clasificación con entre 1 y 8 etiquetas sobre una entrada de hasta 128 tokens tokenizados. Las etiquetas pueden ser de elección, sí/no u ordinales, y las probabilidades son sigmoides independientes, no un softmax normalizado. Solo se devuelven los primeros logits correspondientes al número de etiquetas.

Es relevante para desarrolladores que necesiten clasificación de texto de baja latencia en macOS sin depender de la nube: el checkpoint original tiene 575.637.510 parámetros y el paquete Core ML ocupa unos 880 MB en disco. No es un modelo generativo ni cubre otras tareas de GLiFormer como NER, extracción de layout, visión o audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DeBERTa de 24 capas con embeddings de marcadores de prompt y cabeza de clasificación lineal |
| Parametros totales | 575.637.510 (checkpoint original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens tokenizados (fija, L128) |
| Tipos de cuantizacion | FP16 (paquete principal) e int8 simétrico por canal (paquete opcional W8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (.mlpackage); el código auxiliar es Python |

## Arquitectura y entrenamiento

La arquitectura deriva de GLiFormer Large: un encoder DeBERTa de 24 capas con pooling CLS, un ancla de prompt padre, fusión lineal de padre y categoría y puntuación por producto escalar. La conversión fija la forma de atención de DeBERTa para hacerla convertible sin alterar los pesos entrenados; la máscara finita de trazado sustituye el mínimo de fp32 por -10000 antes de la conversión a FP16. El RNN a nivel de palabra del modelo original se evalúa aguas arriba pero no puede afectar a estos logits de clasificación con la configuración de este checkpoint.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El proceso de conversión está documentado: `export.py --convert --precision fp16` construye el paquete desde el checkpoint fijado en `assets.lock.json`, y `verify.py --precision fp16` compara los logits de Core ML con PyTorch nativo. La validación reporta una coincidencia del wrapper matemático de decisión con los logits nativos dentro de 3,82e-6 y un error absoluto máximo de logit de 0,1139 en el modelo FP16 exportado.

## Capacidades

- Clasificación de texto con un grupo de 1 a 8 etiquetas por llamada.
- Etiquetas de elección, sí/no y ordinales mediante la misma cabeza de clasificación entrenada.
- Puntuación con sigmoides independientes por etiqueta (no softmax normalizado).
- Procesamiento de entradas de hasta 128 tokens tokenizados; las entradas que exceden ese límite o los ocho grupos de etiquetas fallan de forma explícita.
- Inferencia completamente local en macOS 15 o posterior con Python 3.12, sin cargar pesos PyTorch originales.
- Tokenizador y configuración incluidos en el paquete.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta entrante en colas como facturación o soporte técnico usando el ejemplo de la model card, con latencia de milisegundos en hardware Apple.
- Moderación o triaje de contenido: asignar una petición a una de hasta ocho categorías predefinidas antes de pasarla a un sistema mayor.
- Clasificación binaria sí/no: decidir si un texto cumple una condición concreta (por ejemplo, si requiere revisión humana) mediante etiquetas de tipo yes/no.
- Etiquetado ordinal: ordenar la severidad o prioridad de una incidencia con etiquetas ordinales sobre la misma cabeza entrenada.
- Procesamiento en el dispositivo: ejecutar la clasificación en un Mac sin enviar datos a la nube, útil para datos sensibles o entornos sin conectividad.
- Prefiltrado en pipelines locales: descartar o etiquetar rápidamente lotes de texto antes de un modelo mayor, aprovechando el paquete W8 de 488 MB para reducir espacio en disco.
- Integración en aplicaciones macOS nativas: empaquetar el `.mlpackage` en una app que use Core ML directamente, con el runtime Python `JeffCoreML` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la calidad completa del Decision Index, otras longitudes de entrada, otras cabezas de tarea y el rendimiento amplio de latencia/ANE no se han evaluado.

| Metrica | FP16 | W8 (int8) |
|---|---|---|
| Etiqueta elegida en los 4 fixtures | 4 de 4 | 4 de 4 |
| Error absoluto máximo de logit | 0,1139 | 0,129469 (umbral 0,25) |
| Tamano del paquete | 922.812.014 bytes | 488.374.793 bytes |
| Latencia p50, todo el cómputo (M5 Pro) | 10,12 ms | 10,07 ms |
| Latencia con CPU + Neural Engine | ~19 ms | ~19 ms |

## Requisitos de hardware

- Inferencia en macOS 15 o posterior con Python 3.12; el paquete Core ML está pensado para Apple Silicon y el Neural Engine.
- Espacio en disco: unos 880 MB para el paquete FP16 y 488 MB para el W8.
- VRAM: no aplica en el sentido de GPU dedicada; el modelo se ejecuta en memoria unificada del Mac. No se especifica el consumo de memoria en la información disponible.
- GPU recomendadas: no disponible; la model card solo reporta pruebas en un Apple M5 Pro.
- Cabe en hardware consumer Apple; no hay datos de compatibilidad con GPU NVIDIA ni con CUDA.
- Opciones de despliegue: Core ML a través del runtime `JeffCoreML` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: p50 de 10,07–10,12 ms con todo el cómputo en el M5 Pro; unos 19 ms forzando CPU más Neural Engine. El W8 no mostró ventaja de velocidad frente al FP16 en esa prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| FluidInference/jeff-coreml | 575.637.510 | 128 tokens | Clasificación de texto (1–8 etiquetas) | Apache 2.0 | Core ML |
| knowledgator/gliformer-large-v1 | 575.637.510 | no disponible | Clasificación y otras tareas GLiFormer | Apache 2.0 | PyTorch |
| Modelos DeBERTa-large genéricos | ~435 M (típico) | hasta 512 tokens (típico) | Clasificación y NLU | variable | PyTorch, safetensors |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada. El modelo base GLiFormer Large es el referente directo, pero no se han publicado datos de rendimiento comparativo entre ambos en esta ficha.

## Limitaciones y advertencias

- Solo cubre la ruta de clasificación: NER, extracción de layout, visión, audio y estructuración no están exportados.
- Límite estricto de 128 tokens y 8 etiquetas; las entradas fuera de rango fallan explícitamente.
- Las probabilidades son sigmoides independientes, no un softmax normalizado; no deben interpretarse como una distribución que suma 1.
- Solo se devuelven los primeros `len(labels)` logits.
- La validación se limita a cuatro fixtures reales; no hay evaluación amplia de calidad ni de latencia en ANE.
- Riesgo de sesgo y alucinación: no se documentan sesgos conocidos ni tasas de error fuera de los fixtures; al ser un clasificador, el riesgo principal es una asignación errónea de etiqueta, no la generación de texto.
- Idiomas soportados no disponibles; no se puede garantizar el comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el código del adaptador de decisión de Jeff es MIT y conserva su atribución.
- En macOS, la compilación de Core ML rechazó un archivo de pesos enlazado simbólicamente desde la caché de Hugging Face; hay que usar un directorio local materializado con `local_dir`.
- El paquete FP32 de diagnóstico no se incluye por tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/jeff-coreml
- Modelo base: https://huggingface.co/knowledgator/gliformer-large-v1
- Repositorio Jeff: https://github.com/logan-markewich/jeff
- Implementación DeBERTa de Transformers: https://github.com/huggingface/transformers
