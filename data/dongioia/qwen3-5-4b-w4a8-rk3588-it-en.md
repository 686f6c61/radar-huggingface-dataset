# dongioia/Qwen3.5-4B-W4A8-RK3588-IT-EN

## Resumen
Qwen3.5-4B-W4A8-RK3588-IT-EN es una cuantización post-entrenamiento W4A8 (pesos de 4 bits, activaciones de 8 bits) del modelo Qwen3.5 4B de Alibaba Cloud, publicada por el usuario dongioia. Su objetivo es ejecutar el modelo en la NPU del SoC Rockchip RK3588 (probado en una placa ROCK 5B+) mediante el driver abierto Rocket y el motor de inferencia del repositorio dongioia/rk3588-npu. Parte del checkpoint W4A8 de happyme531, calibrado para chino, inglés y matemáticas, y recalibra 197 matrices de pesos de 4 bits con texto en italiano, inglés y comandos de shell.

La aportación principal es la recalibración para italiano e inglés, manteniendo intactas las 52 matrices de 8 bits, la torre de visión, el bloque MTP, el tokenizador y el formato de archivo. En una batería de 89 preguntas en placa con decodificación greedy, las respuestas correctas pasan de 53 a 61 (29 en italiano, 32 en inglés y 16 en comandos de shell), con una divergencia KL frente al modelo Q8_0 que baja de 0,0964 a 0,0493, sin cambios en la velocidad (19,9 s para 512 tokens de entrada y 129 de salida).

Es relevante porque demuestra cuantización de un modelo de 4B orientada a hardware específico de borde (NPU RK3588), con formato compressed-tensors safetensors compatible con el motor Rocket, un nicho poco cubierto frente a los formatos GGUF/RKLLM habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), cuantización W4A8 con rotación y anchos de bit mixtos; incluye torre de visión y bloque MTP |
| Parametros totales | 4B (modelo base Qwen3.5 4B); recuento exacto no disponible |
| Parametros activos | No disponible (no consta como MoE) |
| Longitud de contexto | 4.096 tokens en el servicio de referencia (límite del motor, no necesariamente del modelo) |
| Tipos de cuantizacion | W4A8: pesos de 4 bits y activaciones de 8 bits; 197 matrices a 4 bits y 52 matrices a 8 bits; escalas por fila |
| Idiomas soportados | Italiano e inglés (calibrado y probado); el modelo base soporta más idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | compressed-tensors safetensors (no RKLLM); incluye `tune-cache/` con planes de ejecución para estos pesos |

## Arquitectura y entrenamiento
El modelo es una cuantización post-entrenamiento del Qwen3.5 4B (transformer, con torre de visión y bloque MTP en el checkpoint original) en formato W4A8 de happyme531, que aplica rotación y anchos de bit mixtos: 197 matrices de pesos a 4 bits y 52 a 8 bits. La cuantización preserva los tamaños de tile que espera el motor Rocket, de modo que el rendimiento no cambia respecto al checkpoint de partida.

El proceso de recalibración, documentado y con scripts públicos en el repositorio, consta de tres pasos: generación de 1.053 prompts en italiano e inglés con Qwen3.5 4B en Q8_0 (GGUF de Unsloth), recálculo de los nuevos códigos de 4 bits mediante GPTQ con una restricción que mantiene los tamaños de tile del motor, y entrenamiento de una escala por fila para que el modelo cuantizado imite las probabilidades del siguiente token del modelo Q8_0, incluyendo activaciones de 8 bits. No se recalibró con chino ni se modificaron las matrices de 8 bits, la torre de visión, el bloque MTP ni el tokenizador.

## Capacidades
- Generación de texto y conversación multi-turno en italiano e inglés.
- Razonamiento y resolución de preguntas generales (evaluado con 89 preguntas propias).
- Generación de comandos de shell (31 de las 89 preguntas de la evaluación; 16 correctas con estos pesos).
- Soporte de tool calls, según indica el conjunto de prompts de calibración.
- Capacidad de visión presente en el checkpoint original (torre de visión sin modificar), aunque el autor declara que solo ha probado texto con el motor Rocket.
- Bloque MTP (multi-token prediction) heredado del checkpoint base, sin modificar.
- No consta soporte de audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Asistente de chat en italiano o inglés sobre placa RK3588: el servicio de referencia gestiona una petición a la vez con 4.096 tokens de contexto, adecuado para consultas puntuales o soporte técnico en un dispositivo embebido.
- Generación de comandos de shell en un dispositivo de borde: el modelo está calibrado con texto de comandos de shell, por lo que puede proponer comandos a partir de lenguaje natural (con revisión manual obligatoria).
- Automatización local sin nube: al ejecutarse en la NPU del RK3588 con el driver abierto Rocket, permite despliegues offline en placas con 24 GB de memoria (caso ROCK 5B+).
- Integración con tool calling en flujos de automatización doméstica o industrial: el conjunto de calibración incluye llamadas a herramientas, lo que permite encadenar funciones locales mediante prompts estructurados.
- Evaluación de pipelines de cuantización: el modelo sirve como referencia reproducible para estudiar el impacto de recalibrar matrices de 4 bits frente a mantener el checkpoint original (comparativa con KL y examen de 168 preguntas).
- Prototipado de aplicaciones conversacionales en una placa dedicada: el punto de entrada `service/rocket_session.py` permite servir conversaciones desde un servicio local con el motor `open_rknpu2_lm_infer`.

## Benchmarks y rendimiento

Comparativa en placa (89 preguntas, italiano e inglés, decodificación greedy, veredicto leído dos veces):

| Respuestas correctas | happyme531 W4A8 | Estos pesos |
|---|---:|---:|
| Total (89) | 53 | 61 |
| Italiano (43) | 28 | 29 |
| Inglés (46) | 25 | 32 |
| Comandos de shell (31) | 11 | 16 |
| Resto (58) | 42 | 45 |

| Metrica | happyme531 W4A8 | Estos pesos |
|---|---:|---:|
| Divergencia KL frente a Q8_0 (tareas fuera de calibración) | 0,0964 | 0,0493 |
| 512 tokens de entrada, 129 de salida (segundos) | 19,9 | 19,9 |

Simulación en PyTorch (4 respuestas por pregunta, 168 preguntas): Qwen3.5 4B Q8_0 respondió 63,1 % correctamente; estos pesos, 60,6 %; happyme531 W4A8, 58,5 %. No se publican MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- NPU del RK3588 (probado en ROCK 5B+ con 24 GB de memoria); el motor de referencia habla directamente con la NPU mediante el driver Rocket.
- Kernel Linux parcheado 7,4-rc4 y dispositivo con el display desactivado en el device tree de prueba.
- Memoria: el repositorio ocupa 4,7 GB; requisito de VRAM/RAM concreto para inferencia no disponible, aunque el tamaño de la placa de prueba es 24 GB.
- No cabe en GPU consumer convencional (RTX 4090, etc.): el formato compressed-tensors con tiles del motor Rocket está pensado para la NPU RK3588, no para CUDA.
- Opciones de despliegue: `service/rocket_session.py` con `engine/build/target/release/open_rknpu2_lm_infer` y el directorio `tune-cache/` del modelo; no se ha probado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 19,9 s para 512 tokens de entrada y 129 de salida, con decodificación greedy y una petición cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dongioia/Qwen3.5-4B-W4A8-RK3588-IT-EN | 4B (cuantizado W4A8) | 4.096 tokens en el servicio | Apache-2.0 | HF + motor Rocket engithub |
| happyme531/Qwen3.5-4B-W4A8-Mixed-QQQ-Rot-RK3588 | 4B (cuantizado W4A8) | No disponible | Apache-2.0 | HF |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache-2.0 | HF |
| unsloth/Qwen3.5-4B-GGUF (Q8_0 de referencia) | 4B (8 bits) | No disponible | Apache-2.0 | HF |

El modelo recalibrado obtiene 61/89 frente a 53/89 del checkpoint de happyme531 y reduce la KL a la mitad; la referencia Q8_0 en simulación obtiene 63,1 % frente al 60,6 % de estos pesos.

## Limitaciones y advertencias
- Solo se ha probado en una placa (ROCK 5B+, 24 GB) con kernel parcheado 7.4-rc4; no hay garantía en otro hardware.
- El servicio tiene 4.096 tokens de contexto y atiende una petición por turno: no sirve para cargas concurrentes.
- Un modelo de 4B a 4 bits comete errores; el autor recomienda revisar los comandos de shell antes de ejecutarlos.
- Sin soporte/buen rendimiento en chino: no se calibró ni se probó con chino; para ese idioma se recomienda el checkpoint de happyme531.
- No es un archivo RKLLM; el formato es compressed-tensors safetensors y requiere el motor y el `tune-cache/` específicos de estos pesos (los planes de otros pesos no funcionan).
- La mejora de 53 a 61 respuestas correctas se describe como probable pero no demostrada (una distribución así ocurre por azar en torno a una de cada diez veces); en italiano no se aprecia mejora.
- Riesgo de alucinación propio de un modelo pequeño y cuantizado; no se reportan sesgos específicos.
- Los archivos en `base-checkpoint/` describen el checkpoint de partida, no estos pesos; sus enlaces relativos apuntan al repositorio original.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y las atribuciones a Qwen, happyme531 y Unsloth.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dongioia/Qwen3.5-4B-W4A8-RK3588-IT-EN
- Modelo base cuantizado: https://huggingface.co/happyme531/Qwen3.5-4B-W4A8-Mixed-QQQ-Rot-RK3588 (revisión `1c568f0f49451e950ee31c1f04b39e9d0c2957d5`)
- Modelo original Qwen3.5 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF Q8_0 de referencia: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Motor y scripts: https://github.com/dongioia/rk3588-npu
- Resultados detallados: https://github.com/dongioia/rk3588-npu/blob/main/results/quality-it-en.md
- Scripts de conversión W4A8: https://github.com/dongioia/rk3588-npu/tree/main/conversion/w4a8
