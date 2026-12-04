# Avanish05/climate-stance-minilm-onnx

## Resumen

`Avanish05/climate-stance-minilm-onnx` es una conversión a ONNX del modelo `MoritzLaurer/multilingual-MiniLMv2-L12-mnli-xnli`, publicada por el usuario Avanish05 y pensada para ejecutarse en el navegador mediante transformers.js. No se trata de un clasificador de posturas (stance) entrenado desde cero, sino de un modelo de inferencia de lenguaje natural (NLI) reutilizado con una regla de decisión separada para mapear las etiquetas de entailment, neutral y contradiction a etiquetas de postura climática. El autor lo indica explícitamente en la model card.

El modelo base es un transformer encoder de tipo MiniLMv2 de 12 capas, multilingüe, derivado de la familia XLM-R. La conversión conserva la arquitectura y los pesos del original, pero los empaqueta en formato ONNX con constantes almacenadas en float16 que se convierten a float32 antes de las operaciones aritméticas, con el objetivo de reducir el tamaño de descarga sin introducir diferencias de redondeo en backends enteros. El repositorio ocupa 0,4 GB y declara soporte para hindi (hi) y bengalí (bn).

Su relevancia es acotada y experimental: permite ejecutar un clasificador NLI multilingüe directamente en el navegador sin backend servidor, lo que facilita prototipos de análisis de discurso climático en textos en hindi y bengalí. La precisión real de la clasificación de posturas en esos idiomas es, según el propio autor, desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2, 12 capas), base XLM-R |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX con constantes float16 convertidas a float32 en tiempo de ejecucion (carga recomendada: dtype fp32); artefacto entero anterior conservado como experimental |
| Idiomas soportados | hindi (hi), bengali (bn); modelo base multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder transformer MiniLMv2 de 12 capas, derivado de la familia XLM-R y multilingüe, originalmente entrenado por Moritz Laurer para inferencia de lenguaje natural sobre los conjuntos MNLI y XNLI. El modelo produce tres logits correspondientes a las etiquetas NLI en el orden entailment, neutral y contradiction. La conversión a ONNX no modifica los pesos ni reentrena el modelo: se limita a exportar el grafo y almacenar las constantes grandes en float16, casteándolas a float32 antes de la aritmética para evitar diferencias de redondeo y saturación en backends enteros.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset más allá de MNLI/XNLI, ni sobre fases de RLHF o DPO, ya que se trata de una conversión y no de un entrenamiento nuevo. La capa específica de clasificación de postura climática no forma parte del modelo: se implementa mediante una regla de decisión versionada de forma separada, que mapea las salidas NLI a etiquetas de postura. El autor remite a `conversion.json` para consultar los hashes del modelo fuente y la verificación numérica de la conversión.

## Capacidades

- Clasificación de texto mediante inferencia de lenguaje natural (NLI) con tres etiquetas: entailment, neutral y contradiction.
- Clasificación de postura climática por derivación: una regla de decisión externa traduce las salidas NLI a etiquetas de postura.
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web, sin backend servidor.
- Soporte declarado de hindi y bengalí, además del multilingüismo heredado del modelo base.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-step ni para uso como agente.
- No dispone de modo thinking, visión ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación.

## Casos de uso

- Análisis de discurso climático en navegador: permite clasificar titulares o publicaciones en hindi y bengalí directamente en el cliente, sin enviar el texto a un servidor, útil para herramientas de investigación con requisitos de privacidad.
- Prototipado rápido de clasificadores de postura: la regla de decisión separada puede ajustarse y versionarse sin reexportar el modelo, lo que agiliza la iteración sobre las etiquetas objetivo.
- Moderación de contenido ligera en el borde: al ejecutarse en transformers.js, puede integrarse en extensiones de navegador o aplicaciones web para filtrar afirmaciones climáticas antes de su publicación.
- Anotación asistida en corpus multilingües: sirve como preetiquetador para revisión humana en proyectos de etiquetado de textos en hindi y bengalí sobre cambio climático.
- Aplicaciones offline o de bajo recurso: el formato ONNX y el tamaño de 0,4 GB permiten desplegarlo en entornos sin GPU ni infraestructura de servidor dedicada.
- Demostraciones educativas de NLI: útil para mostrar cómo se deriva un clasificador de postura a partir de un modelo NLI multilingüe en un curso o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la precisión independiente de clasificación de posturas en hindi y bengalí es desconocida, y remite a `conversion.json` para la verificación numérica de la conversión, no para métricas de tarea.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un encoder MiniLM de 12 capas, la inferencia es ligera y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en navegador (CPU/WASM o WebGPU mediante ONNX Runtime Web).
- Cabe en GPU de consumo: sí, con amplio margen, aunque el destino principal es el cliente web.
- Opciones de despliegue: transformers.js con ONNX Runtime Web; también puede servirse con cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avanish05/climate-stance-minilm-onnx | no disponible (MiniLMv2 L12) | no disponible | Clasificacion NLI / postura climatica | MIT | Hugging Face, ONNX |
| MoritzLaurer/multilingual-MiniLMv2-L12-mnli-xnli | no disponible (MiniLMv2 L12) | no disponible | NLI multilingue | MIT | Hugging Face, PyTorch |
| Otros clasificadores de postura climatica | no disponible | no disponible | Clasificacion de postura | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo fuente del que deriva la conversión.

## Limitaciones y advertencias

- No es un clasificador de postura entrenado: la calidad depende de la regla de decisión externa y de la transferencia del NLI a la tarea climática.
- La precisión en hindi y bengalí es desconocida según el propio autor; no debe asumirse un rendimiento fiable sin evaluación propia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas por desajuste de dominio.
- El artefacto entero anterior se conserva solo como experimental y no se usa en la aplicación por defecto; debe cargarse con dtype fp32.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base NLI multilingüe.
- Licencia MIT, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en producción.
- El repositorio tiene muy poca tracción (29 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que sugiere un artefacto reciente y poco validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avanish05/climate-stance-minilm-onnx
- Modelo fuente: https://huggingface.co/MoritzLaurer/multilingual-MiniLMv2-L12-mnli-xnli
- Repositorio del modelo fuente (commit referenciado): https://huggingface.co/MoritzLaurer/multilingual-MiniLMv2-L12-mnli-xnli/tree/0d55db361c5f291640208c51ff8c181146aa8eff
- transformers.js: https://github.com/huggingface/transformers.js
