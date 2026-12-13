# guicybercode/br-sovereign-llm-research

## Resumen

BR Sovereign LLM es un proyecto de investigación publicado en Hugging Face por el usuario guicybercode que no contiene pesos entrenados, sino el protocolo, el pipeline de código, las configuraciones y el manuscrito para entrenar un modelo de lenguaje en portugués brasileño desde cero sobre infraestructura local o nacional. El objetivo declarado es la "soberanía operativa": capacidad de entrenar, recuperar, evaluar y servir el modelo sin depender de servicios cloud externos obligatorios, manteniendo trazabilidad legal y técnica de cada artefacto.

El repositorio se organiza en torno a una escalera de escalas de modelo (nano de 20-30M de parámetros hasta stretch de unos 7B), todas basadas en una familia de decoder estilo Llama con atención causal, RMSNorm, RoPE, SwiGLU y grouped-query attention, con contexto fijado en 2.048 tokens para evitar confundir escala de modelo con longitud de contexto en los experimentos de scaling.

Es relevante ahora porque aborda un problema poco tratado en la literatura: la procedencia y los derechos documentales del corpus como requisito de primer nivel, rechazando explícitamente agregados web masivos (Common Crawl, mC4, OSCAR, CulturaX, BrWaC, GigaVerbo) cuya licencia no cubre cada texto subyacente. El estado del proyecto es un manuscrito pre-arXiv versión 1.0.0, sin identificador arXiv asignado y sin métricas de calidad a escala objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: atención causal, RMSNorm, RoPE, SwiGLU, grouped-query attention |
| Parámetros totales | Escalera de planificación: 20-30M (nano), 100-125M (micro), ~350M (small), ~1,3B (medium), ~3B (target), ~7B (stretch). Ninguna escala completada |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en los experimentos de scaling |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño |
| Licencia | Apache-2.0 para código y documentación del proyecto; los documentos del corpus conservan sus licencias de origen |
| Formato de pesos | No disponible (el repositorio no contiene pesos entrenados; el proyecto prevé exportación de tokenizer, configuración y pesos en formatos abiertos) |

## Arquitectura y entrenamiento

Todas las escalas de la escalera comparten la misma familia de decoder con atención causal, RMSNorm, RoPE, SwiGLU y grouped-query attention. Tokenizers y pesos se inicializan y entrenan dentro del proyecto, sin partir de checkpoints de terceros. Los experimentos de scaling mantienen un contexto de 2.048 tokens de forma deliberada, para no confundir el efecto de la escala del modelo con el de la longitud de contexto.

El pipeline de datos parte de un registro de fuentes con base de derechos, evidencia, atribución, revisión, hash de contenido e historial de transformación por documento. Las fuentes admitidas inicialmente son dumps de Wikimedia en portugués bajo CC BY-SA, ítems del Portal da OBMEP con cobertura CC BY 3.0 Brasil verificada, leyes y actos oficiales brasileños cubiertos por el artículo 8(IV) de la Ley 9.610/1998, recursos de ProEdu con licencia CC0, CC BY o CC BY-SA a nivel de ítem, y artículos de SciELO Brasil con CC BY 4.0 exacta a nivel de ítem. El pipeline rechaza licencias desconocidas, restricciones no comerciales, cláusulas no-derivadas, evidencia ausente y corpus web agregados ambiguos. El flujo continúa con snapshots crudos inmutables, extracción, normalización Unicode y filtrado de PII e idioma. No se documentan en la información disponible fases de RLHF o DPO, ni el número total de tokens efectivamente procesados.

La contribución metodológica se formula como nueve capacidades de soberanía verificables de forma independiente (linaje de fuentes y derechos, custodia local con verificación de hash, entrenamiento y exportación sin API remota obligatoria, entornos reproducibles, equivalencia de ejecución entre perfiles locales y Slurm, recuperación determinista de checkpoints y cursor de datos, exportación en formatos abiertos, calidad medida en bytes, cómputo y dominio, y divulgación explícita de dependencias de proveedor y jurisdiccionales). Cada capacidad se acompaña de evidencia, objetivo y estado `pass`, `fail` o `not_measured`, sin puntuación agregada de soberanía.

## Capacidades

- Generación de texto en portugués brasileño: el proyecto está orientado a text-generation, aunque no se publican pesos con los que ejecutarla.
- Entrenamiento desde cero reproducible: pipeline completo de registro de fuentes, snapshots inmutables, extracción, normalización Unicode y filtrado de PII e idioma.
- Ejecución en infraestructura local y en clústeres Slurm, con perfiles de ejecución validados y equivalentes.
- Recuperación determinista de checkpoints y restauración del cursor de datos, pensada para reanudar entrenamientos interrumpidos sin deriva.
- Exportación de tokenizer, configuración y pesos en formatos abiertos.
- Auditoría de procedencia: hash de aserciones de derechos para detección de manipulación y rechazo automático de fuentes sin base legal trazable.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Diseño de un corpus legalmente auditable: el registro de fuentes con hash de evidencia y atribución por ítem permite construir un conjunto de entrenamiento en portugués donde cada documento tiene base de derechos verificable, algo necesario para instituciones públicas que no pueden asumir el riesgo de un corpus web agregado.
- Reproducción de experimentos de scaling a pequeña escala: la escalera nano (20-30M) y micro (100-125M) sirve para validar pipeline, sobreajuste y recuperación antes de comprometer recursos en escalas mayores.
- Entrenamiento en HPC nacional: los perfiles Slurm y la equivalencia de ejecución entre local y clúster permiten usar supercomputación brasileña sin depender de servicios cloud extranjeros.
- Reanudación fiable de entrenamientos largos: la recuperación determinista de checkpoint y cursor de datos reduce el coste de fallos de nodo en ejecuciones multi-nodo de días de duración.
- Investigación en gobernanza de datos: el marco de nueve capacidades con estados `pass`/`fail`/`not_measured` es reutilizable como plantilla de evaluación para otros proyectos de modelos soberanos.
- Auditoría de dependencias de proveedor: la divulgación explícita de dependencias de vendor y jurisdiccionales permite a una institución evaluar qué partes del stack quedan fuera de su control.
- Base para experimentos de tokenizer y mezcla de datos en portugués: la escala micro está designada específicamente para experimentos de tokenizer, mezcla y semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El manuscrito declara explícitamente que la calidad a escala objetivo, la ejecución en supercomputador brasileño, la energía y la residencia quedan como `not_measured`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados. Como referencia teórica de la escalera planificada, un modelo de 3B en FP16 requiere del orden de 6 GB de pesos y uno de 7B del orden de 14 GB, antes de caché KV y overhead; son estimaciones de orden de magnitud, no medidas del proyecto.
- GPU recomendadas: no disponible. El proyecto cita ejecución en infraestructura local y perfiles Slurm, sin especificar modelos de acelerador.
- Cabe en GPU consumer: no confirmado; las escalas nano, micro y small serían plausibles en GPU consumer por tamaño, pero el proyecto no publica requisitos ni pesos.
- Opciones de despliegue: no disponible. El proyecto prevé exportación en formatos abiertos, sin especificar vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El proyecto menciona throughput medido como criterio de decisión de la escala final, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos | Enfoque |
|---|---|---|---|---|---|
| BR Sovereign LLM | Escalera 20M-7B (ninguna completada) | 2.048 | Apache-2.0 (código y docs) | No (solo pipeline y manuscrito) | Protocolo de soberanía operativa y procedencia documental |
| TeenyTinyLlama | ~460M y ~160M | No disponible en esta ficha | No disponible en esta ficha | Sí | Modelos pequeños en portugués brasileño |
| Tucano / Tucano 2 | Varias escalas | No disponible en esta ficha | No disponible en esta ficha | Sí | Suite de modelos en portugués |
| Sabiá | Varias escalas | No disponible en esta ficha | No disponible en esta ficha | Sí | Modelos en portugués |

La comparación relevante no es de rendimiento, ya que el proyecto no publica pesos ni métricas, sino de planteamiento: TeenyTinyLlama, Tucano, Tucano 2 y Sabiá son modelos entrenados y evaluables, mientras que BR Sovereign LLM es un protocolo de reproducibilidad y linaje legal. El propio autor reconoce que estos proyectos descartan cualquier afirmación de novedad amplia del tipo "primer modelo en portugués".

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: es código, configuraciones y un manuscrito. No es utilizable para inferencia.
- No hay identificador arXiv ni Hugging Face Paper Page asignados; el manuscrito es una versión pre-arXiv 1.0.0.
- La calidad a escala objetivo, la ejecución en supercomputador brasileño, la energía y la residencia están marcadas como `not_measured`.
- La escalera de escalas es una planificación condicionada al inventario de tokens únicos con licencia, al throughput medido, a la asignación de aceleradores y a los resultados de scaling; no es una promesa de entrenamiento completado.
- Los hashes de aserciones de derechos sirven para detección de manipulación, pero no constituyen prueba legal independiente; la publicación final requiere revisión legal.
- La licencia Apache-2.0 se aplica al código y la documentación del proyecto, no a una futura colección de texto mixta; los documentos del corpus conservan sus licencias de origen, lo que puede imponer condiciones de atribución o compartir-igual en trabajos derivados.
- El alcance lingüístico es exclusivamente portugués, con foco brasileño; no hay capacidades multilingües declaradas.
- El contexto de 2.048 tokens limita casos de uso que requieran ventanas largas; el proyecto lo fija así de forma deliberada para los experimentos de scaling.
- No se documentan evaluaciones de sesgo, alucinación ni seguridad, al no existir modelo entrenado que evaluar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/guicybercode/br-sovereign-llm-research)
- [Dataset del corpus](https://huggingface.co/datasets/guicybercode/br-sovereign-llm-corpus)
- Manuscrito: `paper/manuscript.pdf` dentro del repositorio
- Fuente arXiv determinista: `paper/br-sovereign-llm-arxiv-v1.0.0.tar.gz`
- Metadatos de envío: `paper/arxiv-metadata.json`
- Guía de envío del autor: `paper/SUBMISSION.md`
- Preregistro de la investigación: `docs/research/preregistration.md`
