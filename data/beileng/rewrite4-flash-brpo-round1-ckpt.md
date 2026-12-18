# beileng/rewrite4-flash-brpo-round1-ckpt

## Resumen

rewrite4-flash-brpo-round1-ckpt es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (RL) publicado por el usuario beileng sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. El checkpoint corresponde a la ronda 1 de una etapa de RL online denominada BRPO (Group-Symmetric Pairwise / Swiss-Tournament Policy Optimization), guiada por un modelo de recompensa generativo (GRM) llamado beileng/rewrite-grm-logic1-fp8.

El repositorio no contiene un modelo completo, sino adaptadores LoRA incrementales organizados por "waves" (wave_000, wave_XXX) apilados sobre el backbone congelado Qwen/Qwen4-35B-A3B y sobre un adaptador SFT previo (beileng/rewrite4-flash-early-lora). Incluye pesos LoRA para 250 modulos lineales, de atencion y de MLP compartido, ademas de LoRA especificos para el down_proj de los expertos enrutados del MoE en 40 capas guardados en float32.

Su relevancia es fundamentalmente de investigacion: documenta de forma granular el proceso de entrenamiento RL (curvas, metricas de torneo, rollouts on-policy y evaluaciones canary), lo que lo convierte en material util para estudiar optimizacion de politicas con recompensas generativas, pero no en un modelo listo para produccion. No se dispone de licencia, idiomas declarados ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con adaptadores LoRA PEFT |
| Parametros totales | 35B (modelo base); adaptador LoRA incremental (tamano de repo 24,2 GB) |
| Parametros activos | ~3B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; expertos down_proj en float32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT: adapter_model.safetensors, experts_down_lora.safetensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y ~3B activos. Sobre el se aplica un esquema PEFT con dos componentes: LoRA en 250 modulos lineales, de atencion y de MLP compartido (adapter_model.safetensors), y LoRA especificos en el down_proj de los expertos enrutados en 40 capas, guardados en float32 (experts_down_lora.safetensors). El adaptador se apila sobre un SFT congelado previo (beileng/rewrite4-flash-early-lora).

El entrenamiento corresponde a la etapa 2 online de BRPO (Group-Symmetric Pairwise / Swiss-Tournament Policy Optimization), una variante de optimizacion de politica basada en torneos por pares con simetria de grupo, guiada por el GRM beileng/rewrite-grm-logic1-fp8. El repositorio registra por paso el gradiente de politica, la fraccion de clipping, el anclaje KL y la norma de gradiente (train_meta.json), ademas de curvas acumuladas (metrics/training_curve.jsonl), metricas de recompensa de torneo, JEV y solapamiento por wave, rollouts on-policy tokenizados con ventajas de grupo (rollouts/wave_XXX_rollouts.pt) y evaluaciones canary fijas de 16 x 8 prompts emparejados. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el detalle del proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y reescritura (el nombre "rewrite4" sugiere una tarea orientada a reescritura, aunque no se documenta explicitamente).
- Razonamiento y optimizacion de politica mediante RL con recompensa generativa (GRM).
- Capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en RL con recompensas generativas: el repositorio permite reproducir y analizar el entrenamiento BRPO paso a paso gracias a los logs de gradiente, clipping, KL y norma de gradiente en train_meta.json.
- Estudio de optimizacion de politica con torneos por pares: las metricas de recompensa de torneo, JEV y solapamiento por wave permiten evaluar la dinamica de la politica a lo largo del entrenamiento.
- Analisis de rollouts on-policy: los archivos rollouts/wave_XXX_rollouts.pt con IDs de token y ventajas de grupo sirven para depurar el sesgo de la politica y el calculo de ventajas.
- Evaluacion canary reproducible: las evaluaciones fijas de 16 x 8 prompts emparejados permiten detectar regresiones o deriva de la politica entre waves.
- Desarrollo de tecnicas de LoRA para MoE: el esquema de LoRA separado para expertos enrutados (down_proj en float32) es un ejemplo practico de ajuste eficiente de modelos MoE.
- Base para experimentos de reescritura de texto: si el objetivo del proyecto es la reescritura, el checkpoint puede servir como punto de partida para continuar el RL o para evaluar el efecto de BRPO frente al SFT previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye metricas internas de entrenamiento (recompensa de torneo, JEV, solapamiento, evaluaciones canary), pero no resultados estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; al tratarse de un adaptador LoRA sobre Qwen4-35B-A3B, los requisitos son los del modelo base. Con ~3B parametros activos, la inferencia en precision completa requiere del orden de 70 GB de VRAM (35B x 2 bytes), y en cuantizacion de 4 bits aproximadamente 20-25 GB.
- GPU recomendadas: A100 80GB o H100 para precision completa; RTX 4090 (24 GB) solo viable con cuantizacion agresiva del modelo base.
- Cabe en GPU de consumo: posible con cuantizacion de 4 bits en GPUs de 24 GB o superiores, sujeto a confirmacion con el modelo base.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI para el modelo base; la carga de los adaptadores LoRA PEFT requiere soporte de PEFT o de adaptadores LoRA en el servidor de inferencia (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-brpo-round1-ckpt | 35B totales / ~3B activos (base) + LoRA | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| beileng/rewrite4-flash-early-lora | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la comparativa se limita a la relacion con el modelo base y el adaptador SFT previo del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un checkpoint de RL sobre un modelo base, hereda los sesgos del mismo, no documentados.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, por lo que no puede asumirse uso comercial sin verificacion adicional.
- Es un checkpoint intermedio de entrenamiento (ronda 1), no una version final; su calidad y estabilidad no estan garantizadas.
- Requiere combinar el adaptador con el modelo base Qwen/Qwen4-35B-A3B y el adaptador SFT previo; no es un modelo autonomo.
- El repositorio pesa 24,2 GB e incluye rollouts y metricas de entrenamiento, no solo pesos.
- No hay descargas ni likes registrados, lo que sugiere un uso muy limitado o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite4-flash-brpo-round1-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador SFT previo: https://huggingface.co/beileng/rewrite4-flash-early-lora
- GRM guia: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
