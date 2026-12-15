# mkd-ai/keural-tokenizer-v2

## Resumen

`mkd-ai/keural-tokenizer-v2` es un tokenizador BPE publicado por el autor `mkd-ai` bajo licencia Apache 2.0, pensado para acompañar a los checkpoints de la familia Keural (por ejemplo, `mkd-ai/Keural-Lab-1214`). No es un modelo de lenguaje en sí, sino el componente de tokenizacion que define como se segmenta el texto de entrada y se convierte en IDs antes de alimentar a los modelos de esa familia.

Su relevancia practica radica en que el vocabulario (216.064 tokens) condiciona directamente la longitud efectiva de contexto, el coste de embeddings y la compatibilidad con los checkpoints que lo usan. Cualquier evaluacion o despliegue de un modelo Keural debe cargar este tokenizador exacto para evitar desalineaciones de IDs. La informacion publica disponible es minima: no se documentan idiomas soportados, arquitectura interna, datos de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) |
| Parametros totales | No aplica (no es un modelo neural con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo usa, no del tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (la model card muestra un ejemplo con ingles y coreano: "Hello, 안녕하세요") |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face `transformers` (vocabulario y merges de BPE; no se detalla el formato exacto) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE (Byte Pair Encoding), un esquema de segmentacion subword que construye el vocabulario mediante fusiones iterativas de los pares de bytes o caracteres mas frecuentes en un corpus. El unico dato tecnico publicado es el tamano de vocabulario: 216.064 tokens, un valor alto en comparacion con vocabularios tipicos de 32k-128k, lo que sugiere un corpus de entrenamiento amplio y multilingue, aunque el autor no lo confirma.

No se ha publicado informacion sobre el corpus de entrenamiento (tamano en tokens, composicion, dominios o idiomas), ni sobre normalizacion Unicode, politica de tokens especiales, tokens de control, pre-tokenizacion o si se emplean byte-level fallbacks. Tampoco se documenta si el vocabulario esta optimizado para codigo, matematicas o algun idioma concreto.

## Capacidades

- Segmentacion de texto a IDs y decodificacion inversa mediante la API estandar de `transformers` (`AutoTokenizer`).
- Manejo de texto multilingue en la medida en que el vocabulario lo cubra; la model card solo demuestra ingles y coreano.
- Integracion directa con checkpoints de la familia Keural (por ejemplo, `Keural-Lab-1214`).
- Compatibilidad con el ecosistema `transformers` y, presumiblemente, con librerias que consumen tokenizadores de Hugging Face.
- No es un modelo generativo: no realiza razonamiento, generacion, tool calling ni funciones de agente.

## Casos de uso

- **Evaluacion de checkpoints Keural**: cargar el tokenizador exacto con `AutoTokenizer.from_pretrained("mkd-ai/keural-tokenizer-v2")` antes de ejecutar inferencia o benchmarks sobre `Keural-Lab-1214` u otros checkpoints de la familia, garantizando que los IDs de entrada coinciden con los usados en entrenamiento.
- **Calculo de longitud efectiva de contexto**: medir cuantos tokens consume un prompt real (documentos, codigo, conversaciones) para planificar el truncado y estimar costes de atencion, dado el vocabulario de 216.064 tokens.
- **Preprocesado de datasets multilingues**: tokenizar corpus en pipelines de entrenamiento o fine-tuning de modelos Keural, verificando la tasa de compresion (caracteres por token) por idioma antes de fijar la longitud maxima de secuencia.
- **Integracion en servicios de inferencia**: configurar servidores compatibles con Hugging Face (por ejemplo, vLLM o TGI) que resuelven el tokenizador a partir del ID del repositorio, asegurando coherencia entre el modelo servido y su tokenizador.
- **Analisis de cobertura de vocabulario**: inspeccionar como se segmentan terminos tecnicos, identificadores de codigo o caracteres no latinos para detectar fragmentaciones excesivas que degraden el rendimiento en dominios concretos.
- **Auditoria de reproducibilidad**: fijar la version del tokenizador en un entorno reproducible (con hash de revision) para que los resultados de evaluacion de los modelos Keural sean comparables entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador, las metricas relevantes serian la tasa de compresion por idioma o dominio y el tamano efectivo del vocabulario, pero el autor no proporciona ninguna.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador BPE no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo: el coste en memoria es el del vocabulario (216.064 entradas) y las tablas de merges, del orden de decenas de megabytes en RAM, aunque el autor no publica el tamano exacto de los ficheros.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y cualquier runtime que cargue tokenizadores de Hugging Face (por ejemplo, vLLM o TGI al servir un checkpoint Keural).
- Latencia y throughput: no disponibles; dependen del volumen de texto y de la implementacion (tokenizador rapido en Rust frente a Python).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada tokenizadores comparables de la misma familia ni datos que permitan contrastar vocabulario, cobertura o licencia con alternativas.

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay datos de idiomas soportados, corpus de entrenamiento, tokens especiales ni politica de normalizacion, lo que dificulta evaluar su idoneidad fuera de los checkpoints Keural.
- El vocabulario de 216.064 tokens implica matrices de embeddings grandes en los modelos que lo usan, con el consiguiente coste de memoria y de parametros dedicados al vocabulario.
- No se documenta el comportamiento con idiomas distintos del ingles y el coreano mostrados en el ejemplo; la cobertura real es desconocida.
- Al ser un tokenizador, no debe esperarse ninguna capacidad generativa, de razonamiento o de uso de herramientas.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la licencia y los terminos de los checkpoints concretos que lo utilizan, que pueden ser distintos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte comunitario.
- Para produccion, es recomendable fijar la revision del repositorio y validar la tokenizacion de casos reales antes de desplegar, dada la ausencia de documentacion tecnica detallada.

## Enlaces

- Hugging Face: https://huggingface.co/mkd-ai/keural-tokenizer-v2
- Checkpoint de ejemplo de la familia Keural: https://huggingface.co/mkd-ai/Keural-Lab-1214
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
