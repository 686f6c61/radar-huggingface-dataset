# albralemam/akkah-bonsai-4b

## Resumen

AKKAH Baloot assistant es un modelo de chat orientado a dispositivo (on-device) desarrollado por el usuario albralemam para la aplicación de Baloot «إكة» (AKKAH). No se trata de un modelo entrenado desde cero, sino de un LoRA (r64, cuantizado en q8_0) sobre el modelo base Ternary-Bonsai-2-4B de PrismML, que a su vez es una compilación ternaria de Qwen3.5-4B del equipo Qwen (Alibaba Cloud). El adaptador se distribuye junto al modelo base en formato GGUF y se ejecuta con llama.cpp.

El modelo resuelve un problema muy acotado: responder preguntas sobre las reglas del Baloot saudí (el reglamento de la aplicación y las reglas de las partidas reales en majlis) y sobre la propia aplicación AKKAH, en árabe saudí e inglés. Su relevancia radica en que ilustra el patrón de adaptación de un modelo pequeño cuantizado de forma agresiva (ternaria, Q2_0) mediante LoRA para un dominio vertical concreto y despliegue local.

El repositorio ocupa 1,3 GB y contiene dos ficheros: el modelo base sin modificar y el adaptador LoRA. El número de parámetros reportado en safetensors (84.934.656) no coincide con el tamaño nominal del modelo base (4B), por lo que debe interpretarse con cautela y probablemente corresponde solo a una parte del adaptador o a un recuento parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con pesos ternarios (Ternary-Bonsai-2-4B); adaptador LoRA r64 |
| Parametros totales | 4B nominales en el modelo base; 84.934.656 reportados en safetensors (dato inconsistente, ver limitaciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_0 (modelo base ternario) y q8_0 (adaptador LoRA) |
| Idiomas soportados | ar (árabe saudí), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ternary-Bonsai-2-4B es una versión ternaria de Qwen3.5-4B, es decir, un transformer de 4B parámetros con pesos cuantizados a valores ternarios y empaquetados en GGUF Q2_0 para reducir el espacio en disco y permitir inferencia en dispositivo. Sobre él se aplica un adaptador LoRA de rango 64, cuantizado en q8_0, que se carga de forma separada en llama.cpp mediante el flag `--lora`.

El adaptador se entrenó con el reglamento de la aplicación AKKAH y con reglas de Baloot del mundo real (majlis), en árabe saudí e inglés. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que el adaptador solo responde preguntas sobre Baloot y la aplicación AKKAH, lo que sugiere un ajuste muy especializado y de alcance restringido.

## Capacidades

- Generación de texto conversacional en árabe saudí e inglés sobre el dominio del Baloot y la app AKKAH.
- Respuesta a preguntas sobre reglas del juego (reglamento de la app y variantes de majlis).
- Asistencia de ayuda dentro de la aplicación (FAQ, explicación de funcionalidades).
- Ejecución local en dispositivo mediante llama.cpp, sin dependencia de API externa.
- Compatibilidad con el modo chat de Qwen (ChatML) con bloque think vacío en el turno de respuesta (se recomienda desactivar el razonamiento).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el adaptador está restringido a su dominio).
- Capacidades multilingües: limitadas a ar y en.
- Capacidades especiales (visión, audio, thinking mode): no disponible; el thinking se desactiva explícitamente.

## Casos de uso

- Asistente de reglas dentro de la app AKKAH: el modelo responde dudas sobre puntuación, triunfos y convenciones del Baloot saudí, integrado en la propia aplicación mediante llama.cpp y el adaptador LoRA.
- Onboarding de nuevos jugadores: explica las reglas básicas y las variantes de majlis en árabe saudí, reduciendo la curva de aprendizaje sin conexión a internet.
- Soporte de ayuda in-app: resuelve preguntas frecuentes sobre funcionalidades de AKKAH (creación de partidas, ajustes, perfiles) en árabe e inglés.
- Moderación de dudas en comunidades: como bot de FAQ en canales de soporte de la app, con respuestas acotadas al dominio para minimizar respuestas fuera de tema.
- Despliegue en dispositivos de gama media: al usar un base ternario Q2_0 y un LoRA q8_0, el conjunto cabe en memoria de móviles y equipos con poca VRAM, permitiendo inferencia totalmente local.
- Prototipado de asistentes verticales: sirve como plantilla para adaptar un modelo pequeño cuantizado a un dominio concreto (reglamento + ayuda de producto) mediante LoRA, replicable en otros juegos o aplicaciones.
- Pruebas de integración con llama.cpp: referencia práctica para configurar `llama-server` con `--lora` y `--jinja` en pipelines de CI o entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 1,3 GB; el modelo base Q2_0 y el LoRA q8_0 juntos deberían caber en torno a 1-2 GB de memoria, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño, es apto para GPU de consumo y para CPU.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060 y superiores), así como en dispositivos móviles, dado el formato ternario y la cuantización Q2_0.
- Opciones de despliegue: llama.cpp (`llama-server -m Ternary-Bonsai-2-4B-Q2_0.gguf --lora akkah-bonsai-4b-lora-q8_0.gguf --jinja`). No se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AKKAH Baloot assistant (este) | 4B base + LoRA r64 | no disponible | Apache 2.0 | GGUF | Especializado en Baloot y app AKKAH; ar/en |
| Qwen3.5-4B (base original) | 4B | no disponible | Apache 2.0 (según base) | safetensors/GGUF | Modelo generalista; sin adaptación de dominio |
| Ternary-Bonsai-2-4B (PrismML) | 4B ternario | no disponible | Apache 2.0 | GGUF | Base cuantizada ternaria; sin LoRA |
| Otros asistentes verticales con LoRA | variable | variable | variable | GGUF | Depende del dominio; no comparable directamente |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador está diseñado exclusivamente para preguntas sobre Baloot y la app AKKAH; fuera de ese dominio su comportamiento no está garantizado.
- El recuento de parámetros en safetensors (84.934.656) no concuerda con el tamaño nominal de 4B del modelo base; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- Riesgo de alucinación en reglas concretas del juego si la pregunta se sale del reglamento cubierto en el entrenamiento.
- Idiomas limitados a árabe saudí e inglés; no se garantiza un comportamiento correcto en otros dialectos árabes o en castellano.
- Longitud de contexto no documentada; puede limitar conversaciones multi-turno largas.
- El modo thinking debe desactivarse (bloque think vacío en ChatML); no se documenta el comportamiento con razonamiento activado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el adaptador; el modelo base conserva su propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni reportes de uso en producción.
- No se documentan opciones de despliegue distintas de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/albralemam/akkah-bonsai-4b
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen (equipo Alibaba Cloud): https://huggingface.co/Qwen
