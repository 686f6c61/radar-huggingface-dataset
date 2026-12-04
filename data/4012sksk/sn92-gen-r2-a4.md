# 4012sksk/sn92-gen-r2-a4

## Resumen

sn92-gen-r2-a4 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario 4012sksk en Hugging Face. Con 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), se trata de un modelo de gran tamaño orientado a generación de texto, derivado de una familia que el tag `gemma4` sugiere emparentada con la arquitectura Gemma. El repositorio tiene acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

La información pública disponible es muy limitada. No se han publicado resultados de benchmarks, no consta pipeline declarado, no se especifican idiomas soportados ni detalles del proceso de entrenamiento o de los datos utilizados. La model card únicamente aporta los tags de licencia (Apache 2.0), formato (safetensors) y el modelo base del que deriva.

Por su tamaño y licencia permisiva, el modelo resulta relevante para quienes necesiten un LLM de ~31B con pesos abiertos y posibilidad de uso comercial, si bien la ausencia de documentación técnica y de evaluaciones publicadas obliga a validarlo empíricamente antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere familia Gemma) |
| Parámetros totales | 31.273.088.876 (~31,3B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. El tag `gemma4` en Hugging Face apunta a que el modelo base MachinePulseAI/karpo-decision-31B pertenece o deriva de la familia Gemma, lo que implicaría un transformer decoder-only, pero este extremo no está confirmado en la documentación disponible. Tampoco se detalla si emplea atención con ventana deslizante, atención lineal u otras variantes.

Respecto al entrenamiento, se desconoce el número de tokens utilizados, la composición del dataset, si hubo fases de RLHF, DPO o ajuste supervisado, y qué modificaciones concretas introduce este finetune sobre el modelo base. El nombre `sn92-gen-r2-a4` no aporta pistas verificables sobre la metodología. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva (capacidad inherente a un modelo de ~31B, aunque no documentada explícitamente).
- Razonamiento y respuesta a instrucciones: no confirmado por documentación; depende del finetune aplicado.
- Generación de código: no disponible.
- Matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que la documentación es mínima, los casos de uso deben plantearse como escenarios a validar empíricamente:

- Generación de texto asistida en dominio general: serviría como base para prototipos de escritura y resumen, siempre que las pruebas internas confirmen calidad suficiente.
- Ajuste adicional (fine-tuning) sobre dominio propio: al ser Apache 2.0 y estar en safetensors, puede reentrenarse para tareas específicas con datos propios.
- Investigación sobre ajustes finos de modelos de ~31B: útil para estudiar el efecto de finetunes sobre un base concreto (karpo-decision-31B).
- Despliegue self-hosted para experimentación: el formato safetensors permite cargarlo con frameworks estándar (vLLM, TGI, Transformers) en infraestructura propia.
- Evaluación comparativa de modelos base frente a finetunes: sirve como punto de comparación en estudios de calidad.
- Generación de borradores en pipelines internos: con validación humana obligatoria, dado el riesgo de alucinación no caracterizado.

No se recomienda su uso en producción crítica sin una evaluación previa, dada la ausencia de benchmarks y de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62-63 GB solo para pesos, más overhead de KV cache; requiere GPUs de 80 GB (A100/H100) o múltiples GPUs.
- Cuantización a 8 bits: ~31-33 GB de pesos, cabe en una A100 40 GB o H100 80 GB con margen.
- Cuantización a 4 bits: ~16-18 GB de pesos, podría caber en GPUs consumer de 24 GB (RTX 3090/4090) con contexto limitado.
- GPUs recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2×RTX 4090 con cuantización).
- Despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (previo paso a GGUF). El repo solo contiene safetensors, por lo que para llama.cpp/Ollama habría que convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sn92-gen-r2-a4 | ~31,3B | no disponible | Apache 2.0 | Gated en HF | Finetune de karpo-decision-31B, sin benchmarks |
| MachinePulseAI/karpo-decision-31B | ~31B (base) | no disponible | no disponible | HF | Modelo base del que deriva |
| Gemma 2 27B | 27B | 8K | Gemma license | Abierto | Referencia de la familia Gemma; benchmarks públicos |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Abierto | Alternativa de tamaño similar con benchmarks publicados |

La comparación con Gemma 2 27B y Qwen2.5 32B es orientativa por tamaño y posible parentesco arquitectónico; no se dispone de datos de rendimiento del modelo evaluado para una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card detallada: no hay evidencia pública de calidad, seguridad o alineación.
- Riesgo de alucinación no caracterizado; requiere validación humana en cualquier uso sensible.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento en castellano sin probarlo.
- Longitud de contexto desconocida: limita el diseño de aplicaciones que dependan de ventanas largas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y disponer de cuenta autorizada.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la licencia del base (karpo-decision-31B) antes de explotación comercial.
- Repositorio con muy pocas descargas (2) y sin likes: no hay comunidad que haya validado el modelo; el soporte es inexistente.
- Fecha de creación futura respecto a la información habitual (2026): conviene confirmar la integridad y procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-a4
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
