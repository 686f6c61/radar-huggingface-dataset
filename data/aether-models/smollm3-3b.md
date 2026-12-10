# aether-models/smollm3-3b

## Resumen

SmolLM3 3B en formato Core AI es una conversión del modelo HuggingFaceTB/SmolLM3-3B, empaquetada por aether-models para su uso con el SDK Aether en iOS y macOS 27 o superior. El modelo original, desarrollado por Hugging Face, es un transformer decoder-only de 3.000 millones de parámetros pensado para generación de texto y razonamiento ligero en entornos con recursos limitados. Esta versión concreta no modifica los pesos más allá de una cuantización int8 lineal por bloques de 32, y conserva el tokenizador original.

La relevancia de este bundle es su formato: pesos en `.aimodel` (Core AI) en lugar de safetensors o GGUF, lo que permite ejecución nativa en Apple Silicon mediante GPU en macOS y en el chip H18 Pro de iPhone. El paquete incluye registros de verificación por digest de bundle con resultados T0, T1 y T2 sobre dispositivos reales (iPhone18,2 y Mac17,6), lo que aporta trazabilidad sobre la equivalencia funcional respecto a la exportación sin cuantizar.

El repositorio ocupa 6,6 GB en total, con variantes de 3,27 GB cada una. La licencia es Apache-2.0, heredada del modelo base, y el autor incluye el texto canónico de la licencia porque el modelo original no distribuía fichero de licencia pese a declararla en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 lineal por bloque de 32 (8 bits por peso) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Core AI `.aimodel` (macOS) y `.aimodelc` compilado (iOS) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer decoder-only de 3.000 millones de parámetros. La model card del bundle no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esa información correspondería a la model card del modelo original de Hugging Face, no incluida en la información proporcionada.

La innovación técnica de este repositorio no está en el entrenamiento sino en el pipeline de conversión: Aether forge (receta `smollm3-3b@2`) transforma los pesos PyTorch a formato Core AI con cuantización int8 lineal por bloques de 32. Se ofrecen dos variantes: `macos-any-gpu`, que se especializa en la primera carga y funciona sobre cualquier GPU Apple, y `ios-h18p-gpu`, compilada específicamente para el chip h18p y que requiere el entitlement `com.apple.developer.kernel.increased-memory-limit`. La verificación se realiza por digest de bundle contra una exportación sin cuantizar de referencia, con pruebas T2 estrictas de 19/19 sobre el fixture `edbd242c1ba166f2`.

## Capacidades

- Generación de texto autoregresiva, capacidad heredada del modelo base SmolLM3-3B.
- Ejecución nativa en macOS 27+ sobre GPU Apple y en iOS sobre chip h18p.
- Integración con el SDK Aether mediante API Swift (`Aether().chat(...)`) y CLI (`aether run`).
- Inferencia cuantizada a 8 bits con verificación de equivalencia funcional frente a la exportación sin cuantizar (19/19 en pruebas estrictas).
- Soporte de tokenizador original del modelo base, sin modificaciones.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada para esta conversión.

## Casos de uso

- Aplicaciones iOS on-device: el modelo puede integrarse en apps para iPhone con chip h18p para generar texto sin enviar datos a servidores, siempre que la app declare el entitlement de límite de memoria incrementado y el dispositivo tenga recursos suficientes para los 3,27 GB del bundle compilado.
- Asistentes de escritorio en macOS: mediante el SDK Aether, una app Mac puede cargar la variante `macos-any-gpu` y ofrecer generación de texto local con la API Swift, aprovechando la especialización en primera carga para reducir el arranque en ejecuciones posteriores.
- Prototipado rápido con CLI: el comando `aether run smollm3-3b --prompt "Hello"` permite validar respuestas del modelo en terminal antes de integrarlo en una app, útil para comparar la salida cuantizada con la de referencia.
- Procesamiento de texto en local para privacidad: al ejecutarse íntegramente en el dispositivo, encaja en flujos donde el texto del usuario no puede salir del terminal (notas, correos, documentos internos), con la salvedad de que la calidad depende de las capacidades del modelo base.
- Pruebas de regresión de pipelines Core AI: los registros de verificación por digest permiten usar este bundle como referencia para validar conversiones propias o actualizaciones del SDK, comparando resultados T2 contra el fixture publicado.
- Generación de texto en entornos con GPU Apple unificada: la variante macOS funciona sobre cualquier GPU Apple, lo que permite desplegarla en Mac mini o Mac Studio como servicio local de generación de texto para herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta resultados de verificación funcional (T0, T1 y T2) sobre dispositivos concretos, no métricas de calidad como MMLU, HumanEval o GSM8K.

| Variante | Tier | Resultado | Detalle | Dispositivo | Build SO |
|---|---|---|---|---|---|
| `ios-h18p-gpu` | T0 | pass | sin detalle | iPhone18,2 | 24A437 |
| `ios-h18p-gpu` | T2 | pass | 19/19 estricto, perfil quantized-8bit | iPhone18,2 | 24A437 |
| `macos-any-gpu` | T0 | pass | sin detalle | Mac17,6 | 26A428 |
| `macos-any-gpu` | T1 | pass | sin detalle | Mac17,6 | 26A428 |
| `macos-any-gpu` | T2 | pass | 19/19 estricto, perfil quantized-8bit | Mac17,6 | 26A428 |
| referencia sin cuantizar (no publicada) | T2 | pass | 19/19 estricto, perfil strict | Mac17,6 | 26A428 |

## Requisitos de hardware

- VRAM o memoria unificada: cada variante pesa 3,27 GB en disco; la carga en memoria requiere al menos ese tamaño más overhead de activaciones y contexto, aunque la model card no especifica el pico exacto.
- macOS: variante `macos-any-gpu` sobre cualquier GPU Apple, sin compilación previa (se especializa en la primera carga). Verificada en Mac17,6 con build 26A428.
- iOS: variante `ios-h18p-gpu` exclusiva para chip h18p, verificada en iPhone18,2 con build 24A437. Requiere el entitlement `com.apple.developer.kernel.increased-memory-limit`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato `.aimodel` es específico de Core AI y no se distribuyen pesos en safetensors ni GGUF en este repositorio.
- Opciones de despliegue: SDK Aether (Swift) y CLI `aether run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aether-models/smollm3-3b | 3.000 M | no disponible | Core AI `.aimodel` / `.aimodelc` | Apache-2.0 | Hugging Face, 4 descargas |
| HuggingFaceTB/SmolLM3-3B | 3.000 M | no disponible en esta ficha | safetensors (PyTorch) | Apache-2.0 | Hugging Face (modelo base) |
| Otros bundles Core AI de 3B | no disponible | no disponible | Core AI | no disponible | no disponible |

La comparación directa más relevante es con el modelo base original: misma arquitectura y licencia, pero distinto formato y cuantización. Frente a alternativas de otros ecosistemas (GGUF, safetensors para vLLM), este bundle no es intercambiable porque depende del runtime Aether y de Core AI.

## Limitaciones y advertencias

- El bundle está atado al ecosistema Apple: no puede ejecutarse en Linux, Windows ni GPU NVIDIA sin una conversión adicional no incluida en el repositorio.
- La variante iOS exige chip h18p y el entitlement de memoria incrementada; en otros dispositivos Apple no está verificada.
- La cuantización int8 por bloques de 32 introduce una pérdida de precisión respecto al modelo sin cuantizar, aunque la verificación T2 estricta (19/19) sugiere equivalencia funcional en el fixture probado; no se garantiza en todos los prompts.
- La model card no documenta sesgos, idiomas soportados ni tasa de alucinación del modelo base; esos riesgos deben evaluarse contra la documentación de HuggingFaceTB/SmolLM3-3B.
- El repositorio tiene 4 descargas y 0 likes, por lo que la validación comunitaria es prácticamente nula; conviene tratar el bundle como no probado en producción a escala.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que el modelo original no incluía fichero de licencia y que el `LICENSE` del bundle es el texto canónico de apache.org; verificar la procedencia antes de redistribuir.
- No se publican métricas de calidad (MMLU, HumanEval, GSM8K) para esta conversión; los resultados T0/T1/T2 son pruebas de integridad funcional, no de rendimiento cognitivo.
- El tamaño del repo (6,6 GB) incluye ambas variantes y los registros de verificación; la descarga completa no es necesaria si solo se usa una plataforma.

## Enlaces

- Repositorio del bundle: https://huggingface.co/aether-models/smollm3-3b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Revisión del modelo base referenciada: `a07cc9a04f16550a088caea529712d1d335b0ac1`
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación del SDK Aether: no disponible en la información proporcionada
