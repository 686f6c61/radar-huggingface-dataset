# Abhayn01/ARKA-v3-Base-CPT

## Resumen

ARKA-v3-Base-CPT es un modelo de lenguaje publicado en Hugging Face por el usuario Abhayn01 bajo el identificador `Abhayn01/ARKA-v3-Base-CPT`. Por la nomenclatura del repositorio, se trata de un modelo base entrenado mediante continued pre-training (CPT), es decir, un modelo preentrenado al que se le ha aplicado una fase adicional de entrenamiento sobre un corpus específico, sin un ajuste posterior de instrucciones o alineación. El repositorio no incluye model card descriptiva, por lo que la mayor parte de los metadatos habituales (arquitectura declarada, idiomas, licencia, pipeline) no están disponibles.

El dato objetivo más relevante es el recuento de parámetros a partir de los pesos en safetensors: 505.661.184 parámetros, es decir, aproximadamente 0,5 mil millones. Se trata, por tanto, de un modelo pequeño, situado en la franja de los modelos compactos que pueden ejecutarse en hardware de consumo. El repositorio ocupa 14,2 GB, un tamaño desproporcionado respecto al número de parámetros, lo que sugiere que contiene múltiples ficheros de pesos (posiblemente varias precisiones o checkpoints) o artefactos adicionales de entrenamiento.

La relevancia de esta ficha es limitada pero necesaria: el modelo tiene 13 descargas y 0 likes en el momento de la consulta, y carece de documentación pública. Cualquier evaluación rigurosa debe partir de la premisa de que se trata de un artefacto de investigación sin garantías de calidad, soporte ni licencia clara, y que su uso en producción requeriría una validación empírica propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `arka_v3` con `custom_code`; no se especifica transformer, MoE ni híbrida) |
| Parámetros totales | 505.661.184 (≈0,5 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 14,2 GB |
| Descargas / likes | 13 / 0 |
| Fecha de creación / actualización | 2026-12-06 / 2026-12-12 |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna. La etiqueta `custom_code` indica que el repositorio incluye código propio necesario para instanciar el modelo, lo que implica que no se carga con una clase estándar de Transformers sin ejecutar código remoto (`trust_remote_code=True`). La etiqueta `arka_v3` apunta a una familia o versión interna del autor, sin documentación asociada.

El sufijo `Base-CPT` sugiere un entrenamiento de continued pre-training sobre un modelo base previo, pero no se especifican el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o variantes de atención eficiente. Con 505 M de parámetros, el modelo encaja en el rango de los transformers densos pequeños, pero esta afirmación es una inferencia por tamaño, no un dato confirmado por el autor.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable en un modelo de lenguaje base, aunque no verificada empíricamente por falta de documentación.
- Razonamiento y matemáticas: sin datos de benchmarks que lo respalden; no se puede afirmar ningún nivel de competencia.
- Generación de código: no documentada.
- Tool calling / function calling: no documentado; los modelos base rara vez lo soportan sin ajuste específico.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el idioma o idiomas de entrenamiento son desconocidos.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Al no ser un modelo ajustado por instrucciones (sufijo `Base`), es previsible que responda mejor a continuación de texto que a instrucciones directas, si bien esto no está confirmado.

## Casos de uso

- Investigación sobre continued pre-training: el modelo puede servir como punto de partida o referencia para estudiar cómo afecta una fase de CPT a un modelo de ~0,5 B, comparando perplejidad antes y después en dominios concretos.
- Experimentación académica con modelos pequeños: su tamaño permite entrenar y evaluar variantes en una sola GPU, útil para trabajos que necesitan un baseline compacto y modificable.
- Fine-tuning específico de dominio: al ser un modelo base, es candidato a ajuste supervisado sobre datos propios (por ejemplo, textos técnicos o legales) para tareas de clasificación o generación acotada.
- Generación de texto asistida en local: con ~0,5 B de parámetros, puede ejecutarse en CPU o en GPU de gama baja para prototipos de autocompletado o generación de borradores sin requisitos de infraestructura.
- Evaluación de riesgos y sesgos en modelos no alineados: útil como caso de estudio de qué comportamientos emergen en un modelo base sin instrucciones ni filtros documentados.
- Reproducción de pipelines de carga con código personalizado: sirve para validar flujos de `trust_remote_code` y empaquetado de arquitecturas no estándar en entornos controlados.
- No se recomienda su uso en atención al cliente, generación de código en producción ni agentes autónomos, dado que no hay evidencia de calidad, alineación ni licencia que lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB solo para pesos (505 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, del orden de 1,5-2,5 GB según longitud de contexto.
- VRAM estimada en fp32: aproximadamente 2 GB para pesos, más overhead; en torno a 3-4 GB en total.
- Cuantización a 8 bits: ~0,5 GB de pesos; a 4 bits: ~0,25-0,3 GB de pesos, si bien no se publican ficheros GGUF y habría que generarlos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) es suficiente; también A100/H100 si se busca throughput agregado en batch.
- Cabe holgadamente en GPU consumer y puede ejecutarse en CPU con llama.cpp u Ollama, siempre que se conviertan los pesos a GGUF.
- Opciones de despliegue: al requerir `custom_code`, la carga con vLLM o TGI no está garantizada y dependerá de que la arquitectura sea compatible; la vía más segura es Transformers con `trust_remote_code=True` o una conversión manual a GGUF para llama.cpp.
- Latencia y throughput: no disponibles; en un modelo de este tamaño, en GPU consumer se espera un throughput alto (decenas a cientos de tokens por segundo), pero es una estimación teórica no medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ARKA-v3-Base-CPT | 505 M | no disponible | no disponible | Hugging Face, 13 descargas | Sin model card; requiere `custom_code` |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base e instruct documentados y con benchmarks |
| SmolLM2-360M | 362 M | 8 192 tokens | Apache 2.0 | Hugging Face | Entrenado sobre trillones de tokens, con variantes instruct |
| TinyLlama-1.1B | 1,1 B | 2 048 tokens | Apache 2.0 | Hugging Face | Algo mayor, con benchmarks publicados |

La comparación es estructural: los tres modelos de referencia tienen documentación, licencia permisiva y resultados publicados, mientras que ARKA-v3-Base-CPT no ofrece ninguno de esos elementos. No se dispone de datos de rendimiento para situarlo frente a ellos.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, idiomas, arquitectura ni intenciones del autor, lo que impide evaluar sesgos de forma sistemática.
- Licencia no especificada: no se puede asumir permiso para uso comercial; en ausencia de licencia explícita, los derechos quedan reservados por defecto en muchas jurisdicciones.
- Riesgo elevado de alucinación y de salidas incoherentes: al ser un modelo base de ~0,5 B sin alineación documentada, es previsible que genere texto plausible pero factualmente incorrecto.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de usarlo en entornos de producción.
- Tamaño del repositorio (14,2 GB) muy superior al esperado para 505 M de parámetros en fp16 (~1 GB), lo que sugiere checkpoints redundantes o artefactos no documentados; conviene inspeccionar los ficheros antes de descargar.
- Idiomas y cobertura lingüística desconocidos: no se puede garantizar un rendimiento aceptable en castellano ni en ningún otro idioma.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no hay evidencia de que el modelo supere a alternativas establecidas de tamaño similar.
- Popularidad muy baja (13 descargas, 0 likes): no hay comunidad, issues ni mantenimiento documentado, lo que reduce la probabilidad de corrección de errores.
- No apto para producción sin una evaluación propia exhaustiva y sin una licencia aclarada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhayn01/ARKA-v3-Base-CPT
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
