# audnai/penclaw-c15-offsec-v3-step20

## Resumen

`audnai/penclaw-c15-offsec-v3-step20` es un checkpoint de un modelo de lenguaje de gran escala publicado en Hugging Face por el usuario audnai. Por el identificador y los tags asociados (`kimi_k31`, `custom_code`, cuantización de 8 bits), se trata de una adaptación o fine-tuning del modelo Kimi K3, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Moonshot AI. El nombre "offsec" sugiere un ajuste orientado a tareas de seguridad ofensiva, y "step20" indica que es un checkpoint intermedio de un proceso de entrenamiento por etapas.

El dato más relevante es su escala: 2,78 billones de parámetros totales según los pesos en safetensors, con un repositorio de 1,83 TB. Es, por tanto, un modelo de frontera que no puede ejecutarse en hardware de consumo y que requiere infraestructura de centro de datos con múltiples nodos de GPU. La licencia, los idiomas soportados y la pipeline no están declarados en la información disponible.

El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La relevancia de esta ficha es principalmente documental: permite entender qué es el artefacto, qué se puede esperar de él y qué precauciones tomar, aunque la información pública es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), inferida del tag `kimi_k31` |
| Parametros totales | 2.780.110.363.392 (≈2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits (tag `8-bit`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code` para la carga) |

## Arquitectura y entrenamiento

El tag `kimi_k31` apunta a una base Kimi K3, un transformer MoE de gran escala. El tag `custom_code` indica que el repositorio incluye código propio para definir la arquitectura o el pipeline de carga, por lo que no basta con `transformers` estándar: es necesario confiar en el código del autor o revisarlo antes de ejecutarlo. Los pesos están almacenados en 8 bits, lo que reduce el espacio frente a fp16 pero sigue requiriendo ~1,8 TB en disco.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El sufijo `offsec` y `step20` sugieren un fine-tuning especializado en seguridad ofensiva en un checkpoint intermedio, pero no se dispone de detalles del proceso.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de la base Kimi K3 (no verificable en la información disponible).
- Posible especialización en tareas de seguridad ofensiva (pentesting, análisis de vulnerabilidades), inferida del nombre `offsec`; no confirmada por documentación.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad ofensiva: el modelo podría emplearse para generar y analizar hipótesis de ataque en entornos controlados (laboratorios, CTFs), dado el ajuste sugerido por el nombre. Requiere validación previa de capacidades reales.
- Análisis de código y revisión de vulnerabilidades: un modelo de esta escala puede procesar repositorios grandes si el contexto lo permite; útil en pipelines de auditoría, aunque el contexto no está documentado.
- Evaluación comparativa de modelos de frontera: sirve como referencia en estudios académicos sobre escalado y fine-tuning especializado.
- Generación de documentación técnica de seguridad: redacción de informes de pentesting a partir de notas estructuradas, si el modelo conserva capacidades de texto de la base.
- Investigación sobre alineación y seguridad: estudiar cómo un fine-tuning "offsec" altera el comportamiento de rechazo de un modelo base.
- Despliegue en entornos aislados de I+D: con acceso gated y licencia desconocida, su uso realista es interno y experimental, no producción comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 2,78 billones de parámetros en 8 bits, se necesitan aproximadamente 2,78 TB de VRAM solo para pesos, más overhead de activaciones y KV cache. No cabe en una sola GPU.
- GPU recomendadas: clústeres multi-nodo con H100 (80 GB) o A100 (80 GB); se requieren decenas de GPUs en paralelo (tensor/pipeline parallelism).
- Consumer GPU: no es viable en ninguna GPU de consumo (RTX 4090, 3090, etc.).
- Opciones de despliegue: vLLM o TGI con paralelismo multi-nodo; llama.cpp no es adecuado por escala. El `custom_code` puede requerir un runtime específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| penclaw-c15-offsec-v3-step20 | ≈2,78 B (billones) | no disponible | no disponible | gated |
| Kimi K3 (base) | no disponible en la información | no disponible | no disponible | no disponible |
| Otros MoE de frontera (p. ej. DeepSeek-V3, Mixtral) | no comparable directamente | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; verificar condiciones antes de cualquier despliegue.
- Acceso gated: requiere aceptar términos en Hugging Face; puede haber restricciones adicionales del autor.
- `custom_code`: implica ejecutar código no auditado al cargar el modelo; revisar antes de usarlo en producción.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala, no cuantificado.
- Sesgos desconocidos: sin documentación sobre datos de entrenamiento ni evaluaciones de sesgo.
- Especialización "offsec": un modelo ajustado para seguridad ofensiva puede generar contenido peligroso; usar solo en entornos controlados y con supervisión.
- Checkpoint intermedio (`step20`): puede no representar el estado final del entrenamiento y tener calidad inconsistente.
- Contexto e idiomas no documentados: no planificar producción sin validación empírica.
- Escala extrema: inviable en hardware de consumo; requiere infraestructura de centro de datos.

## Enlaces

- Hugging Face: https://huggingface.co/audnai/penclaw-c15-offsec-v3-step20
