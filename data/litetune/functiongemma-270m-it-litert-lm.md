# litetune/functiongemma-270m-it-litert-lm

## Resumen

FunctionGemma 270M for LiteRT-LM es un paquete de inferencia en dispositivo (`int8/model.litertlm`) publicado por litetune a partir de `google/functiongemma-270m-it`, el modelo ligero de Google para *function calling* construido sobre Gemma 3 270M. El modelo base recibe texto y las declaraciones de herramientas que se le proporcionan, y responde con la llamada a una de ellas; el paquete de litetune lo convierte y cuantiza para LiteRT-LM 0.21.0, con el backend de CPU.

El repositorio ocupa 0,5 GB y contiene un único bundle de 455.890.224 bytes (456 MB) preparado con la receta `dynamic_wi8_afp32`. Según la model card, todos los 236 tensores de los pesos coinciden exactamente con el modelo original antes de la conversión, y el rendimiento medido no se degrada: en 640 peticiones de `google/mobile-actions` el bundle obtiene un 29,7% frente al 24,8% del original en float32 (diferencia de +4,8 puntos, fuera del intervalo de McNemar al 95%).

Es relevante para desarrolladores que necesiten ejecutar *tool calling* íntegramente en local en Android, iOS, web o Flutter sin servidor: el bundle incorpora su *chat template*, el runtime renderiza firmas y docstrings de las funciones como declaraciones de herramientas y admite tanto llamada manual (`automatic_tool_calling=False`) como ejecución automática de la herramienta y envío del resultado de vuelta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Gemma 3 270M, transformer; no detallado en la model card) |
| Parametros totales | 270M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo `int8` (receta `dynamic_wi8_afp32`; bundle de 456 MB) |
| Idiomas soportados | no disponibles |
| Licencia | gemma (Gemma Terms of Use, sección 3.2 y Gemma Prohibited Use Policy) |
| Formato de pesos | `.litertlm` (LiteRT-LM; safetensors solo en el modelo base de Google) |

## Arquitectura y entrenamiento

El paquete deriva de `google/functiongemma-270m-it`, un modelo de 270 millones de parámetros de Google construido sobre Gemma 3 270M como punto de partida para modelos de *function calling* propios. La model card verificada no documenta la arquitectura interna, el número de tokens de entrenamiento, la composición del corpus ni si el modelo base empleó RLHF o DPO.

Lo que sí se detalla es el proceso de conversión: litetune 0.13.1 ejecutó `litetune convert litertlm` sobre `google/functiongemma-270m-it` en la revisión `39eccb09`, sin modificar los pesos (los 236 tensores coinciden exactamente con el original). Antes de medir, `litetune verify` comprobó que el fichero responde (sin respuestas vacías, repetidas ni de tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt. Los cuantizados son dinámicos en pesos a int8 con activaciones en punto flotante de 32 bits (`dynamic_wi8_afp32`).

## Capacidades

- Generación de llamadas a funciones: recibe texto y declaraciones de herramientas y devuelve una llamada a una de ellas, con nombre y argumentos.
- Integración del *chat template* dentro del propio `.litertlm`, aplicado por el runtime.
- Llamada a herramientas manual (`automatic_tool_calling=False`) o automática (`automatic_tool_calling=True`, ejecuta la función y reenvía el resultado).
- Renderizado de firmas y docstrings de funciones como declaraciones de herramientas por parte de LiteRT-LM.
- Ejecución en dispositivo: CPU de Apple M5 Pro probada con LiteRT-LM 0.21.0; también integrable en Android, iOS, web y Flutter.
- Capacidades multilingües: no disponibles.
- Visión, audio y razonamiento extendido: no disponibles.

## Casos de uso

- Asistente de alarma en móvil: el ejemplo de la model card declara una función `set_alarm(time, label)` y el modelo responde `ToolCall(name='set_alarm', arguments={'time': '07:30'})` ante "Wake me up at 7:30 tomorrow"; funciona sin conexión porque el bundle ocupa 456 MB y corre en CPU.
- Automatización de acciones en apps móviles: con el conjunto `google/mobile-actions` y sus siete declaraciones de herramientas, el modelo selecciona y parametriza la acción; es el propio benchmark de la model card, con un 29,7% de acierto exacto de nombre y todos los argumentos.
- Agente local de un solo paso en Android/iOS: `automatic_tool_calling=True` permite que la app ejecute la herramienta y devuelva el resultado al modelo, útil para operaciones de sistema (red, archivos, calendario) sin servidor.
- Despliegue web o Flutter: al ser un único bundle LiteRT-LM con chat template integrado, se puede empotrar en una app Flutter o en el navegador para asistentes que invocan APIs declaradas.
- Punto de partida propio: el repositorio es la base de un flujo *fine-tuning → conversión → verificación* con `pip install litetune` para adaptar el modelo a dominios concretos (por ejemplo, herramientas internas de una empresa).
- Selección de herramientas en pipelines de bajo coste: con 270M de parámetros y 456 MB en disco, encaja en dispositivos muy restringidos donde un modelo mayor no cabe y la tarea se reduce a elegir una herramienta de un catálogo corto.

## Benchmarks y rendimiento

| Modelo | Acierto en `google/mobile-actions` (640 peticiones) | Cambio frente al original |
|---|---|---|
| `google/functiongemma-270m-it` (Transformers, float32) | 24,8% | — |
| `int8/` (este bundle, LiteRT-LM 0.21.0, CPU) | 29,7% | +4,8 puntos (intervalo 95% de McNemar: −0,0484 ±0,0289, diferencia clara) |

La métrica exige coincidencia exacta del nombre de la función y de todos los valores de sus argumentos. La model card advierte que esta prueba mide si la conversión alteró las respuestas del modelo, no su calidad absoluta.

## Requisitos de hardware

- VRAM/RAM: el bundle pesa 456 MB; se ejecuta en CPU, sin necesidad de GPU. No se indica el pico de memoria en ejecución.
- Hardware probado: CPU de un Apple M5 Pro, con LiteRT-LM 0.21.0.
- Cabe en cualquier dispositivo con ~0,5 GB libres, incluido móvil (Android, iOS), web y Flutter.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`litert_lm` en Python, o `litert-lm run --from-huggingface-repo ...` en línea de comandos). No se ofrecen cuantizaciones GGUF ni pesos safetensors en este repositorio, por lo que vLLM, llama.cpp, Ollama y TGI no aplican a este bundle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponible |
|---|---|---|---|---|---|
| Este bundle (`litetune/functiongemma-270m-it-litert-lm`) | 270M | no disponible | `.litertlm` int8 (456 MB) | Gemma Terms of Use | Sí, CPU LiteRT-LM 0.21.0; 29,7% en `mobile-actions` |
| `google/functiongemma-270m-it` | 270M | no disponible | Transformers, float32 | Gemma Terms of Use | Sí; 24,8% en `mobile-actions` |

No se proporcionan otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El acierto absoluto en `google/mobile-actions` es del 29,7%: dos de cada tres peticiones no producen la llamada exacta esperada. No es un modelo fiable para *tool calling* sin validación posterior.
- Riesgo de alucinación de funciones o argumentos no declarados: la model card solo exige coincidencia exacta en su métrica, pero no cuantifica los casos de herramienta inventada.
- Idiomas soportados y longitud de contexto no disponibles; no se puede asumir cobertura multilingüe ni ventanas largas.
- Licencia Gemma: el uso está sujeto a la sección 3.2 de los Gemma Terms of Use y a la Gemma Prohibited Use Policy; hay que conservar `LICENSE` y `NOTICE`, ya que los ficheros son modificaciones del original.
- El bundle solo se ha probado en la CPU de un Apple M5 Pro con LiteRT-LM 0.21.0; no hay datos de rendimiento en otros dispositivos.
- El repositorio tiene 13 descargas y 0 likes: es un artefacto reciente (creado el 2026-12-26) sin validación comunitaria.
- La diferencia de +4,8 puntos a favor del bundle int8 es contraintuitiva; la model card solo afirma que la conversión no degradó las respuestas y publica el intervalo de McNemar, sin explicación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/functiongemma-270m-it-litert-lm
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Página del modelo en litetune: https://litetune.dev/models/functiongemma-270m
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Uso de los ficheros en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Metodología de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
