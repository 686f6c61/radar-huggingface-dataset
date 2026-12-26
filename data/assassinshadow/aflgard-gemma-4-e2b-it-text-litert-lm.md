# assassinshadow/Aflgard-Gemma-4-E2B-it-text-LiteRT-LM

## Resumen

Aflgard-Gemma-4-E2B-it-text-LiteRT-LM es una conversión y recorte de un modelo de la familia Gemma 4 en su variante E2B-it (orientada a instrucciones y con perfil de eficiencia), publicada por el usuario assassinshadow en Hugging Face. El repositorio ocupa 2,6 GB y se distribuye en formato LiteRT-LM, el runtime de Google para ejecutar modelos en dispositivos (móvil, edge y CPU). La model card es mínima: se limita a declarar la licencia Apache 2.0 y describir el contenido como una «versión recortada de Gemma».

El interés práctico del artefacto es su orientación a despliegue local y en borde: LiteRT-LM permite ejecutar modelos de texto con pesos ya empaquetados para el runtime, sin depender de vLLM o de una GPU de datacenter. Al tratarse de un recorte, no se documenta qué componentes del modelo original se han eliminado ni con qué método.

La ficha se basa únicamente en los metadatos disponibles del repositorio. No hay información publicada sobre arquitectura, número de parámetros, contexto, datos de entrenamiento ni benchmarks, por lo que todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de la familia Gemma 4, sin detalle publicado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en formato LiteRT-LM; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (repositorio de 2,6 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El nombre indica que deriva de Gemma 4 en su variante E2B-it, orientada a instrucciones, y que ha sido «recortada» por el autor del repositorio, pero no se especifica si el recorte consiste en poda de capas, reducción de dimensión, destilación o eliminación de capacidades multimodales.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El único dato técnico verificable es el formato de empaquetado: LiteRT-LM, el runtime de inferencia de Google para modelos en dispositivo.

## Capacidades

- Generación de texto en modo instrucciones, inferido del sufijo «it» del nombre del modelo.
- Capacidades de razonamiento, código y matemáticas: no documentadas.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo pensamiento, visión, audio): no documentadas. El nombre incluye «text», lo que sugiere que el artefacto es solo de texto, aunque no se confirma en la model card.
- Ejecución en dispositivo mediante LiteRT-LM: es la capacidad que se deriva directamente del formato de los pesos.

## Casos de uso

- Inferencia local en dispositivos móviles o edge: el formato LiteRT-LM está pensado para ejecutar modelos en CPU y aceleradores de dispositivo, por lo que el artefacto encaja en aplicaciones Android o en entornos embebidos donde no hay GPU dedicada.
- Prototipado offline en portátil: con un repositorio de 2,6 GB, el modelo se puede descargar y ejecutar sin conexión para pruebas de generación de texto en local.
- Asistentes de texto integrados en aplicaciones de escritorio: al estar empaquetado para un runtime ligero, se puede incrustar en una app de escritorio con respuestas de baja latencia sin servidor externo.
- Filtrado o resumen de texto en el borde: un modelo de instrucciones pequeño permite resumir correos o notas antes de enviarlos a un servicio en la nube, reduciendo el volumen de datos que salen del dispositivo.
- Clasificación y etiquetado de texto en pipelines locales: el modelo puede usarse para asignar categorías a documentos en un proceso por lotes ejecutado en máquina local.
- Evaluación de la cadena de herramientas LiteRT-LM: dado que el artefacto es una conversión no documentada, sirve como caso de prueba para validar el runtime y comparar el comportamiento frente al modelo Gemma original antes de adoptarlo en producción.
- Generación de borradores de texto en entornos con restricciones de red: al no requerir conexión, permite redactar respuestas o plantillas en escenarios aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,6 GB, lo que da una cota inferior aproximada del espacio en disco y memoria necesario para cargar los pesos, pero no se especifica el tipo de cuantización ni la memoria adicional de activaciones.
- GPU recomendadas: no disponibles. Al estar en formato LiteRT-LM, el objetivo declarado por el formato es la ejecución en dispositivo (CPU/NPU móvil) más que en GPU de datacenter.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no documentada.
- Opciones de despliegue: LiteRT-LM es el runtime indicado por el formato de los pesos. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aflgard-Gemma-4-E2B-it-text-LiteRT-LM | no disponible | no disponible | apache-2.0 | LiteRT-LM | Hugging Face, 0 descargas, 0 likes, creado el 25-12-2026 |
| Familia Gemma 4 (modelo base del que deriva) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible | No verificada en esta ficha |
| Otros modelos LiteRT-LM de Google en el hub | no disponible en la informacion proporcionada | no disponible | no disponible | LiteRT-LM | No verificada en esta ficha |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Model card mínima: el autor no documenta el proceso de recorte, la arquitectura resultante ni qué capacidades del modelo original se han eliminado. Cualquier evaluación de calidad requiere pruebas propias.
- Riesgo de alucinación: no se ha publicado ninguna evaluación de fiabilidad; en modelos pequeños y recortados el riesgo de generación incorrecta es elevado y debe asumirse.
- Sesgos conocidos: no documentados. Al derivar de la familia Gemma, es razonable esperar sesgos heredados del modelo base, pero no hay datos verificables en esta ficha.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, modificación y distribución con atribución y sin garantía. Al ser un derivado de Gemma, conviene verificar que el recorte cumpla con los términos del modelo original; el repositorio declara únicamente Apache 2.0.
- Ausencia de adopción: 0 descargas y 0 likes en el momento de la consulta, con creación el 25-12-2026 y última actualización el 26-12-2026. No hay historial que respalde el artefacto.
- Uso en producción: no recomendado sin una validación previa de calidad, latencia y estabilidad, dado que no existen benchmarks ni pruebas documentadas.
- Formato: los pesos en LiteRT-LM solo son utilizables con ese runtime; no se indica conversión a GGUF, safetensors ni a otros formatos habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assassinshadow/Aflgard-Gemma-4-E2B-it-text-LiteRT-LM
- Runtime LiteRT-LM (referencia del formato): no disponible en la información proporcionada
- Paper, blog o repositorio del autor: no disponible
- Demos o espacios asociados: no disponible
