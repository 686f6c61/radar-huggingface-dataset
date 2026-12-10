# hutubros-lab/Inkling-2-Mini-XDNA2

## Resumen

Inkling-2-Mini-XDNA2 es un checkpoint precompilado y empaquetado del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con capas en bucle (loop), adaptado especificamente para ejecutarse sobre la NPU XDNA2 de los procesadores AMD Ryzen AI (arquitectura Strix Point) mediante el motor de inferencia TriHelix v1.0.0. Lo publica el usuario hutubros-lab y deriva de una cadena de ajustes: parte de thinkingmachines/Inkling-2-Mini y del afinado incoai/Inkling-2-Mini-DFlash2, que anade un modelo borrador especulativo.

El modelo resuelve un problema de despliegue concreto: permitir inferencia local de un MoE de gran tamano (128 expertos por capa, vocabulario de 200K) en hardware de consumo AMD sin necesidad de reempaquetar pesos. Emplea 24 capas fisicas reutilizadas tres veces (48 visitas) para aumentar la profundidad de razonamiento sin triplicar el uso de memoria, y combina cuantizacion INT4 para los expertos enrutados con Q8/BF16 para la atencion densa.

Es relevante ahora porque demuestra un flujo de cuantizacion y despliegue especifico para NPU (no GPU) con decodificacion especulativa integrada, alcanzando velocidades de decodificacion de 11-14 tokens por segundo en un Ryzen AI 9 HX 370. La licencia es Apache 2.0 y el repositorio ocupa 19,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (24 capas fisicas, 48 visitas) |
| Parametros totales | no disponible (128 expertos por capa, H=2304, vocab=200K) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IRON INT4 (expertos enrutados, WHT-128), Planar Q8_BF16 (atencion densa, controles de bucle, capas 20..23, cabecera LM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .xdna v2 (checkpoint empaquetado para TriHelix), con SHA256SUMS.txt |
| Tamano del repositorio | 19,6 GB (checkpoint principal 17,80 GB; borrador DFlash2 504 MB) |
| Hardware objetivo | AMD NPU XDNA2 (Ryzen AI, Strix Point) |
| Motor de inferencia | TriHelix v1.0.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos por capa y dimension oculta H=2304, con un vocabulario de 200.000 tokens. La innovacion estructural principal es el bucle de capas: dispone de 24 capas fisicas que se recorren tres veces, produciendo 48 visitas efectivas y, por tanto, mayor profundidad de razonamiento sin multiplicar el consumo de memoria. El checkpoint empaquetado aplica cuantizacion IRON INT4 con transformada WHT-128 a los expertos enrutados y Planar Q8_BF16 a la atencion densa, los controles de bucle y la cabecera LM.

Sobre el modelo base se aplica el afinado incoai/Inkling-2-Mini-DFlash2, que incorpora un borrador especulativo (DFlash2) de 504 MB. Este borrador propone de 1 a 3 tokens por delante que el modelo principal verifica en una sola pasada, manteniendo paridad codiciosa bit a bit con la generacion autorregresiva pura. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autorregresiva con decodificacion especulativa opcional (DFlash2).
- Razonamiento profundo gracias a las 48 visitas efectivas de las capas en bucle.
- Generacion de codigo (el autor reporta mayor velocidad en modo code con decodificacion especulativa).
- Razonamiento matematico (modo math con ventana W=3 en la verificacion especulativa).
- Ejecucion local en NPU AMD XDNA2 sin dependencia de GPU ni Python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar codigo sobre una NPU integrada en un portatil Ryzen AI, con 14,15 tok/s en modo code y sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Razonamiento matematico asistido: con el modo math (W=3) y 14,11 tok/s, sirve para resolver problemas paso a paso en un equipo de sobremesa o portatil sin GPU dedicada.
- Prototipado de agentes en el borde: el bucle de 48 visitas aporta profundidad de razonamiento que permite encadenar pasos intermedios en un dispositivo de consumo, aunque el soporte explicito de tool calling no esta documentado.
- Generacion de texto y redaccion asistida: con 12,03 tok/s en prosa, es viable para borradores, resumenes y reescritura en aplicaciones de escritorio que corran sobre Ryzen AI.
- Despliegue en entornos sin GPU: al ejecutarse sobre XDNA2, permite inferencia de un MoE grande en equipos donde no hay A100, H100 ni RTX, reduciendo coste de infraestructura.
- Evaluacion e investigacion de cuantizacion en NPU: el checkpoint y sus metricas de paridad (Top-1 97,65%, Top-5 100%) sirven como referencia para estudiar el impacto de INT4/Q8 en calidad frente al modelo original.
- Integracion en pipelines de CI/CD para pruebas de modelos: el arranque con dos comandos y la carga por mmap de 0,09 s facilitan ciclos de prueba rapidos en maquinas de desarrollo AMD.

## Benchmarks y rendimiento

Metricas de calidad reportadas por el autor sobre eval-kl-inkling2 (597 predicciones):

| Metrica | Valor |
|---|---|
| Mean KL | 0,006067 nats |
| Median KL | 0,001255 |
| P95 KL | 0,025174 |
| Perplejidad referencia | 3,9766 |
| Perplejidad candidato | 3,9870 |
| Top-1 | 97,65% |
| Top-5 | 100,00% |

Rendimiento en Ryzen AI 9 HX 370 (Zen 5 AVX-512 VNNI, TRIHELIX_THREADS=8):

| Modo | Velocidad |
|---|---|
| AR puro B=1 (DFLASH=0) | 11,51 tok/s (prefill 1,94 s, carga mmap 0,09 s) |
| Especulativo DFlash2, prosa (auto) | 12,03 tok/s |
| Especulativo DFlash2, codigo (auto) | 14,15 tok/s |
| Especulativo DFlash2, matematicas (W=3) | 14,11 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 (Ryzen AI, arquitectura Strix Point); probado en Ryzen AI 9 HX 370.
- Memoria: el checkpoint principal ocupa 17,80 GB en disco; se recomienda al menos 20 GB de RAM disponible para la carga por mmap, aunque no se especifica el consumo exacto en ejecucion.
- No requiere GPU dedicada; el diseno esta orientado a la NPU integrada.
- Despliegue mediante TriHelix v1.0.0 (repositorio Mikehutu/trihelix), con scripts start.ps1 (Windows) o start.sh (WSL2).
- Configuracion de hilos mediante TRIHELIX_THREADS (8 en las pruebas reportadas).
- Decodificacion especulativa opcional mediante DFLASH=1 y ventana W.
- Latencia y throughput: prefill de 1,94 s y 11-14 tok/s de decodificacion segun modo.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (el formato .xdna es especifico de TriHelix).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base thinkingmachines/Inkling-2-Mini y el afinado incoai/Inkling-2-Mini-DFlash2 son las referencias directas, pero no se aportan sus especificaciones completas (parametros totales, contexto, benchmarks estandar) para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-XDNA2 | no disponible | no disponible | Apache 2.0 | .xdna v2 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dirigido exclusivamente a NPU AMD XDNA2 (Strix Point); no es portable a GPU NVIDIA ni a otras NPU sin reempaquetado.
- El formato .xdna v2 es propietario de TriHelix; no es compatible con ecosistemas estandar como GGUF, safetensors o vLLM.
- Las metricas de calidad y velocidad proceden del autor y de un unico dispositivo (Ryzen AI 9 HX 370); no hay validacion independiente.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- No se especifica el contexto maximo soportado, lo que impide planificar aplicaciones de contexto largo.
- La cuantizacion INT4 en expertos puede degradar la calidad frente al modelo original; el autor reporta Top-1 del 97,65%, pero no hay comparacion con el modelo sin cuantizar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/hutubros-lab/Inkling-2-Mini-XDNA2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Afinado DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor TriHelix: https://github.com/Mikehutu/trihelix
- Repositorio de despliegue: https://github.com/Mikehutu/Inkling-2-Mini-XDNA2-Ryzen-AI-HX370
