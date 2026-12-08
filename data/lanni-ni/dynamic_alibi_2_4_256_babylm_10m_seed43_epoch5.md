# Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch5

## Resumen

`Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch5` es un modelo de lenguaje de pequeno tamano (27.447.040 parametros) publicado en Hugging Face por el usuario Lanni-ni. Por la nomenclatura del identificador se trata de un experimento de investigacion sobre mecanismos de atencion con sesgo posicional dinamico (dynamic ALiBi), entrenado sobre el corpus BabyLM en su variante de 10 millones de palabras, con una configuracion de 2 capas y 4 cabezas de atencion (la secuencia `2_4_256` sugiere 2 capas, 4 cabezas y dimension de modelo o de contexto de 256), semilla 43 y 5 epocas de entrenamiento. El modelo se distribuye con pesos en safetensors y requiere `trust_remote_code` por incluir codigo propio (`custom_code`) para el mecanismo de atencion.

Su relevancia es acotada y de caracter academico: no es un modelo de proposito general ni compite con LLM comerciales, sino una pieza dentro de una linea de experimentos sobre eficiencia en el preentrenamiento con datos limitados (BabyLM Challenge). El interes tecnico reside en la variante de ALiBi dinamico, que modifica los sesgos de atencion en funcion de la longitud de secuencia, y en el hecho de que el modelo es lo bastante pequeno para entrenarse e inferirse en una unica GPU de consumo.

La model card es la plantilla autogenerada de Hugging Face y no aporta informacion sustantiva sobre datos, licencia, idiomas o evaluacion. Cualquier dato no confirmado por los metadatos del repositorio se marca en esta ficha como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion dynamic ALiBi (codigo propio, `custom_code`) |
| Parametros totales | 27.447.040 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la nomenclatura `256` sugiere 256 tokens, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (entrenado previsiblemente en ingles por el corpus BabyLM, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `trust_remote_code`) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 47 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con 27,4 millones de parametros. El elemento diferencial es la atencion con dynamic ALiBi: en lugar de los sesgos lineales fijos de ALiBi original (paper arXiv:1910.09700, referenciado en los tags del repositorio), la implementacion aplica un sesgo posicional que varia con la longitud de la secuencia. El repositorio incluye codigo propio para esta capa, de ahi el tag `custom_code` y la necesidad de cargar el modelo con `trust_remote_code=True`.

El entrenamiento se realizo sobre BabyLM en su configuracion de 10 millones de palabras (variante `babylm_10m`), un corpus disenado para estudiar el aprendizaje linguistico con presupuestos de datos comparables a la exposicion infantil. La nomenclatura indica 5 epocas y semilla 43, lo que apunta a un barrido de hiperparametros o a un estudio de reproducibilidad con multiples semillas. No se dispone de informacion sobre composicion exacta del dataset, regimen de precision (fp32, bf16, etc.), uso de RLHF/DPO ni detalles del optimizador; la model card deja todos esos campos como "More Information Needed".

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano (27,4 M de parametros) y por un corpus de entrenamiento de solo 10 M de palabras.
- Modelado de lenguaje a nivel de token y de secuencia corta; util como banco de pruebas de mecanismos de atencion.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus BabyLM es predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.
- Al ser un checkpoint de investigacion, su uso previsto es la evaluacion de arquitecturas, no la produccion.

## Casos de uso

- Investigacion sobre sesgos posicionales: comparar dynamic ALiBi frente a ALiBi estatico y atencion absoluta en tareas de modelado de lenguaje con presupuesto de datos fijo, usando este checkpoint como una de las semillas del estudio.
- Reproducibilidad de experimentos BabyLM: al estar identificado por semilla (43) y numero de epocas (5), sirve para replicar curvas de aprendizaje y analizar varianza entre semillas.
- Ablaciones de longitud de contexto: su configuracion compacta permite entrenar y evaluar variantes en una sola GPU de consumo, aislando el efecto del mecanismo de atencion.
- Analisis de representaciones internas: con 2 capas y 4 cabezas, es viable inspeccionar mapas de atencion y patrones posicionales sin infraestructura dedicada.
- Docencia y divulgacion: ejemplo minimo y ejecutable de un transformer con atencion personalizada, adecuado para explicar ALiBi y sus variantes en un curso.
- Pruebas de integracion de `custom_code`: validar pipelines de carga con `trust_remote_code` en transformers antes de escalar a modelos mayores con el mismo mecanismo.
- Generacion de texto de baja exigencia en entornos con recursos minimos (prototipos, demos offline), asumiendo calidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada y los metadatos del repositorio no aportan metricas (perplejidad, BLiMP, GLUE ni similares).

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa aproximadamente 0,1 GB en safetensors (fp32); en la practica cabe en cualquier GPU con 1-2 GB libres e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada; el modelo no aprovechara su capacidad de computo.
- GPU de consumo: si, cabe con holgura en todas las GPU de consumo actuales y en iGPU con suficiente memoria compartida.
- Despliegue: transformers con `trust_remote_code=True` es la via natural; al no haber GGUF publicado, llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan garantizados por el codigo de atencion personalizado.
- Latencia y throughput: no disponibles; por el tamano, la latencia por token sera del orden de milisegundos en GPU y decenas de milisegundos en CPU, sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dynamic_alibi_2_4_256_babylm_10m_seed43_epoch5 | 27,4 M | no disponible | Dynamic ALiBi, BabyLM 10M | no disponible | Hugging Face, 47 descargas |
| Checkpoints BabyLM de referencia (p. ej. variantes GPT-small/BabyLM) | ~10-125 M | 128-512 tokens tipico | Transformers estandar sobre BabyLM | variable segun autor | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | Transformer absoluto clasico | MIT | Amplia |
| Modelos ALiBi originales (p. ej. BLOOM o MPT en mayor escala) | 560 M - 7 B+ | 2048+ tokens | ALiBi estatico | variable | Hugging Face |

La comparacion es orientativa: no se dispone de resultados de benchmarks del modelo para contrastar rendimiento real frente a estas alternativas. Su nicho es la investigacion con presupuesto de datos, no la comparacion por capacidad.

## Limitaciones y advertencias

- Model card autogenerada sin informacion de sesgos, datos o evaluacion; no hay garantias documentadas sobre el comportamiento del modelo.
- Riesgo alto de alucinacion y de texto incoherente por el reducido tamano (27,4 M de parametros) y el corpus de entrenamiento (10 M de palabras).
- Contexto efectivo muy limitado (posiblemente 256 tokens, sin confirmar), lo que impide conversaciones multi-turno largas o documentos extensos.
- Idiomas: no confirmados; es previsible un rendimiento muy pobre fuera del ingles.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; auditar el codigo antes de cargarlo en entornos sensibles.
- Sin cuantizaciones publicadas ni soporte verificado en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp).
- No apto para produccion: es un artefacto de investigacion con 47 descargas y sin mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch5
- Paper de ALiBi (referenciado en los tags): https://arxiv.org/abs/1910.09700
- BabyLM Challenge (contexto del corpus de entrenamiento): https://babylm.github.io/
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
