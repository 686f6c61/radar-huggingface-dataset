# ghotriw/koro-kokoro-coreml

## Resumen

`ghotriw/koro-kokoro-coreml` es un repositorio de modelos Core ML derivados de `hexgrad/Kokoro-82M`, un modelo de síntesis de voz (text-to-speech) de código abierto con licencia Apache-2.0. Lo publica el desarrollador ghotriw como artefacto de inferencia en dispositivo para su aplicación Koro, que fija un commit concreto del repositorio y verifica cada fichero mediante SHA-256.

El modelo base Kokoro-82M es una arquitectura TTS ligera de unos 82 millones de parámetros, orientada a generar voz inglesa de calidad razonable en hardware modesto. Esta variante no entrena un modelo nuevo: convierte los pesos originales a formato Core ML y reorganiza los generadores (decoder-pre, generadores plegados con seno nativo y polinomio, y generador híbrido) en paquetes multifunción que comparten pesos, con variantes plegadas para duraciones de 3, 7, 10, 15 y 30 segundos.

Su relevancia es práctica: permite ejecutar TTS inglés completamente en dispositivo en el ecosistema Apple (Core ML), sin servicio en la nube, con un tamaño de repositorio de 0,4 GB. No hay métricas de descargas ni de rendimiento publicadas, y la documentación se limita a la disposición de ficheros y al origen de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal derivado de Kokoro-82M, exportado a Core ML (generadores plegados e híbridos, decoder-pre, duración t256) |
| Parametros totales | ~82 M (según el modelo base Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; el repo incluye pesos hn-NSF en JSON y voces en float32 little-endian (510×256); el tag indica `base_model:quantized:hexgrad/Kokoro-82M` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlpackage`), JSON (`kokoro-vocab.json`, `hnsf_weights.json`, `hybrid/plan.json`), binarios de voces (`voices/<name>.bin`) y `hybrid/adain.bin` |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: los pesos proceden de `hexgrad/Kokoro-82M` (Apache-2.0) y la conversión Core ML, las voces, el vocabulario y los pesos hn-NSF provienen de `mattmireles/kokoro-coreml` en la revisión `034f7741bf938fd6b4b9c75c22bc72cd795f908a`. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Los cambios técnicos respecto a la conversión de origen son de empaquetado y exportación: los generadores plegados (decoder-pre por buckets, seno nativo y polinomio) y el generador híbrido se fusionan en paquetes multifunción que almacenan los pesos compartidos una sola vez por paquete, y las dos variantes plegadas cubren duraciones de 3, 7, 10, 15 y 30 segundos. Además, el par de duración t256 (`coreml/kokoro_duration_*_t256.mlpackage`) se exporta desde `hexgrad/Kokoro-82M` con `export_duration_ane.py --tokens 256` de `mattmireles/kokoro-coreml` en el commit `6b3bbac`. El repositorio incluye 28 voces inglesas en `voices/<name>.bin` con formato float32 little-endian de dimensión 510×256, el vocabulario de fonemas en `kokoro-vocab.json` y los pesos lineales hn-NSF en `hnsf_weights.json`.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto o fonemas, con 28 voces incluidas.
- Inferencia en dispositivo mediante Core ML, sin dependencia de servicios externos.
- Control de duración mediante variantes plegadas para 3, 7, 10, 15 y 30 segundos.
- Exportación con paquetes multifunción que reducen la duplicación de pesos.
- Verificación de integridad por SHA-256 en la aplicación consumidora (Koro).
- No se documentan capacidades de visión, audio de entrada, tool calling, razonamiento multi-paso ni generación de código; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura por voz en aplicaciones iOS/macOS: integrar los `.mlpackage` en una app que convierta texto en audio localmente, aprovechando Core ML para ejecutar en el Neural Engine o la GPU del dispositivo sin red.
- Asistentes de accesibilidad: narrar contenido de pantalla o documentos para usuarios con discapacidad visual, con latencia baja al no depender de una API remota.
- Audiolibros y boletines generados localmente: sintetizar artículos o resúmenes con las 28 voces disponibles y duraciones controladas de hasta 30 segundos por segmento.
- Notificaciones y avisos de sistema: generar mensajes de voz breves en apps de productividad o domótica, donde el coste de una llamada a la nube sería desproporcionado.
- Prototipado de interfaces conversacionales: probar flujos de voz en inglés en un Mac o iPhone antes de decidir si se requiere un TTS en la nube de mayor calidad.
- Privacidad en el procesamiento de texto: escenarios en los que el texto no debe salir del dispositivo (notas personales, mensajes internos) y se requiere una síntesis local verificable por hash.
- Integración en la app Koro: uso previsto por el autor, que fija un commit y comprueba cada fichero por SHA-256 para garantizar reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,4 GB; el modelo base tiene ~82 M de parámetros, por lo que la inferencia cabe holgadamente en memoria unificada de dispositivos Apple.
- GPU recomendadas: no se especifican; al ser Core ML, el destino natural son Apple Silicon (M1/M2/M3/M4) y los Neural Engine/GPU de iPhone y iPad. No hay soporte documentado para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y en iPhone/iPad compatibles con Core ML; no está pensado para CUDA.
- Opciones de despliegue: Core ML (formato nativo del repositorio). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS Core ML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| ghotriw/koro-kokoro-coreml | ~82 M | No aplica (TTS) | Inglés | Apache-2.0 | Core ML, repo de 0,4 GB |
| hexgrad/Kokoro-82M | ~82 M | No aplica (TTS) | Inglés (principal) | Apache-2.0 | Pesos originales en Hugging Face |
| mattmireles/kokoro-coreml | ~82 M | No aplica (TTS) | Inglés | Apache-2.0 | Core ML (conversión de origen) |

Los tres comparten pesos base; la diferencia está en el empaquetado Core ML y en las optimizaciones de exportación. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Es un artefacto de conversión, no un modelo entrenado por el autor: la calidad de la voz depende íntegramente de Kokoro-82M y de la fidelidad de la conversión Core ML.
- No hay benchmarks, métricas de calidad (MOS) ni evaluaciones publicadas en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción fuera de la app Koro.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución de `hexgrad/Kokoro-82M` y `mattmireles/kokoro-coreml`.
- El autor fija un commit concreto y verifica ficheros por SHA-256; actualizar a otra revisión puede romper la compatibilidad con la app consumidora.
- Al ser Core ML, no es portable a entornos Linux/CUDA sin una nueva conversión.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero sí puede haber errores de pronunciación o prosodia propios de un TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghotriw/koro-kokoro-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Conversión Core ML de origen: https://huggingface.co/mattmireles/kokoro-coreml
- Repositorio de la conversión: https://github.com/mattmireles/kokoro-coreml
- Aplicación Koro: https://github.com/ghotriw/koro
