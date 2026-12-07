# AgriVision-Agent/gemma-4-E2B-it-lite-litert-lm

## Resumen

Gemma 4 E2B-it lite es una compilación modificada del modelo Gemma 4 E2B-it de Google en formato LiteRT-LM, orientada a inferencia en dispositivo (on-device) sobre teléfonos Android. La ha publicado el usuario AgriVision-Agent para alimentar una aplicación de asesoramiento agronómico sobre roya del trigo que funciona sin conexión. No se ha reentrenado ni recuantizado ningún peso: los enteros son los originales de Google y los cambios se limitan a eliminar componentes y a reducir el vocabulario.

El problema que aborda es el tamaño de despliegue. El fichero original de Google ocupa 2.588 MB y este build 1.142 MB, lo que reduce el pico de memoria de la aplicación de 3,35 GB a 2,00 GB en GPU y a 1,68 GB en CPU, manteniendo un tiempo de respuesta mediano prácticamente idéntico (8,4 s frente a 8,3 s en un Pixel 9 Pro con Tensor G4). Es relevante porque demuestra una vía de adaptación de modelos multimodales grandes a entornos móviles restringidos sin reentrenamiento, mediante poda de vocabulario y eliminación de grafos no utilizados.

El resultado es un modelo estrictamente texto-a-texto, con contexto de 4.096 tokens en las pruebas reportadas, licencia Apache 2.0 y soporte de inglés y urdu (incluido urdu en escritura latina). Su ámbito de validez es deliberadamente estrecho: los prompts de asesoramiento agrícola de una aplicación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it), formato LiteRT-LM; sin codificadores de visión ni audio |
| Parametros totales | no disponible (el modelo base es Gemma 4 E2B-it; el repositorio no declara el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (contexto usado en las mediciones reportadas) |
| Tipos de cuantizacion | no disponible; los pesos son los enteros originales de Google, sin recuantizar |
| Idiomas soportados | ingles y urdu (incluye urdu en escritura latina / roman urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero `gemma-4-E2B-it-lite.litertlm` de 1.142.376.048 bytes |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B-it de Google, un transformer multimodal en su versión original. Esta compilación conserva únicamente la torre de texto: se han eliminado los codificadores de imagen y audio junto con sus grafos, de modo que la entrada y la salida son exclusivamente texto. No hay reentrenamiento, ajuste fino ni recuantización; los pesos son los enteros publicados por Google.

Los cambios respecto al fichero original son tres. Primero, la eliminación de visión y audio. Segundo, la reducción del vocabulario de 262.144 a 78.457 tokens (29,9% del original): se conservan los tokens usados por los textos de la aplicación (base de conocimiento, preguntas y respuestas, reglas, prompts y herramientas), los tokens presentes en el 80% del texto general en inglés, urdu y roman urdu, las 40.000 piezas latinas y árabes con mayor puntuación SentencePiece, las 8.457 piezas en escritura urdu, todos los caracteres latinos y urdu individuales, los tokens de control y bytes, cerrado bajo merges BPE. Las filas de embedding y de salida de los tokens eliminados se borran y el tokenizador interno se reescribe en consecuencia. Tercero, se eliminan las firmas `verify` y `prefill_1024` y la sección `mtp_drafter` (decodificación especulativa), que la aplicación nunca ejecuta.

El coste de la poda de vocabulario es un aumento de la longitud de tokenización en texto general no visto: entre +0,4% y +3,4% de tokens en las pruebas reportadas. Es decir, el modelo no es más capaz que el original, sino más pequeño a costa de un tokenizador menos eficiente fuera de su dominio.

## Capacidades

- Generación de texto en inglés y urdu (incluido roman urdu) orientada a diálogo de asesoramiento.
- Razonamiento de dominio restringido sobre roya del trigo: identificación de decisiones de pulverización según reglas de la aplicación.
- Llamada a herramientas (tool calling) mediante el runtime LiteRT-LM, con la salvedad de que la decodificación restringida para tool calls debe estar desactivada porque la gramática de LiteRT-LM asume el vocabulario completo de Gemma.
- Ejecución completamente offline en dispositivo Android, sin dependencia de servidor.
- No soporta visión: las imágenes y el audio no están disponibles en este build.
- No soporta audio.
- Capacidades multilingües limitadas a inglés y urdu; el resto de idiomas no está cubierto por el vocabulario podado.
- No se documenta modo de razonamiento extendido ni etiquetas think en esta compilación.

## Casos de uso

- Asesoramiento agronómico offline sobre roya del trigo: es el caso para el que se construyó. La aplicación formula preguntas al modelo y este responde con recomendaciones de tratamiento; encaja porque el build cabe en 1,68-2,00 GB de memoria y funciona sin red en un Pixel 9 Pro.
- Aplicaciones de campo sin conectividad: técnicos agrícolas en zonas rurales sin cobertura pueden consultar una base de conocimiento local empaquetada con el modelo, ya que toda la inferencia ocurre en el dispositivo.
- Clasificación y enrutado de decisiones con reglas externas: el modelo emite una decisión de herramienta que la aplicación valida con reglas fijas antes de actuar; adecuado cuando se necesita una capa de lenguaje natural sobre un motor determinista.
- Soporte en urdu y roman urdu: atención a usuarios que escriben en urdu o en urdu latinizado, gracias a la conservación íntegra de las 8.457 piezas en escritura urdu y a los tokens de roman urdu del vocabulario.
- Despliegue móvil de sub-1,2 GB: cualquier app Android que necesite un modelo de lenguaje empaquetado por debajo de 1,2 GB de descarga y con menos de 2 GB de pico de memoria puede reutilizar este build como base, aceptando la pérdida de multimodalidad.
- Prototipado de asistentes de dominio cerrado: útil para validar flujos de preguntas y respuestas con tool calling en un dispositivo antes de invertir en infraestructura de servidor, dado que el modelo se ejecuta con `flutter_gemma` sobre LiteRT-LM.
- Evaluación de técnicas de poda de vocabulario: sirve como referencia reproducible (con SHA-256 del fichero) para estudiar el equilibrio entre tamaño, memoria y calidad de tokenización en modelos on-device.

## Benchmarks y rendimiento

Mediciones reportadas por el autor en un Pixel 9 Pro (Tensor G4), aplicación completa, build compilado en perfil, contexto 4.096:

| Metrica | Fichero de Google | Este fichero |
|---|---|---|
| Descarga | 2.588 MB | 1.142 MB |
| Memoria pico de la app, GPU | 3,35 GB | 2,00 GB |
| Memoria pico de la app, CPU | no disponible | 1,68 GB |
| Tiempo mediano de respuesta, GPU | 8,3 s | 8,4 s |
| Preguntas de prueba del asesor (24) | 24/24 | 24/24 (GPU y CPU) |
| 15 granjas no vistas, decisiones en inglés/urdu coincidentes con las reglas | 15/15 | 14/14 (ver nota) |
| 20 prompts generales en inglés/urdu, lectura comparada | referencia | casi idénticos |

Nota del autor: en urdu, 12 respuestas correctas según el evaluador automático y 2 más marcadas como pulverizar con una redacción que el evaluador no detectó, verificadas a mano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,68 GB de pico en CPU y 2,00 GB en GPU en un Pixel 9 Pro con Tensor G4, para la aplicación completa con contexto 4.096.
- GPU recomendadas: el caso validado es un SoC móvil Tensor G4; no hay datos publicados para A100, H100 ni RTX 4090, y el formato LiteRT-LM está pensado para despliegue en dispositivo, no para servidor.
- Cabe en hardware de consumo móvil: sí, en un teléfono Android de gama alta reciente; no se documenta compatibilidad con GPU de escritorio.
- Opciones de despliegue: runtime LiteRT-LM (repositorio google-ai-edge/LiteRT-LM), probado a través de `flutter_gemma`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: tiempo mediano de respuesta de 8,4 s en GPU y sin dato explícito para CPU; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it lite (este) | no disponible | 4.096 (uso reportado) | 1,68-2,00 GB pico | Apache 2.0 | Hugging Face, formato LiteRT-LM |
| Gemma 4 E2B-it (original de Google) | no disponible | no disponible | 3,35 GB pico en GPU | Apache 2.0 | Hugging Face, formato LiteRT-LM |
| Alternativas on-device de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente con el fichero original de Google, del que este build deriva: misma calidad en las pruebas del dominio, aproximadamente la mitad de descarga y un 40% menos de memoria pico en GPU. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito estrecho: está construido y probado para los prompts de asesoramiento agrícola de una aplicación concreta. Fuera de ese dominio se comporta como Gemma 4 E2B-it con un vocabulario menor, no mejor.
- Errores en granjas no vistas: falló aproximadamente una decisión de herramienta de cada 15, donde el fichero de Google no falló ninguna.
- Confusión entre roya parda y roya amarilla al responder de memoria; la aplicación valida las decisiones de pulverización con reglas fijas.
- No debe usarse el texto libre del modelo como consejo agronómico ni médico.
- Las respuestas en urdu no han sido revisadas por un hablante nativo ni por un agrónomo.
- La decodificación restringida para tool calls debe estar desactivada, porque la gramática de LiteRT-LM asume el vocabulario completo de Gemma; activarla puede producir fallos.
- Sin visión ni audio: cualquier flujo que dependa de imágenes o sonido no es viable con este build.
- Tokenizador degradado fuera de dominio: el texto general no visto requiere entre un 0,4% y un 3,4% más de tokens, lo que reduce el contexto efectivo en esas entradas.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de modificación (sección 4(b)) debe conservarse; Gemma es marca de Google LLC y este build no está hecho ni respaldado por Google.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AgriVision-Agent/gemma-4-E2B-it-lite-litert-lm
- Modelo base: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
