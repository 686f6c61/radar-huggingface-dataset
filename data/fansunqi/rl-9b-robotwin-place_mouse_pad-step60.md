# fansunqi/RL-9B-RoboTwin-place_mouse_pad-step60

## Resumen

RL-9B-RoboTwin-place_mouse_pad-step60 es un checkpoint de investigación de fansunqi que aplica aprendizaje por refuerzo online con GRPO sobre el modelo base Fast-RUA-9B-SFT (derivado de Qwen3.5-9B) para la tarea de manipulación robótica `place_mouse_pad` del benchmark RoboTwin 2.0. Se trata de un modelo multimodal imagen-texto-a-texto orientado a agentes robóticos (robot-use agent), con 9.409.813.744 parámetros y un tamaño de repositorio de 19,8 GB en formato safetensors.

El modelo resuelve el problema de la toma de decisiones de manipulación robótica de un solo brazo en tiempo real: dado un estado visual y una instrucción en lenguaje natural, genera acciones concretas dentro de un presupuesto de 400 pasos por episodio. Su relevancia radica en la mejora obtenida mediante RL: alcanza un 94 % de éxito en el protocolo oficial de 100 semillas de RoboTwin 2.0 (instrucciones no vistas, modo no-thinking), frente al 21 % del modelo SFT base, lo que demuestra que el ajuste por refuerzo con recompensa binaria de éxito de tarea produce ganancias sustanciales en políticas de manipulación.

El checkpoint corresponde al paso 60 de GRPO y está pensado como material de investigación reproducible para experimentos de RL de una sola tarea sobre la infraestructura Fast-RUA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B, imagen-texto-a-texto) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; presupuesto de episodio: MAX_PROMPT=20480, MAX_RESPONSE=8192 |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Fast-RUA-9B-SFT, un Qwen3.5-9B ajustado con supervisión (SFT) y co-entrenamiento VQA en proporción 50:50, orientado a la percepción 3D y la generación de acciones robóticas mediante el pipeline `rua_harness`. Sobre esa base se aplica GRPO online con filtro de grupo DAPO y centrado de puntuaciones, ejecutado en el motor Fast-RUA verl + Ray.

La recompensa es binaria y terminal: el éxito de la tarea según el verificador de RoboTwin. El entrenamiento se realiza en modo no-thinking (`enable_thinking=false`) para producir decisiones de acción concisas en tiempo real, coherentes con el protocolo de evaluación. El actor se entrena con parámetros completos usando FSDP8 y Ulysses-SP4 sobre 8 GPU A100 de 40 GB, con rollouts mediante réplicas vLLM TP1, escenas SAPIEN de RoboTwin y percepción 3D con SAM3. El presupuesto por episodio es de 20 480 tokens de prompt y 8 192 de respuesta, con un límite de 400 pasos.

## Capacidades

- Generación de acciones robóticas de manipulación de un solo brazo a partir de observaciones visuales y texto.
- Razonamiento multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Agente de uso robótico (robot-use-agent) con decisiones de acción en tiempo real en modo no-thinking.
- Percepción 3D integrada en el pipeline de evaluación (SAM3) para localizar objetos y planificar la manipulación.
- Ejecución de la tarea específica `place_mouse_pad` dentro del benchmark RoboTwin 2.0.
- Soporte de instrucciones en lenguaje natural no vistas durante el entrenamiento (evaluación con `test100`).
- No se documentan capacidades de tool calling, agentes multi-paso generales, visión genérica ni audio en la información disponible.

## Casos de uso

- Investigación en RL para robótica: reproducir y extender el experimento de GRPO sobre Fast-RUA para estudiar cómo la recompensa binaria de éxito de tarea mejora políticas de manipulación, usando el checkpoint como punto de partida o referencia.
- Evaluación comparativa de políticas de manipulación: servir como baseline RL frente al SFT base (94 % frente a 21 % de éxito) en el protocolo oficial de 100 semillas de RoboTwin 2.0.
- Desarrollo de agentes robóticos de un solo brazo: integrar el modelo en el pipeline `rua_harness` para tareas de colocación de objetos sobre superficies, con decisiones de acción en modo no-thinking y presupuesto de 400 pasos.
- Generación de datos sintéticos de manipulación: usar los rollouts del modelo en escenas SAPIEN para producir trayectorias etiquetadas con éxito/fracaso que alimenten futuros ciclos de SFT o RL.
- Estudio de percepción 3D acoplada a lenguaje: analizar cómo el modelo combina la percepción SAM3 con instrucciones textuales para localizar y colocar objetos.
- Benchmarking de infraestructura de entrenamiento: emplear la configuración FSDP8 + Ulysses-SP4 + vLLM TP1 como referencia reproducible para experimentos de RL multimodal a escala de 9B en 8×A100-40GB.
- Validación de protocolos de evaluación: verificar la robustez del modelo ante instrucciones no vistas y en modo no-thinking, como paso previo a despliegues en entornos simulados.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| RoboTwin 2.0 `place_mouse_pad` (protocolo oficial 100 semillas, `test100`, instrucciones no vistas, no-thinking) | Tasa de éxito | 94 % |
| Mismo protocolo, modelo base Fast-RUA-9B-SFT | Tasa de éxito | 21 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,4B parámetros en safetensors, el peso en precisión completa ocupa aproximadamente 19 GB, por lo que se requiere al menos una GPU de 24 GB en fp16/bf16 y menos con cuantización (no documentada).
- GPU recomendadas: el entrenamiento se realizó en 8×A100-40GB; para inferencia se recomienda A100, H100 o RTX 4090 (24 GB) en precisión reducida.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bf16, aunque no está confirmado en la información disponible.
- Opciones de despliegue: vLLM (usado en los rollouts del entrenamiento, TP1), transformers (librería declarada), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no documentadas).
- Latencia y throughput: no disponibles. El modo no-thinking está diseñado para decisiones de acción concisas en tiempo real, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-9B-RoboTwin-place_mouse_pad-step60 | 9,41B | No disponible (presupuesto de episodio 20480/8192) | 94 % éxito en RoboTwin 2.0 `place_mouse_pad` | Apache 2.0 | Hugging Face (fansunqi) |
| Fast-RUA-9B-SFT | 9B (Qwen3.5-9B) | No disponible | 21 % éxito en la misma tarea | No disponible en la información | Hugging Face (Haodong082399) |
| Qwen3.5-9B (base) | 9B | No disponible | No evaluado en RoboTwin en la información | No disponible en la información | No disponible en la información |

No se dispone de otros modelos comparables de manipulación robótica con RL en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una sola tarea (`place_mouse_pad`); no se ha validado su generalización a otras tareas de RoboTwin ni a entornos reales.
- El rendimiento del 94 % se obtiene en simulación (SAPIEN/RoboTwin 2.0) con el protocolo `test100`; no hay evidencia de transferencia sim-a-real.
- El modo de operación es no-thinking; no se documenta comportamiento en modo thinking ni su impacto en la calidad de las acciones.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo multimodal de acciones, los errores de percepción 3D pueden traducirse en fallos de manipulación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- El checkpoint corresponde al paso 60 de GRPO; no se documenta si es el mejor checkpoint de la curva de entrenamiento ni su estabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- No se proporcionan cuantizaciones ni formatos GGUF, lo que limita el despliegue en hardware de consumo sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansunqi/RL-9B-RoboTwin-place_mouse_pad-step60
- Modelo base Fast-RUA-9B-SFT: https://huggingface.co/Haodong082399/Fast-RUA-9B-SFT
- Código Fast-RUA: https://github.com/roboterax/Fast-RUA
- Paper Fast-RUA: https://arxiv.org/abs/2612.06021
