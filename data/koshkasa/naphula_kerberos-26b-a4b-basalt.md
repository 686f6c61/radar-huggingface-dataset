# Koshkasa/Naphula_Kerberos-26B-A4B-basalt

## Resumen

Naphula_Kerberos-26B-A4B-basalt es un paquete de pesos en formato Basalt publicado por el usuario Koshkasa sobre el modelo base Naphula/Kerberos-26B-A4B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Gemma 4, con 26B de parámetros totales y 4B activos por token, orientado a escritura creativa, narrativa de ficción, roleplay y generación de tramas. El paquete incluye el modelo drafter de asistencia de Google (gemma-4-26B-A4B-it-assistant) y restaura la torre de visión.

El modelo base Kerberos-26B-A4B es un merge (mediante mergekit/mergekit-exp) de finetunes y abliteraciones de Gemma 4, con etiquetas que indican contenido sin censura (uncensored, swearing) y especialización en géneros como terror, romance, suspense y ciencia ficción. La relevancia de esta publicación es logística: empaqueta todo lo necesario para inferencia con Basalt, una alternativa de runtime que no es compatible con llama.cpp.

El autor declara explícitamente que su única contribución es el empaquetado de pesos; el mérito del merge y de los finetunes pertenece a sus creadores originales. La licencia del paquete es Apache 2.0, aunque conviene verificar las condiciones de los modelos base subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Gemma 4 |
| Parametros totales | 26B |
| Parametros activos | 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato Basalt propietario del runtime) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (.basalt), no compatible con llama.cpp ni derivados |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Gemma 4, con 26B de parámetros totales y 4B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 4B manteniendo la capacidad representacional de uno de 26B. El modelo base Kerberos-26B-A4B se construyó mediante técnicas de merging (mergekit y mergekit-exp) a partir de finetunes y abliteraciones de Gemma 4, según las etiquetas de la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El paquete Basalt añade el modelo drafter de asistencia de Google (gemma-4-26B-A4B-it-assistant), lo que sugiere soporte para decodificación especulativa, y restaura la torre de visión del modelo, habilitando capacidades multimodales de imagen. No se detallan innovaciones técnicas adicionales más allá de las inherentes a Gemma 4 y al empaquetado Basalt.

## Capacidades

- Generación de texto creativo y narrativo: ficción, relatos, tramas y sub-tramas, con especialización declarada en terror, romance, suspense y ciencia ficción.
- Roleplay y conversación multi-turno, con etiquetas de contenido sin censura (uncensored, swearing).
- Continuación de escenas (scene continue) y generación de prosa vívida.
- Capacidades de visión restauradas mediante la torre de visión incluida en el paquete.
- Decodificación especulativa mediante el drafter de asistencia empaquetado.
- Soporte multilingüe limitado al inglés (idioma declarado: en).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Escritura creativa asistida: el modelo está especializado en generación de ficción y prosa vívida, por lo que resulta adecuado para redactar relatos, capítulos y descripciones con estilo narrativo, aprovechando su entrenamiento orientado a géneros literarios.
- Roleplay en entornos de chat: las etiquetas de roleplaying y conversación multi-turno, junto con la naturaleza uncensored, lo hacen apto para personajes interactivos en plataformas como SillyTavern (el autor recomienda los presets de nohurry para modelos Gemma 4).
- Generación de tramas y sub-tramas: puede emplearse en pipelines de escritura para proponer arcos narrativos, giros argumentales y subtramas de suspense o terror.
- Continuación de escenas: la capacidad de scene continue permite completar fragmentos narrativos existentes manteniendo coherencia de estilo y personajes.
- Prototipado de asistentes de escritura con visión: la torre de visión restaurada permite describir imágenes y convertirlas en texto narrativo o incorporar referencias visuales a la historia.
- Inferencia de bajo coste con decodificación especulativa: el drafter empaquetado reduce la latencia en entornos Basalt, útil para aplicaciones interactivas de generación de texto en tiempo real.
- Exploración de modelos abliterados: para investigadores que estudian el efecto de la abliteración y el merging en modelos MoE de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26B parámetros totales y 4B activos, el peso en precisión completa ronda los 52 GB en fp16 (el repositorio ocupa 18,4 GB, lo que sugiere cuantización o empaquetado comprimido), pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato Basalt no es compatible con llama.cpp, por lo que no se puede asumir despliegue en consumer GPU mediante las herramientas habituales.
- Opciones de despliegue: exclusivamente Basalt (https://github.com/jesdga95/basalt). No es compatible con llama.cpp ni sus derivados. No se documenta soporte para vLLM, TGI, Ollama u otros runtimes.
- Latencia y throughput estimados: no disponible; la inclusión del drafter de asistencia sugiere mejora de latencia mediante decodificación especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo comparte familia (Gemma 4) y configuración MoE 26B/A4B con el modelo base Naphula/Kerberos-26B-A4B y con el drafter google/gemma-4-26B-A4B-it-assistant, pero no se han publicado comparativas de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Koshkasa/Naphula_Kerberos-26B-A4B-basalt | 26B totales / 4B activos | no disponible | apache-2.0 | Basalt |
| Naphula/Kerberos-26B-A4B | 26B totales / 4B activos | no disponible | no disponible | no disponible |
| google/gemma-4-26B-A4B-it-assistant | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato propietario: el paquete .basalt solo es cargable con el runtime Basalt; no funciona con llama.cpp ni derivados, lo que limita las opciones de despliegue.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Contenido sin censura: las etiquetas uncensored y swearing implican que el modelo puede generar contenido explícito o soez; requiere filtrado o políticas de uso en producción.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad factual; al ser un modelo orientado a ficción, no es adecuado para tareas de precisión factual sin verificación.
- Licencia: el paquete declara Apache 2.0, pero el modelo base es un merge de finetunes y abliteraciones de Gemma 4; conviene revisar las condiciones de los modelos subyacentes antes de uso comercial.
- Longitud de contexto no documentada: no se puede planificar el uso en escenarios de contexto largo sin verificar el límite real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El autor no asume responsabilidad sobre el modelo base: solo empaqueta pesos; la calidad y el comportamiento dependen de los creadores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Koshkasa/Naphula_Kerberos-26B-A4B-basalt
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Drafter de asistencia: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
- Presets de SillyTavern recomendados por el autor: https://huggingface.co/nohurry/sillytavern
