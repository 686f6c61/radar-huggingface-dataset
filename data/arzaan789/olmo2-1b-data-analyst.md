# arzaan789/olmo2-1b-data-analyst

## Resumen

OLMo-2 1B Data Analyst es un ajuste fino (fine-tune) del modelo base allenai/OLMo-2-0425-1B, publicado por el usuario arzaan789 en Hugging Face. Se trata de un modelo de generacion de texto orientado a tareas de analisis de datos: generacion de consultas SQL, codigo Pandas y breves interpretaciones escritas de resultados tabulares. El modelo cuenta con 1.484.916.736 parametros (aproximadamente 1,5 mil millones) y se distribuye en formato safetensors y GGUF (con cuantizacion Q4_K_M incluida), con licencia Apache 2.0.

El ajuste se realizo mediante LoRA SFT (rank 16) sobre un conjunto de datos sintetico generado por plantillas, entrenado en un Apple M2 con 8 GB de memoria unificada y fusionado posteriormente en los pesos del modelo base. El autor lo describe explicitamente como un "pilot fine tune" y no realiza ninguna afirmacion sobre benchmarks. Su relevancia radica en que demuestra un flujo completo de especializacion de un modelo de menos de 2B en local, con despliegue sencillo mediante Ollama o llama.cpp, y con pesos cuantizados listos para entornos consumer como Apple Silicon.

El repositorio tiene un tamano de 3,9 GB y fue creado el 30 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar esta ficha, lo que indica un lanzamiento muy reciente y sin validacion comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo-2-0425-1B); fine-tune LoRA rank 16 fusionado en los pesos |
| Parametros totales | 1.484.916.736 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluida; safetensors en precision completa del base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | allenai/OLMo-2-0425-1B |
| Tamano del repositorio | 3,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de allenai/OLMo-2-0425-1B, un transformer decoder-only de la familia OLMo 2 de AI2. Sobre esos pesos se aplico un ajuste fino supervisado (SFT) con LoRA de rango 16, entrenado sobre un dataset sintetico generado por plantillas y centrado en tres tareas: consultas SQL, codigo Pandas e interpretacion escrita de resultados tabulares. La adaptacion LoRA se fusiono posteriormente en los pesos originales del modelo base, produciendo un unico conjunto de pesos safetensors del que tambien se genero una cuantizacion GGUF Q4_K_M con llama.cpp.

El autor indica que todo el proceso se realizo en un Apple M2 con 8 GB de memoria unificada. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, si se aplico RLHF o DPO, ni detalles de decodificacion especulativa o atencion lineal. El propio autor advierte que los datos de entrenamiento son "pequenos, sinteticos y generados por plantillas" y que el modelo es un ajuste piloto, no un lanzamiento optimizado para benchmarks ni se realizan afirmaciones de rendimiento.

## Capacidades

- Generacion de consultas SQL a partir de descripciones en lenguaje natural.
- Generacion de codigo Pandas para manipulacion de datos tabulares.
- Interpretacion breve y escrita de resultados tabulares.
- Generacion de texto general (capacidad heredada del modelo base OLMo-2 1B).
- Despliegue local mediante Ollama (`ollama run hf.co/arzaan789/olmo2-1b-data-analyst`) y llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- Orientado a entornos Apple Silicon y modelos locales de bajo consumo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo "thinking".

## Casos de uso

- Generacion de consultas SQL en un asistente de analisis de datos: el modelo traduce preguntas de negocio en SQL basico para consultar bases de datos, gracias a su entrenamiento especifico en SQL sobre el modelo base OLMo-2 1B.
- Prototipado de scripts de Pandas: un desarrollador puede pedir transformaciones sobre dataframes (limpieza, agregaciones, pivotes) y obtener codigo Pandas para iterar rapidamente.
- Documentacion y explicacion de resultados: dado un conjunto de resultados tabulares, el modelo produce una interpretacion breve en lenguaje natural, util para informes internos o notificaciones de business intelligence.
- Entornos sin conexion con Apple Silicon: al estar cuantizado en GGUF Q4_K_M, se puede ejecutar en un Mac con memoria unificada limitada (por ejemplo, un M2 de 8 GB) sin depender de la nube.
- Aplicaciones locales de bajo coste: como modelo de 1,5B, es adecuado para embedders, prototipos y demos donde no se dispone de GPU dedicada.
- Fine-tuning experimental: sirve como ejemplo reproducible de un flujo LoRA SFT + cuantizacion GGUF iniciado en local, util para equipos que quieran replicar el proceso con sus propios datos.
- Educacion y aprendizaje: por su tamano reducido y su licencia Apache 2.0, es apropiado para talleres sobre ajuste fino y despliegue local de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica explicitamente en la model card que no realiza afirmaciones sobre benchmarks y que se trata de un ajuste piloto.

## Requisitos de hardware

- El modelo tiene 1,5B de parametros; en cuantizacion Q4_K_M de GGUF el peso ronda los 1 GB, y en safetensors en precision completa el tamaño ronda los 3 GB (el repositorio ocupa 3,9 GB).
- VRAM estimada para inferencia: alrededor de 1-1,5 GB en Q4_K_M; alrededor de 3-4 GB en precision completa, mas el espacio de contexto.
- Cabe en GPU consumer de gama media (por ejemplo, RTX 3060 o superior) y en Apple Silicon con memoria unificada desde 8 GB, que es precisamente el entorno en que el autor entrenó el ajuste.
- GPU recomendadas para produccion: A100, H100 o RTX 4090 sobran; para este tamano bastan GPUs consumer como RTX 3060/4060 o integradas Apple M1/M2.
- El autor confirma ejecucion en Apple M2 con 8 GB de memoria unificada durante el entrenamiento.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/arzaan789/olmo2-1b-data-analyst`) y llama.cpp (`./llama-cli -m model-q4_k_m.gguf -n 128 -p "Hello"`). El tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo OpenAI-compatible, pero no se detallan configuraciones de vLLM, TGI ni llama.cpp server.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arzaan789/olmo2-1b-data-analyst (este) | 1,5B | no disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | Fine-tune LoRA piloto en datos sinteticos para SQL y Pandas |
| allenai/OLMo-2-0425-1B (base) | 1,5B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin especializar en analisis de datos |
| Otros fine-tunes de ~1B para SQL/datos | no disponible | no disponible | no disponible | no disponible | No se dispone de modelos comparables documentados en la informacion proporcionada |

No hay datos de benchmarks que permitan comparar el rendimiento del fine-tune frente a su modelo base ni frente a alternativas. La comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El autor describe el modelo como un ajuste piloto ("pilot fine tune"), no optimizado para benchmarks, y no realiza ninguna afirmacion de rendimiento.
- Los datos de entrenamiento son pequenos, sinteticos y generados por plantillas; es probable que el modelo tenga un rendimiento limitado en dominios y esquemas SQL fuera de lo visto en dichas plantillas.
- Riesgo de alucinacion en consultas SQL y codigo Pandas, especialmente con esquemas complejos de bases de datos o transformations encadenadas.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad; al estar entrenado sobre datos sinteticos y sin datos de evaluacion, el sesgo es incierto.
- Longitud de contexto no disponible; en un modelo de 1,5B el margen de contexto es probablemente limitado para tablas o esquemas extensos.
- La licencia Apache 2.0 es permisiva y permite uso comercial, pero el modelo se distribuye "tal cual", sin garantias.
- Repositorio muy reciente (creado el 30 de diciembre de 2026), con 0 descargas y 0 likes, por lo que no hay validacion comunitaria ni casos de uso en produccion contrastados.
- La model card no especifica precision de los pesos safetensors ni si hay variantes cuantizadas adicionales aparte de Q4_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arzaan789/olmo2-1b-data-analyst
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
