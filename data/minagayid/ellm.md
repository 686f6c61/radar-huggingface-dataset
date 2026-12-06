# minagayid/ELLM

## Resumen

ELLM (Evolving Large Language Model) v0.2.0 es un adaptador PEFT LoRA de investigación publicado por el usuario minagayid sobre el checkpoint base SmolLM2-135M-Instruct de HuggingFaceTB. No es un modelo fundacional entrenado desde cero, sino un adaptador de 135M parámetros base más un pequeño módulo LoRA orientado a una tarea de triaje de estados de evidencia con cuatro etiquetas (`RELEASE`, `WAIT`, `ABSTAIN`, `HUMAN_REVIEW`) a partir de metadatos estructurados.

El modelo es relevante como caso de estudio de gobernanza de modelos: su propia model card documenta que el adaptador falló la promoción a producción. En la evaluación retenida sintética clasificó 177 de 192 ejemplos no liberables como `RELEASE` (92,2%), con una precisión exacta de 79/256 (30,9%) y un recall del 0% para `WAIT` y `ABSTAIN`. El autor lo etiqueta explícitamente como `research-prototype`, `failed-promotion` y `not-ready-for-deployment`.

El repositorio incluye además un adaptador experimental separado para Qwen3-14B orientado a uso de herramientas (tool use), también con puerta de promoción fallida. La licencia es Apache-2.0 y el tamaño del repositorio es de 0,0 GB, ya que no duplica el checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con adaptador PEFT LoRA |
| Parametros totales | 135M (modelo base) + adaptador LoRA (tamaño no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card del base indica inglés; esta release no tiene resultados multilingües) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), base en safetensors |
| Libreria | peft, transformers |
| Pipeline | text-generation |
| Revision base fijada | 12fd25f77366fa6b3b4b768ec3050bf629380bac |
| Descargas | 79 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se monta sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135M parámetros. La capa LoRA se entrena exclusivamente con ejemplos sintéticos generados de forma procedural mediante `training/synthetic_data.py`; no se usa texto web ni datasets de terceros. El entrenamiento requiere GPU CUDA local y se detiene intencionadamente si no hay CUDA disponible, sin fallback a servicios de pago.

La tarea objetivo es un triaje asesor de cuatro etiquetas a partir de metadatos de evidencia estructurada. La model card describe una puerta determinista de evidencia como autoridad final de liberación, independiente del adaptador, con umbrales conservadores: al menos 30 días de observación y verificación de la afirmación, cuatro registros de soporte firmados y frescos, tres editores y grupos de independencia, una fuente primaria, atestaciones válidas de fuente/reutilización/privacidad y ausencia de contradicciones no resueltas. No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y clasificación de etiquetas sobre metadatos de evidencia estructurada.
- Triaje asesor en cuatro categorías: `RELEASE`, `WAIT`, `ABSTAIN`, `HUMAN_REVIEW`.
- Fallo cerrado: el objeto de predicción expone `label=None` si la salida no coincide exactamente con una etiqueta permitida.
- Integración con PEFT y transformers mediante `LocalTriageAdvisor`.
- No añade conocimiento web general ni percepción visual.
- No incluye ejecutor de acciones ni runtime de permisos.
- No hay soporte documentado de tool calling, agentes multi-paso ni modo thinking en el adaptador raíz.
- El subdirectorio `qwen3-14b-agentic` contiene un adaptador separado para tool use sobre Qwen3-14B, con precisión de primera herramienta de 23/24 (95,83%) frente a 24/24 del base.

## Casos de uso

- Evaluación de gobernanza de modelos: sirve como ejemplo reproducible de un adaptador que falla su puerta de promoción y de cómo documentar el rechazo con métricas exactas.
- Investigación sobre sesgo de etiqueta: el colapso hacia `RELEASE` (177/192) permite estudiar desequilibrios en datos sintéticos y calibración de clasificadores pequeños.
- Docencia en PEFT y LoRA: el repositorio incluye scripts de generación de datos, entrenamiento y evaluación deterministas, útil para reproducir el pipeline completo en una GPU consumer.
- Pruebas de integración de fallo cerrado: el comportamiento `label=None` ante salidas inválidas es un patrón reutilizable en sistemas que deben abstenerse ante incertidumbre.
- Comparación base frente a adaptador: permite medir si el fine-tuning degrada una tarea concreta, como ocurre en el adaptador Qwen3-14B (24/24 a 23/24).
- Prototipado de triaje humano-en-el-bucle: el flujo deriva casos de alto riesgo y acciones no informativas a revisión humana, sin ejecutar acciones.
- Estudio de puertas deterministas de evidencia: los umbrales configurables (30 días, cuatro registros firmados, tres editores) sirven como referencia para diseñar verificaciones independientes del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision exacta (held-out, 256 ejemplos) | 79/256 (30,9%) |
| Ejemplos no liberables etiquetados como `RELEASE` | 177/192 (92,2%) |
| Recall `WAIT` | 0% |
| Recall `ABSTAIN` | 0% |
| Primera herramienta correcta (adaptador Qwen3-14B) | 23/24 (95,83%) |
| Primera herramienta correcta (base Qwen3-14B) | 24/24 (100%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible. El autor advierte que el benchmark cerrado es un juguete y no evidencia precisión factual ni seguridad real.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador raíz: muy baja, en el orden de 1 GB o menos para el base de 135M en fp16, más el adaptador LoRA.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el entrenamiento requiere CUDA local.
- Cabe en GPU consumer: sí, en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: PEFT + transformers mediante `LocalTriageAdvisor`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El adaptador Qwen3-14B requiere hardware muy superior; no se detalla VRAM en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| ELLM (este) | 135M base + LoRA | No disponible | Triaje de evidencia | Apache-2.0 | Promocion rechazada |
| SmolLM2-135M-Instruct | 135M | No disponible | Instrucciones generales | Apache-2.0 | Base estable |
| Qwen3-14B | 14,8B | No disponible | Tool use / agentes | No disponible | Base estable |
| Adaptador ELLM Qwen3-14B | 14,8B base + LoRA | No disponible | Tool use | Apache-2.0 | Promocion rechazada |

## Limitaciones y advertencias

- El adaptador falló la promoción y no debe usarse para decisiones operativas; su etiqueta nunca autoriza una publicación ni una acción.
- Sesgo severo hacia `RELEASE`: 92,2% de ejemplos no liberables clasificados como liberables y recall nulo en `WAIT` y `ABSTAIN`.
- Precisión exacta del 30,9%, muy por debajo de un umbral razonable para producción.
- Entrenado solo con datos sintéticos generados proceduralmente; no hay validación con datos reales.
- No añade conocimiento web general ni percepción visual.
- No dispone de resultados de calidad multilingüe ni árabe, pese a que el base está etiquetado en inglés.
- No incluye ejecutor de acciones ni runtime de permisos; cualquier acción externa queda fuera del alcance.
- Los umbrales de la puerta de evidencia son conservadores pero no están calibrados empíricamente.
- El adaptador Qwen3-14B tampoco supera su puerta de promoción y se publica solo para evaluación controlada.
- No se documenta restricción adicional de uso comercial más allá de Apache-2.0, pero el estado de investigación desaconseja cualquier uso operativo.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/ELLM
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Carpeta adaptador Qwen3-14B: https://huggingface.co/minagayid/ELLM/tree/main/qwen3-14b-agentic
- Modelo Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Referencia arXiv 2005.11401: https://arxiv.org/abs/2005.11401
- Referencia arXiv 2310.01798: https://arxiv.org/abs/2310.01798
