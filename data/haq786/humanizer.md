# Haq786/humanizer

## Resumen

humanizer es un modelo de 12B parámetros derivado de google/gemma-4-12B mediante fine-tuning, desarrollado por Haq786 y orientado a una tarea muy concreta: reescribir borradores generados por IA (correos, ensayos, informes, publicaciones de foro) para que suenen a escritura humana. El modelo está entrenado para preservar números, unidades, fechas, nombres y citas, y para no añadir información nueva.

El modelo se distribuye principalmente en formato GGUF para su ejecución local con llama.cpp, con cuantizaciones especiales (2-bit, Q3 y Q4_K_M) que emplean entrenamiento consciente de la cuantización y destilación desde el modelo bf16 completo para reducir la pérdida de calidad frente a cuantizaciones estándar. Soporta inglés y chino, y está pensado para ejecutarse en equipos de consumo, incluyendo máquinas con 8 GB de memoria.

Su relevancia actual radica en el problema creciente de detectar y humanizar texto generado por IA en contextos donde la autenticidad estilística importa, con resultados reportados de un 95 % de reescrituras juzgadas como humanas por Originality.ai en su configuración más estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified, fine-tune de google/gemma-4-12B) |
| Parametros totales | 12B (según modelo base google/gemma-4-12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K, Q4_K_M, Q3, 2-bit (GGUF) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B, un transformer multimodal de 12B parámetros con soporte image-text-to-text, mediante fine-tuning específico para reescritura de texto y transferencia de estilo. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que no se empleó ningún detector de IA durante el entrenamiento.

Un elemento técnico destacable es el proceso de cuantización: en los ficheros de 2-bit y Q3 se midió la sensibilidad de cada tensor de pesos para asignar más bits a los tensores críticos y menos a los robustos; posteriormente se aplicó entrenamiento consciente de la cuantización capa por capa y destilación desde el modelo bf16 completo como profesor, sobre datos de reescritura en inglés y chino. Según la model card, esto eleva la coincidencia top-1 con bf16 del 70 % (cuantización estándar) al 87 % en el fichero de 2-bit (3,9 GB). Los ficheros Q6_K y Q8_0 son cuantizaciones estándar de llama.cpp.

## Capacidades

- Reescritura de texto generado por IA para que suene a escritura humana (humanización estilística).
- Transferencia de estilo y parafraseado en inglés y chino.
- Preservación de hechos: números, unidades, fechas, nombres y citas, con instrucción explícita de no añadir información.
- Procesamiento de documentos largos por partes (soporte de .txt, .md y .docx mediante la CLI).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque la model card se centra en texto.
- Uso conversacional con plantillas de chat (tag conversational).
- Integración con llama.cpp, llama-server y agentes de código mediante AGENTS.md.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Humanización de correos profesionales: el modelo reescribe borradores de email en inglés o chino manteniendo fechas, cifras y nombres intactos, útil para equipos que redactan con asistentes de IA pero necesitan un tono natural.
- Edición de ensayos y artículos: reescritura de prosa académica o divulgativa conservando citas y datos, con procesamiento por bloques para documentos extensos.
- Publicaciones en foros y comunidades (foros, Zhihu): ajuste de respuestas generadas por IA a un registro más coloquial y humano.
- Informes internos: reescritura de informes corporativos en los que la precisión numérica es crítica, gracias al entrenamiento específico para no alterar cifras ni unidades.
- Procesamiento local y privado de documentos: ejecución offline en Mac Apple silicon o Windows con 8 GB de memoria, adecuada para material confidencial que no puede salir a la nube.
- Integración en pipelines de agentes: uso desde agentes de código o scripts CLI (hz) para humanizar la salida de sistemas generativos antes de publicarla.
- Procesamiento de ficheros .docx y PDF: la aplicación de escritorio importa estos formatos y permite marcar pasajes con "Create fact" para preservarlos literalmente.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Reescrituras juzgadas humanas por Originality.ai (configuración más estricta) | 95 % (11 de 210 marcadas como IA) | 210 borradores en inglés, pesos bf16, 2026-10-02; versión anterior: 26 marcadas |
| Reescrituras sin problema factual (juez LLM estricto) | 376 de 420 | Medido sobre humanizer-12b-Q8_0.gguf; más del 90 % de los fallos son una sola palabra o frase |
| Coincidencia top-1 con bf16 (fichero 2-bit, 3,9 GB) | 87 % | Frente al 70 % de una cuantización estándar del mismo tamaño |
| Problemas detectados en el conjunto completo de evaluación en inglés | 135 problemas en 44 de 420 reescrituras | 125 de los 135 son una sola palabra o frase |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,9 GB para el fichero 2-bit; el resto de cuantizaciones (Q3, Q4_K_M, Q6_K, Q8_0) escalan proporcionalmente hasta el tamaño del modelo de 12B en Q8_0.
- Cabe en GPU de consumo: la aplicación de escritorio elige automáticamente entre cinco tamaños según la memoria disponible, con soporte declarado hasta máquinas de 8 GB.
- Plataformas con aplicación oficial: Mac con Apple silicon (.dmg) y Windows (instalador x64).
- Opciones de despliegue: llama.cpp, llama-server, la aplicación de escritorio (Humanizer 0.3.2) y la CLI `hz` instalable con pipx.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio en Hugging Face: 87,6 GB (incluye múltiples formatos y cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| humanizer (Haq786) | 12B | no disponible | Reescritura/humanización EN-ZH | Apache 2.0 | Hugging Face (GGUF y safetensors), app Mac/Windows |
| google/gemma-4-12B (base) | 12B | no disponible | Modelo generalista multimodal | no disponible en la información | Hugging Face |
| Alternativas de reescritura/humanización de 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de reescritura o humanización alternativos de la misma categoría.

## Limitaciones y advertencias

- La propia model card advierte de que, en el conjunto de evaluación en inglés, el juez factual marcó 44 de 420 reescrituras con problemas (135 en total, 125 de ellos una sola palabra o frase); recomienda revisar el resultado antes de enviarlo, especialmente números, fechas y nombres.
- Los ejemplos "antes y después" mostrados son seleccionados entre 8 muestras por borrador, por lo que no representan la calidad media.
- Solo soporta inglés y chino; no hay indicación de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- El modelo está afinado para una tarea estrecha (humanización de texto); su rendimiento en tareas generales de razonamiento o código no está evaluado en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-12B, cuya licencia no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente sin validación comunitaria amplia.
- El tamaño del repositorio (87,6 GB) implica que conviene descargar solo el fichero de cuantización necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Haq786/humanizer
- GGUF files (repo separado): https://huggingface.co/jialinyyzz/humanizer-GGUF
- GitHub del proyecto: https://github.com/sgaofen/humanizer-local-model
- App Mac (Apple silicon): https://github.com/sgaofen/humanizer-local-model/releases/download/app-v0.3.2/Humanizer-0.3.2-macos-arm64.dmg
- App Windows: https://github.com/sgaofen/humanizer-local-model/releases/download/app-v0.3.2/Humanizer-0.3.2-windows-x64-setup.exe
- Documentación de cuantización: https://github.com/sgaofen/humanizer-local-model/blob/main/docs/QUANTIZATION.md
- Guía de instalación: https://github.com/sgaofen/humanizer-local-model/blob/main/docs/INSTALL.md
- README en chino: https://github.com/sgaofen/humanizer-local-model/blob/main/README.zh.md
- Ejemplos de evaluación (8 muestras por borrador): https://github.com/sgaofen/humanizer-local-model/blob/main/eval/outputs/examples-12b-Q8_0_x8.json
- Modelo base: google/gemma-4-12B (referenciado en la model card, sin enlace directo en la información proporcionada)
