# bahattinyunus/kam-edge-moe-b158

## Resumen

KAM-Edge-MoE-v2 es un modelo experimental de generación de texto publicado por Bahattin Yunus Çetin (usuario `bahattinyunus`) bajo licencia Apache 2.0. Se presenta como un "motor cognitivo autónomo soberano" que combina una arquitectura híbrida poco convencional: capas Conv1D con atención de ventana deslizante (SWA), un módulo Liquid-SSM integrado con Runge-Kutta de cuarto orden (RK4) y una mezcla de 8 expertos dispersos. El modelo se empaqueta en formato GGUF y se distribuye para su ejecución con Ollama, con un enfoque explícito en despliegue local y air-gapped.

La propuesta técnica central es la cuantización ternaria BitNet b1.58, que restringe los pesos a los valores {-1, 0, +1}. Según la model card, el resultado son 848 parámetros ternarios con una compresión declarada de 10,13x. Esta cifra es notablemente baja para un modelo de lenguaje funcional y no se acompaña de especificaciones verificables sobre el número real de parámetros, el volumen de datos de entrenamiento o el tokenizador. El repositorio de Hugging Face aparece con un tamaño de 0,0 GB y cero descargas en el momento de la consulta.

El modelo se integra en un ecosistema más amplio denominado KAM Sovereign OS v4.0, que incluye otros modelos GGUF (basados en Qwen3 8B, Qwen 2.5 7B, DeepSeek-R1 7B y variantes de 1,5B) y un agente autónomo con herramientas de sistema. La relevancia actual del proyecto reside en su exploración de arquitecturas híbridas SSM-transformer y cuantización ternaria para edge AI, aunque la falta de documentación técnica verificable limita seriamente su evaluación rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Conv1D + SWA (sliding window attention) + Liquid-SSM con integrador RK4 + MoE de 8 expertos |
| Parámetros totales | 848 parámetros ternarios (según model card; no verificable) |
| Parámetros activos | No disponible (MoE de 8 expertos, sin especificar top-k) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria BitNet b1.58 ({-1, 0, +1}); formato GGUF |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para Ollama y llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada combina tres componentes: capas convolucionales 1D, atención de ventana deslizante y un módulo Liquid-SSM (red neuronal líquida con estado) resuelto mediante el integrador numérico Runge-Kutta de cuarto orden. Sobre esta base se superpone una mezcla de expertos con 8 expertos dispersos. La cuantización ternaria BitNet b1.58 implica que las multiplicaciones matriciales se reducen a sumas y restas de pesos en {-1, 0, +1}, lo que en teoría permite inferencia muy eficiente en CPU y hardware de bajo consumo.

No se proporcionan datos sobre el corpus de entrenamiento: se desconoce el número de tokens, la composición del dataset, si hubo fases de RLHF, DPO o ajuste supervisado, ni el tokenizador empleado. Tampoco se documenta el proceso de destilación o conversión a GGUF. La model card menciona conceptos como "principio de energía libre de Friston" y "active inference" como marco teórico, pero no describe cómo se implementan en el entrenamiento ni en la función de pérdida. La afirmación de 848 parámetros totales resulta incompatible con un modelo de lenguaje capaz de generar texto coherente, por lo que probablemente se refiera a un recuento parcial, a un subcomponente o a una unidad distinta (por ejemplo, miles de parámetros); no es posible determinarlo con la información disponible.

## Capacidades

- Generación de texto en turco e inglés, según los idiomas declarados en la model card.
- Razonamiento de múltiples pasos y uso de herramientas a través del agente ReAct + CodeAct del ecosistema KAM (40+ herramientas de Win32, PowerShell, Python, web y archivos), aunque esta capacidad pertenece al sistema agente y no necesariamente al modelo en sí.
- Análisis visual multimodal, declarado como parte del stack KAM; no se especifica si el modelo GGUF incorpora un codificador visual propio.
- Soporte de plugins de carga en caliente (`plugins/*.py`) en el runtime del ecosistema.
- Perfiles de persona dinámicos (`sovereign`, `engineer`, `secops`, `minimal`) gestionados por el sistema, no por el modelo.
- Memoria episódica de largo plazo y motor de recuperación BM25/TF-IDF, implementados a nivel de aplicación.
- No se documenta soporte nativo de function calling, modo thinking ni decodificación especulativa en la model card.

## Casos de uso

- Inferencia en dispositivos edge con recursos muy limitados: la cuantización ternaria BitNet b1.58 y el formato GGUF permiten, en teoría, ejecutar el modelo en CPU sin GPU dedicada, lo que encaja en escenarios de IoT o sistemas embebidos con restricciones de memoria.
- Despliegue air-gapped en entornos de defensa o seguridad: el ecosistema KAM se presenta como 100% local y sin envío de datos a la nube, adecuado para organizaciones que no pueden externalizar inferencia.
- Prototipado de agentes autónomos locales: el modelo puede servir como núcleo de un agente ReAct + CodeAct que ejecute tareas de automatización en Windows mediante PowerShell y Python, aunque la madurez del stack es incierta.
- Experimentación académica con arquitecturas híbridas SSM-transformer: investigadores interesados en Liquid-SSM con RK4 y MoE ternaria pueden usar el modelo como banco de pruebas reproducible.
- Generación de texto bilingüe turco-inglés en aplicaciones de asistencia local: para tareas de resumen o respuesta conversacional en turco donde no se requiera alta calidad.
- Evaluación de cuantización ternaria en pipelines de llama.cpp/Ollama: útil para medir el impacto real de BitNet b1.58 en latencia y perplejidad frente a cuantizaciones Q4_K_M o Q8_0.
- Educación y demostraciones de "soberanía digital": el discurso del proyecto (sin telemetría, sin nube) puede ilustrar debates sobre IA local frente a IA como servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, perplejidad ni comparaciones cuantitativas con otros modelos. Las únicas cifras declaradas son de infraestructura (latencia de hooks eBPF < 12 μs, parcheo JIT en 41,2 ms, radar EW a 17,4 GHz), no de calidad del modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio aparece con 0,0 GB, lo que impide calcular el tamaño real de los pesos. Un modelo de 848 parámetros ternarios ocuparía del orden de bytes, pero un modelo de lenguaje funcional en GGUF ternario requeriría típicamente entre 0,3 y 1 GB para la variante más pequeña del ecosistema (kam:1.5b, 986 MB).
- GPU recomendadas: no disponible. Por el diseño edge, se orienta a CPU y GPUs integradas; no se documentan requisitos de A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: probable en cualquier GPU con más de 2 GB de VRAM si el modelo real ronda los 1-2B parámetros, pero no confirmado.
- Opciones de despliegue: Ollama (`ollama run hf.co/bahattinyunus/kam-edge-moe-b158`), llama.cpp por el formato GGUF, y el stack propio KAM (web_ui.py, desktop_ui.py con PyQt6).
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAM-Edge-MoE-b158 | 848 (ternarios, según card) | No disponible | BitNet b1.58 / GGUF | Apache 2.0 | Hugging Face, Ollama |
| Microsoft BitNet b1.58 2B4T | 2B | 4.096 tokens | Ternaria 1.58-bit | MIT | Hugging Face, llama.cpp |
| Qwen 2.5 1.5B | 1,5B | 32.768 tokens | GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face, Ollama |
| SmolLM2 1.7B | 1,7B | 8.192 tokens | GGUF, AWQ | Apache 2.0 | Hugging Face, Ollama |

La comparación directa es difícil porque KAM-Edge-MoE no publica métricas ni tamaño real de pesos. Frente a BitNet b1.58 2B4T de Microsoft, el referente canónico de cuantización ternaria, KAM carece de paper, evaluación y tokenizador documentados. Frente a modelos densos pequeños como Qwen 2.5 1.5B o SmolLM2 1.7B, la propuesta de KAM es arquitectónicamente más exótica pero sin evidencia de calidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay forma de verificar la calidad de generación, el razonamiento ni el soporte bilingüe real.
- Inconsistencia en el recuento de parámetros: "848 parámetros" no es plausible para un modelo de lenguaje; podría tratarse de un error de unidades o de un subcomponente.
- Repositorio vacío o casi vacío: tamaño de 0,0 GB y cero descargas sugieren que los pesos pueden no estar subidos o que el modelo no ha sido validado por terceros.
- Documentación mezclada con marketing: la model card combina especificaciones técnicas con afirmaciones sobre radar EW, misiles HJI 9G y criptografía PQC que no guardan relación con un modelo de texto y dificultan distinguir lo real de lo aspiracional.
- Riesgo elevado de alucinación y de comportamiento impredecible en producción, dado que no hay evaluación publicada.
- Idiomas limitados a turco e inglés; no se declara soporte de castellano.
- Licencia Apache 2.0 permite uso comercial, pero la falta de pesos verificables hace arriesgado desplegarlo en producción.
- Sin información sobre sesgos, filtrado de seguridad, tokenizador ni política de datos de entrenamiento.
- El ecosistema KAM incluye funcionalidades de "defensa autónoma" y "guerra electrónica" que, si se interpretan literalmente, plantean cuestiones éticas y de exportación; conviene tratarlas como retórica del proyecto hasta que exista documentación técnica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor en GitHub: https://github.com/bahattinyunus
- Modelo relacionado kam:apex (Qwen3 8B): https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Modelo relacionado kam:7b (Qwen 2.5 7B): https://huggingface.co/bahattinyunus/kam-7b-gguf
- Modelo relacionado kam:r1 (DeepSeek-R1 7B): https://huggingface.co/bahattinyunus/kam-r1-gguf
- Modelo relacionado kam:coder: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Modelo relacionado kam:r1-nano: https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Modelo relacionado kam:coder-nano: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Modelo relacionado kam:1.5b: https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
