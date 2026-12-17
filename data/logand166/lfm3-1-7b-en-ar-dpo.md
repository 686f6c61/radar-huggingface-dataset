# logand166/LFM3-1.7B-EN-AR-DPO

## Resumen

LFM3-1.7B-EN-AR-DPO es un ajuste fino del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario logand166, orientado a traduccion bidireccional ingles-arabe. El modelo parte de la arquitectura Lfm3ForCausalLM de LiquidAI, con un vocabulario de 128k tokens y 1.7B parametros, y ha sido entrenado en dos fases: un ajuste supervisado (SFT) sobre el corpus Helsinki-NLP/opus-100 en ambos sentidos, seguido de una alineacion con DPO mediante LoRA (r=8) sobre las proyecciones de atencion q, k, v y o, con 1.000 pares de preferencia y 63 pasos, tras lo cual el adaptador se fusiono en los pesos base.

El resultado es un modelo ligero de traduccion conversacional que publica pesos en fp16 (3.5 GB en el repositorio) y una variante GGUF Q4_K_M de aproximadamente 1.1 GB, lo que permite ejecutarlo en hardware modesto, incluida una unica GPU T4 como la empleada durante el entrenamiento en Google Colab. Su relevancia actual radica en que demuestra un flujo completo de ajuste fino y alineacion con DPO sobre un modelo de 1.7B para una tarea concreta de traduccion, con un coste computacional muy bajo y una licencia derivada de LFM 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer causal, modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.7B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (repo principal); GGUF Q4_K_M (repo separado, ~1.1 GB) |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | lfm1.0 (other), derivada de LiquidAI/LFM3-1.7B |
| Formato de pesos | safetensors (Transformers, fp16, pesos fusionados sin adaptador); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Lfm3ForCausalLM de LiquidAI/LFM3-1.7B, un transformer causal con vocabulario de 128k tokens. Sobre esta base se aplico un ajuste supervisado (SFT) para instruccion en traduccion bidireccional usando el dataset Helsinki-NLP/opus-100 (par ar-en), con frases y parrafos en ambos sentidos. Posteriormente se realizo una alineacion con DPO mediante LoRA de rango 8 en las proyecciones q_proj, k_proj, v_proj y o_proj, en fp16, durante 63 pasos con 1.000 pares de preferencia. La perdida de DPO paso de 0.6817 a 0.6266, dato que el autor senala como senal de entrenamiento unicamente. Finalmente, el adaptador LoRA se fusiono en los pesos base, de modo que el repositorio contiene pesos completos sin necesidad de cargar un adaptador.

El entrenamiento se llevo a cabo en Google Colab con una unica GPU T4. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal especifica del ajuste; las capacidades tecnicas provienen del modelo base. El autor advierte que se requiere una version reciente de transformers compatible con Lfm3ForCausalLM.

## Capacidades

- Traduccion bidireccional ingles-arabe (EN -> AR y AR -> EN), con calidad asimetrica: EN -> AR es mas solida que AR -> EN.
- Traduccion de frases y parrafos, con coherencia gramatical en EN -> AR segun la evaluacion cualitativa del autor.
- Generacion de texto conversacional en el contexto de tareas de traduccion.
- Instrucciones en lenguaje natural indicando el idioma destino ("Translate to English: ...").
- El modelo puede emitir etiquetas think en la salida, que deben eliminarse antes de mostrar el resultado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica EN -> AR: el modelo puede traducir parrafos de documentacion o guias de usuario del ingles al arabe, aprovechando su calidad superior en esa direccion, con revision humana posterior para terminologia especializada.
- Localizacion de interfaces y cadenas de texto: para cadenas cortas y frases de UI, el modelo ofrece traduccion EN -> AR coherente y gramatical, adecuada como primer borrador en pipelines de localizacion.
- Atencion al cliente en arabe con entrada en ingles: en escenarios donde el cliente escribe en ingles y se requiere respuesta o resumen en arabe, el modelo puede servir como componente de traduccion dentro de un sistema mayor.
- Prototipado de sistemas de traduccion en hardware modesto: gracias a la variante GGUF Q4_K_M (~1.1 GB), puede desplegarse en equipos con GPU consumer o incluso CPU para pruebas y demos.
- Generacion de pares de entrenamiento sinteticos: el modelo puede producir traducciones EN -> AR que sirvan como datos adicionales para otros modelos o para aumentar un corpus de traduccion.
- Investigacion sobre alineacion DPO en modelos pequenos: el repositorio documenta el flujo SFT + LoRA DPO + merge, util como referencia reproducible para experimentos de ajuste fino con recursos limitados.
- Traduccion de correos o mensajes cortos AR -> EN: para frases simples, el modelo puede traducir del arabe al ingles, aunque con menor fiabilidad y riesgo de devolver la entrada sin traducir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se calcularon metricas automaticas (BLEU, chrF, COMET) y que la evaluacion fue cualitativa junto con el seguimiento de la perdida de DPO. No se reclaman numeros de benchmark; se recomienda validar con datos propios.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.4-4 GB solo para pesos (1.7B parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, alrededor de 4-6 GB segun longitud de contexto y batch.
- VRAM estimada con GGUF Q4_K_M (~1.1 GB): cabe en GPU consumer de gama media-baja y en CPU con llama.cpp.
- GPU recomendadas: el entrenamiento se realizo en una unica T4; para inferencia son suficientes T4, RTX 3060/4060 (8 GB o mas), RTX 4090, A100 o H100 si se requiere mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas en fp16, y en configuraciones menores con la cuantizacion Q4_K_M.
- Opciones de despliegue: Transformers (AutoModelForCausalLM con device_map="auto"), llama.cpp u Ollama mediante el GGUF Q4_K_M, y servidores compatibles con endpoints (el repo esta marcado como endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-EN-AR-DPO | 1.7B | no disponible | Traduccion EN-AR con SFT + DPO | lfm1.0 (other) | Hugging Face (repo principal y GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | Modelo generalista | lfm1.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-ar | no disponible | no disponible | Traduccion neuronal dedicada EN-AR | no disponible en la informacion | Hugging Face |
| Modelos de traduccion de 1-2B (p. ej. variantes NLLB) | no disponible | no disponible | Traduccion multilingue | no disponible en la informacion | Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los modelos listados se incluyen como referencia de categoria.

## Limitaciones y advertencias

- Calidad asimetrica: EN -> AR es claramente superior a AR -> EN, que en frases cortas y simples a veces devuelve la entrada sin traducir.
- Sensibilidad al enunciado del prompt, incluida confusion de direccion si no se especifica el idioma destino de forma explicita.
- Debilidad en parrafos largos y densos y en terminologia especializada.
- Pueden aparecer etiquetas think en la salida, que deben eliminarse antes de su uso.
- Hereda las limitaciones de un modelo base de 1.7B; no es adecuado para usos de alto riesgo sin revision humana.
- No se han publicado metricas automaticas de traduccion (BLEU, chrF, COMET); el rendimiento real no esta cuantificado.
- Restricciones de licencia: es un derivado de LiquidAI/LFM3-1.7B y se aplica la licencia upstream lfm1.0; los datos de entrenamiento estan sujetos a los terminos de Helsinki-NLP/opus-100. Conviene revisar ambas licencias antes de un uso comercial.
- Riesgo de alucinacion y de traducciones inexactas en contenido tecnico o especializado; se recomienda validacion humana en produccion.

## Enlaces

- Repositorio principal: https://huggingface.co/logand166/LFM3-1.7B-EN-AR-DPO
- Version GGUF Q4_K_M: https://huggingface.co/logand166/LFM3-1.7B-EN-AR-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
