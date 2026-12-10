# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-vs16

## Resumen

cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-vs16 es un checkpoint de aprendizaje por refuerzo (RL) derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF, aplicado directamente sobre el modelo base sin una fase previa de SFT. El objetivo declarado es mejorar la correccion del codigo generado, usando una recompensa binaria de exito en tests.

El checkpoint corresponde al paso global 26 de la ejecucion de RL `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_q4v3_vs16` y el autor lo etiqueta como el mejor hasta la fecha segun pass@8. El entrenamiento se realizo sobre el denominado "cobalt-train ≤2/64 frontier": 1833 problemas de entrenamiento y 112 de validacion que el modelo base resolvia como maximo en 2 de 64 muestras, es decir, un subconjunto deliberadamente dificil.

Por su naturaleza, es un artefacto de investigacion mas que un modelo listo para produccion: el repositorio tiene 7 descargas, no declara licencia ni idiomas, y la model card no incluye metricas de evaluacion finales. Su interes radica en documentar una receta concreta de RL sobre Qwen3-4B con penalizaciones anti-truncamiento (estilo ProRL y DAPO) para generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con GRPO |
| Parametros totales | 4.411.424.256 (4,4 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el nombre del repo incluye "q4v3", sin detalle de su significado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Algoritmo de entrenamiento | GRPO (OpenRLHF), sin penalizacion KL |
| Paso global del checkpoint | 26 |
| Tamano del repositorio | 8,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4,4 mil millones de parametros. Sobre ese modelo se aplico RL directo con GRPO, sin semilla de SFT intermedia: el autor indica explicitamente que el punto de partida fue el modelo base y que el RL se aplico directamente. El bucle de entrenamiento usa 8 muestras por prompt, batch de rollout y de entrenamiento de 128, y un maximo de 4096 tokens nuevos por rollout, con 2 episodios y learning rate constante de 1e-06.

La senal de recompensa es binaria: 1.0 si el programa generado pasa los tests del problema y 0.0 en caso contrario. Se anaden dos mecanismos de modelado de recompensa: una penalizacion "stop-properly" que asigna -1.0 a las muestras truncadas (enfoque anti-truncamiento al estilo ProRL) y una penalizacion DAPO "overlong" que aplica un castigo aditivo creciente hasta -0.25 en los ultimos 1024 tokens antes del limite. El conjunto de entrenamiento se restringe a problemas de la frontera "≤2/64": aquellos que el modelo base resolvia como mucho en 2 de 64 intentos, lo que concentra el aprendizaje en casos de alta dificultad. La validacion se muestrea a temperatura 1.0.

## Capacidades

- Generacion de codigo: capacidad principal entrenada, con recompensa basada en pasar tests.
- Razonamiento de multiples pasos orientado a resolucion de problemas de programacion.
- Generacion de texto general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este checkpoint.
- Capacidades de agente: no confirmadas explicitamente; el entrenamiento RL con recompensa de tests sugiere tolerancia a rollouts largos, pero no hay evidencia documentada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la model card de este checkpoint.

## Casos de uso

- Generacion de codigo en pipelines de evaluacion automatizada: el modelo esta optimizado para producir programas que pasen tests, por lo que encaja en entornos con verificacion automatica (por ejemplo, generacion de funciones con suite de tests asociada).
- Investigacion en RL para codigo: sirve como checkpoint de referencia para reproducir o comparar recetas GRPO con penalizaciones anti-truncamiento sobre Qwen3-4B.
- Aumento de datos de programacion: generar soluciones candidatas a problemas dificiles (los de la frontera ≤2/64) para ampliar datasets de entrenamiento o evaluacion.
- Asistente de resolucion de ejercicios de programacion competitiva: su entrenamiento sobre problemas de alta dificultad lo hace adecuado para entornos tipo juez en linea con validacion por tests.
- Experimentos de ablacion de recompensas: util para estudiar el efecto de la penalizacion stop-properly y DAPO overlong en la calidad del codigo generado.
- Base para ajuste posterior: al ser un checkpoint intermedio de RL, puede servir como punto de partida para continuar el entrenamiento con otras recompensas o dominios.
- Prototipado local en GPU de consumo: con 4,4 mil millones de parametros y pesos safetensors, es viable para experimentos en una sola GPU con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de evaluacion en este checkpoint "no estan disponibles en el log de entrenamiento" y que el checkpoint es el mejor por pass@8 de la ejecucion, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 16-24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 3-4 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o L40S para inferencia en bf16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en RTX 4060 Ti (16 GB) o superiores es viable con cuantizacion.
- Opciones de despliegue: transformers (carga directa con `revision="main"`), vLLM (`vllm serve ... --revision main`), y TGI por los tags del repo; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-vs16 | 4,4 B | no disponible | GRPO sobre Qwen3-4B-Instruct-2507 | no disponible | Hugging Face (7 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,4 B | no disponible en esta ficha | SFT + preferencias (modelo base) | no disponible en esta ficha | Hugging Face (modelo base ampliamente usado) |
| Checkpoints RL comparables de Qwen3-4B | no disponible | no disponible | GRPO / RL | no disponible | no disponible |

No se dispone de datos de rendimiento de este checkpoint que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso global 26) de una ejecucion de investigacion, no un modelo final pulido para produccion.
- No declara licencia, lo que impide determinar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 antes de cualquier despliegue.
- No se declaran idiomas soportados; el comportamiento multilingue no esta garantizado ni documentado.
- Riesgo de alucinacion y de codigo incorrecto fuera del dominio de entrenamiento (problemas de la frontera ≤2/64); la recompensa binaria por tests no garantiza correccion general.
- El entrenamiento se limita a un subconjunto estrecho de problemas de codigo, lo que puede degradar capacidades generales del modelo base (olvido catastrofico no evaluado).
- No hay metricas de evaluacion publicadas en la model card, por lo que las afirmaciones de mejora (pass@8) no son verificables con los datos disponibles.
- El nombre del repositorio incluye "q4v3", cuyo significado no se explica; no debe asumirse que los pesos publicados esten cuantizados a 4 bits.
- Solo 7 descargas y 0 likes: sin validacion externa de la comunidad.
- Uso de vLLM y TGI mencionado, pero sin garantias de compatibilidad con todas las versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-vs16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Weights & Biases (proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_q4v3_vs16`): no se proporciona URL directa en la informacion disponible
- OpenRLHF: no se proporciona URL en la informacion disponible
- Paper de GRPO: no se proporciona URL en la informacion disponible
- Paper de DAPO: no se proporciona URL en la informacion disponible
- ProRL: no se proporciona URL en la informacion disponible
