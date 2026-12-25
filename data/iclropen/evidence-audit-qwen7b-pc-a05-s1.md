# iclropen/evidence-audit-qwen7b-pc-a05-s1

## Resumen

`evidence-audit-qwen7b-pc-a05-s1` es un adaptador LoRA entrenado sobre Qwen2.5-VL-7B-Instruct (Qwen, Alibaba) para la tarea de video temporal grounding, es decir, localizar el intervalo temporal de un evento descrito en texto dentro de un vídeo. Lo desarrolla el equipo del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), y forma parte de la release anónima de revisión del trabajo.

El problema que aborda es el de la "dependencia de evidencia": un modelo puede acertar el intervalo por sesgos del prompt o del dataset sin estar realmente mirando el vídeo. El adaptador se entrena con un objetivo placebo-controlado (peso α sobre la verosimilitud de la respuesta más márgenes por operador de edición) para forzar que la respuesta anotada sea más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en un vídeo con el evento editado.

Es relevante ahora porque ofrece un punto de partida reproducible y ligero (repo de 0,2 GB, LoRA r=16) para evaluar y entrenar grounding temporal fiable en Charades-STA, con ganancia reportada de +5,9 puntos de R@0.5 sobre el base (56,6% frente a 50,7%) y métricas de dependencia de evidencia Γ positivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | no disponible (adaptador r=16 sobre modelo base de 7B; repo de 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no especificados; el adaptador en bfloat16 se aplica sobre el base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-VL-7B-Instruct y ajusta las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. Los pesos LoRA torre de visión quedaron a cero: los entrenamientos con transformers 4.51 usaron gradient checkpointing, bajo el cual los pesos LoRA de la torre de visión no reciben gradiente, por lo que el adaptador solo modifica el modelo de lenguaje. Hiperparámetros LoRA: r=16, alpha=32, dropout 0,05.

El entrenamiento emplea el objetivo placebo-controlado descrito en la Sección 4 del paper: conserva la verosimilitud de la respuesta ponderada por α y añade dos márgenes por operador de edición (la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo fuera del evento que en el vídeo con el evento editado), con un hinge que limita la caída bajo la edición placebo a 1.25 × caída de referencia + 0.10. Ajustes: α=0.5, β=0.1, pesos de operador con Group-DRO, 2.400 pares de entrenamiento de Charades-STA, 300 pasos, acumulación de gradiente 8, learning rate 5e-6, seed 1, operadores de edición swap, mask, blur, tshift y shuffle (dos por ejemplo), vídeo a 2 fps y máximo 768 frames, plantilla de prompt `timer1_default`, trainer `code/27_papo_train_qcdro_v3seln.py`.

## Capacidades

- Localización de intervalos temporales (video temporal grounding) en vídeo a partir de una consulta textual, con salida parseable en el 97,9% de las respuestas.
- Auditoría de dependencia de evidencia: el adaptador está diseñado para que las métricas Γ (mask, swap) midan si el modelo usa realmente el contenido del vídeo.
- Razonamiento multimodal limitado al idioma/vídeo heredado de Qwen2.5-VL-7B-Instruct; el adaptador no añade capacidades nuevas fuera del grounding.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Entrada de vídeo: 2 fps, hasta 768 frames.

## Casos de uso

- Búsqueda de momentos en archivos de vídeo: dado un vídeo y una consulta ("una persona abre una puerta"), el adaptador devuelve el intervalo temporal; es adecuado porque se entrena específicamente en Charades-STA y muestra +5,9 puntos de R@0.5 sobre el base.
- Evaluación de fiabilidad de modelos de grounding: el adaptador y sus scripts de auditoría (Γ mask/swap) permiten comprobar si un modelo acierta mirando el vídeo o por sesgo del prompt, útil en investigación y control de calidad.
- Recorte automático de materiales audiovisuales: localizar el tramo relevante antes de un pipeline de edición o generación de clips, aprovechando la salida estructurada de intervalos.
- Anotación asistida de datasets: preetiquetar intervalos en vídeos nuevos a partir de descripciones, reduciendo el coste de anotación manual en Charades-STA u otros conjuntos similares.
- Detección de ediciones y manipulación: comparando respuestas sobre vídeo limpio y vídeo editado (mask, blur, shuffle), se pueden señalar segmentos donde el modelo cambia su predicción, útil en verificación de contenido.
- Investigación reproducible en ICLR/harness académico: el adaptador se carga con transformers 4.51.3 y peft 0.20 para replicar las tablas del paper (Tabla 24, Apéndice F).
- Integración como complemento en pipelines QA de vídeo: se aplica sobre Qwen2.5-VL-7B-Instruct y puede servir de referencia frente al base en tareas de localización temporal.

## Benchmarks y rendimiento

| Metrica | Adaptador reentrenado (este repo) | Base Qwen2.5-VL-7B-Instruct | Seed-0 principal |
|---|---|---|---|
| R@0.5 (3.720 preguntas test Charades-STA, 2 fps, greedy) | 56,6% (+5,9 puntos [4,8; 7,2] sobre base) | 50,7% | no disponible |
| Γ mask (nats/token, 200 primeras preguntas test, n=108) | +1,50 [1,26; 1,75] | referencia | +1,62 (n=108) |
| Γ swap (mismo protocolo) | +1,42 [1,25; 1,58] | no disponible | no disponible |
| Respuestas con intervalo parseable | 97,9% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: modelo base de 7B en bfloat16 (aprox. 14 GB de pesos) más el adaptador LoRA de 0,2 GB; el total dependerá de la cuantización elegida para el base.
- GPU recomendadas: A100 40/80 GB o H100 para mayor throughput; RTX 4090 (24 GB) para inferencia en bfloat16 del base con margen ajustado.
- En consumer GPU: sí, si se cuantiza el base (por ejemplo 4-bit) o se dispone de 24 GB de VRAM; el adaptador es ligero.
- Opciones de despliegue: transformers 4.51.3 + peft 0.20.0 es el entorno probado; vLLM/llama.cpp/Ollama/TGI no están verificados en la información disponible.
- Latencia y throughput: no disponibles; la entrada de vídeo a 2 fps y hasta 768 frames condiciona fuertemente el coste por consulta.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Licencia | Rendimiento |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-s1 (este repo) | LoRA PEFT sobre VLM | Qwen2.5-VL-7B-Instruct | LoRA r=16, 0,2 GB | apache-2.0 | R@0.5 56,6% en Charades-STA; Γ mask +1,50 |
| evidence-audit-qwen7b-pc-a05-s0 | LoRA PEFT sobre VLM | Qwen2.5-VL-7B-Instruct | no disponible | no disponible | Γ mask +1,62 (n=108); R@0.5 no disponible |
| Qwen2.5-VL-7B-Instruct (base) | VLM completo | — | — | no disponible en la información proporcionada | R@0.5 50,7% en Charades-STA |
| Otros adaptadores de grounding comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen2.5-VL-7B-Instruct y aplicar el adaptador; sin el base no funciona.
- Compatibilidad de versión: adaptadores guardados con transformers 4.51 y 5 usan nombres de módulos distintos; cargar el adaptador con la versión equivocada no da error pero deja los pesos LoRA sin usar. Usar transformers 4.51.3 y peft 0.20, y comprobar con `tools/check_lora_keys.py`.
- El adaptador solo modifica el modelo de lenguaje; los pesos LoRA de la torre de visión son cero por el gradient checkpointing.
- El adaptador detrás de los números del paper no se conservó; este checkpoint es un reentrenamiento con el mismo código, datos, ajustes, seed y orden de ejemplos. Los números del paper proceden del run original.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; como VLM base, puede generar intervalos plausibles sin evidencia real, motivo por el que se audita Γ.
- Evaluación limitada a Charades-STA; no hay datos de generalización a otros conjuntos, idiomas o dominios.
- Licencia apache-2.0; conviene verificar la licencia del modelo base Qwen2.5-VL-7B-Instruct antes de uso comercial.
- La release es una copia anónima de revisión de ICLR 2027; el paper fue aceptado y liberado con nombres de autores, pero el checkpoint se mantiene sin cambios.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código y evaluación (espejo): https://huggingface.co/iclropen/evidence-audit-code
