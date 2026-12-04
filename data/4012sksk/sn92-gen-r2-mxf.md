# 4012sksk/sn92-gen-r2-mxf

## Resumen

sn92-gen-r2-mxf es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) publicado en Hugging Face por el usuario 4012sksk. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, del que hereda la arquitectura y el entrenamiento base. La etiqueta "gemma4" en los metadatos sugiere que la familia subyacente deriva de la arquitectura Gemma, aunque no se dispone de documentación oficial que lo confirme.

El modelo se distribuye en formato safetensors, con un repositorio de 62,6 GB, lo que es coherente con pesos en precisión de 16 bits para 31,3 mil millones de parámetros. La licencia declarada es Apache 2.0, si bien el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

La información pública disponible es muy limitada: no hay model card descriptiva, no se declaran idiomas soportados ni pipeline, y el modelo acumula únicamente 2 descargas y 0 likes desde su creación el 1 de diciembre de 2026. Esto lo convierte en una publicación de nicho, probablemente experimental, sin validación comunitaria ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "gemma4"; sin confirmación documental) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. Los metadatos lo etiquetan como "gemma4" y lo vinculan como fine-tune de MachinePulseAI/karpo-decision-31B, pero no se documenta si se trata de un transformer denso, un modelo con mezcla de expertos o una variante híbrida. Tampoco se especifican la longitud de contexto nativa, la composición del dataset de entrenamiento ni el número de tokens utilizados.

Respecto al proceso de ajuste, no hay información sobre si se emplearon técnicas de alineación como RLHF, DPO o instrucción supervisada, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Cualquier afirmación al respecto sería especulativa y no se incluye en esta ficha.

## Capacidades

- Generación de texto: capacidad esperable por el tamaño y la familia del modelo base, aunque no verificada documentalmente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que no existe documentación sobre capacidades verificadas, los siguientes casos son escenarios plausibles para un modelo denso de ~31 B parámetros, no garantías de funcionamiento:

- Experimentación e investigación: servir como punto de partida para estudiar el efecto de fine-tunes sobre el modelo base karpo-decision-31B, comparando comportamientos antes y después del ajuste.
- Generación de texto asistida en entornos controlados: desplegar el modelo en un entorno interno para tareas de redacción y resumen, validando previamente la calidad con evaluaciones propias.
- Evaluación comparativa de fine-tunes: incluirlo como candidato en un banco de pruebas junto a otros derivados del mismo modelo base para medir degradación o mejora.
- Prototipado de asistentes conversacionales: aprovechar el tamaño de 31 B para conversaciones multi-turno, siempre que se confirme empíricamente la ventana de contexto.
- Fine-tuning posterior específico de dominio: al estar bajo Apache 2.0 y en safetensors, puede reajustarse con herramientas estándar (por ejemplo, PEFT/LoRA) para tareas concretas.
- Despliegue en infraestructura propia con vLLM o TGI: el formato safetensors facilita la carga en servidores de inferencia, aunque requiere GPU de alta capacidad.

En todos los casos es imprescindible una evaluación previa, dado que no hay benchmarks ni model card que respalden el comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 62-64 GB solo para pesos, más overhead de activaciones y caché KV.
- Cuantización a 8 bits: en torno a 32-34 GB de VRAM.
- Cuantización a 4 bits: en torno a 17-19 GB de VRAM (viable en GPUs consumer de gama alta con 24 GB, como RTX 3090/4090, con margen ajustado).
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPUs de 24-48 GB para fp16; para cuantización 4 bits, RTX 4090, RTX 3090 o L40S.
- Cabe en GPU consumer: sí, únicamente con cuantización agresiva (4 bits) y en tarjetas de 24 GB o más.
- Opciones de despliegue: vLLM y TGI para safetensors en fp16; llama.cpp u Ollama requerirían conversión previa a GGUF, que no se ofrece en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Benchmarks publicados |
|---|---|---|---|---|---|
| sn92-gen-r2-mxf | ~31,3 B | no disponible | Apache 2.0 | Gated | No |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B (presumible) | no disponible | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Abierto | Sí (publicados por Google) |
| Qwen2.5 32B (referencia de tamano) | 32,5 B | 128K | Apache 2.0 | Abierto | Sí |

La comparativa con Gemma 2 27B y Qwen2.5 32B se ofrece solo como referencia de categoría por tamaño; no implica que sn92-gen-r2-mxf comparta arquitectura o rendimiento con ellos. No se dispone de datos que permitan una comparación cuantitativa real.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentación sobre entrenamiento, datos, sesgos ni evaluación, lo que impide conocer sus limitaciones reales.
- Riesgo elevado de alucinación: sin benchmarks ni evaluaciones publicadas, no puede descartarse un comportamiento degradado tras el fine-tune.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, raza, idioma o ideología.
- Idiomas no declarados: se desconoce qué lenguas soporta y con qué calidad; el castellano no está confirmado.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Licencia Apache 2.0 declarada, pero al ser un derivado de MachinePulseAI/karpo-decision-31B conviene verificar que la licencia del modelo base permite la redistribución y el uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en pipelines.
- Sin validación comunitaria: 2 descargas y 0 likes indican ausencia de revisión por terceros; no debe usarse en producción sin una evaluación exhaustiva propia.
- Fecha de creación futura en los metadatos (2026-12-01): conviene tratar los metadatos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-mxf
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
