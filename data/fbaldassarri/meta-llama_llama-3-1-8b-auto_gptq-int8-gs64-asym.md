# fbaldassarri/meta-llama_Llama-3.1-8B-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo Llama 3.1 8B de Meta, publicada por el usuario fbaldassarri. Se trata de un artefacto derivado que aplica cuantización de solo pesos (weight-only quantization, WoQ) mediante el algoritmo GPTQ implementado en Intel AutoRound v0.16.1, con precisión INT8, tamaño de grupo 64 y esquema asimétrico. El objetivo es reducir el espacio de almacenamiento y los requisitos de memoria del modelo original manteniendo una calidad de generación próxima al modelo en bfloat16, y está específicamente orientado a la inferencia sobre hardware Intel: CPU, iGPU Arc (a través de intel-extension-for-pytorch) y NPU AI Boost de la serie Core Ultra (mediante OpenVINO).

El modelo base es Llama 3.1 8B, un transformer causal decoder-only de Meta con 8.030 millones de parámetros nominales y una ventana de contexto de 128.000 tokens, entrenado sobre datos multilingües y con capacidades de tool calling y razonamiento. Al ser un modelo base (completion), no incorpora ajuste por instrucciones ni plantilla de chat: se le debe alimentar directamente con texto crudo. La cuantización preserva la arquitectura y el tokenizador del original, pero sustituye los pesos lineales por versiones INT8 con metadatos GPTQ.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización con 18 descargas y sin likes en el momento de la consulta, publicado en diciembre de 2026, lo que sugiere un uso experimental o de validación de pipelines de cuantización más que un despliegue en producción a gran escala. El interés principal reside en que documenta de forma reproducible el proceso de cuantización (receta, condiciones de ejecución y telemetría de pérdida por bloque) y en que apunta a un stack de inferencia Intel poco habitual en el ecosistema de Llama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Llama 3.1), pesos lineales cuantizados a INT8 con GPTQ (AutoRound) |
| Parámetros totales | 8.030 millones nominales en el modelo base; el safetensors del artefacto reporta 2.933.329.920 elementos (pesos cuantizados empaquetados) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantización | INT8, group size 64, asimétrico (sym=false), formato auto_gptq; dtype de carga bfloat16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con configuración GPTQ (auto_gptq), compatible con transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer denso decoder-only con atención por cabezas agrupadas (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). Meta lo entrenó sobre un corpus multilingüe de más de 15 billones de tokens (dato público del modelo original, no verificado en esta ficha), con fases de ajuste supervisado y optimización por preferencias para la variante instruct; esta versión concreta es la base, por lo que no incorpora RLHF ni DPO.

La innovación técnica de este artefacto no está en la arquitectura, sino en el proceso de cuantización. Intel AutoRound aplica una búsqueda de redondeo basada en SignSGD sobre los pesos para minimizar la pérdida de reconstrucción por bloque, con 128 muestras de calibración, 200 iteraciones, longitud de secuencia 512 y batch de 4, ejecutado en CPU con torch 2.15.0+cpu y transformers 4.55.3. La telemetría reportada por el autor muestra 32 bloques procesados, con un factor de mejora medio de 1,4× y máximo de 1,6× en el bloque 31, y una duración total de 34.292,8 segundos (unas 9,5 horas). Los valores de pérdida inicial y final se reportan como 0,00000 en la model card, lo que impide evaluar cuantitativamente la degradación introducida por la cuantización a partir de esos datos.

## Capacidades

- Generación de texto autoregresiva en modo completion, sin plantilla de chat ni instrucciones.
- Razonamiento general y respuesta a preguntas en los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th).
- Generación de código y matemáticas, heredada del modelo base Llama 3.1 8B.
- Soporte de tool calling y function calling en el modelo original; esta versión base no incluye el formato de plantilla necesario para explotarlo directamente.
- Capacidad de contexto largo (hasta 128.000 tokens), sujeta a la memoria disponible en el hardware de destino.
- No incluye visión, audio ni modo de razonamiento explícito (thinking mode).
- Inferencia optimizada para CPU Intel, iGPU Arc y NPU Core Ultra mediante intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Validación de pipelines de cuantización: sirve como artefacto de referencia para comprobar que una instalación de Intel AutoRound v0.16.1 reproduce exactamente los mismos pesos y telemetría, útil en equipos que mantienen cadenas de compresión de modelos.
- Inferencia en CPU Intel sin GPU dedicada: al ser INT8 con group size 64, reduce el footprint de memoria frente a bfloat16 y permite ejecutar generación de texto en servidores con CPU Xeon o Core de gama alta usando intel-extension-for-pytorch.
- Despliegue en equipos con NPU AI Boost (Core Ultra): la model card indica compatibilidad vía OpenVINO, lo que habilita asistentes locales de texto en portátiles sin consumo de GPU.
- Prototipado de completado de texto en entornos de investigación: al ser un modelo base, es adecuado para experimentos de continuación de texto, análisis de perplejidad y evaluación de calidad tras cuantización.
- Generación de código en local para entornos con requisitos de privacidad: el modelo hereda la capacidad de código de Llama 3.1 8B y puede ejecutarse en estaciones de trabajo Intel sin enviar datos a la nube.
- Evaluación comparativa de esquemas de cuantización: útil para contrastar INT8 gs64 asimétrico frente a otras variantes (INT4, simétricas, GPTQ vs. AWQ) sobre el mismo modelo base en tareas de generación y perplejidad.
- Fine-tuning ligero sobre el artefacto cuantizado: aunque no es el flujo recomendado, permite experimentar con adaptadores sobre pesos INT8 en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye telemetría interna de pérdida de reconstrucción por bloque durante la cuantización, con valores reportados como 0,00000 que no permiten extraer conclusiones cuantitativas sobre la degradación de calidad.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 11,5 GB en disco; en inferencia INT8 el modelo requiere aproximadamente 8-9 GB de memoria para pesos, más overhead de activaciones y caché KV según la longitud de contexto.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD en la model card; el artefacto está orientado a CPU Intel, iGPU Arc (por ejemplo Core Ultra 185H) y NPU AI Boost de la serie Core Ultra.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que el backend soporte GPTQ INT8; no obstante, el soporte oficial declarado es para hardware Intel.
- Opciones de despliegue: transformers con auto_gptq, intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU), y text-generation-inference según los tags del repositorio. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card no reporta métricas de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Llama 3.1 8B INT8 GPTQ) | 8.030 M (2.933 M elementos en safetensors) | 128.000 | INT8 gs64 asimétrico | llama3.1 | Hugging Face, 18 descargas |
| meta-llama/Llama-3.1-8B (original) | 8.030 M | 128.000 | bfloat16 | llama3.1 | Hugging Face, ampliamente adoptado |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | bfloat16 | llama3.1 | Hugging Face, con plantilla de chat |
| Otras cuantizaciones INT8/INT4 de Llama 3.1 8B (GPTQ, AWQ) | 8.030 M | 128.000 | INT4/INT8 | llama3.1 | Múltiples repositorios comunitarios |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones con formato de chat; requiere prompts de completion en texto crudo.
- La cuantización INT8 introduce una degradación de calidad no cuantificada en la información disponible; los valores de pérdida reportados como 0,00000 impiden estimar el impacto real.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Llama 3.1, no evaluados en esta ficha.
- Riesgo de alucinación: presente como en cualquier modelo generativo de 8B; no se han publicado evaluaciones específicas para esta versión cuantizada.
- Limitaciones de idioma: los ocho idiomas declarados no implican calidad uniforme; el rendimiento en hindi, tailandés o español puede ser inferior al inglés.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso comercial, atribución y restricciones para empresas con más de 700 millones de usuarios mensuales; debe revisarse antes de un despliegue en producción.
- Compatibilidad de hardware limitada: el artefacto está pensado para el stack Intel (intel-extension-for-pytorch, OpenVINO); su uso en GPU NVIDIA/AMD no está documentado por el autor.
- Repositorio de bajo uso (18 descargas, 0 likes) y publicado en diciembre de 2026: no hay evidencia de validación comunitaria ni de mantenimiento a largo plazo.
- El enlace de receta de replicación apunta a un dominio no estándar (git.epicdynamic.com), lo que conviene verificar antes de ejecutar scripts de instalación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/meta-llama_Llama-3.1-8B-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- Receta de replicación (auto-round-pipeline): https://git.epicdynamic.com/auto-round-pipeline
