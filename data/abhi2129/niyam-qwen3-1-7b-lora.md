# Abhi2129/niyam-qwen3-1.7b-lora

## Resumen
Niyam es un adaptador LoRA de Qwen3-1.7B desarrollado por Abhi2129, pensado para sistemas de generacion aumentada por recuperacion (RAG) sobre las Master Directions del Banco de la Reserva de la India (RBI). Se entrena desde Qwen/Qwen3-1.7B con LoRA en MLX, sobre 336 ejemplos sinteticos de pregunta-respuesta creados a partir de 70 documentos regulatorios.

El modelo no genera conocimiento nuevo: su tarea es responderse de forma concisa, con anclaje obligatorio a los pasajes numerados que recibe, o rechazar con la frase exacta "Not found in the provided RBI directions." cuando los pasajes no responden. El checkpoint seleccionado es la iteracion 300 (perdida de validacion minima 0.211).

Es relevante como ejemplo de adaptador especializado de bajo coste en modelos pequenos (1.7B) para dominios regulatorios, con mejoras medidas en fidelidad a las citas (94.5 % frente a 83.0 % de la base) y en rechazo de preguntas fuera de alcance (100 % frente a 85 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.7B en el modelo base; LoRA con ~1.0 % de parametros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | adapters.safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento
El adaptador se entrena sobre Qwen/Qwen3-1.7B con LoRA de rango 16 aplicado a todas las proyecciones de atencion y MLP, lo que supone aproximadamente el 1.0 % de parametros entrenables. El entrenamiento se ejecuta con MLX sobre un Apple M5, y el checkpoint distribuido corresponde a la iteracion 300, elegido por perdida de validacion (0.211).

Los datos de entrenamiento son 336 ejemplos sinteticos y verificados construidos a partir de 70 documentos RBI Master Directions. Cada ejemplo empareja una pregunta con los cinco fragmentos recuperados mejor valorados y una respuesta objetivo que cita el parrafo como [n]; cuando los pasajes no contienen la respuesta, el objetivo es la negativa literal "Not found in the provided RBI directions.". No se indica uso de RLHF ni DPO.

## Capacidades
- Generacion de respuestas concisas con citas numeradas al estilo [n] sobre pasajes recuperados.
- Anclaje estricto a evidencia: cuando los pasajes no contienen la respuesta, devuelve la frase de rechazo prefijada.
- Comportamiento especifico de Niyam: debe usarse con el formato de prompt del proyecto (prompt de sistema mas pasajes numerados) y con thinking desactivado (enable_thinking=False).
- Soporte en el ecosistema MLX mediante mlx_lm.
- Soporte de tool calling, agentes y multi-turno: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- Copiloto regulatorio interno para el personal de cumplimiento de entidades financieras: se inyectan los pasajes relevantes de las Master Directions de RBI y el modelo responde con citas [n] verificables, lo que reduce el tiempo de localizacion manual de la clausula aplicable.
- Verificacion de respuestas en un RAG de normativa: el modelo actua como capa de redaccion anclada sobre los pasajes que devuelve el retriever, con una fidelidad a la cita del 94.5 % en la evaluacion retenida.
- Deteccion de preguntas fuera de alcance: su tasa de rechazo del 100 % en preguntas fuera de dominio permite filtrar preguntas no cubiertas por la normativa recuperada antes de que lleguen a un humano.
- Formulacion de consultas de auditoria y revision documental: dado un conjunto de parrafos, el modelo resume las exigencias aplicables y apunta la fuente, util para preparar revisiones internas.
- Prototipado local en portatiles Apple: al ser un adaptador LoRA de un modelo de 1.7B y ejecutarse en MLX, permite ejecutar pruebas sobre un portatil M5 sin infraestructura GPU.
- Base para adaptar el enfoque a otros dominios regulatorios: la receta (336 ejemplos verificados, 5 pasajes por pregunta, respuesta con cita o rechazo) es replicable, ya que el codigo y el pipeline de datos estan publicados.

## Benchmarks y rendimiento
Evaluacion retenida de 174 preguntas (154 de directivas nunca vistas en entrenamiento y 20 fuera de alcance), con los mismos pasajes recuperados para todos los sistemas y Qwen3-8B como juez:

| Metrica | Qwen3-1.7B base + RAG | Niyam (fine-tuned) + RAG |
|---|---|---|
| Respuestas correctas | 79.9 % | 84.7 % |
| Fidelidad a los pasajes citados | 83.0 % | 94.5 % |
| Rechazo de preguntas fuera de alcance | 85 % | 100 % |
| Cifras copiadas exactamente | 86.2 % | 89.7 % |
| Rechazos falsos en preguntas respondibles | 0.6 % | 5.8 % |

## Requisitos de hardware
- Modelo base de 1.7B y adaptador LoRA de ~0.1 GB de repositorio; inferencia viable en Apple Silicon mediante MLX, tal como se describe en la model card (entrenado en un M5).
- VRAM estimada no disponible en la informacion proporcionada; para un modelo de 1.7B sin cuantizar, la carga completa suele caber en GPUs de consumo, pero no hay dato oficial en la ficha.
- GPU recomendadas: no disponible.
- Despliegue: instrucciones oficiales con mlx_lm (load con adapter_path). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Niyam (este adaptador) | 1.7B base + LoRA (~1 % entrenable) | no disponible | 84.7 % correctas; 94.5 % fidelidad; 100 % rechazo fuera de alcance | apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3-1.7B base | 1.7B | no disponible | 79.9 % correctas; 83.0 % fidelidad; 85 % rechazo | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA regulatorios de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es asesoramiento legal: el propio autor advierte de que las respuestas deben comprobarse contra el texto citado de RBI.
- El modelo solo cubre las 70 Master Directions de RBI usadas para construir el conjunto de datos; normativa distinta o muy reciente puede quedar fuera de alcance.
- Sesgo de rechazo: la tasa de rechazos falsos sube del 0.6 % al 5.8 % en preguntas respondibles, por lo que el modelo puede responder con "Not found in the provided RBI directions." aunque la informacion este en los pasajes.
- Dependencia del formato de prompt: si no se usa el prompt de sistema y los pasajes numerados del proyecto, el comportamiento esperado no esta garantizado; requiere enable_thinking=False.
- Riesgo de alucinacion no medido de forma independiente; la metrica de fidelidad se evalua con Qwen3-8B como juez, no con revision humana.
- Artefacto poco validado por la comunidad: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia.
- El adaptador depende de la arquitectura Qwen3-1.7B y del runtime MLX; el uso fuera de ese ecosistema no esta documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Abhi2129/niyam-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo, datos, prompts y evaluacion: https://github.com/Abhinav73888/niyam-rbi-regulatory-copilot
