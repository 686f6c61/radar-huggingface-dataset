# JanSchachtschabel/fmt-phasentext-mt5-small-de

## Resumen
`fmt-phasentext-mt5-small-de` es un modelo seq2seq en alemán desarrollado por Jan Schachtschabel para la aplicación de investigación *Szenariobaukasten*, basada en la Faceted Method Taxonomy (FMT). Su tarea es redactar un párrafo corto de entre 50 y 90 palabras que describa una fase concreta de una secuencia didáctica, partiendo de un conjunto estructurado de campos (método, pasos, tema, objetivos, nivel educativo, asignatura, duración, forma social y materiales).

El modelo se apoya en `deutsche-telekom/mt5-small-sum-de-mit-v1`, un mT5-small alemán de 80,3 millones de parámetros cuyo vocabulario se recortó de 250.112 a 35.406 tokens para acelerar la generación en CPU unas tres veces. Se ofrece por tanto como alternativa sin LLM de gran tamaño: puede ejecutarse en la CPU de un servidor pequeño con un uso de memoria de 0,5 a 0,65 GB y una latencia de 1,7 a 2,1 segundos por fase en el bucle ONNX.

La relevancia actual es doble: muestra un caso de destilación de un LLM grande (textos objetivo generados por Claude Haiku 5.5) hacia un modelo compacto de dominio específico, y sirve como prototipo de investigación para generación de contenido educativo en alemán con requisitos de hardware mínimos. Es un prototipo, y el propio autor advierte de que la calidad es claramente inferior a los textos con los que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (T5/mT5) |
| Parametros totales | 80.317.824 (80,3 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens de entrada, 256 tokens de salida |
| Tipos de cuantizacion | ONNX fp32 publicado; int8 probado internamente pero no publicado |
| Idiomas soportados | Alemán (`de`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (encoder_model.onnx y decoder_model_merged.onnx), configuración de transformers |

## Arquitectura y entrenamiento
El modelo es un T5/mT5-small seq2seq con encoder y decoder de 6 capas y dimensión de modelo 512 (inferido a partir de la forma de caché `[1, 6, 0, 64]` indicada en la model card). El tokenizador original de mT5 fue recortado para retener los 35.406 tokens presentes en los datos más los caracteres latinos individuales, lo que mantiene las salidas y acelera la generación en CPU aproximadamente tres veces. El modelo base es `deutsche-telekom/mt5-small-sum-de-mit-v1`, también con licencia MIT.

El entrenamiento utiliza 80.597 fases para entrenamiento, 4.536 de validación y 4.344 de prueba, divididas por tema para que ningún término principal se comparta entre particiones. Las entradas, con una mediana de 479 tokens (máximo 857), se generaron pasando secuencias didácticas sintéticas por la aplicación sin lenguaje natural; alrededor del 5 % incluyen material, extraído de recursos educativos abiertos de WirLernenOnline (WLO), hasta dos por fase. Los textos objetivo los produjo Claude Haiku 5.5 bajo reglas fijas: usar solo la información presente en la entrada. No se indica explícitamente si hubo RLHF o DPO; el entrenamiento es supervisado sobre texto sintético, sin refuerzo documentado. Se descartó `GermanT5/t5-efficient-gc4-all-german-small-el32` porque su tokenizador carecía de caracteres como `=`, `→`, `°`, `×`, `{`, `}`, letras griegas y acentos, presentes en el 13 % de las entradas.

## Capacidades
- Redacción de párrafos descriptivos de 50 a 90 palabras para una fase de una secuencia didáctica, en alemán.
- Formateo a partir de campos estructurados (tema, asignatura, nivel, objetivos, fase, método, pasos, rol del docente, rol del alumnado, materiales y fases anterior y posterior).
- Integración de referencias a materiales de enseñanza hasta dos por fase.
- Generación con decodificación voraz (greedy) sin `no_repeat_ngram_size`, configuración de referencia.
- Exportación ONNX para inferencia en CPU con bucle greedy propio y caché de clave-valor.
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni capacidades agénticas.
- Sin capacidades multilingües: entradas y salidas solo en alemán.

## Casos de uso
- Redacción de borradores de secuencias didácticas: el profesorado introduce los campos de cada fase en Szenariobaukasten y el modelo genera un párrafo adaptado a método, objetivos y materiales, listo para revisión manual.
- Plataformas educativas en entornos sin GPU: el modelo se despliega en la CPU de un servidor pequeño (ONNX, 0,5-0,65 GB de memoria, ~2 s por fase), por lo que puede ofrecer generación de texto en herramientas de planificación docencia sin infraestructura de aceleración.
- Generación masiva de materiales curriculares en alemán: su coste por llamada bajo permite procesar miles de fases en un servidor modesto, por ejemplo para poblar un catálogo de plantillas de clase.
- Asistentes de formación docente: integración en herramientas de diseño instruccional que ayuden a describir cómo interactúan profesorado y alumnado en cada fase.
- Enriquecimiento de metadatos de contenidos: dado un método y unos objetivos, generar una descripción corta y coherente de la actividad asociada a un recurso de WirLernenOnline.
- Prototipado de pipelines ONNX en producción: el modelo sirve como referencia de bucle greedy con caché de clave-valor (`use_cache_branch` en false con tensores vacíos de forma `[1, 6, 0, 64]`) y validación de equivalencia exacta entre PyTorch y ONNX.
- Evaluación de destilación de LLM: comparar la calidad de un modelo de 80 M entrenado con textos de Claude Haiku 5.5 frente a un LLM grande que redacte la misma fase.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Se documentan, no obstante, evaluaciones específicas de la tarea: el 77 % de los textos generados no presentan hallazgos automáticos, frente al 73 % de `GermanT5/t5-efficient-gc4-all-german-small-el32` sobre 10.000 fases. Desactivar el bloqueo de repetición de 4 tokens redujo las palabras nunca vistas en entrenamiento de 26,7 a 9,8 por cada 100 textos, y en una valoración ciega de 60 fases de validación la puntuación de alemán subió de 3,2 a 3,9 (mejor en 33, peor en 1, igual en 26). La búsqueda por haz de 4 hipótesis menciona el material algo más a menudo pero degrada el tema y es unas cinco veces más lenta. La cuantización int8 iguala aproximadamente la velocidad (1,6 s frente a 1,7 s) pero empeora el alemán (3,17 frente a 3,47 en valoración ciega).

## Requisitos de hardware
- VRAM estimada: no necesita GPU; en CPU utiliza entre 0,5 y 0,65 GB de memoria en el bucle ONNX.
- GPU recomendadas: no aplica. El modelo está orientado a CPU; cualquier GPU consumer puede ejecutarlo, pero no aporta requisito específico.
- Cabe en GPU consumer: sí, con pesos fp32 de ~320 MB (80,3 M de parámetros), aunque su diseño prioriza CPU.
- Opciones de despliegue: `transformers` (PyTorch) y `onnxruntime` con bucle greedy propio. El autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI; ONNX es la vía de producción indicada.
- Latencia y throughput: 1,7 s por fase en Python y 2,1 s en Node.js con 4 hilos de la CPU del servidor de referencia (ONNX), frente a 4,7 s con PyTorch en la misma ejecución (5,5 s en una medición anterior). Los pesos ONNX ocupan 148 MB el encoder y 246 MB el decoder fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JanSchachtschabel/fmt-phasentext-mt5-small-de` | 80,3 M | 1.024 entrada / 256 salida | 77 % de textos sin hallazgos automáticos | MIT | Hugging Face, ONNX incluido |
| `deutsche-telekom/mt5-small-sum-de-mit-v1` (modelo base) | ~80 M (checkpoint del que deriva) | No disponible | No evaluado en la tarea de fases | MIT | Hugging Face |
| `GermanT5/t5-efficient-gc4-all-german-small-el32` | No disponible | No disponible | 73 % de textos sin hallazgos automáticos | No disponible | Hugging Face |

## Limitaciones y advertencias
- Estado de prototipo de investigación: el autor indica explícitamente que es claramente más débil que los textos con los que se entrenó y que la salida debe usarse como borrador que el profesorado revise y corrija.
- Solo alemán; no se contemplan otros idiomas y el tokenizador no cubre muchos caracteres no presentes en los datos.
- Riesgo de alucinación: aunque la consigna de entrenamiento pide usar solo lo que está en la entrada, el modelo no es garantía de fidelidad y puede introducir contenido no presente en los campos de entrada.
- Tendencia a repetir estructuras (por ejemplo, "Die Lernenden ...") si se activa el bloqueo de repetición, que además produce formas incorrectas como "Die Lernende".
- La valoración ciega de alemán obtiene 3,2 a 3,9 según configuración; la cuantización int8 degrada la naturalidad del texto.
- La licencia MIT permite uso comercial, pero la calidad y el origen sintético de los textos objetivo (Claude Haiku 5.5) no eximen de revisión humana en producción educativa.
- No se documentan sesgos específicos; no se dispone de análisis de sesgo.
- No hay capacidades agénticas, tool calling ni razonamiento multi-paso; el uso está restringido a la tarea de redacción de fases.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/JanSchachtschabel/fmt-phasentext-mt5-small-de
- Modelo base: https://huggingface.co/deutsche-telekom/mt5-small-sum-de-mit-v1
- Repositorio de la taxonomía FMT: https://github.com/janschachtschabel/Facettierte-Methodentaxonomie
- Alternativa GermanT5 evaluada: https://huggingface.co/GermanT5/t5-efficient-gc4-all-german-small-el32
- Recursos educativos abiertos WLO: https://wirlernenonline.de
