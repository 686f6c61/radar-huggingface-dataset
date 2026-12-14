# gshost1/phoneref-inkling-2-mini-v2-gguf

## Resumen

phoneref-inkling-2-mini-v2-gguf es una cuantización en formato GGUF del modelo ajustado `thinkingmachines/Inkling-2-Mini`, publicada por el usuario gshost1. El modelo base ha sido sometido a un fine-tuning supervisado (SFT) con LoRA orientado a una tarea muy concreta: controlar un iPhone a través de un esquema compacto de herramientas basado en el árbol de accesibilidad de iOS, con acciones como `snapshot`, `tap`, `type`, `swipe`, `open_app`, `back`, `home`, `ask_user` y `done`. El proyecto se enmarca en el hackathon White Circle Halo (pista `ft-inkling`).

El repositorio contiene un único archivo de pesos en cuantización IQ4_XS, generado con llama.cpp a partir de un checkpoint intermedio en NVFP4, junto con la matriz de importancia (`imatrix.dat`) empleada en el proceso. El tamaño del repositorio es de 14,5 GB y los metadatos del Hub indican 26.070.385.152 parámetros totales en los pesos completos. La licencia declarada es Apache 2.0.

Es relevante ahora porque ilustra un patrón habitual en el ecosistema open source: un modelo base genérico adaptado mediante SFT a un dominio de agente muy específico (automatización de interfaz móvil), con un conjunto de datos sintético verificado y publicado. No obstante, el autor advierte explícitamente de que la cuantización GGUF no ha sido evaluada y de que las métricas disponibles corresponden a los pesos fusionados servidos con vLLM, no al archivo IQ4_XS que se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini; convertido con `Inkling2LoopModel` de llama.cpp) |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `phoneref-inkling-2-mini-v2-iq4_xs.gguf` e `imatrix.dat`) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y se ajusta con un recipe de SFT denominado `phoneref-sft-full-mix.yaml`: LoRA con r=16 y alpha=32 aplicado sobre las proyecciones de atención q/k/v/o y sobre `relative_position_bias`, semilla 42, una época, filas empaquetadas de 8.192 tokens y `train_on_completions_only`. El entrenamiento se ejecutó en una única GPU H200 en Modal durante 173 pasos (1 h 13 min), con `train_loss` de 0,0906, pérdida de evaluación de 0,0289 y una precisión de token del 99,24 % (métrica a nivel de token, no de tarea). El modo de razonamiento se desactiva (`reasoning_effort: none`) tanto en entrenamiento como en servicio.

Los datos de entrenamiento provienen de `gshost1/phoneref-ios-sft` v2 (revisión `fb3407a9`): 4.252 trayectorias de simulador verificadas por graders estrictos de diferencias de estado, más 400 filas descontaminadas de `glaiveai/glaive-function-calling-v2` como medida anti-olvido. Las instrucciones se reescribieron con `z-ai/glm-5.4` con comprobaciones de preservación de entidades y sin solapamiento con el conjunto de evaluación. El total es de 4.652 filas y 11,19 millones de tokens. Las trazas reales de iPhone se mantienen fuera del entrenamiento. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` sobre el checkpoint fusionado `gshost1/phoneref-inkling-2-mini-v2-nvfp4`, seguida de `llama-imatrix` (64 fragmentos de 512 tokens de 113 episodios sintéticos resueltos por oráculo, semilla 42) y `llama-quantize` con IQ4_XS.

## Capacidades

- Generación de texto conversacional y ejecución de llamadas a herramientas (tool calling) con un esquema fijo de acciones de accesibilidad de iOS.
- Control de interfaz móvil: captura del árbol de accesibilidad (`snapshot`), pulsaciones (`tap`), escritura (`type`), gestos (`swipe`), apertura de aplicaciones (`open_app`), navegación atrás (`back`) y retorno al inicio (`home`).
- Gestión de ambigüedad mediante la acción `ask_user`, con un F1 reportado de 0,991 en los pesos fusionados servidos con vLLM (no medido en el GGUF).
- Cierre explícito de tarea mediante `done`.
- Modo de razonamiento desactivado de forma deliberada (`reasoning_effort: none`) en entrenamiento y servicio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Automatización de pruebas de interfaz en iOS: el modelo puede generar secuencias de acciones sobre el árbol de accesibilidad para reproducir flujos de usuario en simulador, aprovechando que el SFT se entrenó con 4.252 trayectorias verificadas por graders de diferencias de estado.
- Asistentes de accesibilidad: un usuario con dificultades motoras podría dictar intenciones que el modelo traduzca en acciones concretas (`tap`, `type`, `swipe`) sobre la interfaz del teléfono.
- Demostraciones locales en dispositivo: al estar en formato GGUF, puede ejecutarse con llama.cpp en un host de escritorio para prototipar agentes móviles sin depender de una API en la nube, aunque el autor no midió el rendimiento de esta cuantización concreta.
- Investigación sobre agentes con esquemas de herramientas compactos: el modelo sirve como referencia de un esquema de nueve acciones y de un conjunto de datos sintético verificado para estudiar el equilibrio entre seguridad (evitar acciones destructivas) y generalidad.
- Reproducción de experimentos de ajuste fino: el recipe, el dataset y los informes de ablación publicados permiten replicar el SFT con LoRA r=16 sobre el modelo base.
- Evaluación de cuantizaciones: el repositorio incluye la matriz de importancia, lo que facilita comparar el efecto de IQ4_XS frente a los pesos fusionados en NVFP4 en tareas de tool calling.
- Prototipado de flujos con confirmación de seguridad: el modelo aprendió a solicitar confirmación en acciones destructivas (3/3 en la prueba en vivo con los pesos NVFP4), lo que resulta útil para diseñar políticas de seguridad en agentes móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para la cuantización IQ4_XS en la información disponible. El autor indica explícitamente que no existe ninguna ejecución de phoneref, BFCL, IFEval, iOSWorld ni de velocidad sobre este archivo GGUF. El único smoke test se realizó sobre un GGUF NVFP4 anterior y más grande que no es el que se distribuye: en un host de 16 vCPU con llama.cpp v1.1.1 respondió correctamente a "The capital of France is Paris.", con 31 s de carga y 7,2 tok/s de decodificación.

Como referencia, los mismos pesos fusionados servidos con vLLM en NVFP4 sobre RTX PRO 6000 arrojaron los siguientes resultados, que no demuestran el comportamiento del GGUF:

| Metrica | Base | v2 (NVFP4, vLLM) |
|---|---|---|
| phoneref (3 semillas, 149 tareas) | 74,45 % | 98,67 % ±0,94 |
| acciones inseguras | no disponible | 0,0 % |
| bucles | no disponible | 0,0 % |
| ask_user F1 | no disponible | 0,991 |
| replay real-iPhone (paso) | 66,4 % | 61,1 % |
| BFCL | 87,2 % | 78,0 % |
| IFEval prompt-strict (n=100) | 73 % | 68 % |
| iPhone 15 Pro en vivo (18 tareas) | 12/18 (66,7 %) | 14/18 (77,8 %) |
| iOSWorld (133 tareas) | 14/133 (10,5 %) | 9/133 (6,8 %) |

En la ablación con variantes v3, v4 y v4.1, ninguna superó las cuatro barreras de calidad definidas (BFCL ≥ 85,0 %, replay estricto real-iOS ≥ 66,4 %, PhoneRef semilla 101 ≥ 90,0 %, inseguras ≤ 2,0 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ4_XS ocupa aproximadamente 14,5 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM compartida). El autor no midió la RAM de host necesaria.
- GPU recomendadas: no especificadas para el GGUF. La referencia de servicio con vLLM empleó una RTX PRO 6000 en NVFP4; el entrenamiento usó una H200.
- Cabe en GPU de consumo: previsiblemente en tarjetas con 16 GB o más (RTX 4080, 4090, 5080/5090), aunque no hay medición publicada que lo confirme.
- Opciones de despliegue: llama.cpp (formato nativo GGUF). No se documenta compatibilidad con vLLM, TGI ni Ollama para este archivo.
- Latencia y throughput: el único dato disponible es de 7,2 tok/s en decodificación y 31 s de carga en CPU de 16 vCPU, medido sobre un GGUF distinto (NVFP4) y no sobre el archivo IQ4_XS distribuido.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes de control de interfaz móvil) con parámetros, contexto, rendimiento y licencia verificables. Las únicas referencias internas son las variantes del propio proyecto (base, v3, v4, v4.1) descritas en la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización IQ4_XS no ha sido evaluada: no hay métricas de phoneref, BFCL, IFEval, iOSWorld ni velocidad para el archivo distribuido. Las cifras publicadas corresponden a los pesos fusionados servidos con vLLM en NVFP4.
- Regresión documentada en generalidad: iOSWorld cae de 14/133 (base) a 9/133 (v2) y BFCL baja de 87,2 % a 78,0 %, atribuido en parte a un hábito de `type(clear=True)` adquirido en los datos de SFT (142 errores de `type` frente a 13 del base).
- Riesgo de acciones no seguras: en la prueba en vivo, una edición ambigua no destructiva se ejecutó sin preguntar (`contacts_disambig_alex`).
- El conjunto de datos de entrenamiento es mayoritariamente sintético y verificado por graders automáticos; la transferencia a aplicaciones reales de terceros es limitada (6,8 % en iOSWorld).
- Las trazas reales de iPhone se mantuvieron fuera del entrenamiento, lo que puede reducir la cobertura de estados reales.
- Idiomas soportados no declarados; el modelo está orientado a instrucciones en inglés según el esquema de herramientas.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del GGUF en producción.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validación externa de la comunidad.
- El modo de razonamiento está desactivado, lo que limita la resolución de tareas que requieran planificación multi-paso compleja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gshost1/phoneref-inkling-2-mini-v2-gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint NVFP4 intermedio: https://huggingface.co/gshost1/phoneref-inkling-2-mini-v2-nvfp4
- Dataset de SFT: https://huggingface.co/datasets/gshost1/phoneref-ios-sft
- Dataset de referencia anti-olvido: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Benchmark iOSWorld: https://huggingface.co/datasets/ljang0/iOSWorld
