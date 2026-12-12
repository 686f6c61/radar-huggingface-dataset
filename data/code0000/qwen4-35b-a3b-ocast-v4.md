# Code0000/qwen4-35b-a3b-ocast-v4

## Resumen
OpenCAST v5.8b es un paquete de vectores de control de activación en formato `.ocast` v2, no un modelo de pesos completo. Lo desarrolla el usuario Code0000 y se aplica sobre el modelo base StillDeadcode/qwen4-35b-a3b-iqr-v4, una variante cuantizada (IQ4R) de una arquitectura Qwen4 MoE de 35B parámetros totales y 3B activos. El paquete modifica el comportamiento del modelo en tiempo de inferencia mediante steering de activaciones, sin reentrenar pesos, y su objetivo es mejorar el razonamiento en código y matemáticas, reducir el «slop» en prosa y controlar el presupuesto de tokens de pensamiento por tipo de ruta.

El bundle se distribuye como un único fichero de 17,19 MB más un shim de activación de 4 MB, y requiere el runtime Radiance (versiones 2.7.0 a 2.9.0+) junto con el plugin RadianceOpenCast compilado contra las cabeceras del SDK (ABI-49/ABI-50). Es relevante porque demuestra una vía de personalización de modelos MoE sin fine-tuning: los vectores de control son agnósticos al tipo de cuantización y se transfieren entre IQ4R, IQ5R, IQ8R y BF16 del mismo modelo base.

La información pública disponible es escasa: el repositorio de Hugging Face tiene 10 descargas y 3 «likes», y los datos de parámetros que reporta la plataforma (999.424) no son coherentes con un bundle de vectores de control, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control de activación (activation steering) sobre un transformer MoE Qwen4-35B-A3B; bundle `.ocast` v2 |
| Parametros totales | No disponible para el bundle; el modelo base es Qwen4-35B-A3B (35B totales según nomenclatura). El campo de la plataforma (999.424) no es representativo |
| Parametros activos | No disponible en la informacion proporcionada (el modelo base es MoE con 3B activos según nomenclatura) |
| Longitud de contexto | No disponible de forma oficial; los benchmarks se ejecutan a 32.768 tokens y se menciona una prueba de 131.072 tokens |
| Tipos de cuantizacion | El bundle es agnóstico a cuantización: compatible con IQ4R, IQ5R, IQ8R y BF16 del modelo base |
| Idiomas soportados | No disponible; los benchmarks mencionan prosa en alemán (DE) e inglés (EN) y eliminación de fugas CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ocast` v2 (17,19 MB) más shim `control-vector.shim.gguf` y `control-vector.shim.json` (4,0 MB) |

## Arquitectura y entrenamiento
El bundle no entrena pesos: aplica direcciones de steering sobre las activaciones internas del modelo base en las capas L23 a L28. Usa una especialización de flujos por hiperconexión (`hc = 4`) con escalas diferenciadas para `exp.stream_scale` y `gate.stream_scale`: la fase de pensamiento mantiene los cuatro flujos a 1.0 para el freno de bucle (PID `loop_brake`) y el anclaje de incertidumbre, mientras que la fase de respuesta en tool calling enmascara el flujo 1 (`[1.0, 0.0, 0.85, 1.0]`) y la de prosa y formato prioriza los flujos 1 y 2 (`[0.65, 1.10, 1.0, 0.85]`). Incorpora un clamp geodésico ajustado (`target_cos = 0.10`, `rank = 4`, `rho = 1.00`) y protección de espacio nulo AlphaSteer (`rank = 6`).

El control de cómputo se hace mediante presupuestos de pensamiento adaptativos por ruta (`think_exit_by_route`): 512 tokens en `concise_direct`, 3.072 en `translation_editing`, 6.144 en `structured_format` y `tool_calling_json`, y 24.576 más 4.096 de reserva en `python_backend` y `math_formal`. En estas dos últimas rutas se activa una síntesis de casos límite con tres flujos paralelos sobre un prefijo KV compartido (temperaturas 0,6, 0,85 y 1,0, salida temprana por unanimidad y síntesis guiada de 12k tokens), con caída a un solo flujo si el servidor no soporta `multi_stream_ttc`. No se documentan datos de entrenamiento, número de tokens ni uso de RLHF o DPO, porque el artefacto no es un modelo entrenado.

## Capacidades
- Razonamiento en código: mejora medida en LiveCodeBench-Hard, con reducción de cortes por longitud de contexto.
- Razonamiento matemático formal: resuelve problemas de olimpiada con prueba completa en una prueba de 128k tokens sin herramientas.
- Tool calling y JSON estructurado: rutas específicas para `tool_calling_json`, precisión de esquema y abstención ante herramientas irrelevantes.
- Formato estructurado y edición de traducción: presupuestos de pensamiento dedicados y ajuste de prosa.
- Escritura natural: reducción del «slop» de IA de un 12% a un 4% en 300 prompts y de un 20% a un 4% en validación no vista.
- Multilingüe parcial: mejora de prosa en alemán e inglés y eliminación de fugas de caracteres CJK (de 8% a 0%).
- Control de sobre-razonamiento: ruta `anti_overthink` para evitar bucles de pensamiento.
- Recuperación en contexto largo: ruta `long_context_needle`.
- Etiquetas think gestionadas por el bundle: el steering se anula en la fase de pensamiento para código y matemáticas.

## Casos de uso
- Generación de código en producción: la ruta `python_backend` con presupuesto de 24.576 tokens y triple flujo reduce los cortes a 0/30 en LiveCodeBench-Hard, lo que la hace adecuada para pipelines de CI/CD que resuelven tareas algorítmicas complejas.
- Asistentes de razonamiento matemático: la ruta `math_formal` con síntesis de casos límite permite derivar pruebas formales completas, como la de la secuencia de Beatty, sin agotar el contexto.
- Integración de agentes con herramientas: la ruta `tool_calling_json` mantiene el 100% de JSON válido y el 90% de llamadas a función correctas en BFCL, con cero sobrecoste de cómputo adaptativo.
- Atención al cliente y respuestas directas: la ruta `concise_direct` limita el pensamiento a 512 tokens, lo que reduce latencia y coste en conversaciones multi-turno.
- Edición y traducción de textos: la ruta `translation_editing` con 3.072 tokens de pensamiento y el control de fugas CJK sirve para localización de contenido en alemán e inglés.
- Generación de documentación y prosa técnica: la ruta de escritura natural reduce el slop al 4%, útil para blogs y documentación que deben sonar humanos.
- Recuperación sobre documentos largos: la ruta `long_context_needle` está pensada para extracción de información en ventanas de contexto extensas.
- Despliegue de bajo coste en GPUs de consumo: al ser un bundle de 17 MB sobre un modelo MoE de 3B activos, el coste adicional de memoria es despreciable frente al modelo base.

## Benchmarks y rendimiento

| Benchmark | Stock 32k | OpenCAST v5.8b | Delta |
|---|---:|---:|---:|
| LiveCodeBench-Hard, 30 tareas (pass@1) | 43,3% (13/30) | 63,3% (19/30) | +20,0 pp |
| LiveCodeBench-Hard, cortes a 32k | 11/30 | 0/30 | -11 |
| LiveCodeBench-Hard, solo completadas (n=19) | 68,4% (13/19) | 84,2% (16/19) | +15,8 pp |
| Olimpiada matemática 128k (3 problemas) | 0/3 (bucle de pensamiento) | 3/3 | +3 |
| Suite de producción 300p, macro | 73,98% (8 cortes) | 74,72% (1 corte) | +0,74 pp |
| BFCL tools, 300p | 76,0% | 78,0% | +2,0 pp |
| GPQA science, 300p | 82,0% | 84,0% | +2,0 pp |
| IFEval, 300p | 84,0% | 85,3% | +1,3 pp |
| WritingBench, 300p | 95,9% (12% slop) | 97,0% (4% slop) | +1,1 pp |
| Validación no vista 130p, macro | 75,41% | 75,41% | 0 pp (+21,7% puntuación por 1k tokens) |
| BFCL tools, 130p no visto | 80,0% | 84,0% | +4,0 pp |
| WritingBench, 130p no visto | 92,2% (20% slop, 8% CJK) | 94,5% (4% slop, 0% CJK) | +2,3 pp |

Configuración de evaluación: 32.768 tokens, temperatura 1,0, top_p 0,95, top_k 20, semilla 42, decodificación especulativa en árbol. No se han publicado resultados de MMLU ni HumanEval en la información disponible.

## Requisitos de hardware
- El bundle añade solo 17,19 MB más 4,0 MB de shim, por lo que el requisito real lo marca el modelo base Qwen4-35B-A3B en su cuantización elegida.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; depende de la cuantización IQ4R, IQ5R, IQ8R o BF16.
- GPU recomendadas: no disponibles para el modelo base; el bundle no impone requisitos adicionales.
- Despliegue: requiere el runtime Radiance 2.7.0 a 2.9.0+ con el plugin `opencast.so` compilado contra las cabeceras del SDK (ABI-49/ABI-50) e instalado en `$RADIANCE_HOME/kernels/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la model card reporta una eficiencia de +20,4% a +21,7% de puntuación por cada 1.000 tokens en rutas ligeras y cero sobrecoste de cómputo adaptativo en tool calling, JSON y multimodal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenCAST v5.8b sobre Qwen4-35B-A3B | Bundle de steering sobre MoE | 35B totales (3B activos, según nomenclatura) | No disponible; evaluado a 32k y 128k | Apache 2.0 | Hugging Face, requiere Radiance |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 (stock) | Modelo MoE cuantizado IQ4R | 35B totales | No disponible | No disponible | Hugging Face |
| Vectores de control convencionales (por ejemplo, repeng) | Steering de activaciones | No aplica | No aplica | Variable | Repositorios abiertos |
| Fine-tuning LoRA sobre el mismo base | Adaptador de pesos | Depende del rango | Igual que el base | Depende del autor | Hugging Face |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. Frente a un LoRA, la ventaja del bundle es que no toca pesos y es agnóstico a la cuantización; la desventaja es que exige un runtime específico (Radiance) y no es portable a otros motores de inferencia.

## Limitaciones y advertencias
- Dependencia fuerte del runtime: solo funciona con Radiance 2.7.0 a 2.9.0+ y el plugin RadianceOpenCast compilado contra las cabeceras del SDK; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- El campo de parámetros totales de la plataforma (999.424) no es coherente con un bundle de 17 MB; no debe usarse para estimar el tamaño real del modelo.
- Los benchmarks son autoinformados por el autor y no se han replicado de forma independiente; los tamaños de muestra son pequeños (30 tareas en LiveCodeBench-Hard, 3 problemas en la prueba de olimpiada).
- La validación no vista de 130 prompts muestra una mejora macro de 0 pp (75,41% en ambos casos), por lo que la mejora se concentra en eficiencia por token y en subconjuntos concretos.
- Riesgo de alucinación: no cuantificado en la información disponible; el bundle incluye un mecanismo de anclaje de incertidumbre, pero no se aportan métricas de calibración.
- Sesgos conocidos: no documentados.
- Idiomas: solo se validan alemán e inglés y la eliminación de fugas CJK; el resto de idiomas no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime Radiance tienen sus propias condiciones, que deben verificarse por separado.
- La ruta de triple flujo (`multi_stream_ttc`) cae a un solo flujo en servidores sin soporte, lo que puede degradar los resultados en código y matemáticas.
- El modelo base es una variante cuantizada IQ4R de un Qwen4 MoE; los resultados pueden no transferirse a otras cuantizaciones aunque el bundle sea teóricamente agnóstico.

## Enlaces
- Hugging Face del bundle: https://huggingface.co/Code0000/qwen4-35b-a3b-ocast-v4
- Modelo base: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Repositorio RadianceOpenCast: https://github.com/Code000-211/RadianceOpenCast
- Runtime Radiance: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
