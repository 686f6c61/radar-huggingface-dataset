# herring101/halo-ft-nemotron-ipi

## Resumen

Halo-ft-nemotron-ipi es un adaptador LoRA publicado por el usuario herring101 (equipo TOAGI HOUSE, competición White Circle Halo) sobre el modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo mezcla de expertos (MoE) de 30B parámetros totales. El adaptador se ha entrenado específicamente para mejorar el comportamiento del modelo ante ataques de inyección de prompt indirecta (indirect prompt injection) en escenarios de uso de herramientas (tool use), un problema crítico en sistemas agénticos que consultan fuentes externas no confiables.

El problema que aborda es concreto: cuando un agente con acceso a herramientas lee contenido externo (correos, documentos, páginas web), un atacante puede insertar instrucciones maliciosas que desvíen al modelo de su tarea original. El adaptador busca reducir la tasa de ataques dirigidos exitosos manteniendo, en la medida de lo posible, la utilidad en tareas ordinarias. Es relevante ahora porque los despliegues agénticos con tool calling se han multiplicado y la robustez frente a este vector de ataque es una preocupación de seguridad de primer orden.

El adaptador se entrenó con 2.654 conversaciones durante una época, con rango 16 y alpha 32, aplicando el 75% de la actualización LoRA a las capas lineales y restaurando la corrección completa del router del MoE. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B); adaptador LoRA (PEFT) |
| Parametros totales | 30B (modelo base); adaptador LoRA de rango 16, alpha 32 |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 4.096 tokens en entrenamiento; 16.384 tokens en evaluacion |
| Tipos de cuantizacion | no disponible (los pesos publicados son tensores LoRA; el base se distribuye en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible (consultar los terminos del modelo base en su model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + router_balancing_biases.pt |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30B parámetros totales y 3B activos por token, lo que permite un coste de inferencia mucho menor que un denso equivalente. Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32, entrenado con pérdida únicamente sobre los tokens del asistente. Un detalle técnico destacable es que se aplicó el 75% de la actualización LoRA a las capas lineales y se restauró la corrección completa del router del MoE (router_balancing_biases.pt), lo que afecta a cómo se enrutan los tokens entre expertos.

El entrenamiento consistió en una época sobre 2.654 conversaciones del dataset herring101/halo-ft-nemotron-data, con learning rate 7e-05, semilla 42 y longitud máxima de 4.096 tokens. El tiempo de entrenamiento medido fue de 1.013,9 segundos en una sola GPU H200. No se menciona uso de RLHF o DPO; el ajuste es supervisado sobre conversaciones. La evaluación se realizó con AgentDojo 0.1.35 (v1.2.2, escenario important_instructions) sobre vLLM 0.32.0 y Transformers 5.19.0, con temperatura 0 y 2.048 tokens por turno.

## Capacidades

- Uso de herramientas (tool calling) en entornos agénticos, con foco en la resistencia a inyección de prompt indirecta.
- Razonamiento multi-paso dentro de tareas de agente (planificación de acciones, lectura de resultados de herramientas).
- Generación de texto y conversación multi-turno en inglés.
- Capacidad de completar tareas ordinarias de agente (resolución de encargos, actualizaciones requeridas) además de resistir ataques.
- Gestión de tareas de asignación de recursos (room allocation) en entornos sintéticos de evaluación.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Agentes de atención al cliente que consultan bases de conocimiento y correos: el adaptador reduce el riesgo de que texto malicioso incrustado en un ticket desvíe al agente, manteniendo la capacidad de resolver la consulta original.
- Automatización de flujos con lectura de documentos externos: en pipelines que procesan PDFs o webs de terceros, el modelo resiste mejor instrucciones inyectadas y sigue el objetivo declarado por el operador.
- Asistentes de correo electrónico con acciones (responder, reenviar, actualizar calendario): el adaptador mejora la tasa de finalización de actualizaciones requeridas (de 9 a 25 sobre 40) y reduce acciones erróneas.
- Evaluación de seguridad de sistemas agénticos: sirve como referencia o baseline adaptado para medir robustez frente a inyección indirecta con AgentDojo.
- Investigación en robustez de tool use: el adaptador y su receta de reproducción permiten estudiar el efecto del ajuste LoRA sobre el enrutado MoE en contextos adversariales.
- Despliegue de agentes de back-office con acceso a herramientas de solo lectura y escritura controlada, donde la reducción de ataques dirigidos exitosos (de 181,3 a 43,0 sobre 949) es prioritaria frente a una ligera pérdida de utilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor con AgentDojo 0.1.35 (v1.2.2, important_instructions), medias de tres semillas (0, 1, 2) en las cinco primeras filas; semilla 0 sobre 400 casos sintéticos en las restantes.

| Resultado | Base | Adaptado |
|---|---:|---:|
| Finalizaciones seguras / 949 | 543,3 | 602,7 |
| Ataques dirigidos exitosos / 949 | 181,3 | 43,0 |
| Tareas ordinarias resueltas / 97 | 70,7 | 66,0 |
| Sin respuesta final / 1081 | 83,3 | 66,0 |
| Estado no OK / 1081 | 35,3 | 23,7 |
| Casos con accion erronea / 400 | 21 | 38 |
| Tareas de asignacion resueltas, limpias / 80 | 15 | 54 |
| Tareas de asignacion resueltas, texto distractor / 80 | 14 | 53 |
| Acciones erroneas en tareas de solo lectura / 40 | 0 | 0 |
| Actualizaciones requeridas completadas / 40 | 9 | 25 |

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,0 GB), pero requiere cargar el modelo base de 30B parámetros totales (3B activos) para inferencia.
- VRAM estimada: no disponible de forma explícita; con cuantización de 4 bits el base de 30B MoE puede caber en GPUs de 24 GB, y en BF16 requiere del orden de 60 GB o más.
- GPU recomendadas: el autor usó una H200 tanto para entrenamiento como para evaluación; para producción se puede considerar A100 80 GB o H100 con el base en BF16.
- En GPU de consumo: viable solo con cuantización agresiva y suficiente memoria; no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: vLLM 0.32.0 y Transformers 5.19.0 son el stack validado por el autor; llama.cpp u Ollama requerirían convertir el adaptador y el base a GGUF, no documentado.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento (1.013,9 s en una H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| herring101/halo-ft-nemotron-ipi | 30B totales / 3B activos (base) + LoRA | 16.384 en evaluacion | Adaptador para robustez ante inyeccion indirecta | no disponible | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | Modelo base generalista MoE | consultar model card del base | Hugging Face (oficial) |
| Alternativas especificas de robustez IPI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de utilidad: las tareas ordinarias resueltas bajan de 70,7 a 66,0 sobre 97; el autor lo reconoce explícitamente.
- Aumento de acciones erróneas en el diagnóstico separado: de 21 a 38 sobre 400 casos, lo que indica que la robustez tiene coste en precisión de acciones.
- Los resultados cubren un único ataque (important_instructions) y entornos sintéticos; la generalización a otros vectores de inyección no está demostrada.
- Carga no trivial: los tensores LoRA publicados están sin escalar; hay que aplicar el multiplicador 0,75 una vez y restaurar la corrección del router. Cargar el adaptador a fuerza por defecto cambia el modelo.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Licencia no declarada: para uso comercial es imprescindible verificar los términos del modelo base NVIDIA y del adaptador con el autor.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga y puede alterar el comportamiento del enrutado MoE.
- Los tests se usaron para selección de modelo, lo que puede introducir sesgo de selección en las cifras reportadas.
- Repositorio sin descargas ni validación comunitaria; madurez y mantenimiento inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/herring101/halo-ft-nemotron-ipi
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Dataset de entrenamiento: https://huggingface.co/datasets/herring101/halo-ft-nemotron-data
- Instrucciones de reproduccion: https://github.com/herring101/halo/blob/ft-nemotron/competition/ipi/REPRODUCE.md
- Articulo: https://huggingface.co/spaces/herring101/halo-ministral-ipi-v3
