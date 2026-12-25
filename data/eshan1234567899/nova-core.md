# Eshan1234567899/nova-core

## Resumen
Nova Core es un paquete de pesos en formato GGUF publicado en Hugging Face por el usuario Eshan1234567899, destinado a la inferencia en dispositivo (on-device) dentro de la aplicación Nova AI para Android, con un esquema de inferencia por capas transmitidas (layer-streamed inference). Deriva de Qwen2.5-7B-Instruct, según declara la propia model card, y se distribuye bajo licencia Apache 2.0.

El repositorio cubre un total de 7.615.616.512 parámetros según los metadatos del Hub y ocupa 4,7 GB, un tamaño compatible con la cuantización de un modelo de aproximadamente 7.600 millones de parámetros en GGUF. La publicación no incluye pipeline, idiomas declarados, datos de entrenamiento propios ni resultados de evaluación, y registra cero descargas y cero me gusta en el momento de la consulta.

Su relevancia es acotada: se trata de una redistribución cuantizada de un modelo base conocido, empaquetada con etiquetas de despliegue móvil (gguf, on-device, imatrix, endpoints_compatible), sin aportar información verificable sobre el proceso de cuantización ni métricas de calidad. Para evaluar el modelo conviene remitirse a la ficha y a la documentación del modelo original Qwen2.5-7B-Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct según la model card); detalles de capas y atención no disponibles |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card no la declara para este paquete) |
| Tipos de cuantización | GGUF; la etiqueta "imatrix" sugiere cuantización con matriz de importancia, pero no se detallan los niveles (Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | No disponible (no declarados en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card indica que el paquete deriva de Qwen2.5-7B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 con licencia Apache 2.0. El repositorio no documenta modificaciones arquitectónicas, capas, dimensiones de atención ni mecanismos de RoPE o normalización aplicados por el autor del paquete, por lo que la referencia técnica válida es la del modelo original.

No se aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni fases de RLHF, DPO o ajuste de instrucciones en este repositorio; dichos datos corresponden, si existen, al modelo base. La única particularidad técnica declarada es el uso del paquete con inferencia por capas transmitidas en Android, un enfoque que carga capas progresivamente desde almacenamiento para reducir la memoria residente, más la referencia a la etiqueta "imatrix" para la cuantización.

## Capacidades
- Generación de texto conversacional: la etiqueta "conversational" y la herencia de Qwen2.5-7B-Instruct indican uso orientado a diálogo multi-turno.
- Soporte de razonamiento y código: procedente del modelo base, aunque el repositorio no publica evaluación que lo verifique tras la cuantización.
- Multilingüe: no declarado en los metadatos de este paquete; debe consultarse la ficha de Qwen2.5-7B-Instruct.
- Inferencia en dispositivo con transmisión de capas: el paquete está pensado para ejecutarse en Android con memoria limitada.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica aptitud para el despliegue de endpoints de Hugging Face.
- Tool calling, modo thinking, visión y audio: no disponible en la información del repositorio.

## Casos de uso
- Asistente conversacional en Android: el modelo se empaqueta en GGUF con inferencia por capas para ejecutarse en dispositivos con memoria restringida dentro de la aplicación Nova AI, evitando la dependencia de un servidor.
- Chat offline en dispositivos sin conectividad: al residir los pesos en local (4,7 GB de repositorio), puede atender consultas de asistencia básica en escenarios sin red, sujeto a la memoria y el almacenamiento disponibles.
- Generación de texto en proyectos personales con licencia permisiva: la licencia Apache 2.0 permite integración y redistribución en aplicaciones propias con las condiciones de atribución correspondientes.
- Pruebas de cuantización y despliegue: sirve como artefacto de partida para validar carga de GGUF, cuantización con imatrix y rendimiento de inferencia por capas en distintos dispositivos, aunque sin métricas publicadas de referencia.
- Prototipado de aplicaciones móviles con conversación multi-turno: para pruebas internas de interfaz y flujo de diálogo antes de decidir el modelo definitivo, dado que puede desplegarse con runtimes GGUF estándar.
- Despliegue de endpoints en Hugging Face: la etiqueta "endpoints_compatible" sugiere que el paquete puede servirse mediante la infraestructura de endpoints del Hub para demos privadas o pruebas controladas.
- Base para ajuste fino posterior: por tamaño (7,6 mm de parámetros) y licencia, puede servir de punto de partida en entornos con buenas prácticas de procedencia, aunque se recomienda partir del Qwen2.5-7B-Instruct original antes que de una cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en el repositorio; para referencia, un modelo denso de 7,6 mm de parámetros en GGUF cuantizado a 4 bits suele requerir en torno a 4-5 GB de memoria, a 5 bits en torno a 5-6 GB y a 8 bits en torno a 8-9 GB, cifras aproximadas no confirmadas por la fuente.
- GPU recomendadas: no disponible. El paquete declara inferencia on-device en Android con transmisión de capas, sin GPU objetivo documentada.
- En GPU de consumo: no confirmado; por tamaño, una GPU con 8-12 GB de VRAM podría albergar cuantizaciones de 4 o 5 bits usando runtimes GGUF estándar, pero el autor no lo verifica ni publica pruebas.
- Opciones de despliegue: compatibilidad con GGUF, por lo que resultan candidatos runtimes como llama.cpp y Ollama; la etiqueta "endpoints_compatible" implica soporte en los endpoints del Hub. vLLM, TGI y otros no aparecen mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Nova Core (este) | 7.615.616.512 | No disponible | Apache 2.0 | GGUF | No disponible |
| Qwen2.5-7B-Instruct | Aproximadamente 7,6 mm (modelo base declarado) | No disponible en este repositorio | Apache 2.0 | Safetensors y GGUF oficiales | No disponible en esta información |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

El único punto de comparación inequívoco es Qwen2.5-7B-Instruct, del cual Nova Core es una derivación cuantizada: comparten tamaño y licencia, pero el paquete de Nova Core añade una orientación específica a Android con transmisión de capas y no publica evaluaciones que permitan comparar calidad o latencia.

## Limitaciones y advertencias
- Al tratarse de una cuantización GGUF de un modelo de 7,6 mm de parámetros, es previsible una pérdida de calidad frente al modelo base en precisión numérica y tareas sensibles, aunque el grado no está medido en la fuente.
- No se documenta el proceso de cuantización (niveles, calibración con imatrix, conjunto de calibración), lo que dificulta reproducir o auditar la calidad del artefacto.
- No se declaran idiomas soportados ni longitud de contexto; asumirlos desde Qwen2.5-7B-Instruct es una inferencia razonable pero no verificada por el autor.
- Riesgo de alucinación y sesgos: no hay información específica; corresponden al comportamiento del modelo base y a cualquier degradación introducida por la cuantización.
- Registro de uso: cero descargas y cero me gusta en el momento de la consulta, sin validación comunitaria ni evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones de atribución y aviso de cambios de la licencia; conviene conservar el aviso de derivación de Qwen2.5-7B-Instruct.
- Para producción se recomienda validar el paquete contra el modelo base con una batería propia de pruebas, dada la ausencia total de benchmarks publicados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Eshan1234567899/nova-core
- Ficha del modelo base citado (Qwen2.5-7B-Instruct): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper, blog, repositorio de código o demo propios: no disponibles en la información proporcionada.
