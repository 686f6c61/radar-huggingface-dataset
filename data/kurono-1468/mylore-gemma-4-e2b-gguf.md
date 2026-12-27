# kurono-1468/MyLore-Gemma-4-E2B-GGUF

## Resumen

MyLore-Gemma-4-E2B-GGUF es una adaptación en formato GGUF del modelo google/gemma-4-E2B-it, publicada por el usuario kurono-1468 en Hugging Face. Se trata de un experimento de generación de texto en japonés orientado a escritura creativa y a inferencia local sin conexión, construido mediante un LoRA de rango 64 sobre las proyecciones query/value del modelo base y entrenado con QLoRA durante tres épocas sobre ficción japonesa sintética original.

El paquete incluye dos piezas diferenciadas: un GGUF base convertido con llama.cpp (build b9200) en cuantización Q4_K_M, y un adaptador LoRA opcional en F16 que se aplica por separado con el parámetro `--lora`. El modelo base no está fusionado con el adaptador, y este permanece desactivado por defecto en MyLore. El modelo se declara explícitamente sin capacidades de audio ni visión, y está pensado únicamente para generación de texto.

Su relevancia actual es acotada: se trata de una publicación reciente (27 de diciembre de 2026) con cero descargas y cero likes, y el propio autor advierte de que la continuidad narrativa, los pronombres, la precisión factual y la longitud de salida pueden variar. Es útil como referencia para desarrolladores que quieran evaluar un flujo completo de LoRA japonés sobre Gemma 4 E2B en llama.cpp antes de desplegarlo en hardware propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-E2B-it) con adaptador LoRA de rango 64 en query/value |
| Parametros totales | Recuento sin verificar en la ficha de Hugging Face; tamaño del repo 2,8 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M con Q4_K en token embedding por capa (GGUF base); adaptador en F16 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (MyLore-E2B.gguf, 2 822 322 112 bytes); adaptador LoRA en GGUF (adapter.gguf, 21 437 216 bytes) y JSON de metadatos |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it (revisión 4adf15748de9e1a0097b6274cee9c15836c41c37) y añade un adaptador LoRA de rango 64 aplicado sobre las proyecciones query y value. El adaptador se entrenó con QLoRA durante tres épocas sobre un corpus de ficción japonesa sintética original, según indica la model card. Se proporciona en formato F16 y debe aplicarse explícitamente con `--lora adapter.gguf` emparejado con el base correspondiente.

La conversión a GGUF se realizó con llama.cpp build b9200, usando cuantización Q4_K_M y Q4_K en el token embedding por capa. El paquete publica hashes SHA-256 de los tres ficheros (MyLore-E2B.gguf, adapter.gguf y adapter.json), lo que permite verificar integridad y trazabilidad en entornos de producción. No se ha fusionado el adaptador con el base, de modo que la variante con LoRA activo debe invocarse con la plantilla de chat de Gemma y el adaptador cargado.

No se han publicado en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset sintético, procesos de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en japonés orientada a escritura creativa y ficción.
- Aplicación opcional del adaptador LoRA para reforzar el estilo de la ficción sintética entrenada.
- Inferencia completamente local sin conexión mediante llama.cpp, con la plantilla de chat de Gemma.
- Uso con contexto de conversación siempre que la aplicación externa envíe plantillas adecuadas; no hay estado interno de conversación en el modelo.
- No soporta tool calling ni function calling según la información disponible.
- No soporta modos de razonamiento explícito ni etiquetas think; no se menciona thinking mode.
- No soporta visión, audio ni modalidades distintas del texto.
- Multilingüismo limitado al japonés declarado; no se acredita un rendimiento multilingüe general.

## Casos de uso

- Escritura creativa local: el modelo se invoca desde llama.cpp con la plantilla de chat de Gemma y, opcionalmente, con `--lora adapter.gguf` para reforzar el estilo narrativo japonés entrenado.
- Generación de borradores de ficción adulta en equipos personales: al ser GGUF Q4_K_M de 2,8 GB, cabe en equipos modestos y se puede ejecutar sin conexión, lo que encaja con el caso declarado por el autor.
- Evaluación de LoRA sobre Gemma 4 E2B en pipelines de fine-tuning: el paquete permite comparar el rendimiento con y sin adaptador en el mismo binario, útil como testbed para validar hiperparámetros (rango 64, tres épocas, QLoRA).
- Verificación de integridad de artefactos: los hashes SHA-256 publicados por fichero permiten automatizar la validación del paquete antes de desplegarlo en un entorno controlado.
- Generación de texto japonés en entornos con restricciones de red: la inferencia offline con llama.cpp evita depender de APIs externas y cumple con despliegues en máquinas aisladas.
- Prototipado de asistentes de escritura para autores japoneses: la ventana de contexto y el soporte de chat template permiten preparar un asistente por turnos con el base y activar el adaptador solo cuando se requiera mayor adherencia estilística.
- Reproducción de experimentos por terceros: la combinación de revisión del base, build de llama.cpp, cuantización y hashes hace del paquete un objetivo reproducible para estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el fichero GGUF Q4_K_M ocupa 2,8 GB, por lo que la huella de pesos ronda esa cifra y la VRAM total depende de la ventana de contexto y del backend.
- Adaptador LoRA adicional: 21 MB (F16) cuando se aplica `--lora adapter.gguf`.
- GPU recomendadas: no disponibles en la información proporcionada. El autor recomienda probar en el hardware objetivo antes de fiarse de la velocidad o del consumo de memoria.
- Compatibilidad con GPU de consumo: por tamaño del fichero (2,8 GB), previsiblemente cabe en GPUs de consumo con 8 GB o más de VRAM; no se confirma en la ficha.
- Opciones de despliegue: llama.cpp (build b9200 como referencia de conversión); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor declara explícitamente que deben medirse en el hardware de destino.

## Comparativa con modelos similares

No se conocen alternativas comparables publicadas en la información proporcionada que permitan una comparativa fiable con parámetros, contexto, rendimiento y disponibilidad contrastados.

## Limitaciones y advertencias

- El propio autor señala que la continuidad narrativa, el uso de pronombres, la precisión factual y la longitud de salida pueden variar.
- No debe usarse para decisiones de alto riesgo.
- No dispone de capacidades de visión ni audio; es estrictamente textual.
- Soporte limitado al japonés declarado; no se garantiza calidad en otros idiomas.
- Es un experimento sobre ficción japonesa sintética original; no hay evidencia publicada de calidad en dominios generales.
- No se publican benchmarks, por lo que el rendimiento frente a alternativas no es verificable.
- La licencia Apache 2.0 permite uso comercial siempre que se respeten sus condiciones de atribución y aviso; no se indica ninguna restricción adicional por parte del autor más allá de la recomendación de no usar el modelo en contextos críticos.
- El adaptador LoRA debe cargarse solo con el base emparejado; usarlo con otro modelo no está soportado.
- Las cifras de VRAM, latencia y throughput están sin publicar y pueden diferir según el backend y el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/kurono-1468/MyLore-Gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revisión concreta del base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
