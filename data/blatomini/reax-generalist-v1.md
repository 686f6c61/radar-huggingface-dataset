# Blatomini/reax-generalist-v1

## Resumen

Reax-generalist-v1 es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario Blatomini en Hugging Face bajo licencia Apache 2.0. Con 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), se posiciona en la categoría de modelos densos de gran tamano, orientado a tareas de propósito general. El tag `gemma4` sugiere que la arquitectura subyacente deriva de la familia Gemma, aunque la model card pública no detalla la arquitectura exacta.

El modelo se distribuye exclusivamente en formato safetensors, con un repositorio de 62,6 GB, lo que es coherente con pesos en precisión completa (FP16/BF16) para un modelo de 31B. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. En el momento de redactar esta ficha no registra descargas ni likes, y la información pública disponible es muy limitada: no se especifican idiomas soportados, pipeline, datos de entrenamiento ni resultados de benchmarks.

Por su tamano y su naturaleza de fine-tune sobre un modelo base propietario de terceros, resulta relevante para equipos que ya trabajen con la familia karpo-decision o Gemma y busquen una variante afinada para tareas generalistas, aunque la ausencia de documentación técnica y de métricas publicadas obliga a una evaluación empírica antes de considerarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `gemma4` sugiere base tipo Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. El tag `gemma4` en Hugging Face apunta a que el modelo base MachinePulseAI/karpo-decision-31B podría derivar de la familia Gemma, pero no hay confirmación oficial en la información proporcionada. Por el número de parámetros (31,3B) y el tamano del repositorio (62,6 GB), los pesos parecen estar en FP16/BF16, lo que descarta en la distribución original variantes cuantizadas.

Tampoco se documentan los datos de entrenamiento: no se indica el número de tokens utilizados en el ajuste fino, la composición del dataset, ni si hubo etapas de RLHF, DPO o SFT. No se describen innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Toda esta información debe considerarse no disponible hasta que el autor publique una model card detallada.

## Capacidades

- Generación de texto: el modelo es un fine-tune de propósito general, por lo que se espera capacidad de generación de texto libre, aunque no hay evaluación publicada que lo confirme.
- Razonamiento y matemáticas: no hay datos publicados sobre rendimiento en tareas de razonamiento o matemáticas.
- Generación de código: no confirmada en la documentación disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación interna de fine-tunes: dado que es un ajuste sobre karpo-decision-31B, puede usarse para comparar el efecto del fine-tune frente al modelo base en tareas internas de la organización, siempre que se acepte la licencia y se validen los pesos.
- Prototipado de asistentes conversacionales: un modelo denso de 31B puede emplearse en entornos de desarrollo para prototipar chat multi-turno, aunque la ausencia de benchmarks obliga a medir calidad antes de desplegarlo.
- Generación de texto en pipelines de investigación: útil como baseline en experimentos de NLP donde se necesite un modelo de ~31B con licencia Apache 2.0.
- Fine-tuning posterior: al ser Apache 2.0 y distribuirse en safetensors, puede servir como punto de partida para ajustes adicionales con frameworks como Hugging Face Transformers o PEFT.
- Despliegue en infraestructura propia con vLLM o TGI: el formato safetensors es compatible con servidores de inferencia estándar, lo que facilita su integración en clústeres con GPU de gama alta.
- Docencia y experimentación académica: su licencia permisiva permite su uso en entornos educativos y de investigación sin restricciones comerciales adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62-65 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: ~32-35 GB, viable en una A100 40GB o H100 80GB.
- VRAM estimada en cuantización de 4 bits: ~18-20 GB, viable en RTX 4090 (24 GB) o RTX A6000 (48 GB), aunque no se confirman cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPU consumer (2x RTX 4090) para precisión completa.
- Cabe en GPU consumer: solo con cuantización agresiva (4 bits) en una única RTX 4090; en FP16 requiere varias GPU.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (previo empaquetado), Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Blatomini/reax-generalist-v1 | ~31,3B | No disponible | Apache 2.0 | Gated en HF | Fine-tune de karpo-decision-31B; sin benchmarks |
| MachinePulseAI/karpo-decision-31B | ~31B (estimado) | No disponible | No disponible | No disponible | Modelo base del fine-tune |
| Gemma 2 27B | 27B | 8K | Gemma license | Pública en HF | Alternativa densa de tamano similar con benchmarks publicados |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Pública en HF | Alternativa densa con contexto largo y benchmarks extensos |

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide garantizar su comportamiento en producción.
- Riesgo de alucinación: sin benchmarks ni evaluación de fidelidad, no puede descartarse un comportamiento alucinatorio significativo.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, raza o idioma.
- Limitaciones de contexto e idioma: no se especifica la ventana de contexto ni los idiomas soportados; asumir capacidades multilingües sería una suposición no respaldada.
- Acceso restringido: el repositorio es gated, por lo que la descarga requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización en pipelines de CI/CD.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base karpo-decision-31B permita la redistribución bajo esa licencia antes de un uso comercial.
- Sin descargas ni validación comunitaria: al no tener adopción registrada, no existe evidencia externa de su calidad o estabilidad.
- Posible dependencia de la arquitectura Gemma: si el tag `gemma4` es correcto, podrían aplicar restricciones adicionales de la licencia original de Gemma que entren en conflicto con la Apache 2.0 declarada.

## Enlaces

- Hugging Face: https://huggingface.co/Blatomini/reax-generalist-v1
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
