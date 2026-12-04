# 4012sksk/sn92-gen-r2-w1

## Resumen

sn92-gen-r2-w1 es un modelo de lenguaje de aproximadamente 31.270 millones de parametros publicado por el usuario 4012sksk en Hugging Face. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, segun indican las etiquetas de la model card, y se distribuye en formato safetensors con un repositorio de 62,6 GB, lo que sugiere pesos en precision de 16 bits. La licencia declarada es Apache 2.0 y el acceso esta restringido: es necesario aceptar condiciones en la plataforma para descargarlo.

La informacion publica disponible es muy limitada. No se especifica la arquitectura interna mas alla de la etiqueta "gemma4", no se documentan los idiomas soportados, no hay pipeline declarado y no se han publicado resultados de benchmarks ni detalles sobre el proceso de entrenamiento o los datos utilizados. El modelo acumula 13 descargas y ningun "like" en el momento de la consulta, lo que apunta a un artefacto reciente o de circulacion reducida.

Por tanto, esta ficha se construye a partir de los metadatos verificables del repositorio y de las convenciones habituales de la familia Gemma, marcando explicitamente como "no disponible" todo aquello que la model card no documenta. Cualquier evaluacion de calidad, sesgos o rendimiento real requerira probar los pesos directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta "gemma4"; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (~31,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente bf16/fp16 por el tamano de 62,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible es la etiqueta "gemma4", que vincula el modelo a la familia Gemma de Google. El recuento de parametros (31,3 mil millones) y el tamano del repositorio (62,6 GB) son coherentes con un transformer decoder-only con pesos en 16 bits, pero no se confirma ni el numero de capas, ni las dimensiones ocultas, ni el mecanismo de atencion, ni si incorpora componentes hibridos o de atencion lineal.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Se sabe unicamente que es un fine-tune del modelo MachinePulseAI/karpo-decision-31B, cuyo origen y metodologia tampoco se detallan en la informacion proporcionada. No hay evidencia publica de innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable por tratarse de un modelo de lenguaje de 31 mil millones de parametros, aunque no hay documentacion especifica.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Matematicas: no confirmado.
- Vision: no disponible; no se menciona ningun encoder multimodal.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Evaluacion comparativa de fine-tunes: usar el modelo como punto de comparacion frente al base MachinePulseAI/karpo-decision-31B para medir el efecto del ajuste, dado que comparte el mismo recuento de parametros.
- Investigacion sobre alineacion y ajuste fino: al ser un fine-tune con licencia Apache 2.0, puede servir para estudiar como cambia el comportamiento respecto al modelo original en tareas controladas.
- Generacion de texto en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin las restricciones de otras familias, siempre que se verifiquen las condiciones de acceso gated.
- Despliegue en infraestructura propia de 31B: con cuantizacion a 8 o 4 bits puede ejecutarse en una o dos GPU de 24-48 GB, util para prototipos internos que no pueden enviar datos a APIs externas.
- Base para nuevos fine-tunes: al estar en safetensors y con licencia permisiva, es un punto de partida razonable para ajustes especificos de dominio, aunque conviene validar primero su calidad base.
- Experimentacion academica: util para estudiar el comportamiento de modelos de ~31B en tareas de generacion y evaluar la variabilidad entre fine-tunes de un mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 62-63 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 80 GB o mas (A100 80GB, H100 80GB) o reparto multi-GPU.
- Cuantizacion a 8 bits: ~31-32 GB de pesos; cabe en una A100 40GB o en dos RTX 4090 de 24 GB.
- Cuantizacion a 4 bits: ~16-18 GB de pesos; cabe en una RTX 4090, RTX 3090 o similar con margen limitado para contexto largo.
- GPU consumer: si, con cuantizacion 4 bits en GPUs de 24 GB; en 8 bits requiere dos GPUs consumer o una profesional.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en principio con safetensors/transformers, aunque no hay confirmacion de soporte especifico para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| sn92-gen-r2-w1 | ~31,3B | no disponible | Apache 2.0 | Gated | Fine-tune de karpo-decision-31B |
| MachinePulseAI/karpo-decision-31B | ~31B (presumible) | no disponible | no disponible | no disponible | Modelo base del anterior |
| Gemma 2 27B (referencia de familia) | 27B | 8K (tipico) | Gemma license | Abierto | Familia citada por la etiqueta "gemma4" |
| Modelos ~30B de proposito general | 30-34B | variable | variable | variable | Categoria de tamano equivalente |

La comparacion cuantitativa no es posible: no hay benchmarks publicados para sn92-gen-r2-w1 ni datos verificables del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card detallada, ni benchmarks, ni descripcion de datos de entrenamiento, lo que impide evaluar su calidad antes de desplegarlo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada no puede acotarse su magnitud.
- Sesgos desconocidos: al no documentarse la composicion del dataset ni el proceso de alineacion, no es posible identificar sesgos conocidos.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del ingles.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatizacion de despliegues.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar que el modelo base MachinePulseAI/karpo-decision-31B permite la relicencia; si el base tuviera otra licencia, la cadena de licencias podria no ser valida.
- Procedencia incierta: el autor (4012sksk) no tiene historial publico verificable en la informacion disponible, y el modelo tiene muy poca traccion (13 descargas, 0 likes), lo que aconseja tratar los pesos con cautela en produccion.
- Sin garantias de soporte: no hay repositorio de codigo, issues ni comunidad asociada documentada.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-w1
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
