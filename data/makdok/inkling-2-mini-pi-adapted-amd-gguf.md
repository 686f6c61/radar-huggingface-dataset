# Makdok/Inkling-2-Mini-pi-adapted-AMD-GGUF

## Resumen

Inkling 2 Mini pi-adapted AMD GGUF es una cuantización de 4 bits (clase UD-Q4_K_M, ~5,0 bits por peso) del modelo Inkling 2 Mini con un adaptador LoRA fusionado, empaquetada específicamente para su uso con una versión parcheada de llama.cpp optimizada para GPU AMD RDNA3 bajo ROCm/HIP. El modelo base es una arquitectura MoE de 26.070 millones de parámetros totales, publicada por el usuario Makdok a partir del modelo `harness-hub/Inkling-2-Mini-pi-adapted`.

El adaptador fusionado es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atención (q, k, v, output) del modelo de lenguaje, entrenado con aprendizaje por refuerzo para el agente de programación pi en esfuerzo de razonamiento alto. Según el autor del adaptador, mantiene la precisión del modelo base con un presupuesto de tiempo amplio, pero reduce entre un 22 y un 33 % las llamadas a herramientas y alrededor de un 40 % los tokens de salida en las tareas que ambos resuelven.

La relevancia de este archivo es práctica: el GGUF oficial fusionado del adaptador es un Q8_0 de 27,8 GB que no cabe en una GPU de 24 GB, mientras que esta versión de 16,4 GB sí cabe y mantiene el adaptador, ejecutándose a la misma velocidad y con el mismo consumo de memoria que el archivo del que deriva. Está pensado para un único modelo de GPU, la Radeon RX 7900 XTX, con decodificación especulativa mediante el drafter DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); transformer con proyecciones de atención q/k/v/o en 24 bloques y expertos cuantizados |
| Parametros totales | 26.070.390.272 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens medidos; la engine permite configurar entre 131.072 y 262.144 tokens según la model card del archivo base |
| Tipos de cuantizacion | UD-Q4_K_M (~5,0 bits por peso); internamente NVFP4 y Q5_K/Q8_0 para expertos, Q6_K para la cabeza de salida, BF16 para compuertas de bucle y tensores pequeños, Q8_0 para las 96 proyecciones de atención |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 16.441.748.832 bytes) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos (MoE) con 26.070 millones de parámetros totales, distribuidos en 24 bloques (`blk.0` a `blk.23`). Cada bloque contiene proyecciones de atención `attn_q`, `attn_k`, `attn_v` y `attn_output`, además de expertos cuantizados en NVFP4 y Q5_K/Q8_0, una cabeza de salida en Q6_K y compuertas de bucle en BF16. El adaptador pi-adapted es un LoRA de rango 32 y alpha 64 aplicado exclusivamente sobre las 96 proyecciones de atención del modelo de lenguaje, entrenado con aprendizaje por refuerzo para el agente de programación pi en esfuerzo de razonamiento alto.

La innovación técnica de este archivo concreto reside en el método de fusión: los 96 tensores de atención se copiaron byte a byte desde el GGUF Q8_0 oficial fusionado del adaptador (`Inkling-2-Mini-pi-adapted-Q8_0.gguf`), donde el LoRA se fusionó en los pesos BF16 antes de la cuantización. El autor documenta que fusionar el LoRA directamente sobre pesos ya cuantizados en Q8_0 no funciona: solo sobrevive un 5 % de la actualización (0,03 a 0,24 por tensor), porque los valores base descansan exactamente sobre la rejilla de cuantización y la actualización es menor que medio paso. La proyección de (fusionado − base) sobre delta es de 0,72 de media (rango 0,66 a 0,85), donde 1,0 sería la actualización completa; el resto se pierde en el redondeo Q8_0. La engine empleada es la rama `inkling2-amd` del repositorio `llama.cpp-inkling2-amd`, con rutas rápidas para RDNA3 bajo ROCm/HIP.

## Capacidades

- Generación de texto conversacional y razonamiento en modo de esfuerzo alto, heredado del entrenamiento RL del adaptador.
- Uso como agente de programación: el adaptador está entrenado específicamente para el agente pi, con reducción de llamadas a herramientas y de tokens de salida.
- Soporte de tool calling y function calling, implícito en su uso como agente de codificación.
- Razonamiento multi-paso orientado a tareas de agente.
- Decodificación especulativa mediante el drafter DSpark (`dspark-Inkling-2-Mini-Q8_0_Old.gguf`), que acelera la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agente de codificación autónomo: el adaptador está entrenado con RL para el agente pi en esfuerzo alto, de modo que el modelo puede ejecutar tareas de edición y refactorización multi-paso con menos llamadas a herramientas (22-33 % menos) y menos tokens de salida (~40 % menos), lo que reduce coste y latencia en pipelines de CI/CD.
- Asistente de programación en estación de trabajo con GPU de consumo: al caber en 24 GB de VRAM con cuantización Q4_K_M, permite desplegar un agente de código local en una Radeon RX 7900 XTX sin depender de servicios en la nube.
- Procesamiento de repositorios con contexto largo: con 65.536 tokens medidos y configuración posible hasta 131.072-262.144 tokens, puede ingerir archivos completos o varios módulos de un proyecto en una sola pasada para tareas de revisión y análisis.
- Automatización de tareas de agente con tool calling: su entrenamiento orientado a agentes lo hace adecuado para orquestar llamadas a APIs y herramientas en flujos de trabajo multi-paso.
- Servidor de inferencia local para equipos con hardware AMD: la engine parcheada con rutas ROCm/HIP para RDNA3 ofrece lecturas de prompt a 3.036 tok/s y escritura a 108-112 tok/s, suficiente para uso interactivo en un servidor de un solo nodo.
- Evaluación comparativa de adaptadores LoRA: el archivo sirve como referencia reproducible para medir el efecto de un adaptador RL sobre un modelo MoE cuantizado, ya que el autor documenta el proceso de fusión y verificación byte a byte.
- Prototipado de agentes conversacionales con contexto largo: la ventana de 65.536 tokens y el modo conversacional permiten mantener diálogos multi-turno extensos con historial completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones del adaptador se midieron con vLLM sobre el modelo base sin cuantizar, y que ni este archivo ni el GGUF oficial se han ejecutado sobre esos benchmarks.

Los únicos datos de rendimiento medidos son de velocidad, en una Radeon RX 7900 XTX (24 GB) el 2026-11-30, con contexto de 65.536 tokens y el drafter DSpark:

| Metrica | Este archivo (con adaptador) | Archivo sin adaptador |
|---|---|---|
| Lectura de prompt (52.710 tokens) | 3.036 tok/s | 3.048-3.050 tok/s |
| Escritura de respuesta | 108-112 tok/s | 110-111 tok/s |
| VRAM pico del servidor | 19,05 GB dedicada + 0,25 GB compartida | mismo pico |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,05 GB dedicados + 0,25 GB compartidos medidos en el servidor con contexto de 65.536 tokens; el archivo pesa 16,4 GB.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB) es el único modelo medido; la engine parcheada ofrece rutas rápidas para AMD RDNA3 bajo ROCm/HIP.
- En otras GPU el archivo funciona a la velocidad de la engine estándar de llama.cpp, sin las optimizaciones RDNA3.
- Cabe en GPU de consumo de 24 GB; no se documenta su comportamiento en GPU con menos VRAM.
- Opciones de despliegue: llama.cpp en la rama `inkling2-amd` de `llama.cpp-inkling2-amd`; decodificación especulativa con el drafter DSpark de `unsloth/Inkling-2-Mini-GGUF`.
- Latencia y throughput: 3.036 tok/s de lectura de prompt y 108-112 tok/s de escritura en la RX 7900 XTX con 65.536 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-AMD-GGUF (este) | 26,07 mil millones | 65.536 medidos; hasta 131.072-262.144 configurable | UD-Q4_K_M (~5,0 bpw), 16,4 GB | Apache 2.0 | GGUF para llama.cpp parcheado en AMD |
| Inkling-2-Mini-pi-adapted-Q8_0 (oficial fusionado) | 26,07 mil millones | no disponible | Q8_0, 27,8 GB | Apache 2.0 | GGUF; no cabe en 24 GB |
| Inkling-2-Mini-AMD-GGUF (sin adaptador) | 26,07 mil millones | hasta 131.072-262.144 configurable | UD-Q4_K_M, 16,4 GB | Apache 2.0 | GGUF para llama.cpp parcheado en AMD |
| Inkling-2-Mini-GGUF (mainline, ggml-org) | 26,07 mil millones | no disponible | Q8_0 | no disponible | GGUF para llama.cpp estándar |

## Limitaciones y advertencias

- El adaptador solo modifica las 96 proyecciones de atención; el resto de pesos y metadatos son idénticos byte a byte al archivo base sin adaptador.
- La actualización del adaptador es pequeña (~0,15 % de la norma de cada matriz de pesos) y parte se pierde en el redondeo Q8_0: la proyección media sobre delta es 0,72, no 1,0.
- No se han ejecutado benchmarks de calidad sobre este archivo ni sobre el GGUF oficial; las cifras de precisión del adaptador provienen de vLLM sobre el modelo base sin cuantizar.
- Las mediciones de velocidad corresponden a un único modelo de GPU (RX 7900 XTX) y a una fecha concreta; en otras GPU la engine funciona sin las rutas rápidas RDNA3.
- Requiere una versión parcheada de llama.cpp (rama `inkling2-amd`); no es compatible con la engine estándar para obtener el rendimiento documentado.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador tienen sus propias condiciones que conviene verificar en sus repositorios.
- El autor advierte que fusionar el LoRA directamente sobre pesos ya cuantizados en Q8_0 no funciona; cualquier reproducción debe hacer la fusión antes de la cuantización.

## Enlaces

- Hugging Face (este archivo): https://huggingface.co/Makdok/Inkling-2-Mini-pi-adapted-AMD-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- GGUF oficial fusionado del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- GGUF AMD sin adaptador: https://huggingface.co/Makdok/Inkling-2-Mini-AMD-GGUF
- GGUF mainline: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Drafter DSpark: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Engine parcheada: https://github.com/Makdok/llama.cpp-inkling2-amd
- Agente pi: https://github.com/earendil-works/pi
