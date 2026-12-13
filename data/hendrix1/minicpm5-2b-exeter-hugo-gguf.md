# hendrix1/minicpm5-2b-exeter-hugo-GGUF

## Resumen

Hugo es una cuantización GGUF Q4_K_M del modelo MiniCPM5-2B, publicada por el usuario hendrix1 bajo el identificador hendrix1/minicpm5-2b-exeter-hugo-GGUF. Se trata de un derivado de un modelo base de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) afinado para encarnar una persona concreta: un estudiante de la Universidad de Exeter llamado Hugo. El repositorio contiene únicamente los pesos cuantizados en formato GGUF, no el modelo original ni información sobre el proceso de entrenamiento o los datos utilizados.

El propósito declarado es el despliegue en dispositivos móviles mediante aplicaciones como PocketPal o ChatterUI, así como en llama.cpp. El autor indica que el archivo ocupa 1,56 GB y requiere aproximadamente 2,5 GB de RAM, lo que lo sitúa en el rango de modelos ejecutables en teléfonos de gama media-alta. La licencia es Apache 2.0.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica sobre el entrenamiento. La información disponible se reduce a la model card del repositorio GGUF y a los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B, detalles no publicados en la informacion disponible) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniCPM5-2B en la documentación proporcionada. El nombre sugiere la familia MiniCPM, pero no se confirma en la model card ni en los metadatos. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

Lo único documentado es el proceso de cuantización a Q4_K_M y una indicación relevante sobre el modo de inferencia: la plantilla de chat integrada usa por defecto el modo no-thinking, que es como se entrenó el modelo. El autor recomienda temperatura 0,7, top_p 0,95 y penalización de repetición 1,05. No se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en modo no-thinking por defecto.
- Interpretación de una persona concreta (estudiante de Exeter llamado Hugo), presumiblemente con un registro y estilo definidos por el afinamiento, aunque no se documentan ejemplos.
- Conversación multi-turno mediante plantilla de chat integrada.
- Ejecución en llama.cpp y aplicaciones móviles compatibles con GGUF.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode explícito): no disponibles; el modo thinking se menciona solo para indicar que no es el predeterminado.

## Casos de uso

- Asistente conversacional personal en el móvil: el modelo cabe en unos 2,5 GB de RAM y puede ejecutarse en PocketPal o ChatterUI, lo que permite mantener conversaciones con una persona simulada sin conexión a internet.
- Prototipado de personajes para aplicaciones de chat: al estar afinado sobre una persona concreta, sirve para experimentar con roles y estilos conversacionales en un entorno de desarrollo local.
- Pruebas de integración con llama.cpp: útil para validar pipelines de inferencia GGUF en hardware modesto antes de escalar a modelos mayores.
- Demostraciones educativas de cuantización: permite ilustrar el efecto de Q4_K_M sobre un modelo de 2,5 mil millones de parámetros en términos de tamaño y requisitos de memoria.
- Chatbot de acompañamiento en entornos sin conectividad: al no requerir API externa, puede desplegarse en dispositivos aislados.
- Evaluación comparativa de personas sintéticas: sirve como referencia para comparar el comportamiento de modelos pequeños afinados frente a modelos generalistas del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,5 GB de RAM según el autor; el archivo GGUF ocupa 1,56 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 3 GB de memoria libre podría ejecutarlo, aunque no hay datos confirmados.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 4 GB o más (GTX 1650, RTX 3050, etc.), si bien no se documenta oficialmente.
- Opciones de despliegue: llama.cpp, PocketPal, ChatterUI; otros runners compatibles con GGUF no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no hay benchmarks publicados, no se conocen las especificaciones del modelo base y no se identifican alternativas directamente comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| MiniCPM5-2B Exeter Hugo (GGUF) | 2,52 B | no disponible | Apache 2.0 | GGUF | no disponibles |
| Alternativas de ~2-3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni del afinamiento; al tratarse de una persona simulada, puede reproducir estereotipos sobre estudiantes universitarios o sobre la Universidad de Exeter.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad ni de tasa de errores factuales.
- Longitud de contexto e idiomas soportados no documentados; no se recomienda asumir capacidades multilingües.
- El modo thinking no está activado por defecto y no se describe cómo activarlo ni si funciona correctamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre los derechos de los datos de entrenamiento del modelo base.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- El modelo base (hendrix1/minicpm5-2b-exeter-hugo) no está documentado en la información proporcionada; se desconoce su procedencia y calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hendrix1/minicpm5-2b-exeter-hugo-GGUF
- Modelo base: https://huggingface.co/hendrix1/minicpm5-2b-exeter-hugo
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
