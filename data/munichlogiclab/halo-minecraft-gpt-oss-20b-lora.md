# munichlogiclab/halo-minecraft-gpt-oss-20b-lora

## Resumen

Halo Minecraft gpt-oss-20b LoRA es un ajuste fino del modelo abierto `openai/gpt-oss-20b` (20.914.757.184 parametros) entrenado para jugar a Minecraft con el objetivo de derrotar al Ender Dragon. Lo desarrolla el equipo Munich Logic Lab para la competicion White Circle Halo Competition (pista `ft-gpt-oss`), utilizando la receta de GRPO ambiental del toolkit Halo. El modelo recibe como prompt la observacion textual del juego y responde con una unica llamada a herramienta por turno, eligiendo entre once herramientas de alto nivel.

El repositorio contiene los pesos BF16 fusionados del paso de optimizador 15 de la ejecucion `minecraft-train-run-002426`, no un adaptador LoRA. Se carga como un modelo Transformers o vLLM convencional, pero esta disenado para ejecutarse dentro del entorno de la competicion Halo, no en un bucle de chat generico. La relevancia es acotada: es un artefacto de investigacion sobre RL aplicado a agentes en entornos de juego, no un modelo de proposito general.

La arquitectura subyacente es la del gpt-oss-20b original (transformer denso de 20B parametros con contexto largo), sobre el que se aplico un LoRA de rango 64 entrenado con GRPO en 64 entornos de Minecraft en paralelo. La licencia es Apache 2.0 y el repo ocupa 41,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gpt-oss-20b) con ajuste LoRA fusionado |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, nueve shards) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, una version en BF16 del gpt-oss-20b de OpenAI. Sobre esa base se aplico un LoRA con rango 64 y alpha 128, entrenado con GRPO ambiental (environmental GRPO) mediante el toolkit Halo. La tasa de aprendizaje fue 3e-6 con decaimiento coseno y 10 pasos de warmup. El entrenamiento se ejecuto en Modal sobre 2 GPU H200, con 64 entornos de Minecraft en paralelo, 24 episodios por paso de optimizador (3 prompts x 8 generaciones), alcanzando 29 pasos de optimizador y 696 episodios sin errores del entrenador.

La recompensa media por paso subio de -0,02 en el paso 1 a +0,27 en el paso 20 y +0,30 en el paso 29, aunque el propio autor advierte que esta mejora esta confundida con la mezcla de tareas: Halo reparte las filas por longitud, por lo que los primeros pasos estan dominados por tareas de la edad de hierro. La evaluacion en held-out frente al modelo base esta pendiente. Los pesos publicados corresponden al paso 15 fusionados a BF16, lo que descarta parte del delta LoRA y pierde los momentos del optimizador, por lo que este repo no permite continuar el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento dentro del bucle de juego de Minecraft.
- Emision de una unica llamada a herramienta (`<tool_call>`) por turno, eligiendo entre once herramientas de alto nivel.
- Planificacion orientada a objetivo (derrotar al Ender Dragon) a traves de pasos multi-turno.
- Aprendizaje por refuerzo ambiental: la politica se optimiza contra recompensas del entorno, no solo por imitacion.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona el uso de la plantilla harmony de gpt-oss, que incluye etiquetas think, pero no se detalla su comportamiento en este ajuste.
- Vision y audio: no disponible.

## Casos de uso

- Investigacion en RL para agentes: usar el modelo como politica base en experimentos de GRPO ambiental sobre Minecraft, comparando curvas de recompensa frente al gpt-oss-20b sin ajustar.
- Evaluacion de agentes en entornos abiertos: ejecutar el modelo dentro del entorno Halo para medir tasas de exito en tareas de supervivencia y progresion (edad de hierro, mineria, combate).
- Reproducibilidad de experimentos: el repo documenta la ejecucion `minecraft-train-run-002426` con hashes SHA-256 de los nueve shards, util para verificar resultados en publicaciones.
- Benchmark de tool calling en dominios acotados: el modelo emite exactamente una llamada a herramienta por turno sobre un conjunto fijo de once herramientas, lo que sirve para estudiar la precision de seleccion de herramienta bajo RL.
- Estudio de degradacion por fusion de LoRA: comparar estos pesos fusionados con el checkpoint de reanudacion para cuantificar la perdida de rendimiento al descartar el delta y los momentos del optimizador.
- Docencia y divulgacion: ejemplo concreto de pipeline completo (entorno, recompensa, GRPO, fusion de pesos) para cursos de RL aplicado a LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la recompensa media por paso de entrenamiento: -0,02 en el paso 1, +0,27 en el paso 20 y +0,30 en el paso 29, con la advertencia del autor de que esta confundida con la mezcla de tareas. La evaluacion held-out frente al modelo base esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 2 GPU de 24 GB o una de 48 GB o superior.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80 GB. Para cuantizacion a 8 bits o 4 bits, una RTX 4090 de 24 GB podria ser suficiente, aunque no se han publicado pesos cuantizados.
- Cabe en consumer GPU: solo con cuantizacion agresiva (4 bits) y aun asi con margen ajustado en 24 GB; no se distribuyen GGUF en el repo.
- Opciones de despliegue: Transformers (indicado en la model card) y vLLM (mencionado como compatible). No se documentan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Minecraft gpt-oss-20b LoRA | 20,9B | no disponible | GRPO ambiental para Minecraft | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| unsloth/gpt-oss-20b-BF16 | 20,9B | no disponible | Version BF16 del base | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para el entorno de la competicion Halo; no debe usarse en un bucle de chat convencional.
- Los pesos fusionados a BF16 descartan parte del delta LoRA y los momentos del optimizador: no permiten continuar el entrenamiento y pueden rendir por debajo del checkpoint original.
- La mejora de recompensa durante el entrenamiento esta confundida con la mezcla de tareas; no hay evaluacion held-out frente al modelo base.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en este ajuste; el modelo base puede generar llamadas a herramientas invalidas o planes incoherentes.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende del entorno Halo y de la infraestructura mineflayer para funcionar.
- Solo se entrenaron 29 pasos de optimizador (696 episodios), un volumen bajo para RL; el ajuste puede ser inestable fuera de la distribucion de tareas vista.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora
- Dataset de rollouts: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora-rollouts
- Checkpoint para reanudar: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Toolkit Halo: https://github.com/whitecircle/halo
