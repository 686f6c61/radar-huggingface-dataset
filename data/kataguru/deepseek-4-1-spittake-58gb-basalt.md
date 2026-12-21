# kataguru/Deepseek-4.1-SpitTake-58Gb.basalt

## Resumen

Deepseek-4.1-SpitTake-58Gb.basalt es una compresión derivada del modelo oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kataguru bajo el identificador kataguru/Deepseek-4.1-SpitTake-58Gb.basalt. No se trata de un ajuste fino: la model card describe el proceso como "0-SGD" (sin entrenamiento), obtenido únicamente a partir de los pesos oficiales mediante una técnica propia denominada Kide V2.1, que combina anchura variable por experto, enrutamiento dinámico con presupuesto de neuronas y cuantización mixta IQ3_XXS/IQ2_XXS sobre una arquitectura MoE.

El objetivo declarado es ejecutar el modelo base en hardware de estación de trabajo con una GPU consumer de 16 GB (RTX 50xx) más 64-96 GB de RAM, reduciendo los expertos enrutados de 269,1 GiB a 57,99 GiB (-78,5 %) sin eliminar expertos (384/384 activos por capa) y sin cuantización de 1 bit. La model card reporta 86,87 % en GPQA Diamond, 96,0 % en MBPP y 93,25 % en GSM8K, además de soporte multimodal de visión, contexto elástico FP8 MLA de 256k-1M y un runtime propio (Basalt) con mecanismos anti-bucle.

La relevancia es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base referenciado no es verificable de forma independiente en la información disponible. Debe tratarse como una publicación experimental de un autor individual, no como un lanzamiento oficial de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de anchura variable por experto (variable-width), precisión mixta y enrutamiento dinámico; derivada de DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible (el repo ocupa 283,3 GB; pesos activos combinados citados: 68,3 GiB) |
| Parametros activos | no disponible (presupuesto de neuronas cum_n_ff = 13.824, theta = 0,40; k dinámico de 6 a 12 expertos por token) |
| Longitud de contexto | 256k-1M elástico (contexto FP8 MLA); 64k-256k con ~70 GiB combinados de VRAM + RAM libre |
| Tipos de cuantizacion | IQ3_XXS (3,06 bpw) e IQ2_XXS (2,06 bpw, mxfp4_zsign); 0 % IQ1_M; Engram en FP8 sin pérdida |
| Idiomas soportados | en, fi |
| Licencia | MIT |
| Formato de pesos | basalt (librería basalt); no se indica disponibilidad en GGUF ni safetensors |

Datos adicionales de la model card: 384 expertos por capa y 40 capas (15.360 expertos en total), anchura media avg_ff = 930,7 con rango w en [256..2.304], y 57,99 GiB en expertos enrutados.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con mezcla de precisión. Sobre el modelo base se aplica la técnica Kide V2.1, descrita en cinco componentes: (1) anchura de neuronas variable por experto, asignando a cada uno de los 15.360 expertos una anchura propia entre 256 y 2.304 neuronas según saliencia de activación por Hessiano, con los 32 expertos más usados por capa (46,1 % del tráfico de enrutamiento) a anchura completa 2.304 en IQ3_XXS y el resto en IQ2_XXS con relleno de ceros exacto; (2) enrutamiento dinámico con presupuesto de anchura, reclutando entre 6 y 12 expertos por token hasta alcanzar el presupuesto cum_n_ff = 13.824; (3) correcciones sin entrenamiento (media cero mxfp4_zsign y calibración lm_head × gamma para evitar contaminación con caracteres CJK); (4) memoria Engram FP8 sin pérdida transmitida desde NVMe mediante O_DIRECT, sin ocupar RAM ni VRAM; y (5) un runtime Basalt con cuatro capas anti-bucle (StagnationRamp v2, cierre de etiquetas think en límites de frase, SafetyValve-12 y reinicio de historial de penalizaciones).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el autor declara explícitamente cero entrenamiento (0-SGD). La model card menciona decodificación especulativa DSpark y un binario de runtime específico para sm120 (Blackwell). Se citan dos artículos en Zenodo (Parte I y Parte II) como respaldo metodológico.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) según la model card.
- Generación de código: la model card reporta 96,0 % en MBPP y etiqueta el modelo con "coding".
- Matemáticas: 93,25 % en GSM8K según la model card.
- Visión y multimodalidad: pipeline image-text-to-text, con etiqueta "vision".
- Contexto largo: ventana elástica de 256k-1M en FP8 MLA.
- Multilingüe limitado a inglés y finés (en, fi).
- Compatibilidad con GPU Blackwell (sm120) mediante el runtime incluido.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en inglés o finés sobre una estación con GPU de 16 GB y 64-96 GB de RAM, evitando costes de API; es adecuado por su rendimiento declarado en MBPP y su etiqueta "coding".
- Razonamiento matemático en local: para resolución de problemas de varios pasos con modo de pensamiento, aprovechando el 93,25 % declarado en GSM8K, aunque el runtime anti-bucle resulta relevante para evitar sobrepensamiento.
- Procesamiento de documentos extensos: con contexto de 256k-1M, se pueden ingerir manuales, informes o bases de código completas en una sola pasada, siempre que se disponga de memoria suficiente para el contexto elegido.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite describir, clasificar o extraer información de imágenes en flujos locales de documentación técnica.
- Atención al cliente en finés e inglés: conversaciones multi-turno con contexto largo, aunque el soporte multilingüe se limita a esos dos idiomas y no hay datos de calidad conversacional.
- Evaluación de técnicas de compresión MoE: investigadores pueden reproducir el protocolo descrito (comparativa emparejada n = 198 en GPQA Diamond) para validar anchura variable frente a cuantización uniforme.
- Despliegue aislado sin red: al ejecutarse con pesos locales y runtime propio, encaja en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

Resultados declarados en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 86,87 % | Comparativa emparejada n = 198 frente a IQ3_XXS uniforme a 58 GiB: 79,29 % (+7,58 pp, McNemar p = 0,00813) |
| MBPP | 96,0 % | Declarado en la model card |
| GSM8K | 93,25 % | Declarado en la model card |
| Euro-120 (CJK bleed) | 0/120 | Calibración lm_head × gamma |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación con el modelo base oficial en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada: 68,3 GiB de pesos activos combinados; la model card indica ~70 GiB entre VRAM y RAM libre para contexto de 64k-256k, con 57,99 GiB de expertos repartidos entre VRAM y RAM del sistema y 7,94 GiB de tronco denso en la GPU principal.
- GPU recomendadas: RTX 50xx de 16 GB (Blackwell, sm120) como GPU principal según el autor; no se mencionan A100 ni H100.
- Cabe en GPU consumer: sí, según el autor, con 1× RTX 50xx de 16 GB más 64-96 GB de RAM del sistema; no cabe íntegramente en una GPU consumer.
- Almacenamiento: el repo ocupa 283,3 GB; la memoria Engram FP8 (~189 GiB) se transmite desde NVMe mediante O_DIRECT, por lo que se requiere SSD NVMe con espacio libre suficiente.
- Opciones de despliegue: runtime Basalt propio (./runtime/basalt-linux-x86_64-sm120); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deepseek-4.1-SpitTake-58Gb.basalt | no disponible (68,3 GiB activos) | 256k-1M | GPQA 86,87 %, MBPP 96,0 %, GSM8K 93,25 % | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214 (base oficial) | no disponible | no disponible | no disponible | no disponible | Referenciado como base_model |
| Cuantización GGUF típica del base | no disponible | no disponible | no disponible | no disponible | La model card cifra estas cuantizaciones en ~135-145 GiB |

La model card menciona además una comparativa interna frente a una variante IQ3_XXS uniforme a 58 GiB (79,29 % en GPQA Diamond). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Publicación de autor individual con 0 descargas y 0 likes; no hay validación independiente de los resultados declarados.
- El modelo base referenciado (deepseek-ai/DeepSeek-V4.1-Flash-1214) no es verificable en la información disponible; conviene confirmar su existencia y licencia antes de cualquier uso.
- La model card advierte de que 58 GiB es el límite inferior físico de la técnica: por debajo (48 GiB) se cruza un "acantilado" de conocimiento factual, según experimentos controlados del autor.
- Soporte lingüístico limitado a inglés y finés; no hay datos sobre otros idiomas.
- Riesgo de alucinación no cuantificado; la propia model card reconoce que los modelos de razonamiento cuantizados tienden a entrar en bucles, motivo del runtime anti-bucle incluido.
- Dependencia de un runtime propietario del autor (Basalt) y de un binario específico para sm120; no hay soporte documentado en ecosistemas estándar como llama.cpp o vLLM.
- Requisito de NVMe con ~189 GiB de Engram FP8 y repo de 283,3 GB, lo que limita el despliegue en equipos con almacenamiento reducido.
- Licencia MIT declarada, pero al derivar de un modelo base cuya licencia no se detalla, deben revisarse las condiciones del modelo original antes de uso comercial.
- No hay información sobre tool calling, agentes ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Deepseek-4.1-SpitTake-58Gb.basalt
- Artículo Zenodo Parte I: https://doi.org/10.5281/zenodo.25297127
- Artículo Zenodo Parte II: https://doi.org/10.5281/zenodo.25440775
- Modelo base referenciado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (no verificado en la información disponible)
