# chadstthomas/CTRL-2B-ONNX

## Resumen

CTRL-2B-ONNX es la exportación a formato ONNX del modelo Expedient CTRL-2B, un modelo de lenguaje de 2.000 millones de parámetros orientado a generación de texto conversacional. Lo publica el usuario chadstthomas a partir del modelo base expedient-ai/CTRL-2B, que a su vez deriva de MiniCPM5-2B con un adaptador QLoRA de Expedient fusionado en los pesos. La exportación está pensada específicamente para su ejecución en el navegador mediante Transformers.js y WebGPU, con una cuantización q4f16 que reduce el grafo a 1,70 GB.

El interés de esta ficha radica en que empaqueta un modelo conversacional de tamano medio en un formato ejecutable en cliente (navegador) sin servidor, algo poco habitual en el ecosistema. El repositorio ocupa 3,4 GB e incluye el grafo ONNX cuantizado, el tokenizador y la plantilla de chat. La licencia es Apache 2.0, lo que facilita su integración en productos comerciales.

No se dispone de información sobre idiomas soportados ni de mediciones propias de precisión o rendimiento en navegador para esta exportación concreta; el autor remite a la evaluación del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de MiniCPM5-2B) con adaptador QLoRA fusionado |
| Parametros totales | 2.000 millones (aproximado, según nombre del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (MatMulNBits simétrico, block size 128, accuracy_level=4); exportado en FP16 y cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo model_q4f16_v2_q4f16.onnx), tokenizer.json, config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo base CTRL-2B se construye sobre MiniCPM5-2B, al que se le aplica un adaptador QLoRA de Expedient que queda fusionado en los pesos finales. La arquitectura es un transformer decoder-only de aproximadamente 2.000 millones de parámetros. La exportación ONNX se realizó en FP16 y posteriormente se cuantizó a q4f16 mediante MatMulNBits simétrico con block size de 128 y accuracy_level=4, un esquema típico para ejecución en WebGPU a través de Transformers.js.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del modelo base (enlazada desde la del export) describe un runtime que recupera fragmentos de una base de conocimiento y aplica una compuerta de confianza, lo que sugiere un diseño orientado a respuestas fundamentadas en contexto recuperado, aunque los detalles técnicos de ese mecanismo no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Integración con un runtime de recuperación de conocimiento y compuerta de confianza (según la evaluación del modelo base).
- Ejecución en navegador mediante Transformers.js y WebGPU, sin necesidad de servidor.
- Soporte de plantilla de chat propia incluida en tokenizer_config.json.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional en el navegador: el modelo puede cargarse como grafo ONNX de 1,70 GB y ejecutarse en WebGPU directamente en el cliente, sin backend, lo que permite ofrecer un chat privado donde los datos no salen del dispositivo.
- Demos interactivas sin infraestructura: adecuado para publicar demostraciones en Hugging Face Spaces o sitios estáticos donde el coste de servir inferencia en servidor sería prohibitivo.
- Atención al cliente con base de conocimiento local: el diseño del modelo base con recuperación de fragmentos y compuerta de confianza encaja en asistentes que responden a partir de una KB acotada y deben abstenerse cuando la confianza es baja.
- Prototipado rápido de aplicaciones LLM en frontend: al integrarse con Transformers.js, permite a desarrolladores web probar flujos conversacionales sin montar vLLM ni infraestructura GPU.
- Educación y experimentación: su tamano y licencia permisiva lo hacen útil para talleres y cursos sobre inferencia en cliente y cuantización ONNX.
- Aplicaciones con requisitos de privacidad: escenarios donde la normativa impide enviar texto del usuario a servidores externos y se prefiere cómputo local en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta exportación no tiene mediciones propias de precisión ni de rendimiento en navegador, y remite a la evaluación del modelo base expedient-ai/CTRL-2B.

## Requisitos de hardware

- El grafo ONNX cuantizado ocupa 1,70 GB; el repositorio completo, 3,4 GB.
- Al ejecutarse en WebGPU, requiere un navegador compatible (Chrome/Edge con WebGPU habilitado) y una GPU integrada o dedicada con soporte WebGPU.
- En GPU dedicada de escritorio (RTX 3060 o superior) el grafo cabe holgadamente en VRAM; en GPU integradas el rendimiento dependerá del ancho de banda de memoria compartida.
- Despliegue previsto: Transformers.js con backend WebGPU; no está pensado para vLLM, TGI ni llama.cpp (la demo del hermano 0.6B usa llama.cpp WASM, pero este export es ONNX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| CTRL-2B-ONNX (este) | ~2B | no disponible | ONNX q4f16 | Apache 2.0 | Sí (Transformers.js + WebGPU) |
| expedient-ai/CTRL-2B | ~2B | no disponible | safetensors (base) | Apache 2.0 | No (requiere servidor) |
| CTRL-0.6B (hermano) | ~0,6B | no disponible | varios | no disponible | Sí (llama.cpp WASM) |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay mediciones publicadas de precisión ni de latencia para esta exportación concreta; el rendimiento real en navegador debe validarse por el usuario.
- La cuantización q4f16 puede degradar la calidad respecto al modelo base en FP16/BF16, especialmente en tareas de razonamiento o generación de código.
- Riesgo de alucinación inherente a un modelo de 2B; la compuerta de confianza del runtime del modelo base mitiga parcialmente este problema, pero no lo elimina.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Longitud de contexto no especificada, lo que dificulta planificar aplicaciones con conversaciones largas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base MiniCPM5-2B por si impusieran restricciones adicionales.
- El rendimiento en WebGPU depende del navegador, drivers y GPU del usuario final; la experiencia puede variar mucho entre dispositivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chadstthomas/CTRL-2B-ONNX
- Modelo base: https://huggingface.co/expedient-ai/CTRL-2B
- Evaluación del modelo base: https://huggingface.co/expedient-ai/CTRL-2B#measured-results
- Export ONNX del autor original: https://huggingface.co/expedient-ai/CTRL-2B-ONNX
- Grafo ONNX q4f16: https://huggingface.co/expedient-ai/CTRL-2B-ONNX/resolve/main/onnx/model_q4f16_v2_q4f16.onnx?download=true
- Model card interactiva: https://huggingface.co/spaces/expedient-ai/ctrl-2b-info
- Demo en navegador del hermano 0.6B: https://huggingface.co/spaces/expedient-ai/ctrl-0.6b-demo
