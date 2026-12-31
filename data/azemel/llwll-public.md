# azemel/llwll-public

## Resumen

`azemel/llwll-public` es un repositorio publicado por el usuario azemel que reúne un conjunto de modelos comprimidos y cuantizados diseñados para ejecutarse en teléfonos móviles sin conexión a internet. No se trata de un único modelo entrenado desde cero, sino de una colección de pesos derivados de modelos de terceros (Qwen3.5 en versiones 0.8B y 2B, gemma-4-E2B-it, whisper-small y supertonic-3) convertidos a formatos CoreML (iOS) y GGUF/ORT (Android), junto con adaptadores de traducción LoRA para inglés, polaco y ruso.

El conjunto de pesos declarados en los metadatos del Hub asciende a 5.031.222.819 parámetros y el tamaño total del repositorio es de 8,4 GB, repartidos en carpetas con licencias independientes. La propuesta resuelve la necesidad de disponer de traducción, reconocimiento de voz y síntesis de voz en dispositivos locales sin depender de la nube, con especial atención a los idiomas en, pl y ru.

Su relevancia actual reside en que consolida en un solo espacio pesos listos para despliegue on-device (4 bits y 2 bits en CoreML, GGUF cuantizado de 2 y 4 bits en Android), lo que facilita experimentar con inferencia local en iOS y Android sin construir uno mismo la cadena de conversión ni los adaptadores multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos derivados de Qwen3.5, gemma-4-E2B-it, whisper-small y supertonic-3; arquitectura original no detallada en la informacion proporcionada) |
| Parametros totales | 5.031.222.819 (suma de pesos completos declarada en los metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 2-bit en CoreML (iOS); GGUF 4-bit y 2-bit; ORT 4-bit; int8 CoreML para el modelo de voces |
| Idiomas soportados | en, pl, ru |
| Licencia | per-folder (licencia `other`, archivo LICENSE por carpeta) |
| Formato de pesos | CoreML (`.mlmodelc`/`.mlpackage`), GGUF, ORT; adaptadores LoRA independientes por carpeta |
| Pipeline | no disponible |
| Tamano del repositorio | 8,4 GB |
| Fecha de creacion / actualizacion | 2026-12-31 / 2026-12-31 |

Contenido del repositorio por carpeta:

| Carpeta | iOS | Android |
|---|---|---|
| Small | `model/ios/Qwen3.5-0.8B-CoreML-4bit` | `model/android/Qwen3.5-0.8B-GGUF-4bit` |
| Medium | `model/ios/Qwen3.5-2B-CoreML-4bit` | `model/android/Qwen3.5-2B-GGUF-4bit` |
| Large | `model/ios/gemma-4-E2B-it-metal-2bit` | `model/android/gemma-4-E2B-it-GGUF-2bit` |
| Speech recognition | `model/ios/whisper-small-CoreML-4bit` | `model/android/whisper-small-ORT-4bit` |
| Voices | `model/shared/supertonic-3-CoreML-int8` | el mismo |
| Translation adapters of Small | `adapter/Qwen3.5-0.8B` | el mismo |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrupa pesos comprimidos y cuantizados derivados de modelos base de terceros. Los archivos de la categoría Small y Medium corresponden a versiones de Qwen3.5 (0.8B y 2B) en 4 bits, en formato CoreML para iOS y GGUF para Android. La categoría Large corresponde a gemma-4-E2B-it cuantizado a 2 bits, con variante metal para iOS y GGUF para Android. Para voz se incluye whisper-small en 4 bits (CoreML en iOS, ORT en Android) y, para síntesis de voz, supertonic-3 en int8 CoreML compartido entre plataformas.

Los adaptadores de traducción LoRA se publican en la carpeta `adapter/Qwen3.5-0.8B` y permiten convertir entre inglés, polaco y ruso; las versiones más recientes citadas en la model card son `en-pl-b1-v3`, `pl-ru-b1-v3` y `en-ru-b1-v2`. Cada adaptador está ligado únicamente a la red del modelo cuyo nombre aparece en el directorio. No se aportan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas propias de los modelos base; el autor remite a un README y LICENSE independientes dentro de cada carpeta.

## Capacidades

- Generación de texto y conversación en modelos Small, Medium y Large, con cuantización de 4 bits o 2 bits según la categoría.
- Traducción entre inglés, polaco y ruso mediante adaptadores LoRA separados para las combinaciones en-pl, pl-ru y en-ru.
- Reconocimiento automático de voz con whisper-small cuantizado a 4 bits, en CoreML (iOS) y ORT (Android).
- Síntesis de voz con supertonic-3 en int8, con formato CoreML compartido entre iOS y Android.
- Despliegue completamente local, sin conexión a internet, orientado a entornos on-device.
- Compatible con endpoints del Hub (`endpoints_compatible`) y etiquetado como modelo conversacional.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio nativo en LLM o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Traducción offline inglés-polaco-ruso en aplicaciones móviles: usar el modelo Small o Medium junto con los adaptadores `en-pl-b1-v3`, `pl-ru-b1-v3` o `en-ru-b1-v2` para traducir texto sin salida a red, útil en viajes o zonas sin cobertura.
- Dictado y transcripción local: integrar whisper-small CoreML u ORT para convertir voz en texto en el propio dispositivo, manteniendo los audios fuera de servidores externos.
- Asistente conversacional on-device: desplegar Qwen3.5-0.8B o 2B en 4 bits para diálogo Cotidiano sin coste de API y sin filtrado de contenido hacia la nube.
- Lectura en voz alta: combinar supertonic-3 int8 con un LLM local para generar respuestas habladas en aplicaciones de accesibilidad.
- Desarrollo de aplicaciones iOS y Android sin infraestructura: usar los artefactos CoreML, GGUF y ORT para prototipar asistentes embebidos dentro de apps nativas sin servidores intermedios.
- Evaluación de cuantización en dispositivos: comparar las versiones 4-bit de Qwen3.5 frente a la 2-bit de gemma-4-E2B-it para medir el equilibrio calidad/tamaño en hardware real.
- Pruebas de privacidad en entornos regulados: procesar texto y voz localmente en escenarios donde no se permite el envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia dimensional, 0,8B en 4 bits supone aproximadamente 0,4-0,5 GB de pesos, 2B en 4 bits unos 1-1,5 GB y gemma-4-E2B-it en 2 bits menos de 1 GB, siempre añadiendo memoria para el runtime (cifras orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: orientado a aceleradores de dispositivos móviles (GPU/ANE en iOS y GPU/NPU en Android); no se indica soporte documentado para A100, H100 ni RTX 4090.
- Compatibilidad con consumer GPU: el repositorio está pensado para on-device; las variantes GGUF podrían ejecutarse en PC con llama.cpp pero no se detalla el soporte.
- Opciones de despliegue: CoreML en iOS, GGUF con runtimes de Android (por ejemplo llama.cpp u ORT según la carpeta), ORT para whisper-small en Android. Compatible con endpoints del Hub según las etiquetas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| `azemel/llwll-public` (Small: Qwen3.5-0.8B 4-bit) | 0,8B | no disponible | per-folder (`other`) | iOS/Android | Derivado, cuantizado y empaquetado para móvil |
| Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | según el autor original | servidor/PC | No optimizado para on-device; sirve de referencia |
| gemma-4-E2B-it (modelo base) | ~2B | no disponible | según el autor original | servidor/PC | Modelo base del que se deriva la versión 2-bit del repositorio |
| whisper-small | no disponible en la información | no disponible | según el autor original | servidor/PC | Modelo base para reconocimiento de voz; aquí aparece cuantizado a 4 bits |

La información disponible no permite establecer comparativas de rendimiento con alternativas; los datos de los modelos base proceden únicamente de la mención de sus nombres en la model card y no se detallan sus especificaciones.

## Limitaciones y advertencias

- Licencias heterogéneas: cada carpeta tiene su propia licencia (`per-folder`, licencia general `other`). Es obligatorio revisar el LICENSE y el README de cada modelo antes de usarlo comercialmente, ya que las condiciones pueden variar entre pesos derivados.
- Modelos derivados de terceros: el autor declara no estar afiliado ni respaldado por los autores originales, por lo que la responsabilidad sobre los pesos finales recae en quien los use.
- Cuantizaciones agresivas: las variantes a 2 bits y 4 bits pueden degradar la coherencia, el seguimiento de instrucciones y la precisión de la traducción frente a los modelos base; la model card indica que cada carpeta documenta errores conocidos y calidad en su propio README.
- Cobertura lingüística restringida a inglés, polaco y ruso: no hay evidencia de soporte para castellano ni otros idiomas.
- Adaptadores LoRA acoplados: `en-pl-b1-v3`, `pl-ru-b1-v3` y `en-ru-b1-v2` solo funcionan con la red del modelo cuyo nombre aparece en la carpeta; no son intercambiables entre modelos.
- Contexto máximo no documentado: no se indica la longitud de contexto soportada, lo que limita planificar conversaciones largas.
- Riesgo de alucinación: no hay evaluaciones publicadas que cuantifiquen este riesgo; debe asumirse el comportamiento típico de modelos de 0,8B-2B cuantizados.
- Sin benchmarks: no hay datos comparativos verificables para decidir entre las categorías Small, Medium y Large.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad y la cadencia de actualizaciones no están garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azemel/llwll-public
