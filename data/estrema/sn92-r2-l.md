# estrema/sn92-r2-l

## Resumen

estrema/sn92-r2-l es un modelo de lenguaje de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) publicado en Hugging Face por el usuario estrema. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, del que hereda la arquitectura y el conocimiento base. Los tags del repositorio lo vinculan con el ecosistema Bittensor (subnet 92, sn92) y con "reax", lo que sugiere que su proposito esta ligado a tareas de mineria o validacion dentro de esa red descentralizada de IA.

El modelo se distribuye en formato safetensors, con un repositorio de 62,6 GB, lo que es coherente con un modelo denso de 31B en precision bf16/fp16 (aproximadamente 2 bytes por parametro). La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de poder descargarlo.

La relevancia de esta ficha es limitada por la escasez de informacion publica: no hay model card detallada, no se han publicado benchmarks, no consta el pipeline ni los idiomas soportados, y el modelo no tiene descargas ni likes en el momento de la consulta. Cualquier evaluacion en produccion deberia partir de una validacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda de MachinePulseAI/karpo-decision-31B; tag gemma4) |
| Parametros totales | 31.273.088.876 (31,3B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. Los tags del repositorio incluyen "gemma4" y el modelo base es MachinePulseAI/karpo-decision-31B, por lo que es razonable inferir que se trata de un transformer denso derivado de la familia Gemma, pero no hay confirmacion explicita en la informacion proporcionada. El tamano de 31,3B parametros y el repositorio de 62,6 GB son consistentes con pesos en bf16/fp16 sin cuantizar.

Tampoco consta el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de alineacion. El nombre "sn92-r2-l" y el tag "bittensor" apuntan a un fine-tune orientado a la subnet 92 de Bittensor, probablemente entrenado para una tarea especifica de esa red, pero los detalles no estan publicados en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base karpo-decision-31B, sin detalle publico de su alcance.
- Codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Orientacion a Bittensor subnet 92: el tag "sn92" sugiere uso en tareas de mineria/validacion de esa subnet, sin especificacion publica de la tarea.

## Casos de uso

- Mineria o validacion en Bittensor subnet 92: el modelo parece entrenado especificamente para esta red (tags sn92, reax, bittensor); se usaria como minero o validador ejecutando inferencia sobre las tareas que define la subnet.
- Fine-tune especifico de dominio sobre el modelo base: al ser un fine-tune de karpo-decision-31B con licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en dominios concretos, siempre que se valide su comportamiento.
- Evaluacion comparativa de fine-tunes: util para investigadores que estudien el efecto de fine-tunes sobre modelos base de 31B en tareas de decision.
- Experimentacion en entornos gated: dado el acceso restringido, su uso encaja en equipos que ya aceptan las condiciones y quieren reproducir el pipeline de la subnet.
- Generacion de texto general: si el modelo base conserva sus capacidades, podria emplearse en tareas de generacion y resumen, previa validacion empirica.
- Base para despliegue cuantizado: al estar en safetensors, puede cuantizarse a GGUF/AWQ/GPTQ para inferencia en hardware mas modesto, aunque la calidad tras cuantizacion no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-64 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para contexto corto.
- En cuantizacion 8 bits: en torno a 32-34 GB de VRAM.
- En cuantizacion 4 bits: en torno a 16-18 GB de VRAM, lo que permitiria ejecucion en GPUs consumer de gama alta.
- GPU recomendadas: A100 80GB, H100 80GB o multiples GPUs para precision completa; RTX 4090 (24 GB) solo con cuantizacion 4 bits y contexto limitado.
- Cabe en consumer GPU: si, con cuantizacion agresiva (4 bits) en RTX 4090, RTX 3090 o similares con 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; transformers con accelerate para sharding multi-GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| estrema/sn92-r2-l | 31,3B | no disponible | Apache 2.0 | Gated en HF |
| MachinePulseAI/karpo-decision-31B (base) | ~31B | no disponible | no disponible | HF |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto en HF |

La comparativa con alternativas de la misma categoria no puede completarse con datos de rendimiento porque no se han publicado benchmarks del modelo ni de su base en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay informacion sobre datos de entrenamiento, sesgos, alineacion ni evaluaciones.
- Riesgo de alucinacion: no cuantificado; al ser un fine-tune sin evaluacion publica, el riesgo es desconocido.
- Idiomas y contexto no declarados: no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base karpo-decision-31B no imponga restricciones adicionales que condicionen el uso comercial.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion por terceros.
- Orientacion especifica a Bittensor sn92: fuera de ese contexto, su rendimiento puede no ser competitivo frente a modelos generalistas del mismo tamano.
- Fecha de creacion futura (2026-11-29) en los metadatos: conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/estrema/sn92-r2-l
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor: https://bittensor.com
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
