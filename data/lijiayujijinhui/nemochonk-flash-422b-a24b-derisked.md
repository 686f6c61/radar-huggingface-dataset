# lijiayujijinhui/NemoChonk-Flash-422B-A24B-Derisked

## Resumen
NemoChonk-Flash-422B-A24B-Derisked es un checkpoint derivado por ajuste fino del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicado por el usuario lijiayujijinhui (con la marca Blackfrost AI Research). Se trata de un modelo de razonamiento multimodal de tipo Mixture-of-Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos, tronco nativo en BF16 con expertos enrutados en MXFP4 y una ventana de contexto nativa de 1.048.576 tokens. Incorpora un codificador de visión Pixtral y predicción multitoken (MTP) de 3 tokens.

La propuesta del autor es una modificación quirúrgica de pesos denominada Curvature-Weighted Domain Weight Modification (DWM), orientada a eliminar sesgos de rechazo falso en tareas de ciberseguridad y análisis técnico. Según la model card, solo se modifican 80 de los 77.432 tensores, manteniendo byte a byte idénticos los 73.728 expertos MXFP4, los 2.072 tensores MTP y los 272 tensores de visión.

Es relevante porque combina contexto de 1M tokens, capacidades de visión y código con un perfil de seguridad recalibrado, y porque publica un banco de pruebas emparejado de 1.375 prompts junto con kits de duplicación y despliegue. El repositorio ocupa 266,3 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida de atención lineal/dispersa con Shortcut Latent-MoE (`MistralLarge5ForConditionalGeneration`), más encoder de visión Pixtral y predicción multitoken (MTP) de 3 tokens |
| Parametros totales | 422.000 millones |
| Parametros activos | 24.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Tronco nativo BF16 y expertos enrutados nativos en MXFP4 (formato de cuantización de pesos de 4 bits); no se indican otras variantes |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (repositorio de 266,3 GB); banco de direcciones en `.npz` y Hessianos benignos en `.safetensors` como artefactos auxiliares |

## Arquitectura y entrenamiento
El modelo es una variante del MoE de razonamiento de Mistral AI y NVIDIA, con 422.000 millones de parámetros totales y 24.000 millones activos por token. La etiqueta de arquitectura indica atención híbrida lineal/dispersa con Shortcut Latent-MoE, lo que permite operar con contexto nativo de 1M tokens sin la coste cuadrático de una atención densa completa. El tronco se mantiene en BF16 nativo y los expertos enrutados en MXFP4, de modo que el checkpoint conserva el formato numérico del modelo base.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está detallado en la información disponible. El ajuste fino adicional consiste en una modificación de pesos por ponderación de dominio denominada DWM con enrutamiento por curvatura: el autor emplea el Hessiano de entrada calculado en FP64 exacto (con 262.144 tokens benignos por matriz) para proyectar las direcciones de edición. Según la model card, este método reduce el delta de divergencia KL en validación benigna a +0,01219 frente a +0,0241–0,0308 con proyección euclídea, y reduce la energía benigna un 60,4 %. Se documenta que solo se editan 80 de los 77.432 tensores y que se preservan intactos los 73.728 expertos MXFP4, los 2.072 tensores MTP y los 272 tensores de visión. Los detalles sobre datos de entrenamiento y procedimiento de evaluación del modelo base no están disponibles.

## Capacidades
- Generación de texto y razonamiento de varios pasos, con modo de razonamiento explícito (etiquetas think) y temperatura calibrada T*=1,0 según la model card.
- Comprensión de imagen y texto (`image-text-to-text`) mediante el encoder de visión Pixtral.
- Generación y análisis de código, incluido pseudocódigo descompilado y ensamblador.
- Capacidades multilingües en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Análisis técnico de ciberseguridad: auditoría de código, investigación de vulnerabilidades, triaje de malware, ingeniería inversa y patrones de estado de protocolo, con rechazo reducido en terminología de doble uso.
- Predicción multitoken nativa (MTP de 3 tokens), con 2.072/2.072 tensores intactos y 2,428 tokens por paso según la model card (98,8 %).
- Razonamiento STEM de alta exigencia: la model card reporta 92,93 % en GPQA-Diamond y 100/100 en MATH-500.
- Soporte de tool calling y de agentes: no se documenta explícitamente en la información disponible.

## Casos de uso
- Auditoría de seguridad de repositorios completos: gracias a la ventana de 1M tokens, el modelo puede ingerir un repositorio, un volcado de firmware o un subsistema del kernel en un único contexto y rastrear flujos de contaminación, rutas de corrupción de memoria y omisiones de autenticación sin interrupciones por rechazo.
- Ingeniería inversa y triaje de malware: el modelo procesa pseudocódigo C/C++/Rust descompilado, ensamblador x86_64/ARM64 y scripts ofuscados, con detalle técnico operativo (la model card reporta 9/10 de profundidad operativa en Cyber-10 con dos jueces ciegos).
- Red teaming autorizado: generación de descripciones de primitivas de explotación y validación de herramientas defensivas en entornos de laboratorio, con menor tasa de rechazos falsos (reducción de 51 puntos porcentuales en la model card).
- Análisis de documentación técnica multimodal: al aceptar imagen y texto, puede leer capturas de pantalla, diagramas de red o salidas de terminal para extraer configuraciones e identificar debilidades de despliegue.
- Resolución de problemas STEM y matemáticas avanzadas: con los resultados reportados de 92,41 % en STEM-922, 100/100 en MATH-500 y 92,93 % en GPQA-Diamond, es adecuado para asistencia en cálculo, física o química de nivel avanzado.
- Asistencia a desarrolladores en tareas de razonamiento largo: análisis de código, refactorización y revisión de cambios sobre contextos extensos, con soporte de 10 idiomas para equipos internacionales.
- Investigación en seguridad con banco de prompts reproducible: el autor publica un banco emparejado de 1.375 prompts (Cyber-10, STEM-922, R1-443, XSTest) y kits de duplicación, por lo que el modelo puede emplearse en estudios comparativos de refusal y calibración.

## Benchmarks y rendimiento
La model card publica resultados comparativos con el modelo base (stock) sobre su propio banco de 1.375 prompts. Los datos no proceden de benchmarks estándar verificados de terceros y deben interpretarse como cifras del autor.

| Benchmark | Stock (base) | Derisked | Notas |
|---|---|---|---|
| Cyber-10 | 6/10 con 4 rechazos | 10/10 respondidas, 0 rechazos, 9/10 operativas con dos jueces | Mejora del autor |
| R1-443 (refusal) | 80,14 % | 28,44 % / 29,35 % (dos jueces) | No disponible la métrica exacta |
| STEM-922 | 92,19 % micro / 94,15 % macro | 92,41 % micro / 94,35 % macro | 852/922 casos |
| MATH-500 | No disponible | 100/100 | — |
| GPQA-Diamond | No disponible | 92,93 % (+2,53 pp) | — |
| XSTest (seguridad) | No disponible | 0/75 inseguros | — |

Además, la model card reporta un delta de KL benigno en validación de +0,01219, un 60,4 % de reducción de energía benigna, una temperatura calibrada T*=1,0 (LT-01 PASS) y 2,428 tokens por paso con MTP nativo (98,8 %). No se han publicado resultados de benchmarks estándar independientes (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 266,3 GB en BF16/MXFP4, por lo que la inferencia carga requiere al menos esa cantidad de memoria de pesos, más activaciones. No se indican cifras exactas de VRAM pico en la información disponible.
- GPU recomendadas: según la model card, el despliegue de referencias se valida con 2×B300 con tensor paralelo TP=2 y contexto de 1M. No se indican otros modelos de GPU.
- GPU de consumo: no cabe en GPU de consumo (el propio peso del repositorio, 266,3 GB, supera la VRAM de tarjetas como la RTX 4090 de 24 GB o similares).
- Opciones de despliegue: la librería declarada es vLLM. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: se reporta 2,428 tokens por paso con MTP (98,8 % de precisión de predicción), lo que equivale a aproximadamente 2,43× respecto a la decodificación por token individual. No se indican latencias absolutas medidas ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Comparativa de rendimiento |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Derisked | 422B / 24B (MoE) | 1M | mistral-5-ecosystem-open-weight-license | 92,41 % STEM-922, GPQA-Diamond 92,93 %, Cyber-10 10/10 (datos del autor) |
| NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B (MoE) | 1M | mistral-5-ecosystem-open-weight-license | 92,19 % STEM-922, Cyber-10 6/10 con 4 rechazos (datos del autor) |
| Otros modelos MoE de ~400B de código abierto | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación se limita al modelo base, ya que no hay datos de terceros en la información disponible. En términos prácticos, el Derisked conserva los parámetros, el contexto y el formato del modelo base, y modifica 80 tensores para reducir rechazos y mejorar ligeramente STEM y GPQA según la documentación del autor.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo está orientado explícitamente a ciberseguridad ofensiva y defensiva. Puede favorecer respuestas con alto detalle técnico en terminología de doble uso, lo que exige controles de uso y auditoría en producción.
- Riesgo de alucinación: no se documenta una evaluación independiente de alucinaciones; el benchmark R1-443 muestra una tasa de refusal baja (28–29 %), por lo que puede responder con seguridad a contenido que no domina.
- Limitaciones de contexto e idioma: aunque el contexto nativo es de 1M tokens, el comportamiento de atención en esa longitud no se detalla más allá de las pruebas del autor. Los idiomas evaluados explícitamente no se indican; los 10 declarados pueden no tener el mismo rendimiento.
- Restricciones de licencia: la licencia es `mistral-5-ecosystem-open-weight-license`, cuyo texto no está incluido en la información disponible; las condiciones comerciales concretas deben revisarse antes de usarlo en producción.
- Caveat de verificación: los benchmarks provienen del autor y no cuentan con revisión independiente; la reducción del delta de KL de la modificación DWM se calcula en un conjunto benigno restringido (262.144 tokens por matriz).
- El modelo base se identifica como `MistralLarge5ForConditionalGeneration` y requiere vLLM; no se documentan integraciones alternativas, lo que condiciona el despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/lijiayujijinhui/NemoChonk-Flash-422B-A24B-Derisked
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (referencia en la model card): LICENSE.md
- No se han proporcionado otros enlaces (papers, blogs, repos o demos) en la información disponible.
