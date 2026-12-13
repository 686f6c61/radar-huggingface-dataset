# adityabhushannagar/Dhir-2B-think-ONNX

## Resumen

Dhir-2B-think-ONNX es una conversión a formato ONNX del modelo zenteiq-ai/Dhir-2B-think, un modelo de lenguaje de 2.000 millones de parámetros con capacidades de razonamiento (modo think). La conversión la firma el usuario adityabhushannagar y se publica bajo licencia Apache-2.0, la misma del modelo base. El repositorio ocupa 5,5 GB e incluye tres variantes cuantizadas orientadas a inferencia con onnxruntime-genai: INT8, INT4 e INT4/INT8 mixta.

El interés de esta ficha radica en que es un artefacto de despliegue, no un modelo entrenado desde cero: su valor está en permitir ejecutar el modelo base en entornos donde el formato ONNX con operadores MatMulNBits y el runtime onnxruntime-genai son el estándar (aplicaciones .NET, C++, Windows ML, edge). El autor advierte que solo se han hecho pruebas de humo con unos pocos prompts cortos en CPU y que no se ejecutaron benchmarks de calidad, por lo que la fidelidad respecto al modelo original no está verificada más allá de esa comprobación mínima.

La ventana de contexto declarada es de 16.384 tokens. La conversión se realizó mediante un remapeo de la arquitectura original al formato Qwen3, lo que implica que las herramientas compatibles con Qwen3 (tokenizador, plantillas de chat y runtime) pueden cargar estos pesos. No se dispone de información sobre el pipeline, los idiomas soportados ni la composición del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base con arquitectura remapeada a formato Qwen3 para la conversion ONNX) |
| Parametros totales | 2.000 millones (según el nombre del modelo base; no confirmado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | INT8; INT4 block-32; mixta INT4 block-32 (MLP/expertos) + INT8 (atención, lm_head y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con operadores MatMulNBits (carga via onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo base zenteiq-ai/Dhir-2B-think es un transformer de aproximadamente 2.000 millones de parámetros con modo de razonamiento (etiquetas think), según se deduce del nombre y de la referencia a un "Qwen3-format remap". La conversión a ONNX reordena la arquitectura original para que sea compatible con las herramientas y el runtime de Qwen3, lo que sugiere que el modelo base comparte estructura con la familia Qwen3 (atención con query/key normalization, RoPE, etc.), aunque esta correspondencia no se detalla en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento en el modelo original. La conversión en sí no introduce entrenamiento: solo cuantiza y reempaqueta los pesos. Las tres variantes usan cuantización de bloques de 32 elementos (block-32) para INT4, y la variante mixta mantiene en INT8 la atención, el lm_head y los embeddings para preservar calidad en las capas más sensibles.

## Capacidades

- Generación de texto y razonamiento en modo think (etiquetas think), heredado del modelo base.
- Conversión a ONNX con soporte de onnxruntime-genai, lo que permite despliegue en C++, C#/.NET, Python y Windows ML.
- Tres niveles de cuantización para ajustar el equilibrio entre memoria y calidad.
- Contexto de 16.384 tokens para conversaciones multi-turno y documentos largos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas en la información disponible.
- El autor solo realizó pruebas de humo con prompts cortos en CPU; no hay evaluación sistemática de capacidades.

## Casos de uso

- Despliegue en aplicaciones .NET o C++ de escritorio: onnxruntime-genai permite cargar la variante INT8 o INT4 con `og.Model('int8')` sin depender de Python, lo que encaja en aplicaciones Windows nativas.
- Inferencia en CPU y edge: la variante INT4 block-32 reduce el peso del modelo a aproximadamente 1-1,5 GB, lo que permite ejecutarlo en portátiles o dispositivos sin GPU dedicada.
- Asistentes locales con razonamiento: el modo think del modelo base permite generar cadenas de razonamiento antes de responder, útil para tareas de análisis en entornos offline.
- Prototipado rápido de pipelines ONNX: sirve como banco de pruebas para validar flujos de cuantización y carga con onnxruntime-genai antes de pasar a modelos mayores.
- Integración en Windows ML: el formato ONNX con MatMulNBits es compatible con la pila de inferencia de Windows, lo que facilita distribuir la aplicación como un paquete con modelo embebido.
- Evaluación comparativa de cuantizaciones: las tres variantes permiten medir en un mismo entorno la pérdida de calidad y la ganancia de velocidad entre INT8, INT4 y mixta, aunque el autor no publicó esos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que solo se hicieron pruebas de humo con unos pocos prompts cortos en CPU y que no se ejecutaron benchmarks de calidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: INT4 block-32 en torno a 1,5-2 GB; INT8 en torno a 2,5-3 GB; mixta entre ambos. Son estimaciones por tamaño de pesos, no medidas publicadas.
- GPU recomendadas: no disponible; el autor solo menciona pruebas en CPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con 4-6 GB de VRAM para la variante INT4, aunque no está verificado en la información disponible.
- Opciones de despliegue: onnxruntime-genai (carga con `og.Model('int8')` u otras variantes); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dhir-2B-think-ONNX | ~2B | 16.384 | ONNX (INT8/INT4/mixta) | Apache-2.0 | Conversion de zenteiq-ai/Dhir-2B-think; solo smoke test |
| zenteiq-ai/Dhir-2B-think | ~2B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo base original; sin benchmarks publicados en la informacion disponible |
| Qwen3-1.7B | ~1,7B | no disponible | safetensors, GGUF | Apache-2.0 | Referencia de la familia a la que se remapea el formato; datos no verificados en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo se han realizado pruebas de humo con prompts cortos en CPU; no hay evaluación de calidad, sesgos ni alucinación.
- La conversión mediante remapeo a formato Qwen3 puede introducir discrepancias con el modelo original si la arquitectura no es idéntica; no se documenta una validación numérica de la equivalencia.
- La cuantización INT4 block-32 puede degradar tareas de razonamiento sensibles; la variante mixta mitiga parcialmente el efecto en atención y embeddings, pero sin datos publicados.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido.
- Aunque la licencia es Apache-2.0, conviene verificar la licencia y las condiciones del modelo base zenteiq-ai/Dhir-2B-think antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha pasado por revisión de la comunidad.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades en producción sin validarlas.

## Enlaces

- Repositorio ONNX: https://huggingface.co/adityabhushannagar/Dhir-2B-think-ONNX
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B-think
