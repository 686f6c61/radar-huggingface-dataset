# metafloor-ai/manifest-supplier-4b-v0.7

## Resumen

manifest-supplier-4b-v0.7 es un adaptador LoRA publicado por MetaFloor sobre el modelo base Qwen3.5-4B, especializado en un unico dominio: gestion de relaciones con proveedores dentro de la cadena de suministro. Forma parte de la familia Manifest v0.7, un conjunto de adaptadores que cubren ocho areas distintas de supply chain y que responden preguntas de escenario en formato de generacion de texto.

El adaptador incrementa la puntuacion del modelo base en 6,6 puntos (de 46,6 a 53,2 sobre 100) en un conjunto de 50 preguntas reservadas de su area, con una ganancia relativa del 14% y una tasa de mejora frente al base del 58% de los items. Frente a la version anterior (Manifest v0.6 4B, `manifest-orchestrator-4b`), la mejora es de 8,2 puntos en las mismas 50 preguntas.

Su relevancia practica radica en que demuestra un patron de especializacion muy economico: un entrenamiento SFT de solo 0,6 GPU-horas sobre 4.350 filas produce una mejora medible y con intervalo de confianza acotado en una tarea vertical concreta, manteniendo la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3.5-4B; el base combina atencion estandar y atencion lineal (kernels flash-linear-attention) |
| Parametros totales | No disponible para el adaptador (archivo de 122 MB); el modelo base Qwen3.5-4B tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, con dropout 0,05, aplicado sobre los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), de atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) del base Qwen3.5-4B. El adaptador ocupa 122 MB y se entreno con transformers 5.5.0, peft 0.20.0 y kernels flash-linear-attention en bf16.

El entrenamiento consistio en una unica etapa de SFT desde el modelo base, con 4.350 filas (mas 82 de desarrollo) y 2,9 millones de tokens por epoca durante 2 epocas, learning rate 2e-4 y 190 pasos. El coste total fue de 0,6 GPU-horas en una GPU alquilada de 24 GB o mas. La perdida de entrenamiento media fue 1,582 y la de desarrollo final 1,519. Los datos son sinteticos: escenarios generados por codigo con cifras hipoteticas, y las respuestas de entrenamiento fueron redactadas por Claude (Anthropic). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas de escenario en el dominio de gestion de relaciones con proveedores.
- Razonamiento sobre cifras explicitas incluidas en el enunciado de la pregunta (el autor indica que todos los numeros relevantes deben figurar en la pregunta).
- Modo de pensamiento desactivado por recomendacion del autor: la inferencia se ejecuta con thinking off y con un system prompt concreto ("You are a senior supply chain expert. Answer correctly and concisely.").
- Decodificacion greedy recomendada (`do_sample=False`, `max_new_tokens=1536`).
- Soporte multilingue: solo ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion de proveedores: el adaptador responde preguntas de escenario sobre desempeno, riesgo y cumplimiento de un proveedor cuando todos los datos numericos se aportan en el enunciado, lo que permite usarlo como asistente de analisis en procesos de homologacion.
- Soporte a compras y categoria: generar respuestas concisas y consistentes a preguntas tipo de un equipo de compras sobre negociacion, contratos y relaciones con proveedores, con el system prompt de experto en supply chain.
- Formacion interna: servir como base para cuestionarios y material de capacitacion en gestion de proveedores, dado que el modelo esta ajustado sobre preguntas y respuestas de escenario de ese area.
- Triaje de incidencias con proveedores: clasificar y resumir situaciones descritas en texto (retrasos, incumplimientos, disputas de calidad) cuando el usuario aporta las cifras del caso.
- Comparacion de alternativas de suministro: responder preguntas comparativas entre proveedores a partir de numeros explicitos en la consulta, con respuestas breves y directas.
- Integracion en pipelines de analisis documental: como etapa de generacion de respuestas sobre informes de proveedores ya extraidos a texto, siempre que las cifras se pasen en el prompt.
- Evaluacion comparativa de adaptadores: usar el modelo como referencia en experimentos de especializacion LoRA sobre Qwen3.5-4B, ya que el autor publica metodologia de evaluacion, intervalos de confianza y datos de entrenamiento.

## Benchmarks y rendimiento

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Preguntas de su area (50 de QA-SC-400): gestion de relaciones con proveedores | Qwen3.5-4B | 50 | 46,6 | 53,2 | +6,6 (+0,8 a +11,6) | +14% | 58% / 30% / 12% |

| Test | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Preguntas de gestion de relaciones con proveedores (50 de QA-SC-400) | Manifest v0.6 4B (`manifest-orchestrator-4b`) | 50 | 45,0 | 53,2 | +8,2 (+5,4 a +11,0) | 64% / 30% / 6% |

Las puntuaciones van de 0 a 100. La ganancia es la diferencia media por item sobre los mismos items; el intervalo de confianza al 95% proviene de 2.000 remuestreos bootstrap. La evaluacion la realizo Claude Sonnet con una escala 1-10 multiplicada por 10, con contexto nuevo por cada nota y sin herramientas; el 10% de los items incluia una canary con numeros corrompidos y el juez solo se acepto si como maximo el 10% de las canaries obtenian 6 o mas (en este caso, 3,6%). No se han publicado resultados en benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una GPU de 24 GB o mas. El base Qwen3.5-4B en bf16 requiere del orden de 8-10 GB de VRAM para pesos, mas memoria de contexto y activaciones.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A10, L4, A100, H100) es suficiente para cargar el base en bf16 junto con el adaptador.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090 en bf16; con cuantizacion del base en 4 u 8 bits cabria en tarjetas de 12-16 GB, aunque el autor no documenta esa configuracion.
- Opciones de despliegue: el codigo de ejemplo usa `transformers` con `AutoModelForCausalLM` y `peft.PeftModel`, con `device_map="auto"`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un base de transformers, es necesario fusionarlo o cargarlo como adaptador PEFT.
- Latencia y throughput: no disponibles. El unico dato de coste es el entrenamiento (0,6 GPU-horas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el area | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-supplier-4b-v0.7 | LoRA sobre base de 4B | No disponible | 53,2 en 50 preguntas de su area | Apache-2.0 | Hugging Face (4 descargas) |
| Qwen3.5-4B (base) | 4B | No disponible | 46,6 en las mismas 50 preguntas | Apache-2.0 | Hugging Face |
| manifest-orchestrator-4b (Manifest v0.6 4B) | LoRA sobre base de 4B | No disponible | 45,0 en las mismas 50 preguntas | No disponible en la informacion | Hugging Face |
| manifest-supply-chain-4b-v0.7 | LoRA sobre base de 4B | No disponible | Cubre las ocho areas de supply chain; no se dan cifras en esta ficha | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Las respuestas fueron evaluadas por Claude Sonnet y las respuestas de entrenamiento las escribio Claude: el juez podria favorecer el estilo de este modelo. Las preguntas de test las genero otra familia (DeepSeek).
- Solo se ha evaluado en 50 preguntas de su propia area; para preguntas de las ocho areas el autor remite a `manifest-supply-chain-4b-v0.7`.
- No se ha probado en benchmarks publicos; toda la evaluacion procede de conjuntos internos construidos con los mismos motores que los datos de entrenamiento (con flujos aleatorios separados).
- Las habilidades generales (chat, codigo, matematicas, otros dominios) no se evaluaron tras el ajuste y pueden ser peores que las del modelo base.
- Los escenarios de entrenamiento son sinteticos: las cifras son hipoteticas y nunca corresponden a empresas reales. Los numeros deben tratarse como analisis a verificar, no como asesoria financiera, legal u operativa.
- Solo ingles.
- Requiere thinking off y el system prompt de entrenamiento para reproducir los resultados; el uso con otros prompts o con razonamiento activado no esta validado.
- Requiere que la pregunta incluya todas las cifras de las que depende la respuesta; el comportamiento con datos faltantes no esta documentado.
- Licencia Apache-2.0, igual que el modelo base, por lo que no hay restricciones adicionales conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-supplier-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de la version anterior citado: `manifest-orchestrator-4b` (Manifest v0.6 4B), referenciado en la model card sin URL directa
- Modelo de las ocho areas citado: `manifest-supply-chain-4b-v0.7`, referenciado en la model card sin URL directa
- Paper, blog o demo: no disponibles en la informacion proporcionada
