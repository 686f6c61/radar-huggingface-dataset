# fewbox/ZONOS3-Mini-GGUF

## Resumen

Fewbox/ZONOS3-Mini-GGUF es un repositorio espejo (mirror) que reempaqueta dos conversiones GGUF comunitarias del modelo base Zyphra/ZONOS3-Mini, un modelo de texto a voz (text-to-speech) orientado a la generación de audio hablado mediante llama.cpp. No es un modelo nuevo: no se ha reconvertido ni recuantizado ningún peso; los archivos son idénticos byte a byte a los publicados por AtomicChat y prithivMLmods, con un único renombrado y la adición de un `manifest.json` original de FewBox.

El propósito del repositorio es servir como fuente inmutable y verificable para el asistente de voz `gain` de FewBox, que descarga los GGUF a partir de hashes SHA-256 fijados en el manifiesto y rechaza archivos que no coincidan. Esto evita que reconversiones futuras de los repositorios upstream rompan las comprobaciones de integridad del cliente.

Los metadatos del Hub indican 802.038.600 parámetros en los pesos y un tamaño total de repositorio de 1,2 GB, con licencia Apache-2.0 heredada del modelo base. La ficha se centra en el paquete GGUF reempaquetado; para calidad, uso y compatibilidad con llama.cpp, las tarjetas de los repositorios upstream son la referencia autoritativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el repositorio no describe la arquitectura del modelo base; se trata de un reempaquetado de conversiones GGUF) |
| Parametros totales | 802.038.600 (según metadatos del Hub para los pesos completos del modelo base) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (un único archivo cuantizado: `ZONOS3-Mini-AD-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo cuantizado Q4_K_M y proyector multimodal `mmproj` en f16) |

Información adicional del paquete:

| Archivo | Origen | Modificación |
|---|---|---|
| `ZONOS3-Mini-AD-Q4_K_M.gguf` | AtomicChat/ZONOS3-Mini-GGUF | Ninguna (mismo nombre y bytes) |
| `mmproj-ZONOS3-Mini-f16.gguf` | prithivMLmods/ZONOS3-Mini-GGUF (archivo `ZONOS3-Mini.mmproj-f16.gguf`) | Renombrado a la convención `mmproj-`, mismos bytes |
| `manifest.json` | Original de FewBox | Tamaños en bytes y SHA-256 de los dos archivos |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura, el proceso de entrenamiento, el volumen de tokens, la composición del conjunto de datos ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio es explícitamente un espejo: no se han convertido, cuantizado ni alterado los pesos, y las únicas modificaciones son el renombrado de un archivo y la inclusión de un `manifest.json` con tamaños y hashes SHA-256.

La naturaleza multimodal del paquete se deduce de la presencia de un archivo `mmproj` en f16, que en el ecosistema llama.cpp actúa como proyector para entrada o salida multimodal. Dado que el pipeline declarado es text-to-speech, el proyector probablemente acompaña a la generación de audio, aunque los detalles técnicos de arquitectura y entrenamiento deben consultarse en Zyphra/ZONOS3-Mini y en las tarjetas de AtomicChat y prithivMLmods, que el propio autor señala como fuente de verdad.

## Capacidades

- Generación de voz a partir de texto (pipeline declarado: text-to-speech).
- Ejecución mediante llama.cpp, gracias al formato GGUF, lo que permite despliegue en CPU y GPU.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- Descarga verificable e inmutable: el cliente `gain` valida tamaño y SHA-256 antes de cargar cada archivo mediante `manifest.json`.
- Uso del proyector `mmproj` en f16 para las partes multimodales del pipeline.
- Soporte de tool calling, agentes, razonamiento de varios pasos, visión o audio más allá del TTS: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio: el paquete GGUF Q4_K_M puede cargarse con llama.cpp y usarse para convertir texto en audio en local, sin depender de servicios en la nube, lo que resulta adecuado para aplicaciones que requieren privacidad y funcionamiento sin conexión.
- Integración en el asistente de voz `gain` de FewBox: el `manifest.json` permite verificar SHA-256 y tamaño de los archivos antes de cargarlos, garantizando descargas reproducibles y a prueba de cambios silenciosos en los repositorios upstream.
- Pipelines de build con integridad fijada: los equipos pueden fijar versiones exactas del modelo en un manifiesto y auditar sus hashes, evitando que una reconversión upstream rompa la producción.
- Prototipado rápido de TTS en equipos modestos: al estar cuantizado en Q4_K_M con 802 millones de parámetros, puede ejecutarse en CPU y en GPU de consumo con llama.cpp.
- Evaluación comparativa de conversiones GGUF: al mantener los bytes de los repositorios de AtomicChat y prithivMLmods sin cambios, sirve como referencia reproducible al comparar distintas cuantizaciones del mismo modelo base.
- Generación de audio para entornos sin hardware dedicado: el tamaño reducido (802 M de parámetros, repositorio de 1,2 GB) permite desplegar TTS en máquinas sin GPU, adecuado para dispositivos periféricos o servidores de recursos limitados.
- Uso en investigación y benchmarking local: la disponibilidad de un manifiesto con hashes facilita reproducir experimentos y asegurar que todos los participantes emplean exactamente los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio remite a las tarjetas de AtomicChat/ZONOS3-Mini-GGUF y prithivMLmods/ZONOS3-Mini-GGUF para cuestiones de calidad y compatibilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo cuantizado Q4_K_M y el tamaño total de 1,2 GB (que incluye ambos archivos) sugieren un consumo moderado, pero no hay cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible. Al ejecutarse con llama.cpp, es compatible con GPU NVIDIA y otras aceleraciones que soporte el backend.
- Cabe en GPU de consumo: el formato GGUF y la cuantización Q4_K_M están diseñados para ejecución en CPU y GPU de consumo; las GPU concretas no se detallan.
- Opciones de despliegue: llama.cpp (formato GGUF); el autor indica que el cliente `gain` de FewBox lo carga mediante su manifiesto con hashes SHA-256. Otras opciones como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento del modelo base, por lo que la comparación se limita a disponibilidad y licencia del paquete.

| Repositorio | Relación con este paquete | Licencia | Estado |
|---|---|---|---|
| AtomicChat/ZONOS3-Mini-GGUF | Origen del archivo `ZONOS3-Mini-AD-Q4_K_M.gguf` | no disponible en la información proporcionada | Repositorio upstream; puede ser reconvertido con el tiempo |
| prithivMLmods/ZONOS3-Mini-GGUF | Origen del archivo `mmproj-ZONOS3-Mini-f16.gguf` | no disponible en la información proporcionada | Repositorio upstream; puede ser reconvertido con el tiempo |
| Zyphra/ZONOS3-Mini | Modelo base (pesos originales) | Apache-2.0 (heredada por este paquete) | Upstream oficial |
| fewbox/ZONOS3-Mini-GGUF | Este repositorio (espejo inmutable) | Apache-2.0 | Copia fijada con `manifest.json` y SHA-256 |

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo ni una nueva cuantización: es un espejo de dos conversiones GGUF comunitarias sin modificar bytes. No debe atribuirse a FewBox ninguna mejora de calidad o rendimiento.
- La calidad del audio, el comportamiento y la compatibilidad con llama.cpp dependen de los repositorios upstream; la model card indica explícitamente que los datos autoritativos están allí y no en este repositorio.
- Arquitectura, contexto, idiomas y entrenamiento no están documentados en este paquete: hay que consultar Zyphra/ZONOS3-Mini y los dos espejos de origen.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de text-to-speech, los riesgos habituales se refieren a errores de pronunciación y calidad del audio, sin datos empíricos aquí.
- Restricciones de licencia: Apache-2.0 permite uso comercial; la atribución de los pesos originales y de las conversiones GGUF corresponde a Zyphra, AtomicChat y prithivMLmods, según la model card. El texto completo de la licencia está en `LICENSE`.
- Dependencia del manifiesto: si los archivos de este repositorio se modifican, los hashes de `manifest.json` dejarán de coincidir y el cliente `gain` rechazará la carga.
- Solo se ofrece una cuantización (Q4_K_M) y un proyector f16; no hay variantes de mayor precisión ni de menor tamaño en este paquete.
- No se especifica la compatibilidad de versión de llama.cpp requerida para cargar los archivos; debe verificarse en la documentación upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fewbox/ZONOS3-Mini-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Conversión GGUF upstream (archivo Q4_K_M): https://huggingface.co/AtomicChat/ZONOS3-Mini-GGUF
- Conversión GGUF upstream (proyector mmproj): https://huggingface.co/prithivMLmods/ZONOS3-Mini-GGUF
- Artículos, blogs, repositorios de código y demos adicionales: no disponibles en la información proporcionada.
