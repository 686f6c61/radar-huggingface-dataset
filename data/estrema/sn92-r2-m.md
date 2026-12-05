# estrema/sn92-r2-m

## Resumen

estrema/sn92-r2-m es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario estrema en Hugging Face. Con 31.273.088.876 parámetros totales según los pesos en safetensors, se trata de un modelo de la familia Gemma 4 (etiqueta `gemma4` en el repositorio), reentrenado en el contexto de la subred 92 (sn92) de Bittensor, una red descentralizada de incentivos para modelos de IA. La etiqueta `reax` sugiere que el ajuste se ha realizado con la herramienta Reax, orientada a entrenamiento con refuerzo o preferencias.

El modelo hereda la arquitectura y el tamaño del modelo base karpo-decision-31B, del que no se dispone de documentación pública en la información proporcionada. Su relevancia es acotada: se publica bajo licencia Apache 2.0, pero el acceso está restringido (gated) y el repositorio acumula únicamente 3 descargas y 0 likes en el momento de la consulta. No hay model card sustantiva, pipeline declarado ni idiomas especificados, por lo que la mayor parte de las especificaciones técnicas debe tratarse como no disponible.

La ficha que sigue refleja exclusivamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no puede confirmarse. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la información accesible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiqueta `gemma4`); detalles no disponibles |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

El repositorio declara la etiqueta `gemma4`, lo que sitúa al modelo en la familia Gemma 4 de Google, aunque no se especifica la variante exacta ni la configuración de capas, cabezas de atención o dimensión oculta. El número de parámetros (31,27 mil millones) y el tamaño del repositorio (62,6 GB, coherente con pesos en bf16/fp16) indican un modelo denso de gran tamaño, no una arquitectura de mezcla de expertos, si bien esto no puede confirmarse sin la model card del modelo base.

El ajuste se realiza sobre MachinePulseAI/karpo-decision-31B, del que no se dispone de información pública en esta consulta. La etiqueta `reax` apunta a un entrenamiento con la herramienta Reax, probablemente orientada a ajuste por refuerzo o preferencias, pero no se detallan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni ninguna innovación técnica (decodificación especulativa, atención lineal, etc.). Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base, pero no documentada en el repositorio.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Contexto largo: no disponible.

## Casos de uso

Dado que no se documentan capacidades específicas, los casos de uso que siguen son los habituales para un modelo denso de ~31B con licencia Apache 2.0, y deben validarse empíricamente antes de llevarlos a producción:

- Experimentación en la subred 92 de Bittensor: el modelo está etiquetado con `sn92` y `bittensor`, por lo que su uso previsto es participar en los mecanismos de incentivos de esa subred (minería/validación de respuestas). Es el escenario más directo y coherente con el repositorio.
- Ajuste fino posterior (fine-tuning) sobre dominio propio: al ser Apache 2.0 y safetensors, puede reentrenarse con LoRA/QLoRA en infraestructura con varias GPU para tareas específicas de clasificación de decisiones o generación guiada.
- Generación de texto asistida en pipelines internos: con 31B parámetros y pesos en bf16, puede desplegarse en servidores con GPU de 80 GB para tareas de resumen, redacción o extracción, siempre que se valide su calidad.
- Investigación sobre ajuste por refuerzo: la etiqueta `reax` lo hace interesante como objeto de estudio de metodologías de alineación, comparando su comportamiento con el modelo base karpo-decision-31B.
- Evaluación comparativa de modelos de ~30B: sirve como punto de comparación en estudios de rendimiento frente a otros modelos densos de tamaño similar, dado su tamaño de pesos conocido.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial sin las restricciones de licencias tipo Gemma original, lo que facilita su integración en productos propietarios (previa verificación de la licencia del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, más overhead de caché KV; se recomienda al menos 80 GB por GPU o reparto multi-GPU.
- Cuantización a 8 bits: ~31-35 GB de pesos, viable en una A100 40 GB o H100 40/80 GB.
- Cuantización a 4 bits: ~16-18 GB de pesos, viable en RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen limitado para contexto largo.
- GPU recomendadas: H100 80 GB, A100 80 GB, A100 40 GB (8 bits), RTX 4090/3090 (4 bits).
- Despliegue: vLLM o TGI para bf16 en servidores; llama.cpp/Ollama para cuantizaciones GGUF (no publicadas en el repo, habría que generarlas).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| estrema/sn92-r2-m | 31,27B | no disponible | Apache 2.0 | Gated | Finetune de karpo-decision-31B, etiqueta Gemma 4 |
| MachinePulseAI/karpo-decision-31B | ~31B (base) | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma License | Abierto | Modelo denso comparable en tamaño; licencia más restrictiva |
| Qwen 2.5 32B (referencia de familia) | 32,5B | 128K | Apache 2.0 | Abierto | Alternativa densa de tamaño similar con contexto largo documentado |

La comparación con Gemma 2 27B y Qwen 2.5 32B se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre datos de entrenamiento, sesgos, idiomas o evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación: desconocido y no evaluado; no debe asumirse fiabilidad en dominios factuales sin validación.
- Sesgos: no documentados; el ajuste sobre un modelo base opaco puede heredar sesgos no identificados.
- Licencia: Apache 2.0 en este repositorio, pero debe verificarse la licencia del modelo base karpo-decision-31B, ya que podría imponer restricciones adicionales.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Idiomas: no declarados; el comportamiento multilingüe es incierto.
- Contexto: no disponible; planificar despliegues asumiendo ventanas cortas hasta confirmarlo.
- Madurez: 3 descargas y 0 likes indican un modelo recién publicado y sin validación comunitaria.
- Uso en producción: no recomendado sin una evaluación propia exhaustiva de calidad, seguridad y latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/estrema/sn92-r2-m
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (red de incentivos): https://bittensor.com
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
