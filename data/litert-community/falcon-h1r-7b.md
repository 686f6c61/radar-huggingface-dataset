# litert-community/Falcon-H1R-7B

## Resumen

Falcon-H1R-7B en formato LiteRT-LM es la conversión on-device del modelo de razonamiento Falcon-H1R-7B de TII (Technology Innovation Institute), empaquetada por la comunidad `litert-community` para el runtime LiteRT-LM de Google. El modelo base es un decodificador causal con arquitectura híbrida Transformer + Mamba2 de 7.585.648.736 parámetros repartidos en 44 capas, entrenado con supervisión sobre trazas de razonamiento largas y posteriormente con RL (GRPO) para especializarlo en tareas de razonamiento.

El objetivo de esta conversión es ejecutar un modelo de 7B con capacidad de razonamiento en dispositivos de borde (portátiles con GPU, móviles de gama alta) sin depender de la nube. La conversión reduce el contexto respecto al modelo original (4.096 tokens frente a 256K) y ofrece tres artefactos: int8 (7,81 GB), int4 (4,69 GB) y una variante GPU int4 para LiteRT-LM 0.20.0 o superior (4,64 GB). Es relevante ahora porque demuestra que un modelo de razonamiento de 7B con modo think puede ejecutarse localmente con decodificación de ~40 tok/s en un Mac M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer + Mamba2 (atención GQA de 12 cabezas y 2 KV heads + rama Mamba2 de 24 cabezas y estado 256, en paralelo en cada capa) |
| Parametros totales | 7.585.648.736 (44 capas, hidden size 3072, vocabulario 130.048 con embeddings no atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K en el modelo base; 4.096 tokens en estos archivos LiteRT-LM |
| Tipos de cuantizacion | int8 dinámico por capa lineal + embedding int8 (archivo int8); int4 blockwise-32 en lineales + proyección de salida y embedding int8 (archivo int4); misma cuantización int4 con grafo GPU (archivo GPU). Conv y scan de Mamba en float; activaciones GPU declaradas en fp32 |
| Idiomas soportados | Inglés y multilingüe (sin listado completo en la información disponible) |
| Licencia | Falcon LLM License (términos en falconllm.tii.ae) |
| Formato de pesos | LiteRT-LM (`.litertlm`), derivado de safetensors del modelo base |

## Arquitectura y entrenamiento

Falcon-H1R-7B parte de Falcon-H1-7B-Base y mantiene su arquitectura híbrida: cada una de las 44 capas ejecuta en paralelo una rama de atención con grouped-query attention (12 cabezas de query, 2 KV heads) y una rama Mamba2 de selective-scan (24 cabezas, tamaño de estado 256) sobre la misma entrada. El vocabulario es de 130.048 tokens con embeddings no atados, tamaño oculto de 3072 y contexto nativo de 256K tokens.

El entrenamiento de especialización en razonamiento consistió en un cold-start con supervised fine-tuning sobre trazas de razonamiento largas, seguido de reinforcement learning con GRPO. El modelo abre espontáneamente un bloque de etiquetas think antes de responder, lo que el runtime LiteRT-LM separa como canal `thought`. TII recomienda temperatura 0,6 y top-p 0,95 con hasta 65.536 tokens nuevos.

La conversión LiteRT-LM aplica un parche de caché híbrida para tratar el estado de Mamba2, reempaqueta el tokenizador y reescribe la plantilla de chat. El archivo GPU usa los pesos int4 con un grafo nuevo para GPU de LiteRT-LM 0.20.0+.

## Capacidades

- Generación de texto con modo de razonamiento explícito: apertura autónoma de bloques think antes de la respuesta final.
- Etiquetas think declaradas como canal `thought`, lo que permite que el runtime separe razonamiento y respuesta y muestre el pensamiento en la CLI.
- Control del presupuesto de razonamiento mediante `--thinking-budget`. Si el presupuesto se agota, el razonamiento se corta a mitad de frase y la respuesta sale degradada (por ejemplo, 481 para 17 × 23 con un presupuesto de 64 tokens).
- Capacidad multilingüe: el modelo base se describe como inglés y multilingüe.
- Ejecución local en CPU y GPU de Mac y móviles de gama alta mediante LiteRT-LM.
- Aritmética y problemas de varios pasos mediante razonamiento extendido (verificado en GSM8K).

## Casos de uso

- Asistente conversacional local en portátil: con 4.096 tokens de contexto y decodificación de ~40 tok/s en GPU de Mac, el modelo puede gestionar conversaciones multi-turno privadas sin salida a red y con separación del razonamiento visible.
- Razonamiento aritmético y matemático en el dispositivo: el modo think con presupuesto configurable permite resolver problemas de varios pasos (verificado con GSM8K, 96-98) manteniendo la latencia controlada.
- Inferencia en móvil de gama alta: el archivo int4 (4,69 GB) es el candidato para Android de alta gama con LiteRT-LM, aunque en las pruebas con Galaxy S26 y Pixel 8a aparecieron bloqueos por motor GPU o límite de memoria.
- Aplicaciones sin conexión con requisitos de privacidad: la conversión permite razonar sobre datos sensibles locales (notas, documentos, historiales) sin enviarlos a un servidor.
- Integración en asistentes de borde con LiteRT-LM: la plantilla de chat reescrita y el canal `thought` permiten a la aplicación ocultar o visualizar el razonamiento según la interfaz.
- Evaluación y prototipado de modelos híbridos Mamba2 en hardware variado: los archivos int8 e int4 permiten medir rendimiento CPU/GPU y ajustar presupuesto de razonamiento antes de decidir despliegue.
- Como base para ajustes o destilación: el checkpoint base Falcon-H1R-7B está disponible en safetensors en separado (tiiuae/Falcon-H1R-7B) para quien necesite modificarlo antes de reempaquetar.

## Benchmarks y rendimiento

| Metrica | int8 | int4 | Referencia bf16 |
|---|---|---|---|
| GSM8K con presupuesto de 2.048 tokens (Mac M4 Max GPU) | 96 | 98 | 21/21 en las primeras 21 preguntas |
| Prefill 1.024 + decodificación 256 tokens, contexto 2.048 (Mac M4 Max, GPU int4) | — | 8,26 s | — |
| Prefill 1.024 + decodificación 256 tokens, contexto 2.048 (Mac M4 Max, GPU int8) | 8,95 s | — | — |
| Prefill 1.024 + decodificación 256 tokens, contexto 2.048 (Mac M4 Max, CPU int8) | 29,65 s | — | — |
| Prefill 1.024 + decodificación 256 tokens, contexto 2.048 (Mac M4 Max, CPU int4) | — | 37,72 s | — |
| Decodificación GPU (Mac M4 Max) | 35,9 tok/s | 39,7 tok/s | — |
| GPU file vs int4 en M5 Max (LiteRT-LM 0.21.0) | — | 1,37× más rápido | — |
| Tres turnos de conversación con GPU file (0.20.0 / 0.20.1 / 0.21.0) | — | 3 / 3 / 2 aciertos | — |

## Requisitos de hardware

- Archivo int4: 4,69 GB en disco; el archivo GPU ocupa 4,64 GB. Memoria de ejecución intermedia no documentada.
- Archivo int8: 7,81 GB en disco; sin caché de pesos, el benchmark alcanzó 49 GB de memoria en el Mac según la model card.
- GPU de Mac: recomendadas Apple Silicon M4 Max y M5 Max; el archivo GPU requiere LiteRT-LM 0.20.0+, y el int4 funciona en 0.19.x. El archivo int4 con LiteRT-LM 0.17.1 no se probó.
- CPU: los archivos int8 e int4 funcionan en CPU con LiteRT-LM 0.19.0+, aunque la decodificación es de 3-5 veces más lenta que en GPU.
- Móviles: en Galaxy S26 el archivo int4 GPU no llegó a construir el motor; en Pixel 8a el proceso se detuvo por el límite de memoria de la prueba. No se ejecutó en iOS (el miembro 0.6B de la familia es el que corre en iPhone).
- Opciones de despliegue: LiteRT-LM (CLI y librería) como único runtime soportado por estos artefactos; para vLLM, llama.cpp u Ollama habría que usar el modelo base `tiiuae/Falcon-H1R-7B` o reconvertir.
- Throughput medido: 39,7 tok/s en decodificación GPU int4 en M4 Max; prefill 1.024 tokens + 256 nuevos en 8,26 s en GPU int4 y 29,65 s en CPU int8.
- Límite de contexto operativo: 4.096 tokens en estos archivos, aunque el modelo base soporta 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / uso | Licencia | Notas |
|---|---|---|---|---|---|
| Falcon-H1R-7B (LiteRT-LM, este) | 7,59B | 4.096 (archivos) | LiteRT-LM on-device | Falcon LLM License | Razónamiento con think, híbrido Mamba2+Transformer |
| Falcon-H1R-7B (base TII) | 7,59B | 256K | safetensors, uso general | Falcon LLM License | Mismo modelo sin reempaquetar; disponible para servidor y frameworks estándar |
| Falcon-H1-Tiny-R-0.6B (LiteRT-LM) | 0,6B aprox. | no disponible | LiteRT-LM | Falcon LLM License | Miembro de la familia que corre en iPhone; menor capacidad de razonamiento |
| Falcon-H1-3B-Instruct (LiteRT-LM) | 3B aprox. | no disponible | LiteRT-LM | Falcon LLM License | Misma familia con parche de caché híbrida; orientado a instrucciones |

## Limitaciones y advertencias

- El contexto efectivo de estos artefactos LiteRT-LM es de 4.096 tokens, muy inferior a los 256K del modelo base; tareas que dependan de contexto largo no funcionarán.
- Comportamiento del presupuesto de razonamiento: si `--thinking-budget` se agota, la respuesta final puede ser incorrecta (verificado con 17 × 23 devolviendo 481 con presupuesto de 64 tokens).
- Problemas de runtime en LiteRT-LM: las versiones 0.19.0 a 0.20.2 conservan el pensamiento de la respuesta anterior dentro del estado Mamba, lo que degrada turnos posteriores; 0.21.0 corrige el estado pero obtuvo 2 aciertos en 3 turnos frente a 3 con 0.20.0 y 0.20.1.
- Rendimiento en móvil incierto: en las pruebas descritas, el archivo int4 GPU no compiló en Galaxy S26 y el proceso fue detenido por límite de memoria en Pixel 8a. No hay pruebas en iOS.
- Requisitos de memoria altos para int8: hasta 49 GB sin caché de pesos en el Mac, lo que descarta equipos con menos RAM.
- Licencia Falcon LLM License: es licencia "other", con términos específicos en falconllm.tii.ae; hay que revisar restricciones antes de uso comercial.
- El autor del empaquetado indica que los archivos modifican los originales de TII (pesos convertidos y cuantizados, tokenizador y plantilla de chat reescritos); la responsabilidad de los cambios es de litert-community.
- Riesgo de alucinación estándar en modelos de razonamiento generativos: no hay evaluación de seguridad, sesgos ni toxicidad en la información disponible.
- Idiomas: no se publica el listado completo de lenguas soportadas, lo que dificulta planificar despliegues en español u otras lenguas distintas del inglés.
- No se han publicado datos de benchmarks más allá de GSM8K en la model card; no hay MMLU, HumanEval ni comparaciones con modelos de referencia.

## Enlaces

- Modelo LiteRT-LM: https://huggingface.co/litert-community/Falcon-H1R-7B
- Modelo base TII: https://huggingface.co/tiiuae/Falcon-H1R-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Otros miembros de la familia ligados a LiteRT-LM: https://huggingface.co/litert-community/Falcon-H1-3B-Instruct y https://huggingface.co/litert-community/Falcon-H1-Tiny-R-0.6B
- Términos de licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
