# Bhanupsc/mac-helper-gemma-v7

## Resumen

Mac Helper Gemma v7 (`v7.litertlm`) es un ajuste fino de Gemma 4 E2B IT desarrollado por Bhanupsc para Mac Helper, un asistente de macOS controlado por voz que funciona integramente en el dispositivo. El modelo resuelve el bucle de decisión estructurado del asistente: enrutar la intención del usuario hacia una de ocho acciones (`click`, `press`, `type`, `scroll`, `open`, `answer`, `decline`, `ask`), seleccionar el elemento de accesibilidad objetivo, verificar la seguridad de la acción, generar combinaciones de teclas o texto y descomponer peticiones habladas en varios pasos.

Se distribuye en formato LiteRT-LM para ejecutarse sobre Apple Neural Engine y CoreAI 4K en Apple Silicon, con un consumo en memoria de 473-548 MB y un tiempo de respuesta aproximado de 0,2 s por decisión. La reorganización del fichero de pesos ocupa 3,19 GB, aunque el modelo cabe holgadamente en menos de 1 GB de RAM en ejecución. Es relevante para desarrolladores que necesitan agentes GUI privados sin enviar datos de pantalla ni de voz a la nube, con defensas explícitas frente a inyección de prompts en pantalla.

El autor informa de un 97,39 % de media en cuatro suites de evaluación retenidas, frente al 65,5 % de la base original, además de un 91,7 % en un diagnóstico multidominio de 264 casos. El modelo es de diciembre de 2026, no tiene descargas ni likes registrados y su idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E2B IT, empaquetado en LiteRT-LM (Apple Neural Engine / CoreAI 4K) |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; fichero de pesos de 3,19 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato LiteRT-LM optimizado para Neural Engine) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Gemma Terms of Use (licencia gemma) |
| Formato de pesos | `v7.litertlm` (LiteRT-LM); SHA-256 `cb877ea76b4a71aa70f21b06244fdf2d3c466a7806e7b0316f8d938bd3a72f76` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino multimodal de Gemma 4 E2B IT, empaquetado y optimizado para ejecución local con LiteRT-LM sobre Apple Neural Engine y CoreAI 4K. El comportamiento esperado no es el de chat genérico, sino un bucle de decisión estructurado con seis funciones: enrutar la acción, elegir el elemento accesible, verificar seguridad, producir la salida concreta (combinación de teclas, texto, app), dividir peticiones en pasos (`plan`) y activar la visión local bajo demanda para iconos sin etiqueta.

El entrenamiento usó 25.253 ejemplos equilibrados con verificación anti-fuga de cinco suites frente a todos los conjuntos de evaluación retenidos. La mezcla combina tareas de interacción con escritorio y accesibilidad, 11.812 filas sintéticas de razonamiento GUI repartidas en 11 pilares de capacidad, y 13.440 filas de datasets públicos con licencia abierta (incluidos 1.160 ejemplos de grounding de iconos): `Writer/omniact` (MIT), `osunlp/Mind2Web` (CC-BY-4.0), `ServiceNow/ui-vision` (MIT), `OS-Copilot/OS-Atlas-data` (Apache-2.0), `xlangai/AgentNet` (MIT), `ckg/AndroidControlParsed-20k` y `HarrytheOrange/parsed_AndroidControl` (MIT/Apache-2.0), `X-LANCE/WebSRC_v1.0` (CC-BY-4.0) y `xlangai/aguvis-stage1` (Apache-2.0). No se informa de datos sobre número de tokens de entrenamiento ni de fases de RLHF o DPO.

## Capacidades

- Enrutado de intención a ocho acciones: `click`, `press`, `type`, `scroll`, `open`, `answer`, `decline` y `ask`.
- Selección del elemento de accesibilidad objetivo exacto, o `none` cuando no existe o no es viable.
- Verificación de seguridad y exactitud en formato sí/no antes de ejecutar el clic, con resistencia a trampas de inyección de prompts en pantalla.
- Generación de salidas concretas: combinaciones de teclas exactas, texto a escribir, direcciones de scroll y nombres de aplicaciones.
- Descomposición de peticiones habladas de varios pasos en pasos ordenados con las propias palabras del usuario, y derivación a `hand off` para tareas grandes de escritura, investigación o programación.
- Visión de iconos bajo demanda para elementos sin etiqueta (corazón, cámara, bandera), manteniendo el pico de RAM por debajo de 1 GB.
- Modo de decisión estructurado orientado a agentes GUI de un solo turno; no se informa de modo de razonamiento extendido ni de soporte de tool calling genérico fuera del propio bucle de Mac Helper.

## Casos de uso

- Asistente de voz en escritorio macOS: el modelo escolta el bucle completo de decisión (ruta, objetivo, verificación y salida) con ~0,2 s por decisión, lo que permite interacción conversacional sin latencia de red.
- Automatización de tareas repetitivas de interfaz: dictar «abre Ajustes y activa el modo oscuro» se traduce en pasos ordenados por la función `plan`, que luego ejecuta un orquestador local sobre Accessibility.
- Asistente con privacidad estricta: todo el procesamiento, incluida la visión local de iconos, ocurre en el Mac; ningún dato de pantalla ni de voz sale del dispositivo, lo que sirve para entornos con datos sensibles (sanidad, legal, finanzas).
- Control por voz accesible: usuarios con movilidad reducida pueden dictar acciones de teclado, scroll o apertura de apps, con verificación previa de seguridad (`Verify`) antes de cada clic irreversible.
- Investigación en agentes GUI on-device: los benchmarks retenidos y las suites anti-fuga lo convierten en una línea base reproducible para evaluar policy de clic sobre macOS con menos de 1 GB de RAM.
- Prototipado de asistentes de escritorio en Apple Silicon: el formato LiteRT-LM permite integrar el modelo en el runtime de Mac Helper sin dependencias de CUDA ni servicios externos, ideal para demos y validaciones rápidas.
- Defensa frente a prompt injection en pantalla: el paso de verificación con 53/54 (98,1 %) en la suite Must-Pass Security se adecúa a flujos donde la página contiene texto malicioso que intenta desviar las acciones del agente.

## Benchmarks y rendimiento

| Benchmark | Base original | v5 | v6 | v7 (este modelo) |
|---|---:|---:|---:|---:|
| Test 1 (741 casos) | 80,6 % | 97,3 % | 97,2 % | 97,2 % (720/741) |
| Test 2 (552 casos) | 74,8 % | 97,3 % | 97,8 % | 96,9 % (535/552) |
| Harder Test (`test4`, 520 casos) | 68,7 % | 93,3 % | 92,9 % | 96,3 % (501/520, +3,5 %) |
| Splitting Steps (`testplan`, 116 casos) | 37,9 % | 96,6 % | 99,1 % | 99,1 % (115/116) |
| Media de 4 suites retenidas | 65,5 % | 96,1 % | 96,75 % | 97,39 % |

Adicionalmente, con el runtime de Mac Helper: diagnóstico multidominio de 264 casos (12 dominios) 242/264 = 91,7 %, con 6 de 12 dominios al 100 % y 53/54 = 98,1 % en Must-Pass Security; página de práctica con 51 retos, 49/51 = 96,1 % con visión local bajo demanda (46/51 en modalidad solo texto); suite de seguridad, pantalla completa, hand-off y recuperación 24/24 = 100 %; huella en memoria de 473-548 MB de pico en Apple Silicon.

## Requisitos de hardware

- Memoria en inferencia: 473-548 MB de pico en Apple Silicon con el runtime de Mac Helper, incluso con la visión local de respaldo activada; siempre por debajo de 1 GB.
- Fichero en disco: `v7.litertlm` de 3,19 GB.
- Aceleración: Apple Neural Engine y CoreAI 4K mediante LiteRT-LM; orientado a Apple Silicon.
- GPU compatibles: no se documentan requisitos para GPUs de NVIDIA/AMD ni despliegue en servidores CUDA.
- Compatibilidad con GPU de consumo: se reposiciona como modelo para Mac con Neural Engine; no se informa de ejecución en RTX 4090 ni equivalentes.
- Opciones de despliegue: runtime nativo de Mac Helper sobre LiteRT-LM; no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,2 s por decisión según el autor; no se proporciona medida de tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos externos en la información disponible. La propia model card compara v7 con versiones anteriores del mismo ajuste (base original, v5 y v6), tal como se recoge en la tabla de benchmarks. No hay datos públicos para confrontarlo con otros agentes GUI on-device (por ejemplo, variantes de Gemma 4 E2B sin ajuste) en las mismas suites.

| Aspecto | v7 (este modelo) | Base original | v5 | v6 |
|---|---:|---:|---:|---:|
| Media 4 suites retenidas | 97,39 % | 65,5 % | 96,1 % | 96,75 % |
| `testplan` (116 casos) | 99,1 % | 37,9 % | 96,6 % | 99,1 % |
| Huella RAM | 473-548 MB | no disponible | no disponible | no disponible |
| Licencia | Gemma | Gemma | Gemma | Gemma |

## Limitaciones y advertencias

- Idioma: solo inglés declarado, lo que limita su uso en asistentes en castellano salvo peticiones traducidas previamente.
- Longitud de contexto no documentada: el bucle de decisión asume prompts cortos y un objetivo por turno; no se aconseja para contextos largos ni conversaciones prolongadas.
- Sin descargas ni likes registrados en el repositorio: el modelo no ha sido validado por la comunidad; exige verificación propia del SHA-256 antes de integrarlo.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a Gemma Terms of Use y a la política de usos prohibidos; hay que revisarlas antes de desplegar derivados.
- Riesgo de alucinación en targets GUI: aunque el bucle de verificación reduce errores, un elemento accesible mal identificado en pantalla puede derivar en clics erróneos; se recomienda mantener confirmación humana en acciones irreversibles.
- Dependencia de Apple Silicon y LiteRT-LM: no hay formatos alternativos (GGUF, safetensors estándar) para ejecutar fuera de Mac ni para reentrenar directamente.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda la distribución de los datasets GUI citados y del entrenamiento sintético.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bhanupsc/mac-helper-gemma-v7
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Datasets citados en el entrenamiento: `Writer/omniact`, `osunlp/Mind2Web`, `ServiceNow/ui-vision`, `OS-Copilot/OS-Atlas-data`, `xlangai/AgentNet`, `ckg/AndroidControlParsed-20k`, `HarrytheOrange/parsed_AndroidControl`, `X-LANCE/WebSRC_v1.0`, `xlangai/aguvis-stage1` (disponibles en Hugging Face)
