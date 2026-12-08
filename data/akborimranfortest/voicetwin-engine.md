# akborimranfortest/voicetwin-engine

## Resumen

VoiceTwin engine es un paquete de pesos ONNX para síntesis de voz (text-to-speech) con clonación de voz, derivado íntegramente de Chatterbox-Turbo ONNX de Resemble AI. No se ha reentrenado ni modificado el valor de ningún peso: el autor (akborimranfortest) solo ha adaptado algunos grafos para que el modelo pueda ejecutarse en el navegador mediante ONNX Runtime Web, usando WebGPU para el modelo de lenguaje y WebAssembly para el resto de componentes. El resultado es un motor TTS que clona una voz a partir de unos 10 segundos de audio de referencia y funciona en local en el dispositivo del usuario.

El repositorio, de 1,0 GB, contiene los ficheros del modelo base cuantizados en 4 bits (q4 y q4f16), el encoder de voz, el decoder condicional, la tabla de embeddings en fp16 y el tokenizador. La relevancia de esta ficha es doble: por un lado documenta una adaptación técnica concreta de grafos ONNX para entornos web sin soporte de operadores específicos (`GatherBlockQuantized`); por otro, advierte de que se trata de un artefacto de soporte para una demo de Space, no de un modelo con benchmarks propios ni con garantías de producción.

La licencia es MIT, heredada del modelo original, y el único idioma declarado es el inglés. La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; no hay información sobre arquitectura interna, datos de entrenamiento ni evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Chatterbox-Turbo ONNX; componentes separados: language model, speech encoder, conditional decoder, embed_tokens) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4, q4f16 (4 bits); embeddings en fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime y onnxruntime-web) |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la estructura de despliegue: el modelo se distribuye como varios grafos ONNX independientes (modelo de lenguaje, encoder de voz, decoder condicional y tabla de embeddings) más el tokenizador. Esta separación permite asignar el modelo de lenguaje a la GPU vía WebGPU y ejecutar el resto en WebAssembly.

La innovación técnica documentada es la adaptación de los grafos para el entorno web: en los ficheros q4 (language model, speech encoder y conditional decoder) se sustituyó el operador `GatherBlockQuantized` por una tabla fp16 combinada con `Gather` y `Cast`, porque WebAssembly no soporta dicho operador; además se fijó `MatMulNBits` con `accuracy_level=4`. El autor indica que verificó las tablas sustituidas contra las originales, obteniendo los mismos tokens de voz y la misma transcripción (Whisper) para la misma entrada. Los ficheros q4f16 (usados en GPU) y embed_tokens_fp16 se mantienen sin cambios. No se ha reentrenado nada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Clonación de voz a partir de aproximadamente 10 segundos de audio de referencia.
- Ejecución íntegra en el navegador del usuario mediante ONNX Runtime Web, sin servidor de inferencia.
- Aceleración por GPU en el navegador vía WebGPU para el modelo de lenguaje, con fallback a WebAssembly para el resto de componentes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz para el clonado.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Demos de clonación de voz en el navegador: el modelo permite construir una aplicación web en la que el visitante graba unos 10 segundos de su voz y genera locuciones con ella sin enviar audio a un servidor, lo que reduce riesgos de privacidad.
- Prototipado de interfaces de accesibilidad: lectura en voz alta de contenido web con una voz personalizada del propio usuario, ejecutada localmente en el dispositivo.
- Pruebas de concepto de TTS sin backend: equipos que quieran evaluar un pipeline TTS completo sin montar infraestructura de inferencia, aprovechando que el motor corre en WebGPU/WebAssembly.
- Investigación sobre despliegue ONNX en el navegador: el repositorio sirve como referencia de cómo sustituir operadores no soportados (`GatherBlockQuantized`) y ajustar `MatMulNBits` para WebAssembly.
- Generación de audio para contenido en inglés en entornos con requisitos de privacidad: al no salir el audio del cliente, encaja en escenarios donde no se permite subir muestras de voz a la nube.
- Validación de calidad de cuantización q4 frente a q4f16: comparar los dos conjuntos de ficheros en la misma app permite medir la degradación de la voz clonada según el backend (GPU frente a CPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una verificación cualitativa: con las tablas sustituidas se obtienen los mismos tokens de voz y la misma transcripción (Whisper) que con las originales para la misma entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,0 GB, pero no se detalla el reparto entre componentes ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. El diseño apunta a WebGPU en el navegador, por lo que la GPU del cliente debe soportar WebGPU; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible con cifras; al ejecutarse en el navegador del visitante, la viabilidad depende del soporte de WebGPU del dispositivo.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly) según la model card; onnxruntime en entornos nativos sería teóricamente posible al ser ficheros ONNX, pero no está documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| VoiceTwin engine (este) | No disponible | No disponible | Inglés | MIT | ONNX (q4/q4f16) | Adaptación web de Chatterbox-Turbo; sin benchmarks |
| ResembleAI/chatterbox-turbo-ONNX | No disponible | No disponible | No disponible en la información | MIT (según la model card de este repo) | ONNX | Modelo base original; este repo deriva de él |
| Alternativas TTS de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de soporte para una demo (Space VoiceTwin), no un modelo con evaluación publicada; no hay benchmarks ni métricas de calidad.
- Solo admite inglés; no hay soporte multilingüe declarado.
- Riesgo de uso indebido en clonación de voz: el autor advierte explícitamente de clonar únicamente la propia voz o voces con permiso.
- La adaptación de grafos (sustitución de `GatherBlockQuantized`, `MatMulNBits` con `accuracy_level=4`) puede introducir diferencias numéricas frente al modelo original; la verificación del autor es cualitativa (tokens y transcripción), no una evaluación exhaustiva.
- El rendimiento depende del soporte de WebGPU del navegador y del dispositivo del usuario; no se documentan requisitos mínimos ni latencias.
- Licencia MIT heredada: permite uso comercial, pero conviene revisar las condiciones del modelo base y las implicaciones legales del clonado de voz en la jurisdicción de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No hay información sobre sesgos, alucinaciones (en el sentido de artefactos de audio) ni robustez ante entradas adversas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akborimranfortest/voicetwin-engine
- Modelo base: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX
- Demo (Space VoiceTwin): https://huggingface.co/spaces/akborimranfortest/VoiceTwin
- Revisión del modelo base citada: `d21799bd0354adb85e348b8a0442a8405110a2cf`
