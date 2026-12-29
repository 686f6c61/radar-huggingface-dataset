# index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3

## Resumen

Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3 es un checkpoint de investigacion de tipo instruct, obtenido por ajuste fino supervisado (SFT) completo sobre el modelo Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, que a su vez deriva de Meta Llama 3 8B. Lo publica el usuario de Hugging Face index0079 (la model card atribuye la autoria a Yuchen Li) y su proposito declarado es el alineamiento en seguridad mediante un proceso iterativo de generacion y filtrado de respuestas antes de cada ronda de entrenamiento.

El modelo emplea la arquitectura transformer densa de Llama 3 con 8.030.261.248 parametros, pesos en BF16 y una ventana de contexto de 8.192 tokens heredada de Llama 3 8B. La innovacion metodologica no esta en la arquitectura, sino en el bucle de datos: en cada epoca se regeneran respuestas con el checkpoint anterior, se generan cinco candidatos por peticion y se filtran con comprobaciones automaticas antes de reentrenar; la tercera epoca utilizo 19.316 slots de entrenamiento con 19.153 peticiones unicas.

Es relevante ahora como caso reproducible de SFT iterativo con filtrado automatico aplicado a prompts del dataset ThinkSafe, util para investigar alineamiento de seguridad, pero es un artefacto de investigacion con cero descargas y sin evaluaciones publicadas, por lo que no debe tratarse como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only de la familia Llama 3 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Llama 3 8B; no se detalla en la model card) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (no se declara lista de idiomas en los metadatos) |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura de Llama 3 8B: transformer denso decoder-only con normalizacion RMSNorm, activaciones SwiGLU y atencion con RoPE, sin cambios estructurales respecto al modelo base. Se ha ajustado el 100 % de los parametros (full fine-tuning) en BF16, partiendo de Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 y entrenando sobre prompts extraidos del dataset ThinkSafe (Sangsang/ThinkSafe).

El procedimiento de datos es iterativo: tras compartir una primera epoca, en cada epoca posterior las respuestas se regeneran con el checkpoint anterior. Para cada peticion se generan cinco candidatos y se seleccionan los que superan comprobaciones automaticas; la distribucion retenida de prompts puede diferir de la original del dataset. La tercera epoca empleo 19.316 slots de entrenamiento, con 19.153 peticiones unicas y 163 reemplazos dentro de estrato, y el entrenamiento completo termino en el paso de optimizador 3.624. Hiperparametros declarados: AdamW, tasa de aprendizaje maxima 1e-5, plan de decaimiento coseno a tres epocas, tamano de lote 16 y semilla 42. Cada respuesta, incluido su token de fin de turno, aporta una unica perdida media con igual peso. No se menciona uso de RLHF ni DPO, solo SFT.

## Capacidades

- Generacion de texto conversacional multi-turno siguiendo la plantilla de chat del tokenizador, deteniendose en el token de fin de turno o de fin de texto.
- Participacion en un pipeline iterativo de generacion y filtrado automatico, que es la base metodologica del checkpoint (cinco candidatos por peticion).
- Orientacion declarada al alineamiento en seguridad: reduccion de respuestas no seguras segun los criterios automaticos del dataset ThinkSafe.
- Capacidades heredadas de Llama 3 8B en razonamiento, redaccion y codigo, no evaluadas de forma especifica en esta publicacion.
- Tool calling y function calling: no documentados en la model card.
- Modo de pensamiento explicito (thinking): no documentado.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Cobertura multilingue: no declarada; no se dispone de evaluaciones por idioma.

## Casos de uso

- Investigacion en alineamiento de seguridad: reproducir el bucle de regeneracion, filtrado y reentrenamiento con nuevos datasets y medir como evoluciona la tasa de respuestas seguras entre epocas, aprovechando que el articulo documenta paso a paso hiperparametros y tamano de los datos filtrados.
- Linea base experimental de SFT completo: servir como referencia de lo que consigue un ajuste fino denso a 1e-5 de tasa maxima sobre un modelo Magpie, para compararlo con alternativas como LoRA o DPO.
- Generacion de datos sinteticos de entrenamiento: su uso de cinco candidatos por peticion lo hace adecuado para producir conjuntos de respuestas filtradas que luego se reutilicen en otros modelos mas pequenos.
- Evaluacion de robustez ante cuantizacion: la model card indica explicitamente que debe reevaluarse tras cuantizar, por lo que es un caso habitual montar comparativas BF16 frente a INT8/INT4 antes de desplegarlo.
- Estudio de comportamiento de rechazo: el autor advierte de que puede rechazar peticiones benignas, lo que convierte la medicion de falsos positivos de rechazo en un experimento concreto.
- Prototipado interno de chatbots sobre plantilla de chat Llama 3 en entornos de investigacion sin exposicion a usuarios finales, con el modelo cargado en BF16 via transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,1 GB solo de pesos (el repositorio ocupa 16,1 GB), mas cache KV y activaciones, lo que situa el requisito practico en torno a 18-20 GB para contextos cortos y por encima de 20 GB con 8.192 tokens de contexto.
- Con cuantizacion a 8 bits el peso baja a unos 8 GB y a 4 bits a unos 4-5 GB, pero no se publican variantes GGUF ni AWQ/GPTQ; habria que generarlas.
- GPU recomendadas: A100 40/80 GB, H100 o A10G para BF16; en consumer, una RTX 4090 (24 GB) permite BF16 con margen para contexto moderado. En GPUs de 12-16 GB solo cabria con cuantizacion.
- Opciones de despliegue: transformers (metodo indicado por el autor), vLLM y TGI (los tags incluyen text-generation-inference y endpoints_compatible) y llama.cpp u Ollama solo tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3 | 8,03 B | 8.192 tokens | No disponible | llama3 | Publicado en HF, 0 descargas, 0 likes |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8 B | 8.192 tokens | No disponible en esta ficha | llama3 | Modelo base publico en HF |
| Meta Llama 3 8B Instruct | 8,03 B | 8.192 tokens | No disponible en esta ficha | llama3 | Publico en HF, ampliamente desplegado |
| ThinkSafe (dataset) | No aplica | No aplica | No aplica | No disponible | Dataset publico en HF (Sangsang/ThinkSafe) |

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica que puede producir respuestas inseguras o incorrectas y rechazar peticiones benignas.
- Riesgo de alucinacion tipico de la familia Llama 3 8B; no se han publicado evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos; al entrenarse sobre un dataset filtrado, la distribucion de prompts retenidos puede diferir de la original, lo que puede introducir sesgo de seleccion.
- Requiere reevaluacion obligatoria despues de cuantizar o de entrenamiento adicional antes de cualquier uso real.
- La licencia Meta Llama 3 Community License impone atribucion ("Built with Meta Llama 3"), aceptacion de la AUP y restricciones en el uso comercial a gran escala; hay que revisar LICENSE, Notice.txt y USE_POLICY.md del repositorio.
- Los datos de entrenamiento, las salidas de evaluacion y los estados del optimizador no se publican, lo que limita la reproducibilidad completa.
- No hay datos sobre idiomas soportados ni evaluaciones por tarea; el contexto de 8.192 tokens es inferior al de modelos posteriores de 128K.
- El repositorio tiene 0 descargas y 0 likes y se creo en 2026-12-29, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Revision concreta del modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe
- Licencia Llama 3: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3/blob/main/Notice.txt
- Politica de uso aceptable: https://huggingface.co/index0079/Llama-3-8B-Magpie-ThinkSafe-Iterative-SFT-Epoch3/blob/main/USE_POLICY.md
