# IronManRox/hypr-mobile-npu

## Resumen

`IronManRox/hypr-mobile-npu` no es un modelo completo, sino un conjunto de artefactos compilados que permiten a la aplicación Android HYPR (derivada de Google AI Edge Gallery) ejecutar la fase de lectura de prompt (prefill) de Gemma 4 E2B en la NPU del SoC MediaTek Dimensity 7300 (MT6878). La generación de la respuesta sigue ejecutándose en la CPU del dispositivo. El repositorio contiene únicamente dos ficheros: un grafo `.tflite` de prefill compilado para la NPU (286.782.844 bytes) y un binario de valores posicionales RoPE precalculados (`rope_2048.bin`, 3.145.728 bytes).

Se trata de un trabajo de adaptación de ingeniería sobre el modelo base `google/gemma-4-E2B-it`, distribuido por la comunidad LiteRT como `gemma-4-E2B-it_NPU_Uncompiled.litertlm`. Los pesos no se han reentrenado ni ajustado: solo se ha extraído el grafo de prefill, se ha recortado su contexto de 4.096 a 2.048 tokens, se han sustituido operaciones compuestas de RMSNorm por operaciones propias con entradas reescaladas a potencias de dos para encajar en coma flotante de 16 bits, se ha movido Softmax a coma flotante de 32 bits y se ha compilado todo de forma anticipada (AOT) para la NPU MT6878.

Su relevancia es acotada pero interesante para quien trabaje en inferencia en dispositivo: muestra un patrón de hibridación NPU/CPU para modelos de lenguaje en móviles Android de gama media, con una licencia permisiva (Apache 2.0) y un tamaño de repositorio de 0,3 GB. No es un modelo autónomo: requiere descargar aparte `gemma-4-E2B-it.litertlm` del repositorio de LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo LiteRT/TFLite de prefill (fase de lectura de prompt) compilado para NPU MediaTek NeuroPilot; el modelo completo subyacente es Gemma 4 E2B (familia Gemma 4 de Google) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo base indica escala E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens por chat (mensajes y respuestas juntos); el contexto original del grafo era 4.096 tokens |
| Tipos de cuantizacion | No disponible como ficheros GGUF/int8 explicito; se documenta ejecucion en coma flotante de 16 bits para el grafo NPU y Softmax en coma flotante de 32 bits |
| Idiomas soportados | No disponibles (la model card no los declara; solo texto, sin imagen ni audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (grafo de prefill) y `.bin` (RoPE precalculado); requiere `gemma-4-E2B-it.litertlm` como modelo completo |

## Arquitectura y entrenamiento

El artefacto es un grafo computacional extraído del modelo LiteRT `gemma-4-E2B-it_NPU_Uncompiled.litertlm` y compilado de forma anticipada para la NPU del MediaTek Dimensity 7300 (MT6878). Las modificaciones realizadas por el autor son estrictamente de despliegue: extracción del subgrafo de prefill, reducción de la longitud de contexto de 4.096 a 2.048 tokens, descomposición de las operaciones compuestas de RMSNorm en operaciones individuales con entradas reescaladas por potencias de dos para que quepan en float16, mantenimiento de Softmax en float32 y compilación AOT para el runtime NeuroPilot 9.2.1. Adicionalmente se incluye `rope_2048.bin` con los valores de posición precalculados para 2.048 posiciones.

No hay entrenamiento ni ajuste adicional: los pesos del modelo base no se han reentrenado. Por tanto, no hay información sobre número de tokens de entrenamiento, composición del dataset, ni sobre etapas de RLHF/DPO o preferencias; esos datos corresponderían a la model card de `google/gemma-4-E2B-it`, no disponible en la información proporcionada. La innovación técnica aquí es de ingeniería de compilación y precisión numérica, no arquitectónica.

## Capacidades

- Lectura de prompt (prefill) de Gemma 4 E2B sobre NPU MediaTek en Android, acelerando la fase de procesamiento de la entrada.
- El cómputo de la respuesta (decodificación autoregresiva) se realiza en la CPU, no en la NPU.
- Entrada exclusivamente de texto: los prompts con imágenes o audio se procesan en la CPU.
- Ventana práctica de 2.048 tokens por chat; por encima de ese límite, HYPR vuelve a leer el prompt en la CPU.
- Integración con la aplicación HYPR, fork de Google AI Edge Gallery para Android.
- No se declaran capacidades adicionales en la información proporcionada (no hay datos sobre tool calling, agentes, modo de razonamiento explícito ni capacidades multilingües específicas).
- Si la model card del modelo base menciona etiquetas think, no aparecen en la información proporcionada para este repositorio.

## Casos de uso

- Asistentes conversacionales locales en Android con aceleración del prefill: en un Dimensity 7300, HYPR puede leer el historial y el mensaje del usuario en la NPU y generar la respuesta en CPU, reduciendo el tiempo hasta el primer token en turnos con contexto de hasta 2.048 tokens.
- Prototipado de inferencia híbrida NPU/CPU: el repositorio sirve como referencia reproducible para desarrolladores que quieran extraer y compilar un Grafo de prefill de un `.litertlm` de la comunidad LiteRT hacia el runtime NeuroPilot 9.2.1.
- Aplicaciones de texto en dispositivo con requisitos de privacidad: al ejecutarse íntegramente en el teléfono, encaja en escenarios de resumen, reescritura o clasificación de texto donde no se pueden enviar datos a la nube, siempre que el chat no exceda 2.048 tokens.
- Optimización de la latencia percibida en chats móviles: acelerar el prefill es especialmente útil en conversaciones multi-turno, donde el prompt crece y el coste de lectura domina el tiempo hasta el primer token.
- Validación de compilación AOT para NPUs de móviles de gama media: útil para equipos que necesiten comprobar el comportamiento de operaciones RMSNorm reescaladas a potencias de dos en float16 y de Softmax en float32 en entornos con precisión reducida.
- Investigación sobre compromisos de precisión y contexto en aceleradores dedicados: el recorte de 4.096 a 2.048 tokens y la sustitución de composites de RMSNorm son un caso documentado de los ajustes necesarios para encajar un grafo en una NPU móvil.
- Evaluación de fallback NPU/CPU: permite probar cómo se degrada el rendimiento cuando el prompt supera 2.048 tokens o incluye modalidades no soportadas y la aplicación vuelve a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: MediaTek Dimensity 7300 (MT6878) exclusivamente, con runtime NeuroPilot 9.2.1.
- Sistema operativo: probado en un único teléfono con Android 16.
- Memoria: no se especifican requisitos de RAM; el artefacto de prefill ocupa 286.782.844 bytes (aproximadamente 287 MB) más 3.145.728 bytes de RoPE.
- Modelo base necesario: `gemma-4-E2B-it.litertlm` del repositorio `litert-community/gemma-4-E2B-it-litert-lm`, descargado por separado.
- GPU recomendadas: no aplica; el artefacto está destinado a NPU de móvil y el complemento que falta se ejecuta en CPU.
- Compatibilidad con GPU de consumo: no aplica; no hay rutas documentadas para NVIDIA, AMD ni Apple.
- Opciones de despliegue: aplicación HYPR (Android, fork de Google AI Edge Gallery) con el runtime LiteRT yNeuroPilot; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica solo que la NPU acelera la lectura del prompt y que la CPU escribe la respuesta.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Licencia | Estado y disponibilidad |
|---|---|---|---|---|
| `IronManRox/hypr-mobile-npu` (este) | `.tflite` de prefill + `.bin` RoPE | 2.048 tokens | Apache 2.0 | Repositorio comunitario, 0 descargas, 0 likes, requiere `gemma-4-E2B-it.litertlm` |
| `litert-community/gemma-4-E2B-it-litert-lm` | `.litertlm` (grafo de prefill sin compilar, 4.096 tokens de contexto) | 4.096 tokens | Apache 2.0 (según model card citada) | Fuente directa de la que deriva este repositorio; ejecutable en CPU/NPU según runtime |
| `google/gemma-4-E2B-it` | No disponible | No disponible | Apache 2.0 (según model card citada) | Modelo base oficial citado como `base_model` |

No se dispone de datos de benchmarks ni de fichas de modelos equivalentes de terceros para una comparación cuantitativa en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autocontenido: sin `gemma-4-E2B-it.litertlm` del repositorio de LiteRT los ficheros no funcionan.
- Dependencia de hardware muy estricta: exclusivo para MediaTek Dimensity 7300 (MT6878) con NeuroPilot 9.2.1; probado en un único teléfono con Android 16.
- Contexto reducido a 2.048 tokens por chat (incluidas las respuestas); por encima de ese límite el prefill cae a CPU y se pierde la aceleración.
- Solo texto en la ruta NPU: los prompts con imágenes o audio se ejecutan en CPU.
- Cambios de precisión numérica (RMSNorm con entradas reescaladas a potencias de dos en float16, Softmax en float32) que pueden afectar sutilmente a la calidad de salida respecto al modelo original; no se han publicado evaluaciones de calidad.
- Los pesos no se han reentrenado, por lo que hereda los sesgos y riesgos de alucinación de `google/gemma-4-E2B-it`, cuyas métricas no están disponibles en la información proporcionada.
- Licencia Apache 2.0: permisiva para uso comercial, pero el proyecto es no oficial y no está afiliado ni respaldado por Google ni por MediaTek; conviene revisar aparte los términos de uso de Gemma y las notas de licencia del paquete.
- Repositorio recién creado con 0 descargas y 0 likes: sin evidencia externa de validación por terceros.
- Idiomas soportados no declarados; no hay garantía documentada de calidad multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/IronManRox/hypr-mobile-npu
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo LiteRT completo requerido: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Aplicación HYPR: https://github.com/IronManRox228228/hypr-mobile
