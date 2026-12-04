# kurexi/cost-0.8b-lora

## Resumen

cost-0.8b-lora es un adaptador LoRA de rango 16 y alpha 32 publicado por el usuario kurexi sobre el modelo base Qwen/Qwen3.5-0.8B (commit `2fc06364715b967f1860aea9cf38778875588b17`). No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion en formato safetensors que debe cargarse junto al modelo base o fusionarse con el mediante el script `merge_lora.py` incluido en el repositorio del proyecto.

El adaptador esta entrenado para el agente de gestion de gastos "Cost" (identificador interno `qwen3.5-0.8b-grpo-r3`), desarrollado en el repositorio de GitHub kurexi/cost. Segun la model card, el entrenamiento combina una fase de destilacion desde un modelo mayor (Qwen3.8-27B, nomenclatura no estandar) y una fase de aprendizaje por refuerzo con GRPO sobre la recompensa propia del agente. El resultado es un adaptador especializado en las tareas del agente, no un modelo de proposito general.

Su relevancia practica es limitada y muy especifica: sirve como punto de partida para entrenamiento posterior (opciones `--init-adapter` en `train_sft.py` y `train_grpo.py`) y como artefacto intermedio del pipeline del proyecto Cost. Para inferencia, el autor recomienda usar las versiones cuantizadas publicadas por separado (kurexi/cost-0.8b-q8 y kurexi/cost-0.8b-q4_k_m), no este adaptador directamente. El repositorio tiene 14 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible en este repo; el autor publica GGUF q8 y q4_k_m en repos separados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-0.8B (commit 2fc06364715b967f1860aea9cf38778875588b17) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32, es decir, matrices de baja dimensionalidad inyectadas en las capas del transformer base Qwen3.5-0.8B. No se especifica en la informacion disponible sobre que modulos concretos se aplica el adaptador (q_proj, k_proj, v_proj, etc.) ni el numero exacto de parametros entrenables. El modelo base es un transformer denso de 0.8 mil millones de parametros; la model card no detalla su arquitectura interna (numero de capas, dimension oculta, atencion, etc.).

El entrenamiento descrito combina dos etapas: primero una destilacion desde un modelo de 27B (denominado Qwen3.8-27B en la model card) y despues un ajuste con GRPO (Group Relative Policy Optimization) usando la recompensa propia del agente Cost. No se indican el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de datos de destilacion ni los hiperparametros de GRPO. El adaptador se presenta explicitamente como punto de partida para entrenamiento adicional, con soporte para inicializar desde el en los scripts `train_sft.py` y `train_grpo.py` del repositorio.

## Capacidades

- Generacion de texto y razonamiento dentro del dominio del agente de gastos Cost.
- Ejecucion de las tareas del agente para el que fue entrenado (gestion de gastos), segun la recompensa definida en el proyecto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende de las capacidades del modelo base y del formato del agente, no documentadas).
- Soporte de agentes y razonamiento multi-paso: orientado a un agente concreto, pero sin detalle de la logica de planificacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Punto de partida para fine-tuning del agente Cost: el adaptador se puede cargar con `--init-adapter` en `train_sft.py` y `train_grpo.py` para continuar el entrenamiento sin partir de cero, lo que reduce el coste computacional frente a entrenar desde el modelo base.
- Fusion e integracion en el modelo base: mediante `merge_lora.py` se puede fusionar el adaptador con Qwen3.5-0.8B para obtener un checkpoint unico que simplifica el despliegue en entornos sin soporte PEFT.
- Investigacion de recetas de destilacion + GRPO: sirve como caso de estudio reproducible de un pipeline de destilacion desde un modelo de 27B seguido de RL con recompensa de agente sobre un modelo de 0.8B.
- Evaluacion de agentes de gestion de gastos: permite medir el comportamiento del agente Cost en tareas de su dominio y comparar frente a variantes posteriores del mismo pipeline.
- Despliegue en entornos con recursos muy limitados: al apoyarse en un modelo base de 0.8B y existir versiones GGUF q4_k_m y q8, es viable en CPU o GPUs de gama baja, aunque para produccion el autor remite a los repos cuantizados.
- Reproducibilidad de experimentos: el adaptador fija el commit exacto del modelo base, lo que facilita reproducir los resultados del proyecto en el futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si; al tratarse de un LoRA sobre un modelo de 0.8B, el peso dominante es el modelo base. Las versiones GGUF publicadas por el autor (q8, q4_k_m) permiten estimar el consumo segun la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable por el tamano del modelo base (0.8B), pero no confirmado en la documentacion.
- Opciones de despliegue: PEFT para cargar el adaptador; llama.cpp u Ollama para las versiones GGUF publicadas en repos separados. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cost-0.8b-lora (este) | adaptador sobre 0.8B | no disponible | apache-2.0 | safetensors (PEFT) | Especializado en el agente Cost; requiere modelo base |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | no disponible en esta ficha | safetensors | Modelo base generico; sin adaptacion al agente |
| kurexi/cost-0.8b-q8 | 0.8B (cuantizado) | no disponible | apache-2.0 (segun repo) | GGUF q8 | Version lista para inferencia del mismo pipeline |
| kurexi/cost-0.8b-q4_k_m | 0.8B (cuantizado) | no disponible | apache-2.0 (segun repo) | GGUF q4_k_m | Version de menor huella para inferencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3.5-0.8B en el commit indicado o fusionar el adaptador; usarlo sin el modelo base produce errores.
- Especializacion estrecha: entrenado para el agente Cost, su comportamiento fuera de ese dominio no esta documentado y probablemente degrade respecto al modelo base.
- Sesgos conocidos: no disponible; no se documenta la composicion del dataset de entrenamiento ni posibles sesgos heredados del modelo de destilacion o del base.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 0.8B especializado, el riesgo en tareas abiertas es presumiblemente alto, aunque no hay evaluacion publicada.
- Limitaciones de contexto e idioma: no disponible; la model card no especifica ventana de contexto ni idiomas.
- Restricciones de licencia: apache-2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen3.5-0.8B, que no se detalla en la informacion disponible.
- Para produccion, el propio autor recomienda usar los GGUF publicados (cost-0.8b-q8, cost-0.8b-q4_k_m) en lugar de este adaptador.
- Repositorio con muy poca traccion (14 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kurexi/cost-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version GGUF q8: https://huggingface.co/kurexi/cost-0.8b-q8
- Version GGUF q4_k_m: https://huggingface.co/kurexi/cost-0.8b-q4_k_m
- Repositorio del proyecto Cost: https://github.com/kurexi/cost
