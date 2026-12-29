# aangarita/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF

## Resumen

QWEN4-35b-A3B-mxfp4-AB-QD-GGUF es una recopilación de cuantizaciones GGUF publicada por el usuario aangarita (empaquetado original atribuido a eloperadorcosmico) sobre el modelo base Qwen/Qwen3.5-35B-A3B, una arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales con unos 3.000 millones activos por token. Se distribuye en dos variantes: una cuantización dinámica MXFP4 (`QD`, 42,1 GB) y una cuantización extrema mixta (`QE`, 26,3 GB) que combina Q2_K y MXFP4 con calibración imatrix.

El modelo está modificado en dos sentidos: es "abliterated" (se han neutralizado las direcciones de rechazo mediante intervención sobre activaciones) y es "text-only" o de-modalizado (se eliminaron los tensores multimodales del modelo base para liberar presupuesto de VRAM). La motivación práctica es permitir la ejecución de un MoE de 35B en GPU de consumo: la variante QE con la tabla PLE descargada a RAM ocupa unos 14 GiB de grafo de cómputo activo y puede correr las 41 capas activas en 16-24 GB de VRAM, o incluso en GPU de 6-16 GB mediante rotación de expertos contra memoria del sistema.

Su relevancia ahora reside en la combinación de offloading selectivo de expertos y cuantización agresiva de bloques FFN: ofrece una vía realista de desplegar modelos MoE grandes en hardware modesto dentro del ecosistema llama.cpp, a cambio de una degradación de precisión no documentada con benchmarks públicos. Los metadatos del Hub indican 56.376.690.560 parámetros (algo por encima del nominal "35B" del nombre, probablemente por contar los embeddings por capa PLE) y un repositorio total de 68,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (etiquetada en la model card como `qwen4exp`: SSM + atención + Hyper-Connections), 256 expertos por capa, 41 capas activas |
| Parametros totales | Nominal ~35B; 56.376.690.560 según metadatos del Hub (incluye `per_layer_token_embd`) |
| Parametros activos | ~3B por token (`A3B`) |
| Longitud de contexto | 16.384 tokens en los ejemplos de la model card (se ejecuta con `-c 16384` en QE y `-c 32768` en QD); máximo nativo no disponible |
| Tipos de cuantizacion | MXFP4 (variante QD); MXFP4 + Q2_K + Q8_0/Q6_K/F32 (variante QE: routers, SSM y normas en F32; tronco denso en Q8_0/Q6_K; 9/41 anclas de expertos en MXFP4 y 32/41 bloques de expertos en Q2_K) |
| Idiomas soportados | Español e inglés (según los tags `es`, `en`); cobertura del modelo base no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`); dos archivos: `QWEN4-35b-A3B-mxfp4-AB-QD.gguf` (42,1 GB) y `QWEN4-35b-A3B-IT-AB-IMX-QE.gguf` (26,3 GB / 24,529 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 256 expertos por capa y una tasa de activación muy baja: de los ~35B parámetros totales solo se activan ~3B por token. La model card describe una arquitectura híbrida con capas recurrentes tipo SSM, atención clásica, Hyper-Connections, una tabla `per_layer_token_embd` (PLE, embeddings por capa) y una componente `shexp`. Los routers, los tensores `ssm_*` y las normas se preservan en F32 en ambas variantes para no degradar las decisiones de enrutamiento entre los 256 expertos.

Sobre el entrenamiento original (número de tokens, composición del corpus, fases de RLHF/DPO) no hay información en los materiales disponibles. Las modificaciones posteriores documentadas son tres: (1) abliteration de las direcciones de rechazo mediante intervención sobre activaciones; (2) de-modalización, es decir, eliminación de los tensores multimodales del modelo base; (3) cuantización, con la variante QE calibrada mediante imatrix estratificado sobre 128 chunks repartidos en 5 dominios. La variante QE reduce el peso total un 37,47% respecto a QD (-14,70 GiB) y recorta `per_layer_token_embd.weight` de Q8_0 a MXFP4 (-10,13 GiB). No hay datos publicados sobre los chunks usados para calibrar el imatrix.

## Capacidades

- Generación de texto en español e inglés, con la ventana de contexto de trabajo documentada en 16.384 tokens (32.768 en la variante QD).
- Razonamiento analítico, generación de código y seguimiento de instrucciones como capacidades declaradas del modelo base, propias de la serie Qwen 35B-A3B.
- Capacidades conversacionales: el repositorio está etiquetado como `conversational` y la variante QE incluye el sufijo `IT` (instrucción).
- Ejecución híbrida GPU/RAM mediante `llama.cpp`: descarga selectiva de la tabla PLE a memoria del sistema (`-ot "per_layer_token_embd\.weight=CPU"`) y rotación de expertos (`-ot "\.ffn_.*_exps\.=CPU"`).
- Compatibilidad con Flash Attention (`-fa on`) y servidor HTTP vía `llama-server` con endpoints compatibles.
- Sin capacidades multimodales: los tensores de visión se han eliminado explícitamente.
- Modo de razonamiento con etiquetas think: no se documenta en los materiales disponibles.
- Tool calling / function calling y uso como agente: no disponibles en la documentación proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en una GPU de 24 GB: con la variante QE, la tabla PLE en RAM y `-ngl 99`, las 41 capas activas caben en 16-24 GB de VRAM con 16K de contexto, lo que permite usar modelos de gran capacidad de conocimiento en estaciones de trabajo de gama alta sin necesidad de GPU de centro de datos.
- Despliegue en GPU de consumo de 8-16 GB: mediante la rotación de expertos (`\.ffn_.*_exps\.=CPU`), solo los expertos activos por token se mueven a GPU, manteniendo las capas densas, SSM y atención en VRAM; adecuado para prototipado y pruebas de concepto en una RTX 4080/4090.
- Servidor local de chat asistencial o interno: `llama-server` con 32K de contexto en la variante QD sobre 48 GB de VRAM ofrece un endpoint compatible con la API de OpenAI para aplicaciones conversacionales en español e inglés.
- Procesamiento de documentos largos en entornos sin nube: la ventana de 16K-32K permite resumir o extraer información de informes, contratos o expedientes locales, manteniendo los datos en la máquina.
- Generación y revisión de código en IDE local: el modelo hereda la capacidad de programación y el seguimiento de instrucciones de la serie Qwen, y puede servirse con `llama.cpp` como backend de asistentes de código en una máquina de desarrollador.
- Investigación sobre cuantización extrema: las dos variantes (QD y QE) permiten al investigador comparar el efecto de Q2_K + MXFP4 frente a MXFP4 puro en calidad de salida, enrutamiento de expertos y throughput, con una diferencia de tamaño de 14,7 GiB.
- Uso de un modelo "abliterated" para evaluación de seguridad: investigadores que estudian el comportamiento de modelos sin direcciones de rechazo pueden usarlo como objeto de análisis, con las advertencias de licencia y riesgos detalladas más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,0 GiB de grafo de cómputo activo en la variante QE cuando la tabla PLE (10,13 GiB en MXFP4) se descarga a RAM; la variante QD completa requiere 48 GB+ de VRAM según los ejemplos de la model card.
- GPU recomendadas: A100/H100 de 80 GB o RTX 4090 de 24 GB para QE; para QD se presupone un equipo con 48 GB+ de VRAM (A6000, A100 40/80 GB, dos GPUs de 24 GB).
- GPU de consumo: sí, en un rango amplio de configuraciones. Las 41 capas activas caben en 16-24 GB (RTX 4090, RTX 4080, RTX 3090); con rotación de expertos el modelo funciona en GPUs de 6-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) siempre que se disponga de al menos ~24 GB de RAM del sistema.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) con CUDA, Flash Attention (`-fa on`) y offloading selectivo con `-ot`. Otros runtimes (vLLM, TGI, Ollama) no están documentados para estos archivos; Ollama podría importar el GGUF, pero no hay evidencia en los materiales.
- Memoria del sistema: la variante QE exige RAM del sistema para la tabla PLE (~10 GiB) en configuraciones de GPU de 16-24 GB, y bastante más en modo de rotación de expertos (los 32/41 bloques de expertos en Q2_K tienen que caber en RAM).
- Latencia y throughput: no disponibles. La model card solo afirma que la tasa de activación A3B mantiene una velocidad de generación alta incluso con rotación de expertos, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QWEN4-35b-A3B-mxfp4-AB-QD-GGUF (este) | ~35B totales / ~3B activos | 16K documentado (32K en QD) | Apache 2.0 | GGUF | Abliterated, text-only, cuantización extrema mixta QE o MXFP4 dinámica QD |
| Qwen/Qwen3.5-35B-A3B (base) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | safetensors (repositorio original) | Modelo original sin abliteration ni de-modalización; requiere hardware o cuantización propios |
| Otras cuantizaciones GGUF de Qwen3.5-35B-A3B (p. ej. Q4_K_M estándar) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Sin las etiquetas de abliteration, imatrix estratificado ni el esquema de expertos Q2_K de la variante QE; comparación de rendimiento no disponible |

No hay en los materiales disponibles benchmarks ni modelos comparables con datos verificables de rendimiento; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Abliteration: la eliminación de direcciones de rechazo implica que el modelo no aplicará los filtros de seguridad del modelo base. No es apto para entornos sin supervisión ni para productos expuestos a usuarios finales sin controles adicionales.
- Riesgo de alucinación: la variante QE comprime 32 de los 41 bloques de expertos a Q2_K, una cuantización muy agresiva que puede degradar la precisión de razonamiento, el código y el formato respecto al modelo base. No hay benchmarks publicados que cuantifiquen esa pérdida.
- La model card atribuye el empaquetado a eloperadorcosmico pero el repositorio lo publica aangarita; no se documenta la trazabilidad del proceso de abliteration ni del imatrix, lo que dificulta verificar la reproducibilidad.
- Licencia: el modelo base es Apache 2.0, pero la abliteration es una modificación sustancial que puede afectar al cumplimiento de las condiciones de uso responsables del modelo original; se recomienda revisar la licencia y la política de uso de Qwen antes de desplegarlo.
- Idiomas: la documentación solo declara español e inglés; el comportamiento en otros idiomas es desconocido.
- Contexto: los ejemplos de la model card usan 16.384 tokens en QE y 32.768 en QD; superar estos valores sin evidencia de entrenamiento para ventanas mayores puede afectar a la calidad.
- Sin capacidades multimodales: si la aplicación requiere visión o audio, este modelo no las ofrece.
- Sin soporte documentado de tool calling ni agentes: no se puede asumir la existencia de function calling sin evaluarlo antes.
- El offloading a RAM del sistema implica una latencia dependiente del ancho de banda PCIe y de la RAM; en modo rotación de expertos el throughput puede caer sustancialmente y no hay cifras publicadas.
- El número de descargas (734) es bajo para un repositorio de esta serie: hay poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aangarita/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio de llama.cpp (runtime documentado): no se proporciona enlace en los materiales disponibles
- Papers, blogs o demos: no disponibles
