# mradermacher/Tiamat-70B-i1-GGUF

## Resumen

Tiamat-70B-i1-GGUF es una reedición cuantizada del modelo Tiamat-70B, publicado por el usuario c4tdr0ut y empaquetado en formato GGUF por mradermacher. Se trata de un ajuste fino (SFT con QLoRA) sobre una base de la familia Llama 3.3 de 70 mil millones de parámetros, orientado a conversación y con las capas de rechazo eliminadas (etiquetado como "abliterated" y "uncensored"). El resultado es un modelo de gran tamaño pensado para despliegue local con llama.cpp y derivados, no para uso como servicio alojado.

La relevancia de esta ficha es doble: por un lado documenta un caso típico de la cadena de valor de la IA abierta (un fine-tune comunitario sobre pesos Llama, redistribuido en múltiples cuantizaciones); por otro, ilustra las tensiones entre la licencia Llama 3.3 y las modificaciones de alineación que introduce el autor original. El repositorio incluye cuantizaciones con imatrix (etiquetadas i1) desde IQ1_S hasta Q6_K, cubriendo desde 15,4 GB hasta 58 GB, lo que permite ejecutarlo en configuraciones de hardware muy distintas.

El modelo base declarado tiene 70.553.706.560 parámetros (unos 70,55 mil millones), hereda la arquitectura transformer densa de Llama 3.3 y solo declara soporte de inglés. No se han publicado datos de benchmarks ni detalles del dataset de ajuste en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.3, segun tags del repositorio) |
| Parametros totales | 70.553.706.560 (unos 70,55 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones i1 con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (existen tambien cuantizaciones estaticas en mradermacher/Tiamat-70B-GGUF) |

## Arquitectura y entrenamiento

El modelo base Tiamat-70B se construye, segun las etiquetas del repositorio, sobre Llama 3.3 con un ajuste fino supervisado (SFT) mediante QLoRA. La arquitectura subyacente es un transformer denso decoder-only de aproximadamente 70,55 mil millones de parámetros, sin mezcla de expertos. El autor original aplica técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para producir una variante sin filtros de seguridad, y el ajuste QLoRA se orienta a estilo conversacional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del uso de cuantización con imatrix por parte de mradermacher, que genera matrices de importancia para mejorar la fidelidad de las cuantizaciones de baja precisión (especialmente en el rango IQ1–IQ3). El repositorio incluye el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional multi-turno, con estilo de chat.
- Razonamiento general y respuesta a instrucciones, heredado de la base Llama 3.3.
- Generación de código y matemáticas a nivel de un modelo de 70B de la familia Llama (sin datos específicos publicados).
- Modo "uncensored": el abliteration elimina los rechazos aprendidos, por lo que responde a solicitudes que el modelo base rechazaría.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo el abliteration afecta a la distribución de respuestas y a las tasas de rechazo, comparándolo con el Llama 3.3 original en entornos controlados.
- Despliegue local en estaciones de trabajo con GPU única: la cuantización Q4_K_M (42,6 GB) cabe en una RTX 6000 Ada (48 GB) o en dos RTX 4090 (24 GB cada una) con reparto de capas, permitiendo inferencia offline sin dependencia de APIs.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera temáticas que los modelos alineados suelen declinar, con la advertencia de revisión humana posterior.
- Prototipado de asistentes conversacionales en inglés: el modelo mantiene coherencia en diálogos largos gracias al tamaño de 70B, útil para validar productos antes de migrar a modelos alojados.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 variantes i1, lo que permite medir empíricamente la degradación de perplejidad entre IQ1_S y Q6_K en una misma tarea.
- Fine-tuning posterior sobre dominio específico: al estar en GGUF puede usarse para inferencia, pero también como referencia para comparar con el modelo base en tareas de dominio (legal, médico) y detectar sesgos introducidos por el ajuste QLoRA.
- Educación y divulgación: demostrar en un aula o taller el flujo completo de un fine-tune comunitario, su cuantización y su ejecución con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, más overhead de contexto y KV cache):
  - IQ1_S: ~15,4 GB de pesos; ~18-20 GB en ejecución.
  - IQ2_M: ~24,2 GB; ~28-30 GB en ejecución.
  - IQ3_M: ~32,0 GB; ~36-38 GB en ejecución.
  - Q4_K_M: ~42,6 GB; ~46-48 GB en ejecución.
  - Q5_K_M: ~50,0 GB; ~54-56 GB en ejecución.
  - Q6_K: ~58,0 GB; ~62-64 GB en ejecución.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB para Q4_K_M o inferiores; dos RTX 4090 (24 GB) con reparto de capas para Q4_K_M; RTX 3090/4090 individuales solo para cuantizaciones IQ1–IQ2 con contexto reducido.
- ¿Cabe en GPU consumer? Sí, en configuraciones de 24 GB con cuantizaciones IQ1_S/IQ1_M/IQ2_XXS y contexto corto; en 48 GB con Q4_K_M; en 2×24 GB con Q4_K_M o Q5_K_S.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa para este tamaño sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tiamat-70B-i1-GGUF (este) | 70,55 B | no disponible | llama3.3 | GGUF | Fine-tune QLoRA abliterated, solo inglés |
| Llama 3.3 70B Instruct (Meta) | 70,6 B | 128 K (según ficha oficial de Meta) | llama3.3 | safetensors, GGUF | Modelo base alineado, multilingüe |
| Qwen2.5 72B Instruct | 72,7 B | 128 K | Apache 2.0 | safetensors, GGUF | Alternativa abierta con licencia permisiva |
| Mistral Large 2 | 123 B | 128 K | Mistral Research | API/pesos restringidos | Mayor tamaño, licencia no comercial en muchos casos |

La comparación con Llama 3.3 70B Instruct es la más directa: Tiamat parte de esa base, pero sustituye la alineación por abliteration y limita el idioma declarado al inglés. Frente a Qwen2.5 72B, la diferencia clave es la licencia (Llama 3.3 vs Apache 2.0) y el soporte multilingüe, muy superior en Qwen. No se dispone de datos de benchmarks para posicionar Tiamat frente a estas alternativas en tareas estandarizadas.

## Limitaciones y advertencias

- El abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sexualmente explícito. No es apto para producción orientada al público sin capas de moderación externas.
- Riesgo elevado de alucinación, como en cualquier modelo de 70B sin datos de evaluación publicados; la ausencia de benchmarks impide cuantificar su fiabilidad.
- Solo declara soporte de inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- La licencia llama3.3 impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama"), y la redistribución de variantes modificadas puede entrar en conflicto con los términos de la licencia original. Revisar antes de cualquier uso comercial.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- El tamaño del repo (753,2 GB) implica que la descarga completa de todas las cuantizaciones es poco práctica; conviene descargar solo el fichero GGUF necesario.
- No se documentan la longitud de contexto efectiva ni el tokenizador exacto, lo que complica la planificación de aplicaciones con ventanas largas.
- El ajuste QLoRA sobre una base abliterated puede introducir sesgos adicionales no caracterizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tiamat-70B-i1-GGUF
- Modelo base: https://huggingface.co/c4tdr0ut/Tiamat-70B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tiamat-70B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tiamat-70B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
