# aether-models/qwen3-1.7b

## Resumen

Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Alibaba Qwen, aquí distribuido por aether-models como un bundle empaquetado para el SDK Aether, orientado a dispositivos Apple (iOS y macOS 27+). El repositorio no contiene los pesos originales en PyTorch, sino una conversión al formato Core AI (`.aimodel`) generada por la herramienta Aether forge mediante la receta `qwen3-1.7b@2`, con cuantización int8 linear per-channel (8 bits por peso).

La relevancia de esta ficha radica en que ejemplifica el patrón de distribución de modelos para inferencia on-device en el ecosistema Apple: variantes compiladas para GPU de macOS e iOS, verificación por digest del bundle y pruebas de aceptación documentadas. El modelo base Qwen3-1.7B es un transformer denso con modo de razonamiento (etiquetas think) y licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El tamaño del repositorio es de 5,2 GB, mientras que cada variante descargable ocupa 1,74 GB. La información pública sobre el modelo base (contexto, idiomas, datos de entrenamiento) no se detalla en la model card de este bundle; los datos que figuran a continuación proceden de la model card del bundle y, cuando se indica, del modelo base referenciado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B); empaquetado Core AI `.aimodel` |
| Parámetros totales | 1.700 millones (1,7B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card del bundle |
| Tipos de cuantización | int8 linear per-channel (8 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Core AI `.aimodel` (no safetensors ni GGUF en este repo) |
| Variantes | `macos-any-gpu`, `ios-any-gpu`, `ios-h18p-gpu` |
| Tamaño por variante | 1,74 GB |
| Plataformas | macOS 27+, iOS 27+ |
| Revisión del modelo base | `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` |

## Arquitectura y entrenamiento

El bundle no documenta el entrenamiento del modelo, ya que es una conversión del checkpoint Qwen/Qwen3-1.7B publicado por Alibaba Qwen. La arquitectura subyacente es un transformer denso de 1,7B parámetros; la model card del bundle no aporta detalles sobre número de capas, dimensión oculta, cabezas de atención ni composición del dataset de preentrenamiento. Tampoco se documentan fases de RLHF o DPO en esta ficha.

La innovación técnica de este repositorio es el pipeline de conversión y verificación: los pesos se transforman de PyTorch a Core AI con cuantización int8 linear per-channel, y cada variante se valida mediante un sistema de tiers. El tier T2 aplica 19 pruebas estrictas sobre un fixture común (`13a4fa523908f7c0`), y el tier T3 añade evaluaciones funcionales como `gsm8k-test-100` y `copy-fidelity-v1`. Las variantes `macos-any-gpu` e `ios-any-gpu` no vienen compiladas y se especializan en la primera carga; la variante `ios-h18p-gpu` está compilada para el chip H18P.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3-1.7B.
- Modo de razonamiento del modelo base Qwen3, con etiquetas think (según la familia Qwen3; no se detalla explícitamente en esta model card).
- Razonamiento matemático verificado: la prueba T3 `gsm8k-test-100` obtiene 78,0 % frente al 73,0 % de la referencia sin cuantizar.
- Fidelidad de copia verificada: `copy-fidelity-v1` alcanza 100,0 %, igual que la referencia.
- Inferencia on-device en GPU de iPhone y Mac mediante el SDK Aether.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible (el pipeline declarado es text-generation).

## Casos de uso

- Asistentes conversacionales on-device en iOS: el bundle `ios-any-gpu` permite ejecutar un modelo de 1,7B en la GPU del iPhone sin conexión de red, con 1,74 GB de descarga y verificación T2 superada en un iPhone18,2 con build 24A437.
- Funciones de escritura y resumen en aplicaciones macOS: la variante `macos-any-gpu` se especializa en la primera carga y puede integrarse en apps de macOS 27+ mediante el SDK Aether para tareas de generación de texto local.
- Razonamiento matemático ligero en el dispositivo: el resultado de 78,0 % en `gsm8k-test-100` lo hace adecuado para resolver problemas aritméticos y de varios pasos en apps educativas o de productividad, sin enviar datos a la nube.
- Procesamiento de texto con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, es apto para aplicaciones sanitarias, legales o financieras donde el texto no puede salir del terminal.
- Prototipado rápido con el SDK Aether: el comando `aether run qwen3-1.7b --prompt "Hello"` y la API Swift `aether.chat("qwen3-1.7b")` permiten integrar el modelo en un proyecto en pocas líneas.
- Tareas de copia y transformación de texto fiel: la puntuación del 100 % en `copy-fidelity-v1` respalda usos como reescritura controlada, extracción de campos o normalización de texto donde la fidelidad al original es crítica.
- Distribución de modelos en apps iOS con compilación anticipada: la variante `ios-h18p-gpu`, ya compilada, reduce el tiempo de primera carga en dispositivos con chip H18P.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las pruebas de verificación del bundle, no benchmarks estándar del modelo base.

| Prueba | Variante | Resultado | Referencia sin cuantizar | Ítems |
|---|---|---|---|---|
| T2 estricta | `ios-any-gpu` | 18/19 | 19/19 | fixture `13a4fa523908f7c0` |
| T2 estricta | `ios-h18p-gpu` | 18/19 | 19/19 | fixture `13a4fa523908f7c0` |
| T2 estricta | `macos-any-gpu` (cpuOnly) | 18/19 | 19/19 | fixture `13a4fa523908f7c0` |
| `gsm8k-test-100` | `macos-any-gpu` (gpu) | 78,0 % | 73,0 % | 100 |
| `copy-fidelity-v1` | `macos-any-gpu` (cpuOnly) | 100,0 % | 100,0 % | 50 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: cada variante ocupa 1,74 GB en disco; el repositorio completo, 5,2 GB. Al ser inferencia on-device con Core AI, el consumo se gestiona por el runtime del sistema, no por VRAM de GPU dedicada.
- GPU compatibles: cualquier GPU en macOS (variante `macos-any-gpu`) y cualquier GPU en iOS (variante `ios-any-gpu`); la variante `ios-h18p-gpu` está compilada específicamente para el chip H18P.
- Dispositivos verificados: iPhone18,2 con iOS build 24A437 y Mac17,6 con macOS build 26A428.
- Cabe en hardware de consumo: sí, está diseñado para iPhone y Mac de consumo; no requiere GPU de servidor.
- Opciones de despliegue: SDK Aether (CLI `aether run` y API Swift `Aether.chat`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es `.aimodel` y no GGUF ni safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| aether-models/qwen3-1.7b | 1,7B | no disponible | Apache-2.0 | Core AI `.aimodel` | iOS/macOS 27+ vía SDK Aether |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Apache-2.0 | safetensors (PyTorch) | Hugging Face, ecosistema estándar |
| Alternativas de ~1-2B on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato y la cuantización int8, no la arquitectura.

## Limitaciones y advertencias

- El bundle solo es utilizable con el SDK Aether en iOS y macOS 27+; no es compatible con runtimes estándar como transformers, vLLM o llama.cpp sin reconversión.
- La cuantización int8 reduce la precisión: la verificación T2 estricta baja de 19/19 en la referencia sin cuantizar a 18/19 en las tres variantes cuantizadas.
- El resultado de GSM8K (78,0 %) supera a la referencia (73,0 %) en esta prueba concreta, pero se trata de una muestra de 100 ítems y no debe generalizarse como mejora sistemática.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el archivo `LICENSE` incluido y verificar las condiciones del modelo base Qwen3-1.7B.
- Las variantes `macos-any-gpu` e `ios-any-gpu` requieren especialización en la primera carga, lo que añade latencia inicial; solo `ios-h18p-gpu` viene compilada.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- No hay información sobre el contexto máximo soportado en este bundle; para aplicaciones con ventanas largas debe consultarse la model card del modelo base.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/aether-models/qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revisión del modelo base: `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`
- Paper, blog, repositorio o demo del SDK Aether: no disponible en la información proporcionada.
