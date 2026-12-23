# mradermacher/Smaug-Mini-i1-GGUF

## Resumen

Smaug-Mini-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Smaug-Mini, desarrollado originalmente por Abacus.AI y convertido y cuantizado por mradermacher. El modelo base cuenta con aproximadamente 27.320 millones de parametros (27,3 B), lo que lo situa en la categoria de modelos de tamano medio-grande aptos para despliegue en servidores y estaciones de trabajo con GPU de gama alta.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas con tecnicas de imatrix (importance matrix) que permiten reducir el peso del modelo desde decenas de gigabytes hasta formatos ejecutables en hardware mas modesto, manteniendo un compromiso razonable entre calidad y eficiencia. El repositorio incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que facilita adaptar el modelo a distintos presupuestos de memoria.

La informacion disponible sobre el modelo base es limitada: no se detallan la arquitectura exacta, los datos de entrenamiento ni la licencia en los metadatos proporcionados, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Smaug-Mini de Abacus.AI; presumiblemente transformer, sin confirmar) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix; convert_type: hf) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion detallada sobre la arquitectura del modelo base Smaug-Mini ni sobre su proceso de entrenamiento. Los metadatos del repositorio indican que se trata de una conversion desde el formato Hugging Face (convert_type: hf) mediante la herramienta de cuantizacion de mradermacher, con version de cuantizacion 2 (quantize_version: 2) y tensores cuantizados (output_tensor_quantised: 1).

Las cuantizaciones emplean matrices de importancia (imatrix), una tecnica que pondera los errores de cuantizacion segun la relevancia de cada peso para el rendimiento, lo que suele producir modelos cuantizados de mayor calidad que la cuantizacion uniforme, especialmente en niveles agresivos como IQ1, IQ2 e IQ3. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como "conversational", lo que indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse mediante APIs compatibles con el formato estandar de inferencia.
- Razonamiento y generacion general: capacidades propias de un modelo de lenguaje de 27 B, aunque no se detallan tareas especificas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales autoalojados: el modelo puede desplegarse en infraestructura propia mediante llama.cpp, Ollama o vLLM usando las cuantizaciones Q4_K_M o Q5_K_M, ofreciendo un asistente de chat con privacidad total de los datos.
- Prototipado rapido en estaciones de trabajo: las versiones IQ3_S o Q4_K_S permiten ejecutar un modelo de 27 B en GPUs de consumo con 16-24 GB de VRAM, facilitando la experimentacion sin acceso a clusters.
- Evaluacion de calidad frente a cuantizacion: al incluir desde IQ1_S hasta Q6_K, el repositorio sirve para estudiar el impacto de la cuantizacion en el rendimiento de un modelo de 27 B, comparando perplejidad y calidad de generacion entre niveles.
- Integracion en pipelines de inferencia locales: la compatibilidad con endpoints y el formato GGUF permiten servir el modelo a traves de servidores locales (llama-server, Ollama) para tareas de generacion de texto en entornos sin conexion.
- Investigacion sobre tecnicas de cuantizacion con imatrix: el repositorio documenta los parametros de cuantizacion empleados (quantize_version, output_tensor_quantised), lo que lo convierte en una referencia practica para reproducir el proceso.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2_M o Q2_K permiten ejecutar el modelo en hardware con 8-12 GB de VRAM, a costa de una perdida de calidad que debe evaluarse segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (27,3 B de parametros, aproximada segun cuantizacion):
  - Q6_K: ~22-24 GB
  - Q5_K_M: ~19-20 GB
  - Q4_K_M: ~16-17 GB
  - Q3_K_M: ~13-14 GB
  - IQ2_M: ~10-11 GB
  - IQ1_S: ~6-7 GB
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para cuantizaciones Q4_K_M o superiores; RTX 3090 (24 GB) equivalente; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q3_K_M o Q4_K_S.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_M y cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), llama-server, text-generation-webui.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Mini-i1-GGUF (este) | ~27,3 B | no disponible | no disponible | GGUF (multiples cuantizaciones) | Hugging Face |
| Smaug-Mini (base, Abacus.AI) | ~27,3 B | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Alternativas de ~27 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre el modelo base ni sobre alternativas comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no detallarse los datos de entrenamiento, no pueden evaluarse sesgos especificos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay evaluaciones publicadas en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento en tareas de contexto largo o multilingues.
- Restricciones de licencia: la licencia no esta indicada en los metadatos; es imprescindible consultar la licencia del modelo base (abacusai/Smaug-Mini) antes de cualquier uso comercial.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda validar con evaluaciones propias antes de desplegar en produccion. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El modelo es una conversion de terceros (mradermacher), no una publicacion oficial de Abacus.AI; la calidad de la conversion depende del proceso automatizado empleado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-Mini-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Mini
