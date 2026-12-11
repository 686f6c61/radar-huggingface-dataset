# MarxistLeninist/AGILLM-4.4

## Resumen

AGILLM-4.4 es un experimento de destilación de conocimiento con arquitectura inspirada en Matryoshka, publicado por el usuario MarxistLeninist en Hugging Face. El repositorio contiene únicamente el estudiante causal-AR detachable de 49.097.218 parámetros, exportado a partir de un modelo padre de 1.221.580.802 parámetros que continúa entrenándose de forma independiente. El padre no se distribuye en esta release: solo se publican los pesos del estudiante congelados en el paso de checkpoint 2.560.770 del padre.

El interés técnico reside en el mecanismo de acoplamiento: tras cada actualización aceptada del padre, una copia con stop-gradient de una representación oculta AR ya calculada entrena una única subcapa (atención o FFN) del estudiante. El estudiante no tiene autoridad sobre los lotes, el enrutamiento de capas ni los gradientes del padre, lo que lo convierte en un consumidor pasivo de representaciones maduras. El resultado es un modelo denso de 22 capas y anchura 256, con K/V atadas y FFN densa, que cabe en el rango de menos de 50 millones de parámetros.

La relevancia es acotada y experimental: el autor declara explícitamente que no reproduce los resultados del paper de referencia (arXiv:2608.09703) y que las cifras de paridad de benchmarks o ahorro de cómputo de dicho trabajo no aplican a esta implementación. Además, el repositorio pesa 242,6 GB pese a que el artefacto de pesos ocupa unos 183 MB, lo que sugiere la presencia de checkpoints y estados de optimizador adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal-AR denso, destilado de un padre MoE con DiffusionBlock; K/V atadas |
| Parametros totales | 49.097.218 (nucleo de 49.096.704 + compuerta SAT-VAR de 514 parametros) |
| Parametros activos | No aplica (el estudiante es denso; el padre tiene 1.221.580.802 parametros con MoE y 14 DBlocks) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | `.pt` (PyTorch); artefacto `artifacts/detachable-50m/detachable_50m_step02560770.pt` |
| Anchura | 256 |
| Capas | 22 |
| Cabezas de atencion | 4 |
| Rango | 64 |
| FFN | Densa |
| Puente de entrenamiento | LayerNorm(256) + proyeccion sin sesgo 256→1.280 (solo entrenamiento, excluido del export) |
| Parametros estudiante + puente | 49.425.410 |
| Optimizador | PagedAdamW8bit con estado, scaler y RNG separados |
| Modo de actualizacion en vivo | Batch 1, 64 tokens objetivo, una subcapa a la vez, ancla full-stack cada 128 intentos |
| Tamano del repo | 242,6 GB |
| Tamano del artefacto | 182.879.879 bytes |

## Arquitectura y entrenamiento

El estudiante es un transformer causal autorregresivo denso de 22 capas, anchura 256, 4 cabezas de atención con claves y valores atadas y FFN densa, con rango 64. Se inicializó a partir de cortes deterministas de solo lectura del padre y se entrena con representaciones docentes desacopladas mediante stop-gradient. El puente de entrenamiento (LayerNorm de 256 más una proyección sin sesgo de 256 a 1.280) adapta la dimensionalidad del estudiante a la del padre y se excluye del artefacto exportable, de modo que el modelo independiente queda por debajo de los 50 millones de parámetros.

El objetivo de entrenamiento combina entropía cruzada causal exacta en streaming con destilación sobre representaciones ocultas normalizadas mediante similitud coseno. El estado del estudiante se mantiene con su propio optimizador PagedAdamW8bit, scaler y generador aleatorio, y las actualizaciones son de lote 1 con 64 tokens objetivo, tocando una sola subcapa de atención o FFN por actualización, con un ancla full-stack cada 128 intentos. En el checkpoint de origen se registraron 2.900 commits del estudiante, 22 anclas full-stack y cero omisiones por OOM, error o desbordamiento. Las pérdidas almacenadas son CE de 30,8294 y destilación oculta de 0,000406, valores que no deben interpretarse como métricas de calidad lingüística.

El padre, que no se distribuye aquí, tiene 1.221.580.802 parámetros, anchura 1.280, 28 capas, 20 cabezas, K/V atadas, MoE y 14 DiffusionBlocks, con objetivos AR/SAT/NAT y pases de anclaje full-stack. En el momento del snapshot acumulaba 248.383.631.360 tokens observados. El autor aclara que la inspiración Matryoshka no es una reproducción fiel del paper: aquí se adapta un estudiante separado de nivel superior alrededor de un padre ya maduro, en lugar de una suite anidada con parámetros compartidos y entrenamiento extremo a extremo.

## Capacidades

- Generación de texto causal autorregresiva, objeto declarado del pipeline `text-generation`.
- Razonamiento de siguiente token sobre representaciones destiladas del padre; no se documentan modos de pensamiento ni etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- No se documentan capacidades de visión, audio ni multimodalidad.
- No se documentan modos especiales (thinking, decodificación especulativa u otros).
- El repositorio incluye un entrenador/inferencia/supervisor de un solo archivo (`agillm44_singlefile.py`) con módulos de soporte embebidos y tensores semilla SAT.

## Casos de uso

- Investigación sobre destilación con stop-gradient: el artefacto permite estudiar cómo un estudiante de 49 M absorbe representaciones de un padre MoE de 1,22 B sin acceso a sus gradientes, replicando el esquema de subcapa única por actualización.
- Experimentos de acoplamiento profesor-alumno en entornos con recursos limitados: el estudiante cabe en una sola GPU de consumo y permite iterar sobre objetivos de destilación (CE más coseno sobre ocultas normalizadas) sin necesidad de servir el padre.
- Evaluación de arquitecturas inspiradas en Matryoshka: sirve como caso de comparación frente a suites anidadas con parámetros compartidos, ya que el autor documenta explícitamente las diferencias con el paper de referencia.
- Pruebas de integración del entrenador single-file: el script `agillm44_singlefile.py` con sus ocho módulos embebidos y los tensores semilla SAT puede usarse para validar pipelines de entrenamiento reproducibles con Python 3.10 y `requirements-trainer.txt`.
- Estudio de estabilidad numérica en actualizaciones de lote 1: los contadores de OOM, error y overflow a cero en 2.900 commits permiten analizar la robustez del esquema de actualización por subcapa.
- Docencia y divulgación: como ejemplo compacto de un sistema profesor-alumno con checkpointing atómico, punteros inmutables y fronteras de fallo separadas entre padre y estudiante.
- Prototipado de generación de texto a pequeña escala: con 49 M parámetros y pesos en formato `.pt`, es viable para pruebas locales de decodificación, aunque sin métricas publicadas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas internas de entrenamiento (CE de 30,8294 y destilación oculta de 0,000406) y contadores de estabilidad (0 omisiones por OOM, error o overflow), que no constituyen evaluaciones de capacidad. El autor advierte que los resultados del paper Matryoshka citado no son aplicables a esta implementación.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 182,9 MB, por lo que en FP32 cabría holgadamente en cualquier GPU con más de 1 GB de VRAM; no se dispone de estimaciones para cuantizaciones alternativas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU de consumo moderna sería suficiente para el estudiante.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto (menos de 50 M de parámetros), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: el repositorio usa PyTorch y código personalizado (`custom-code`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La inferencia se realiza mediante el script single-file incluido.
- Latencia y throughput: no disponibles.
- Nota: el repositorio completo ocupa 242,6 GB, por lo que el espacio en disco necesario para clonarlo excede con mucho el del artefacto de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AGILLM-4.4 (estudiante) | 49,1 M | No disponible | other | Pesos `.pt` en HF | Destilado de un padre de 1,22 B no publicado |
| Modelo padre AGILLM | 1.221,6 M | No disponible | other | No publicado en esta release | MoE, 28 capas, 14 DBlocks |
| Suite Matryoshka (arXiv:2608.09703) | No disponible | No disponible | No disponible | Paper de referencia | Parámetros compartidos y anidamiento extremo a extremo; no reproducido aquí |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como `experimental` y advierte que no reproduce los resultados del paper Matryoshka.
- Licencia `other` sin términos detallados: no se especifican condiciones de uso comercial, atribución ni redistribución; es necesario contactar con el autor antes de cualquier uso en producción.
- Idiomas no declarados: no hay garantía de cobertura multilingüe ni de calidad en castellano.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Sin benchmarks publicados: no existen métricas de MMLU, HumanEval, GSM8K ni similares que permitan estimar su calidad real.
- Riesgo de alucinación: inherente a un modelo causal de 49 M sin evaluaciones de fidelidad; no se documentan mitigaciones.
- Sesgos: no se documenta ninguna evaluación de sesgos ni composición del dataset de entrenamiento del estudiante.
- Dependencia del padre: el estudiante se congeló en el paso 2.560.770 y no puede actualizarse sin el padre, cuyos pesos no se distribuyen.
- Ausencia de tool calling, agentes y multimodalidad: no apto para pipelines que requieran function calling o razonamiento multi-paso.
- Repositorio de 242,6 GB: el coste de almacenamiento es desproporcionado respecto al artefacto de 183 MB; conviene descargar solo el archivo `.pt` necesario.
- Código personalizado: requiere revisar `agillm44_singlefile.py`, verificar el SHA-256 del fuente y usar el entorno Python 3.10 con `requirements-trainer.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarxistLeninist/AGILLM-4.4
- Entrenador single-file: https://huggingface.co/MarxistLeninist/AGILLM-4.4/resolve/main/agillm44_singlefile.py
- Requisitos del entorno: https://huggingface.co/MarxistLeninist/AGILLM-4.4/blob/main/requirements-trainer.txt
- Documentación de runtime: https://huggingface.co/MarxistLeninist/AGILLM-4.4/blob/main/runtime/README.md
- Paper de referencia Matryoshka: https://arxiv.org/abs/2608.09703
- Artefacto de pesos: https://huggingface.co/MarxistLeninist/AGILLM-4.4/blob/main/artifacts/detachable-50m/detachable_50m_step02560770.pt
