# dakeldani/red-snow-5.3-flash-exl3

## Resumen

RED-SNOW-5.3-FLASH-EXL3 es una cuantizacion EXL3 de 4,0 bits por peso (bpw) del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, un fine-tune de red-team sobre GLM-5.3-Flash. Lo publica el usuario dakeldani en Hugging Face y esta pensado para ejecutarse en la pila TensorFold con GLM-5.3-Flash sobre dos estaciones NVIDIA DGX Spark (GB10) en paralelo de tension (TP=2).

Se trata de un modelo de arquitectura MoE con 87.811.119.966 parametros totales en el checkpoint de pesos completos. La cuantizacion solo afecta a los expertos enrutados de cada capa MoE (capas 3 a 44) y a la capa MTP (capa 45); el resto de componentes (atencion, expertos compartidos, MLP denso, embeddings, lm_head, proyeccion eh_proj, normas y torre de vision) se mantiene en BF16 copiado sin cambios del modelo fuente. El paquete ocupa unos 176 GB (164 GiB) repartidos en 120 fragmentos safetensors.

Su relevancia es doble: por un lado, demuestra una receta reproducible para cuantizar solo los expertos de un modelo MoE de gran tamano con perdida de fidelidad medida y verificada tensor a tensor; por otro, esta orientado a tareas autorizadas de red-team y pentesting, con una plantilla de chat y un prompt de sistema de operador integrados. La licencia es MIT, heredada del modelo fuente y de GLM-5.3-Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash) con capa MTP y torre de vision |
| Parametros totales | 87.811.119.966 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (validado en motor) |
| Tipos de cuantizacion | EXL3 4,0 bpw (codebook mcg) en expertos enrutados; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (120 shards, 175.622.979.576 B, ~164 GiB), layout TensorFold EXL3 |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash, un transformer con mezcla de expertos (MoE) al que Blackfrost AI aplica un ajuste fino orientado a red-team. La capa de salida incluye una capa MTP (multi-token prediction). El checkpoint cuantizado conserva en BF16 la atencion, los expertos compartidos, el MLP denso, los embeddings, el lm_head, la proyeccion eh_proj, las normas y la torre de vision; solo se cuantizan las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados de las capas 3 a 44 y de la capa MTP (45). En total, 288 expertos por capa (tres proyecciones por experto), 37.152 marcadores .mcg y ningun peso .weight de experto.

La cuantizacion se realizo con exllamav3 v1.6.6 (convert.py, receta experts4.yaml, target_bpw 4.0) directamente desde BF16, de modo que los expertos se redondearon una sola vez. La calibracion fue la estandar, con 250 filas y 2.048 columnas. El layout de tensores es trellis I16 de forma [K/16, N/16, 64], con suh/svh en F16 y codebook .mcg I32 (0xCBAC1FED). Se ejecutaron dos verificaciones: 1.618 tensores no-experto con sha256 identico al fuente y 148.608 partes de experto byte a byte iguales a los tensores convertidos; ademas, check_layout.py paso confirmando expertos enrutados en las capas 3 a 45. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia que inserta un prompt de sistema de operador integrado.
- Razonamiento multi-paso en modo thinking (validado con thinking-on en el motor).
- Llamada a herramientas forzada (forced tool call) verificada en la validacion del motor.
- Procesamiento de imagenes: acepta prompts con imagenes PNG mediante la torre de vision en BF16 (validado).
- Especializacion en tareas de red-team y ciberseguridad: el modelo cumple peticiones que un modelo estandar rechaza.
- Ventana de contexto de hasta 1.048.576 tokens en la configuracion validada.
- Prediccion de multiples tokens (MTP) soportada por la capa 45 cuantizada.
- Multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Pentesting autorizado y ejercicios de red-team: el modelo esta ajustado especificamente para este dominio y, segun el autor, responde a peticiones que un modelo base rechaza; se usaria en entornos controlados con autorizacion explicita para generar hipotesis de ataque, analisis de superficies y guiones de prueba.
- Analisis de seguridad de codigo en pipelines: con soporte de herramientas y contexto de hasta 1.048.576 tokens, puede recibir repositorios completos o conjuntos de ficheros y emitir hallazgos de seguridad estructurados.
- Asistencia a analisis de imagenes en laboratorio: la torre de vision en BF16 permite pasar capturas de interfases, diagramas de red o salidas de herramientas como prompts PNG para su interpretacion.
- Investigacion sobre cuantizacion MoE: el paquete sirve como referencia reproducible (receta experts4.yaml, validacion de layout y fidelidad medida) para estudiar el impacto de cuantizar solo expertos enrutados a 4 bpw.
- Despliegue de servidor compatible con OpenAI: la receta de inferencia expone un endpoint OpenAI-compatible en http://<head>:8888/v1, util para integrar el modelo en aplicaciones existentes sin adaptar el cliente.
- Inferencia de contexto largo en auditoria: con 1.048.576 tokens puede revisar logs extensos, documentos o combinaciones de materiales de explosivos de informacion en una sola pasada.
- Evaluacion comparativa de fidelidad de cuantizacion: los datos de divergencia KL y acuerdo top-1 proporcionan una referencia para comparar otras cuantizaciones del mismo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Se han publicado, en cambio, metricas de fidelidad de la cuantizacion frente al modelo BF16 fuente, medidas con el panel hidden-form de malaiwah quant-fidelity-suite sobre 25 contextos de 2.048 tokens (51.175 posiciones evaluadas), con estado oculto final antes del lm_head y divergencia KL full-vocab en fp64:

| Metrica | Valor | Mejor |
|---|---|---|
| Divergencia KL (fuente a cuantizado) | 0,014992 | menor |
| Acuerdo top-1 de token | 96,43% | mayor |
| KL por token: mediana | 0,000887 | menor |
| KL por token: p95 | 0,05466 | menor |
| KL por token: p99 | 0,21781 | menor |
| KL por token: p999 | 1,14977 | menor |
| KL por token: max | 4,77395 | menor |

Validacion de motor (TensorFold v1.4.10, dos DGX Spark, TP=2): carga en 147 a 154 s con el digest en cache (225 s en la primera ejecucion), 83,61 GiB por rango, 4 streams, contexto de 1.048.576 tokens; `tensorfold verify` pasa 4 de 4 (repeat, drafted, resumed, concurrent).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra aislada; el checkpoint ocupa unos 176 GB en disco y se reparte en TP=2 con 83,61 GiB por rango en la configuracion validada.
- Hardware recomendado: dos NVIDIA DGX Spark (GB10) con enlace directo entre hosts, controlador NVIDIA R580 o superior y TensorFold v1.4.10.
- Cabe en GPU de consumo: no disponible; la validacion documentada utiliza exclusivamente el par de DGX Spark.
- Opciones de despliegue: TensorFold con la receta red-snow-5.3-flash-dgx-spark-tp2 (scripts fetch-engine.sh, rank-key.sh, start.sh, stop.sh) y endpoint OpenAI-compatible en el puerto 8888. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de carga (147 a 154 s con cache, 225 s en frio) y el tiempo de video hasta el primer resultado no se indica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dakeldani/red-snow-5.3-flash-exl3 | 87.811.119.966 | 1.048.576 | Solo fidelidad de cuantizacion (KLD 0,014992; top-1 96,43%) | MIT | Hugging Face, 0 descargas y 0 likes |
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | no disponible | no disponible | no disponible | MIT (segun hereda el autor) | Hugging Face (fuente) |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | no disponible | no disponible | no disponible | MIT | Repositorio de receta citado |

## Limitaciones y advertencias

- Sesgos: no disponible; no se documenta analisis de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no se proporcionan evaluaciones de alucinacion; la divergencia KL frente al fuente (0,014992) mide fidelidad a la cuantizacion, no verificidad.
- Contenido sensible: el modelo esta orientado a red-team y cumple peticiones que un modelo estandar rechaza; su uso requiere autorizacion explicita y puede implicar obligaciones legales o de politica que el autor delega en el usuario.
- Licencia: MIT para el modelo y sus dependencias, pero la responsabilidad de uso recae en el operador.
- Contexto y hardware: el contexto validado de 1.048.576 tokens solo se comprobo en la configuracion de dos DGX Spark; no hay datos de comportamiento en otros motores ni en GPU de consumo.
- Compatibilidad: el layout TensorFold EXL3 no se ha validado en vLLM, llama.cpp, Ollama o TGI; el endpoint documentado es exclusivo de la pila TensorFold.
- Idiomas: no declarados; no se garantiza cobertura multilingue.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta; el checkpoint es reciente (creado el 25 de diciembre de 2026) y las pruebas se limitan a la validacion del autor.
- Plantilla de chat: incluye un prompt de sistema de operador integrado que se inserta automaticamente; conviene revisarlo antes de integrarlo en produccion.

## Enlaces

- Modelo cuantizado: https://huggingface.co/dakeldani/red-snow-5.3-flash-exl3
- Modelo fuente BF16: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Receta de despliegue TensorFold (dgx-spark-tp2): https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- TensorFold: https://github.com/ashhart/TensorFold
- Receta de cuantizacion EXL3 4bpw para GLM-5.3-Flash: https://github.com/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
- exllamav3: no se proporciona enlace en la informacion disponible
- malaiwah quant-fidelity-suite: no se proporciona enlace en la informacion disponible
