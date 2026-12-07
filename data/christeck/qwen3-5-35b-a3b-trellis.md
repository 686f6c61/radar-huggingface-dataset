# Christeck/Qwen3.5-35B-A3B-Trellis

## Resumen

Qwen3.5-35B-A3B-Trellis es una redistribución cuantizada del modelo base Qwen3.5-35B-A3B de Qwen (Alibaba), un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La publica Christeck Lab (Christian Leyva) en noviembre de 2026 bajo licencia Apache 2.0, y su valor diferencial no está en el modelo en sí sino en el empaquetado: los pesos se han cuantizado con el codificador Trellis (familia EXL3, derivada de exllamav3) y se han reempaquetado en contenedores GGUF para ejecutarse en Apple Silicon mediante el motor metal-trellis, un fork de llama.cpp con backend Metal.

El objetivo es hacer viable un MoE de 35B en equipos con memoria unificada modesta. El pack PACKED2 ocupa 13,9 GB a ~3,0 bits por peso, lo que permite cargarlo en un Mac de 64 GB junto con una ventana de contexto de 32.768 tokens; el pack PACKED, de 35,8 GB, conserva más pesos en Q8_0 para quien priorice fidelidad numérica sobre huella de memoria.

Es relevante ahora porque demuestra que la cuantización de muy baja precisión (sub-4 bits) sobre arquitecturas MoE, combinada con kernels Metal específicos, puede llevar modelos de clase 35B a hardware de consumo Apple sin depender de CUDA. La contrapartida es una dependencia fuerte del motor: el llama.cpp estándar carga los ficheros pero no los decodifica correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.5), cuantizado con Trellis (EXL3) |
| Parametros totales | 35B en el modelo base; 7.108.758.656 en los safetensors del repo (pesos cuantizados) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 32.768 tokens (medido en la verificación del autor) |
| Tipos de cuantizacion | Trellis/EXL3 a ~3,0 bpw (PACKED2) y pack mixto de mayor precisión con más pesos Q8_0 (PACKED); escalas y normas en FP32; embeddings en mayor precisión |
| Idiomas soportados | Inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor); tensores en formato Trellis/EXL3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen3.5, con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por paso de decodificación frente a un denso equivalente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La aportación técnica de esta ficha es el proceso de cuantización: el codificador Trellis (`conversion/exl3.py`, exllamav3 v1.x) con codebook `mcg` y calibración de 250 filas de 2048 tokens. El pack PACKED2 mantiene 61 tensores en Q8_0 y 371 en tiles Trellis; el pack PACKED invierte la proporción (181 Q8_0 y 251 Trellis). Los pesos de origen son los safetensors ya cuantizados en EXL3 (`TrellisMLX3.5-35`), reempaquetados en GGUF, de modo que el contenido numérico es idéntico y solo cambia el contenedor. La decodificación requiere el motor metal-trellis, un fork de llama.cpp con kernels Metal para el formato Trellis/EXL3.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y español.
- Razonamiento y resolución de tareas de programación: el autor reporta 45/60 (75%) en CT-bench-mini, un conjunto de 60 tareas de código.
- Aprovechamiento de la arquitectura MoE: activa ~3B parámetros por token, lo que abarata la inferencia frente a un denso de 35B.
- Ventana de contexto de 32.768 tokens verificada en el motor metal-trellis.
- Ejecución en Apple Silicon mediante el backend Metal del fork metal-trellis.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia de código en local sobre Mac: con 45/60 en CT-bench-mini, el pack PACKED2 es adecuado para autocompletado, generación de funciones y revisión de parches en un flujo de trabajo de desarrollador que prefiera no enviar código a la nube.
- Prototipado de agentes conversacionales en estaciones de trabajo Apple: la ventana de 32.768 tokens permite mantener historiales largos y documentos de referencia en el contexto sin truncados agresivos.
- Sustitución de API en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, sirve para procesar datos sensibles que no pueden salir de la máquina.
- Evaluación de cuantizaciones de baja precisión: el par PACKED2/PACKED del mismo modelo permite comparar el impacto de ~3,0 bpw frente a un mix con más Q8_0 sobre la misma tarea, útil para investigación en compresión de modelos.
- Generación de documentación técnica y resúmenes en inglés y español: el soporte bilingüe declarado cubre la redacción de READMEs, notas de versión y traducciones técnicas.
- Desarrollo y pruebas del propio motor metal-trellis: los pesos sirven como caso de validación numérica (el autor reporta puertas ID con error de 9,5e-07) para quien trabaje en kernels Metal o en el formato EXL3.
- Inferencia interactiva en portátiles de gama alta: con 18,7 tok/s de decodificación y 0,73 s de TTFT en un M1 Max, es viable para chat y edición asistida en tiempo casi real.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| CT-bench-mini (60 tareas de programación) | 75% (45/60) | PACKED2, M1 Max 64 GB, 23-nov-2026 |
| Decodificación | 18,7 tok/s | PACKED2, M1 Max 64 GB |
| TTFT (time to first token) | 0,73 s | PACKED2, M1 Max 64 GB |
| Puertas numéricas (jueces ID) | 9,5e-07 | PACKED2, banco limpio Paso 4 |

No se han publicado resultados de benchmarks del pack PACKED ni comparaciones con MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 13,9 GB para el pack PACKED2 y 35,8 GB para el pack PACKED, más el espacio de contexto y el overhead del motor.
- Hardware verificado: Apple M1 Max con 64 GB de memoria unificada. No hay datos de funcionamiento en otras configuraciones.
- GPU: no aplica a CUDA; el motor metal-trellis está orientado a Apple Silicon con backend Metal. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en equipos Apple de gama alta con memoria unificada suficiente; el pack PACKED2 deja margen para contexto en máquinas de 32 GB o más, aunque el autor solo valida 64 GB.
- Despliegue: exclusivamente con el fork metal-trellis de llama.cpp (`llama-cli -m Qwen3.5-35B-A3B-Trellis.gguf -c 32768`). No es compatible con vLLM, TGI, Ollama estándar ni llama.cpp sin el fork.
- Rendimiento medido: 18,7 tok/s de decodificación y 0,73 s de TTFT en M1 Max 64 GB con contexto de 32.768.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-Trellis (PACKED2) | 35B | ~3B | 32.768 | Apache 2.0 | GGUF Trellis / metal-trellis |
| Qwen/Qwen3.5-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / ecosistema estándar |
| Qwen3.5-35B-A3B-Trellis (PACKED) | 35B | ~3B | no disponible | Apache 2.0 | GGUF Trellis / metal-trellis |

La comparación con cuantizaciones GGUF convencionales (por ejemplo, Q4_K_M) del mismo modelo base no está disponible en la información proporcionada, ni tampoco datos de rendimiento del modelo base sin cuantizar.

## Limitaciones y advertencias

- Dependencia crítica del motor: los pesos solo se decodifican correctamente con metal-trellis; llama.cpp estándar los carga pero produce salida incorrecta. Esto rompe la portabilidad habitual de GGUF.
- Plataforma restringida a Apple Silicon con Metal; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- El pack PACKED2 opera a ~3,0 bits por peso, lo que implica pérdida de fidelidad frente al modelo original; el autor solo valida numéricamente el cableado, no la degradación cualitativa frente al base.
- El pack PACKED no tiene benchmark publicado, por lo que no se puede estimar su calidad relativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas ni tasas medidas.
- Sesgos: no se aporta información sobre sesgos conocidos del modelo base ni de la cuantización.
- Idiomas limitados a inglés y español según la model card; no se garantiza calidad en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-35B-A3B y del motor metal-trellis por separado.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 0 likes; no hay validación independiente de los resultados reportados por el autor.
- El número de parámetros de los safetensors (7.108.758.656) corresponde a los pesos cuantizados, no a los 35B del modelo base; no debe interpretarse como un modelo más pequeño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Christeck/Qwen3.5-35B-A3B-Trellis
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Motor metal-trellis: https://github.com/Christeck-AI/metal-trellis
- Sitio del autor (Christeck Lab): https://christeck.com/
