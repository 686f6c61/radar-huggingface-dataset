# apartejs/aparte-titler

## Resumen
aparte-titler es un modelo de clasificación de tokens (token-classification) extremadamente compacto, desarrollado por apartejs, cuyo único propósito es generar el título de una conversación a partir del primer mensaje del usuario. No genera texto nuevo: es extractivo por diseño, selecciona entre 3 y 6 palabras del propio mensaje y las devuelve en orden como título. El repositorio alberga toda la familia de modelos: un archivo único para 17 idiomas europeos (133 KB en cuantización int3), un archivo de 6 idiomas y un archivo por idioma (41 KB), cada uno en cuatro precisiones, además de grafos ONNX para cada variante.

Su relevancia radica en la relación capacidad/tamaño: según la model card, el archivo de 133 KB alcanza el 94 % del rendimiento de su modelo profesor de 2,4 GB (unas 18.000 veces más pesado) en los seis idiomas donde la comparación es justa. Se ejecuta en pocos milisegundos sobre un solo núcleo de CPU (2-4 ms en Python, 6-7 ms en el runtime JavaScript puro para un mensaje típico de 300 caracteres), sin framework ni dependencias, en navegador, Node, Python, iOS, macOS y Android.

Al ser puramente extractivo, es inmune a la inyección de prompts por construcción: una instrucción oculta en un mensaje puede, como mucho, producir un título deficiente, pero nunca ejecutarse. Está pensado para aplicaciones de chat que necesitan titular conversaciones de forma local y offline sin realizar llamadas a una API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo extractivo de selección de tokens; la model card no detalla la topología interna) |
| Parametros totales | no disponible (tamaño de artefacto: 133 KB en int3 para 17 idiomas, 41 KB por idioma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con mensajes típicos de 300 caracteres) |
| Tipos de cuantizacion | cuatro precisiones por modelo, incluida int3; el resto no detallado |
| Idiomas soportados | 17: en, fr, es, de, pt, it, nl, pl, sv, da, fi, cs, ro, no, hu, hr, lt |
| Licencia | MIT |
| Formato de pesos | binario propio (.bin) y grafos ONNX |

## Arquitectura y entrenamiento
La model card no describe la topología interna más allá de calificarlo como modelo extractivo de selección de palabras; no se especifican capas, dimensiones ocultas ni mecanismo de atención. El pipeline declarado es token-classification y el artefacto se distribuye en un formato binario propio que leen los runtimes oficiales (JavaScript, Swift, Kotlin y Python con numpy), además de grafos ONNX.

En cuanto a datos, la versión 1.2 entrenó a cada modelo con aproximadamente 33.000 ejemplos por idioma, frente a los 1.000-25.000 de versiones anteriores. Catorce idiomas se completaron con mensajes en inglés traducidos automáticamente por el modelo profesor; el 58 % de los datos de entrenamiento son traducción y cada fila traducida está marcada como tal en el dataset. Los archivos de 17 idiomas dejaron de estar limitados a 12.000 ejemplos por idioma y ahora reciben los mismos ~33.000, con ganancias de +0,023 (latin) y +0,016 (latin-mini). No se menciona RLHF ni DPO; el entrenamiento es de destilación desde un profesor de 2,4 GB.

## Capacidades
- Generación extractiva de títulos de conversación: selecciona 3-6 palabras del primer mensaje del usuario y las devuelve en orden.
- Multilingüe: cubre 17 idiomas europeos con un único archivo de 133 KB, además de variantes de 6 idiomas y monolingües.
- Ejecución en dispositivo: navegador, Node, Python, iOS, iPadOS, macOS, watchOS, tvOS, visionOS, Linux, Android 5.0+ y cualquier JVM 8+.
- Sin dependencias ni framework: runtime de 12 KB de fuente (6 KB minificado) en JavaScript; implementación de referencia en Python solo con numpy.
- Resistencia a inyección de prompts por construcción, al no generar texto nuevo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio; su alcance es exclusivamente la titulación extractiva.

## Casos de uso
- Titulación automática de conversaciones en asistentes de chat: al abrir un hilo nuevo, el modelo extrae un título de 3-6 palabras del primer mensaje en 2-7 ms, sin coste de API ni latencia de red perceptible.
- Aplicaciones de mensajería con privacidad estricta: al ejecutarse en el propio dispositivo (navegador, iOS, Android), el contenido del mensaje nunca sale del terminal, lo que facilita el cumplimiento de normativas de protección de datos.
- Interfaces offline o con conectividad intermitente: funciona sin red gracias a que el modelo pesa entre 41 KB y 133 KB y no requiere descarga en tiempo de ejecución si se empaqueta con la aplicación.
- Aplicaciones móviles nativas: los paquetes Swift (SPM) y Kotlin (Maven Central) permiten integrar la titulación en apps iOS y Android con unas pocas líneas, con resultados verificados idénticos en 1.496 mensajes entre las cuatro precisiones.
- Herramientas de productividad y notas: titulado de entradas o hilos a partir de la primera frase, con selección de palabras clave en 17 idiomas europeos sin configuración adicional.
- Sistemas con requisitos de seguridad frente a prompt injection: al ser extractivo, un mensaje malicioso no puede desencadenar acciones; adecuado en entornos donde el primer mensaje es contenido no confiable.
- Prototipado y demos en navegador: el paquete `@aparte/titler-latin` incluye runtime y modelo por defecto sin dependencias, lo que simplifica su inclusión en aplicaciones web estáticas.

## Benchmarks y rendimiento
La model card informa de que el modelo puntúa cerca del doble que la línea base ingenua (las primeras cinco palabras del mensaje) en el benchmark gold-chat, y que en los seis idiomas con comparación justa el archivo de 133 KB alcanza el 94 % de su profesor de 2,4 GB. No se publican cifras absolutas por métrica ni por idioma en la información disponible.

| Comparación | Resultado |
|---|---|
| Frente a línea base (primeras cinco palabras) | Cerca del doble de puntuación |
| Frente al profesor de 2,4 GB (6 idiomas) | 94 % del rendimiento del profesor |
| Latencia, Python (mensaje de 300 caracteres) | 2-4 ms en un núcleo de CPU |
| Latencia, runtime JavaScript puro | 6-7 ms en un núcleo de CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo extractivo de esta naturaleza.

## Requisitos de hardware
- VRAM: no aplica; el modelo se ejecuta en CPU y ocupa entre 41 KB y 133 KB según la variante.
- GPU: no requiere GPU; está diseñado para un solo núcleo de CPU.
- Compatible con cualquier hardware de consumo, incluidos móviles y navegadores, sin requisitos mínimos relevantes.
- Opciones de despliegue: runtime JavaScript `@aparte/titler` (npm), paquete Swift `aparte-titler-swift` (SPM), biblioteca Kotlin `aparte-titler-kotlin` (Maven Central), implementación de referencia en Python con numpy y grafos ONNX.
- Latencia estimada: 2-4 ms en Python y 6-7 ms en JavaScript puro para un mensaje típico de 300 caracteres; el throughput no se detalla, pero al ser una pasada única sobre el mensaje es prácticamente lineal con su longitud.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables de la misma categoría (titulación extractiva en dispositivo) en la información proporcionada. La referencia más directa es el propio modelo profesor de 2,4 GB mencionado en la model card, del que esta familia alcanza el 94 % en seis idiomas con un archivo 18.000 veces más pequeño.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aparte-titler (17 idiomas, int3) | no disponible (133 KB) | no disponible | 94 % del profesor en 6 idiomas | MIT | Hugging Face, npm, SPM, Maven |
| Profesor citado en la model card | 2,4 GB | no disponible | referencia | no disponible | no disponible |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo produce títulos extractivos: nunca parafrasea ni resume; si el primer mensaje carece de palabras representativas, el título será deficiente.
- Dependencia del primer mensaje: la calidad del título está acotada por la información disponible en ese único turno.
- Sesgos de los datos: el 58 % de los datos de entrenamiento son traducciones automáticas del profesor, lo que puede introducir artefactos de traducción en 14 idiomas.
- Cobertura lingüística limitada a 17 idiomas europeos; otros idiomas no están soportados.
- Riesgo de alucinación nulo por diseño (solo copia palabras), pero puede seleccionar términos poco informativos o fuera de contexto.
- Licencia MIT: permite uso comercial sin restricciones conocidas, si bien conviene revisar los términos de los datasets asociados.
- No apto para generación de texto, razonamiento, código ni tareas conversacionales; usarlo fuera de su ámbito producirá resultados sin sentido.
- Las cifras de rendimiento publicadas corresponden al benchmark gold-chat; las de versiones 1.0 y 1.1 no son comparables con las actuales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/apartejs/aparte-titler
- Presentación y demo: https://apartejs.dev/models/titler/
- Demo directa: https://apartejs.dev/models/titler/#demo
- Código, runtime y paquetes npm: https://github.com/apartejs/aparte-titler-model
- Paquete Swift para iOS y macOS: https://github.com/apartejs/aparte-titler-swift
- Biblioteca Kotlin para Android y JVM: https://github.com/apartejs/aparte-titler-kotlin
- Dataset de entrenamiento: https://huggingface.co/datasets/apartejs/aparte-titler-data
- Benchmark gold-chat: https://huggingface.co/datasets/apartejs/aparte-titler-gold
- Paquete npm del runtime: https://www.npmjs.com/package/@aparte/titler
- Paquete npm con modelo incluido: https://www.npmjs.com/package/@aparte/titler-latin
- Implementación de referencia en Python: https://github.com/apartejs/aparte-titler-model/blob/main/python/aparte_titler/reader.py
