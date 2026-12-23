# AEUPH/jinxai-wan-v2v-motion-relight-nc5-ue-v4

## Resumen

El modelo `AEUPH/jinxai-wan-v2v-motion-relight-nc5-ue-v4` es un adaptador (adapter) de video-a-video (V2V) para la familia Wan Video, orientado a transferencia de movimiento, relighting cinematográfico y preservación de identidad de personajes. Lo publica el usuario AEUPH bajo licencia Apache 2.0 y se distribuye como un fichero de pesos FP16 en formato safetensors de 4,03 MB, lo que indica que se trata de un LoRA o adaptador de bajo rango (rank 128) y no de un modelo base completo.

El adaptador se entrenó durante 2.400 pasos con un esquema de EMA de 8 bloques y rank 128, según la model card. Su relevancia radica en que actúa sobre un modelo base de generación de vídeo (Wan) para añadir control fino de movimiento y reiluminación sin reentrenar el modelo completo, lo que reduce el coste de personalización de pipelines de vídeo generativo.

No obstante, la información pública disponible es muy escasa: el repositorio tiene 0 GB de tamaño reportado, 0 descargas y 0 likes, no se especifica el modelo base exacto, la arquitectura subyacente ni los idiomas soportados, y las métricas de la model card (PSNR de 39,8 dB, cosine de 0,99978) provienen de la validación interna del autor y no de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (LoRA, rank 128, EMA de 8 bloques) sobre modelo base de vídeo Wan (arquitectura del base no disponible) |
| Parametros totales | No disponible (peso del adaptador: 4,03 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (rank 128) con media móvil exponencial de 8 bloques, entrenado durante 2.400 pasos sobre hardware NVIDIA A16 según la telemetría declarada por el autor. La model card menciona la etiqueta `hypermanifold` y el sufijo `nc5-ue-v4`, que parecen referirse a una configuración interna del autor (no documentada públicamente). No se especifica la arquitectura del modelo base Wan sobre el que se aplica, ni el número de tokens, la composición del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO.

Las métricas de validación reportadas por el autor son: reducción de la pérdida de validación del 95,76 % (de 0,002468 a 0,000105), PSNR de validación de 39,8 dB, similitud coseno de validación de 0,99978 y una métrica propietaria denominada "Op1a Phase-Quantum Fidelity" de 0,99976. Estas cifras no corresponden a benchmarks estándar de vídeo generativo (como FVD, VBench o CLIP score) y deben interpretarse con cautela.

## Capacidades

- Transferencia de movimiento en vídeo (video-to-video): transfiere el movimiento de un vídeo de referencia a otro.
- Relighting cinematográfico: modifica la iluminación de un vídeo manteniendo la escena.
- Preservación de identidad de personajes: mantiene la identidad del personaje entre el vídeo fuente y el resultado.
- Integración con el modelo base Wan Video (requiere el base para funcionar; no es autónomo).
- Exposición mediante un espacio de Hugging Face Space ("Live Video Studio") y una pasarela MCP 2.0 ("Live MCP 2.0 Gateway").
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Reiluminación de vídeo de archivo: aplicar el adaptador sobre un modelo Wan base para cambiar la iluminación de metraje existente (por ejemplo, de exterior diurno a interior nocturno) sin regrabar, manteniendo la identidad del personaje gracias al objetivo declarado de preservación de identidad.
- Transferencia de movimiento para animación de personajes: usar un vídeo de referencia con una actuación concreta y transferir ese movimiento a un personaje distinto, útil en previsualización de animación o doblaje de escenas.
- Postproducción de bajo coste: al ser un adaptador de 4,03 MB sobre un base Wan, permite personalizar el pipeline de vídeo sin reentrenar el modelo completo, reduciendo el coste de cómputo frente a un fine-tuning completo.
- Integración en agentes mediante MCP: la pasarela MCP 2.0 declarada permite exponer el adaptador como herramienta a un agente que orqueste tareas de vídeo (por ejemplo, un agente que reciba una petición de reiluminación y la ejecute).
- Prototipado en un espacio de Hugging Face: el "Live Video Studio" permite probar el adaptador sin infraestructura propia, adecuado para validar la calidad antes de desplegar en producción.
- Investigación en adaptadores de vídeo: el artefacto sirve como caso de estudio de LoRA de rank 128 con EMA de 8 bloques sobre modelos de vídeo, con métricas de validación publicadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FVD, VBench, CLIP score, etc.) en la información disponible. Las únicas métricas son las de validación interna declaradas por el autor:

| Metrica | Valor |
|---|---|
| Reduccion de perdida de validacion | -95,76 % (0,002468 -> 0,000105) |
| PSNR de validacion | 39,8 dB |
| Similitud coseno de validacion | 0,99978 |
| Op1a Phase-Quantum Fidelity | 0,99976 |
| Pasos de entrenamiento | 2.400 |
| Rank / EMA | 128 / 8 bloques |

Estas métricas no son comparables con benchmarks públicos de generación de vídeo y no hay datos de comparación con modelos similares.

## Requisitos de hardware

- VRAM estimada para el adaptador: 4,03 MB en FP16; el requisito real de VRAM viene determinado por el modelo base Wan sobre el que se aplique, no por el adaptador.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó en NVIDIA A16 según la telemetría del autor.
- ¿Cabe en GPU de consumo?: el adaptador por sí solo sí (4,03 MB); el modelo base Wan determina si cabe en una GPU de consumo, dato no disponible.
- Opciones de despliegue: Hugging Face Space ("Live Video Studio") y pasarela MCP 2.0 ("Live MCP 2.0 Gateway"); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de adaptadores V2V de reiluminación y transferencia de movimiento sobre Wan Video, ni datos de benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información pública muy escasa: repositorio con 0 descargas, 0 likes y 0 GB reportados; no se especifica el modelo base Wan exacto ni la versión requerida.
- Métricas no estándar: PSNR, cosine y "Op1a Phase-Quantum Fidelity" son métricas de validación interna del autor, no benchmarks públicos de vídeo generativo; no permiten comparación con el estado del arte.
- Dependencia del modelo base: el adaptador no es autónomo; su comportamiento y calidad dependen del modelo Wan sobre el que se aplique, que no se documenta.
- Riesgo de alucinación y artefactos: no hay evaluación independiente de artefactos visuales, parpadeo temporal o deriva de identidad en vídeos largos.
- Sesgos: no disponibles; no se documenta la composición del dataset de entrenamiento.
- Idiomas: no disponibles; no se especifica si hay texto o instrucciones multilingües.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Wan puede tener su propia licencia que restrinja el uso combinado; debe verificarse antes de producción.
- Fecha de creación declarada: 2026-12-23, lo que debe verificarse por si es un artefacto de metadatos.
- Pasarela MCP externa ("mcp.dubwarz.live"): es un dominio de terceros; debe evaluarse su fiabilidad y seguridad antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan-v2v-motion-relight-nc5-ue-v4
- Live Video Studio (Space): https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Live MCP 2.0 Gateway: https://mcp.dubwarz.live/MCP
