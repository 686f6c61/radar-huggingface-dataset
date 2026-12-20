# midorin-Linux/KototokLM-2-890M-Base

## Resumen

KototokLM-2-890M-Base es un modelo de lenguaje de tipo base (sin ajuste por instrucciones) desarrollado por el usuario midorin-Linux, orientado principalmente al japones y con soporte secundario de ingles y chino. Se construye aplicando Depth Up-Scaling (DUS) sobre KototokLM-2-580M-Base: se toma un checkpoint intermedio de 24 capas y se duplica la pila de capas para obtener 48 capas, alcanzando 891 millones de parametros. Sobre esa estructura se realiza un preentrenamiento adicional con aproximadamente 12.000 millones de tokens de datos publicos con predominio del japones.

El modelo emplea una arquitectura compatible con Qwen3 (`Qwen3ForCausalLM`), con 48 capas, 16 cabezas de atencion, dimension de modelo 1024, GQA desactivado y una longitud maxima de contexto de 2048 tokens. Utiliza el tokenizador kototok (`kototok_global_264k`) con un vocabulario de 267.818 tokens, lo que explica que una parte muy significativa de los parametros (274,3M) corresponda a la matriz de embeddings, compartida con la capa de salida.

Su relevancia radica en dos aspectos: por un lado, es un ejemplo reproducible de DUS aplicado a un modelo pequeno en un idioma con recursos limitados como el japones; por otro, su licencia MIT y su reducido tamano lo hacen adecuado para experimentacion en GPU de consumo y para tareas de generacion de texto en japones sin requisitos de hardware elevados. No dispone de ajuste por instrucciones, por lo que su uso directo en chat o agentes requiere tecnicas de prompting o un post-entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compatible con Qwen3 (`Qwen3ForCausalLM`), 48 capas, 16 cabezas, head_dim 64, sin GQA |
| Parametros totales | 891,0M (274,3M en embeddings con pesos compartidos; 616,7M en el resto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Japones (principal), ingles, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only compatible con Qwen3, con 48 capas, dimension de modelo 1024, 16 cabezas de atencion con head_dim 64 y sin GQA, RoPE con theta 10.000, RMSNorm con Pre-Norm, QK-Norm, SwiGLU con dimension intermedia 2816 y sin sesgos. El vocabulario es de 267.818 tokens mediante el tokenizador kototok (`kototok_global_264k`), con la matriz de embeddings redondeada a 267.904 filas y compartida con la capa de salida. Los pesos se publican en BF16, convertidos desde FP32. El codigo de entrenamiento propio se ha adaptado a nombres de Qwen3 verificando la coincidencia de logits en FP32 antes y despues de la conversion.

El entrenamiento parte del checkpoint step 17.750 de KototokLM-2-580M-Base (9,31B tokens, antes de la fase de decaimiento de la tasa de aprendizaje). Se aplica DUS duplicando las 24 capas en el orden `[0..23, 0..23]` sin escalado de pesos ni eliminacion de capas, manteniendo embeddings y RMSNorm final y descartando el estado del optimizador. Tras el DUS la perdida de validacion sube a 3,320 y vuelve a 2,730 en los primeros 500 pasos. El preentrenamiento adicional usa 12,02B tokens de `midorin-Linux/kototoklm-cpt-12B` en un epoch, con tres fases: Stage 1 (2,0B tokens, reparacion de la union entre capas), Stage 2 (8,0B tokens, cuerpo principal con mas japones) y Stage 3 (2,0B tokens, datos de alta calidad para el decaimiento). La composicion combina web japonesa (fineweb-2-edu-japanese, FineWeb2-HQ), PDF japoneses (finepdfs-edu), Wikipedia japonesa, web inglesa (fineweb-edu, DCLM), codigo y matematicas. Se entrena con AdamW (beta1 0,9, beta2 0,95, weight decay 0,1), tasa maxima 5e-4 con schedule WSD (warmup 1.000 pasos, meseta y decaimiento lineal en los ultimos 3.818 pasos), z-loss 1e-4, grad clipping 1,0, batch de 524.288 tokens por paso (2048 x 256) durante 22.917 pasos, en precision mixta BF16. El hardware fue una NVIDIA RTX PRO 6000 Blackwell de 96 GB (pasos 0 a 19.000) y una A100 de 40 GB (pasos 19.000 a 22.917), con unas 94 horas totales.

## Capacidades

- Generacion de texto autoregresiva en japones, con soporte secundario de ingles y chino.
- Modelo base sin ajuste por instrucciones: no esta optimizado para seguir instrucciones complejas ni para conversacion multi-turno sin prompting adecuado.
- Capacidad de continuacion de texto y few-shot para tareas de clasificacion o respuesta corta (se recomienda decodificacion greedy en esos casos).
- No dispone de tool calling, function calling ni soporte nativo de agentes.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada a ja, en y zh, con predominio claro del japones en los datos de entrenamiento.

## Casos de uso

- Generacion de texto en japones para prototipos: el modelo puede continuar prompts en japones con 2048 tokens de contexto, util para experimentar con generacion creativa o completado de documentos en un entorno de recursos limitados.
- Clasificacion y respuesta corta mediante few-shot: con decodificacion greedy y ejemplos en el prompt, puede emplearse para tareas de clasificacion de texto japones o respuesta a preguntas simples, aprovechando su capacidad demostrada en JCommonsenseQA.
- Investigacion sobre Depth Up-Scaling: al ser un caso reproducible con codigo publico y dataset documentado, sirve como referencia para estudiar el efecto de duplicar capas en modelos pequenos y el coste de reparacion de la union entre capas.
- Fine-tuning posterior para tareas especificas: al ser un modelo base con licencia MIT y 891M de parametros, es adecuado como punto de partida para ajuste supervisado en tareas japonesas concretas (resumen, extraccion, generacion de dialogos) en una sola GPU.
- Generacion de datos sinteticos en japones: puede utilizarse para producir texto de entrenamiento o aumentacion de datos en japones en pipelines de bajo coste.
- Evaluacion comparativa de tokenizadores: el uso del tokenizador kototok con vocabulario de 267.818 tokens lo hace interesante para estudiar el impacto del tokenizador en modelos pequenos y en idiomas no ingleses.
- Despliegue en entornos con GPU de consumo: su tamano permite inferencia en GPUs consumer con cuantizacion, adecuado para demos locales de generacion de texto en japones.

## Benchmarks y rendimiento

| Metrica | KototokLM-2-580M-Base | KototokLM-2-890M-Base |
|---|---|---|
| Perdida de validacion (mismo conjunto de evaluacion) | 2,536 | 2,393 |
| JCommonsenseQA acc_norm | 0,591 | 0,668 |
| JCommonsenseQA acc_sum | 0,626 | 0,699 |

Datos adicionales de calidad de generacion (320 generaciones, 20 prompts x 16):

| Configuracion | Salidas con repeticion notable | Salidas terminadas con EOS en 300 tokens |
|---|---|---|
| temperature 0,8 sin penalizacion | 155 / 320 (48%) | 37 / 320 |
| Configuracion recomendada (temperature 0,6, top_p 0,95, top_k 50, presence penalty 2,0) | 6 / 320 (2%) | 127 / 320 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV para 2048 tokens; en cuantizacion de 8 bits puede rondar 1 GB y en 4 bits por debajo de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en BF16 es suficiente; el modelo se entreno en RTX PRO 6000 Blackwell de 96 GB y A100 de 40 GB, pero para inferencia son innecesarias.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares con 8 GB o mas en BF16; en GPUs con menos VRAM requerira cuantizacion.
- Opciones de despliegue: transformers (verificado en versiones 4.57 y 5.27), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; no se documenta soporte explicito de llama.cpp, Ollama o vLLM, aunque al ser compatible con Qwen3 podria convertirse a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| KototokLM-2-890M-Base | 891M | 2048 | MIT | ja, en, zh | Modelo base, DUS desde 580M |
| KototokLM-2-580M-Base | 583M | no disponible | no disponible en la informacion | ja, en, zh | Modelo base original, 24 capas |
| Qwen3 (familia) | no disponible | no disponible | no disponible en la informacion | multilingue | Arquitectura compatible; el modelo usa `Qwen3ForCausalLM` |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y no es adecuado para uso directo en chat o agentes sin post-entrenamiento.
- Riesgo de alucinacion: el autor indica explicitamente que la configuracion recomendada no reduce los errores factuales.
- Longitud de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas: predominio del japones; el soporte de ingles y chino es secundario y puede ser debil.
- Repeticiones en generacion: con temperature 0,8 y sin penalizacion, el 48% de las salidas muestran repeticiones notables; se recomienda usar presence penalty en lugar de repetition_penalty, ya que los logits tienen valores absolutos pequenos y repetition_penalty apenas tiene efecto.
- Licencia MIT: permite uso comercial, pero al ser un modelo base los resultados en produccion dependen del ajuste posterior.
- El tokenizador tiene un vocabulario muy grande (267.818 tokens), lo que infla la matriz de embeddings (274,3M de parametros) y reduce la eficiencia efectiva por parametro.
- No se documentan cuantizaciones oficiales ni soporte verificado en motores de inferencia distintos de transformers y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midorin-Linux/KototokLM-2-890M-Base
- Modelo base: https://huggingface.co/midorin-Linux/KototokLM-2-580M-Base
- Dataset de preentrenamiento continuado: https://huggingface.co/datasets/midorin-Linux/kototoklm-cpt-12B
- Codigo de entrenamiento: https://github.com/midorin-Linux/KototokLM-2-890M
- Tokenizador kototok: https://github.com/sahenjp/kototok
- Base del codigo de entrenamiento (build-nanogpt): https://github.com/karpathy/build-nanogpt
