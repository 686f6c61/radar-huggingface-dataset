# mortenfc/gemma-4-litert-npu

## Resumen

`mortenfc/gemma-4-litert-npu` es una coleccion de builds precompilados AOT (ahead-of-time) del modelo Gemma 4 de Google para ejecucion en la NPU (unidad de procesamiento neuronal) de telefonos Android, empaquetados para el runtime LiteRT-LM. No se trata de un modelo nuevo entrenado por el autor, sino de artefactos derivados de los releases oficiales `litert-community/gemma-4-E4B-it-litert-lm` y `litert-community/gemma-4-E2B-it-litert-lm`, recompilados y adaptados por chip (Qualcomm Snapdragon, Google Tensor y Samsung Exynos). El objetivo declarado es servir resumenes en el dispositivo dentro de la aplicacion Auto Record Moments, sin depender de la nube.

Los ficheros cubren las variantes E2B y E4B (eficientes, orientadas a dispositivo) del modelo base `google/gemma-4-E4B-it`. Cada fichero esta compilado para un SoC concreto: Snapdragon 8 Elite Gen 5 (SM8850, Hexagon v81), Snapdragon 8 Elite (SM8750, v79), Snapdragon 8 Gen 3 (SM8650, v75), Google Tensor G6 y Samsung Exynos 2600 (S5E9965). El autor aplica reescrituras de grafo sin perdida (repack INT2 a INT4 de tablas de embedding por capa, division de bloques de atencion en prefill) para sortear limitaciones de los compiladores y del runtime.

La relevancia actual radica en que demuestra un flujo realista de despliegue de LLM en NPU movil: cuantizacion INT4, eliminacion de secciones multimodales no usadas (audio y vision) para reducir tamano, verificacion bit a bit contra referencias de CPU y validacion en dispositivos fisicos. El repo pesa 23,3 GB y acumula 448 descargas desde su publicacion en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variantes eficientes E2B/E4B); artefacto LiteRT-LM compilado para NPU |
| Parametros totales | no disponible (el modelo base es Gemma 4 E4B/E2B; no se detalla el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (referencias a tablas de prefill de 1024 filas y bloques de atencion de 512 filas en el proceso de compilacion) |
| Tipos de cuantizacion | INT4 (tablas de embedding por capa, repack desde INT2); INT2 en el origen; INT8 mencionado como tipo aceptado por el embedder NPU |
| Idiomas soportados | no disponibles de forma oficial; validado con resumenes en 9 y 10 idiomas en pruebas del autor |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, artefacto compilado AOT para NPU) |

## Arquitectura y entrenamiento

Los ficheros son artefactos de despliegue, no checkpoints entrenables. El modelo subyacente es Gemma 4 en sus variantes E2B y E4B, orientadas a inferencia en dispositivo. La seccion `prefill_decode` esta compilada con QAIRT (Qualcomm AI Engine Direct) en versiones 2.50.0 y 2.52.0 para los chips Snapdragon; para Exynos 2600 se usa Exynos AI LiteCore 1.2.0. En los builds SM8750/SM8650 solo el bloque `prefill_decode` se ejecuta en NPU, mientras que los embedders permanecen en CPU; las secciones de audio y vision se eliminan en todas las variantes, dejando el modelo como text-only.

Las modificaciones tecnicas documentadas incluyen: repack sin perdida de las 42 tablas de embedding por capa de INT2 a INT4 (cada valor de 2 bits cabe exactamente en uno de 4 bits, manteniendo escalas y puntos cero), requerido porque el embedder NPU de LiteRT-LM (v0.18.0–v0.20.0) solo acepta tablas INT4 o INT8 y falla con INT2 con el error "Unsupported table element type: 20". Para Exynos 2600 se aplican reescrituras de grafo (UNPACK a SLICE, INT2 almacenado como INT4, salidas compartidas duplicadas, split FC) y se divide cada bloque de atencion en prefill en dos mitades de 512 filas, ya que sin ello la atencion en tablas de 1024 filas producia resultados incorrectos desde la capa 1. No se documenta el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y resumenes en dispositivo (caso de uso principal: resumenes en la app Auto Record Moments).
- Capacidades multilingues: validado con resumenes correctos en 9 y 10 idiomas en pruebas del autor.
- Inferencia text-only: las secciones de audio y vision han sido eliminadas de todos los builds.
- Ejecucion en NPU con prefill y decode compilados AOT para cada SoC.
- Incluye el MTP drafter (multi-token prediction) del release original, segun se indica en la seccion de cambios del build SM8850 E4B.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Resumen de grabaciones de audio en el dispositivo: el modelo genera resumenes de grabaciones dentro de la app Auto Record Moments sin enviar datos a la nube, con tiempos de 3–16 s por resumen en Snapdragon 8 Elite Gen 5 y pico de memoria de aproximadamente 3,3 GB.
- Procesamiento de notas de voz offline: al ejecutarse en NPU local, permite transcribir y resumir contenido en escenarios sin conectividad, adecuado para dispositivos moviles de gama alta con los SoC soportados.
- Aplicaciones de privacidad estricta: al no requerir backend, el texto del usuario permanece en el dispositivo, lo que encaja en apps de salud, finanzas personales o diarios que no pueden enviar contenido a servidores externos.
- Asistentes de texto integrados en apps Android: el modelo puede generar respuestas y resumenes cortos en local, reduciendo coste de API y latencia de red en funciones auxiliares de la interfaz.
- Prototipado de inferencia en NPU movil: investigadores pueden usar estos artefactos como referencia de compilacion y validacion bit a bit para sus propios despliegues LiteRT-LM en Snapdragon, Tensor o Exynos.
- Distribucion de funcionalidades de IA sin coste de servidor: el desarrollador empaqueta el fichero adecuado por chip y evita gastos recurrentes de inferencia en la nube, a costa de limitar el soporte a los SoC cubiertos.
- Evaluacion comparativa de backends NPU: los builds SM8750 y SM8650 permiten medir latencia de decode (14 y 18 ms por token respectivamente, segun el autor) frente a la referencia SM8850.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento aportados por el autor son mediciones de inferencia en dispositivo:

| Metrica | Valor | Dispositivo |
|---|---|---|
| Tiempo por resumen | 3–16 s | Snapdragon 8 Elite Gen 5 (NX809J), E4B, LiteRT-LM 0.18.0, QNN 2.50/2.52 |
| Memoria pico de la app | ~3,3 GB | Snapdragon 8 Elite Gen 5 (NX809J), E4B |
| Latencia de decode | 14 ms/token | Snapdragon 8 Elite (SM8750), E2B |
| Latencia de decode | 18 ms/token | Snapdragon 8 Gen 3 (SM8650), E2B |
| Resumenes validados | 32 en 10 idiomas | Exynos 2600, E2B |

## Requisitos de hardware

- VRAM: no aplica; son artefactos para NPU movil, no para GPU de escritorio.
- SoCs soportados: Snapdragon 8 Elite Gen 5 (SM8850, Hexagon v81), Snapdragon 8 Elite (SM8750, Hexagon v79), Snapdragon 8 Gen 3 (SM8650, Hexagon v75), Google Tensor G6 y Samsung Exynos 2600 (S5E9965).
- Memoria: pico de app de aproximadamente 3,3 GB en el build E4B para SM8850.
- Tamano por fichero: entre 2,58 GB (E2B SM8650) y 4,37 GB (E2B Exynos 2600); el E4B ronda los 4,1 GB.
- Despliegue: runtime LiteRT-LM (probado con v0.18.0) sobre las librerias QNN 2.50/2.52 en Qualcomm; Exynos AI LiteCore 1.2.0 en Samsung.
- GPU de escritorio, vLLM, llama.cpp, Ollama o TGI: no disponibles; el formato `.litertlm` no es compatible con esos runtimes.
- Latencia: decode de 14 ms/token en SM8750 y 18 ms/token en SM8650 (E2B); resumenes en 3–16 s en SM8850 (E4B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mortenfc/gemma-4-litert-npu | Gemma 4 E2B/E4B | no disponible | `.litertlm` (NPU AOT) | Apache 2.0 | Hugging Face, 5 SoC |
| google/gemma-4-E4B-it | Gemma 4 E4B | no disponible | safetensors / LiteRT-LM | Apache 2.0 | Hugging Face |
| litert-community/gemma-4-E4B-it-litert-lm | Gemma 4 E4B | no disponible | `.litertlm` | Apache 2.0 | Hugging Face |
| litert-community/gemma-4-E2B-it-litert-lm | Gemma 4 E2B | no disponible | `.litertlm` | Apache 2.0 | Hugging Face |

La diferencia principal frente a los releases de `litert-community` es la cobertura de chips adicionales (SM8650, Exynos 2600), el repack INT2 a INT4 para compatibilidad con el embedder NPU, la eliminacion de secciones multimodales y la validacion bit a bit documentada. No se dispone de datos de benchmarks que permitan comparar calidad de salida con alternativas.

## Limitaciones y advertencias

- Artefacto de despliegue, no modelo entrenable: no sirve para fine-tuning ni para uso en GPU de escritorio.
- Text-only: las secciones de audio y vision fueron eliminadas; no procesa imagenes ni audio.
- Un fichero por chip: usar un build en un SoC distinto al indicado puede fallar o producir resultados incorrectos.
- El build Tensor G6 no ha sido verificado en un telefono fisico segun el autor.
- El build SM8850 E2B se valido en un dispositivo de referencia SM8950 de Qualcomm AI Hub; el autor indica compatibilidad con 8 Elite Gen 6 (SM8950, v85) pero la verificacion es indirecta.
- Dependencia de versiones concretas del runtime (LiteRT-LM 0.18.0–0.20.0, QNN 2.50/2.52, QAIRT 2.52.0, Exynos AI LiteCore 1.2.0); cambios de version pueden romper la compatibilidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion; el modelo base Gemma 4 hereda los del modelo original de Google.
- Licencia Apache 2.0, sin garantia explicita; el autor declara "No warranty".
- Idiomas oficialmente soportados no especificados; las pruebas multilingues son empiricas del autor, no una garantia de cobertura.
- Consumo de memoria elevado para movil (~3,3 GB de pico en E4B), lo que puede limitar su uso en dispositivos con poca RAM o con otras apps en primer plano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mortenfc/gemma-4-litert-npu
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Release LiteRT-LM E4B: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Release LiteRT-LM E2B: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
