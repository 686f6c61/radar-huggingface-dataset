# dokdo2013/Hana-0.2-500M-Base

## Resumen

Hana-0.2-500M-Base es un modelo de lenguaje denso de 499,19 millones de parametros (448,86M no-embedding, con 50,33M de embeddings atados) desarrollado por dokdo2013 / HanaLabs, orientado principalmente al coreano y con soporte secundario de ingles. Se trata de un checkpoint base (no instruido) obtenido mediante preentrenamiento continuado desde la rama `pre-cooldown` de 8,5B tokens de `Hana-0.1-500M-Base` hasta alcanzar 16,0B tokens totales mediante un calendario en dos fases: 5,0B tokens estables con contexto de 2.048 y 2,5B tokens de cooldown con contexto de 4.096, sin picos de norma.

La arquitectura es un decoder denso de 32 capas basado en `Qwen3ForCausalLM` (`trust_remote_code=False`), con `d_model=1024`, GQA de 16 cabezas de consulta y 4 de KV (`head_dim=64`), SwiGLU de 3.712, QK-RMSNorm, RoPE con `theta=500.000` y residual scaling CompleteP `1/32` plegado algebraicamente en las proyecciones. El tokenizador es un BPE a nivel de byte con vocabulario de 49.152 entradas, disenado con prioridad al coreano (3,993 bytes UTF-8 por token en Wikipedia coreana).

Su relevancia reside en dos aspectos: por un lado, es un modelo abierto (pesos Apache-2.0) de escala 500M optimizado para coreano, un nicho con pocas alternativas de este tamano; por otro, el informe tecnico documenta de forma inusual la brecha entre rendimiento en benchmarks y comportamiento real a escala 500M, incluyendo analisis de colapso de tareas (KoBEST-BoolQ colapsa a `"아니오"` en todos los modelos evaluados bajo normalizacion por longitud en bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso de 32 capas, `Qwen3ForCausalLM` (`trust_remote_code=False`), `d_model=1024`, GQA 16 query / 4 KV (`head_dim=64`), SwiGLU 3712, QK-RMSNorm, RoPE `theta=500.000`, CompleteP `1/32` residual scaling plegado en proyecciones |
| Parametros totales | 499,19M (448,86M no-embedding; 50,33M embeddings atados, 10,1%) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en el repositorio base; el autor publica una variante Instruct en GGUF (Ollama / llama.cpp) |
| Idiomas soportados | Coreano (prioritario) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (~998 MB, BF16) |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder denso de 32 capas con `d_model=1024`, atencion por grupos (GQA) con 16 cabezas de consulta y 4 de clave/valor de dimension 64, FFN SwiGLU de dimension intermedia 3.712, QK-RMSNorm y RoPE con `theta=500.000`. La innovacion estructural destacada es el uso de CompleteP con residual scaling `1/32` plegado algebraicamente en los pesos de proyeccion, lo que obliga a cargar el modelo en `bfloat16` o `float32` (nunca `float16`, ya que el plegado introduce perdida de precision en FP16).

El entrenamiento parte de la rama `pre-cooldown` de 8,5B tokens de `Hana-0.1-500M-Base` y aplica un calendario en dos fases hasta 16,0B tokens totales: una fase estable de +5,0B tokens con secuencia de 2.048 y una fase de cooldown de +2,5B tokens con secuencia de 4.096, sin picos de norma. La mezcla de datos de alto nivel es 40% coreano / 28% ingles / 17% codigo / 15% matematicas en la fase 1, y 42% coreano de alta calidad / 20% ingles de alta calidad / 15% codigo de alta calidad / 15% matematicas de alta calidad / 8% bridge en la fase 2. El tokenizador es un BPE a nivel de byte de 49.152 entradas con prioridad al coreano (3,993 bytes UTF-8 por token en Wikipedia coreana). No se documenta RLHF, DPO ni ajuste por instrucciones en este checkpoint base.

## Capacidades

- Generacion de texto autoregresiva (completion) en coreano e ingles; es un checkpoint base, no instruido.
- Modelado de lenguaje y puntuacion por verosimilitud zero-shot (util para evaluacion y ranking).
- Capacidad de codigo y matematicas a nivel basico, reflejada en las BPB de codigo y matematicas del informe tecnico.
- No incluye tool calling, function calling ni modo de razonamiento explicito (corresponden a la variante Instruct).
- No incluye vision, audio ni capacidades multimodales.
- Contexto efectivo de 4.096 tokens, apto para documentos cortos y conversaciones breves una vez ajustado.

## Casos de uso

- Punto de partida para ajuste fino en coreano: al ser un base checkpoint con licencia Apache-2.0 y 499M parametros, es adecuado como inicializacion para SFT o LoRA en tareas coreanas especificas (clasificacion, extraccion, resumen) con coste de entrenamiento bajo.
- Evaluacion de modelos en coreano: su tokenizador con 3,993 bytes UTF-8 por token en Wikipedia coreana lo hace util como referencia de BPB y perplejidad para comparar modelos coreanos de distinto tamano.
- Generacion de texto en dispositivos con recursos limitados: 499M parametros en BF16 (~1 GB) permiten inferencia en CPU o en GPU consumer de gama baja, util para prototipos de autocompletado o generacion de texto en coreano.
- Investigacion sobre escalado y mezcla de datos: el informe tecnico documenta el efecto de la fase de cooldown y de la mezcla KO/EN/Code/Math sobre BPB por dominio, lo que lo convierte en una referencia reproducible para estudios de preentrenamiento continuado.
- Base para destilacion o modelos especializados: por su tamano y licencia permisiva, puede servir como profesor o alumno en pipelines de destilacion para tareas coreanas.
- Integracion en pipelines de NLP coreano: como modelo de lenguaje base para scoring de candidatos, reranking por verosimilitud o generacion de borradores en aplicaciones de bajo coste.
- Demostracion educativa de arquitecturas Qwen3 a escala pequena: al usar `Qwen3ForCausalLM` sin `trust_remote_code`, es facil de inspeccionar y modificar en cursos y talleres.

## Benchmarks y rendimiento

Evaluacion zero-shot por log-likelihood sobre 5.414 items fijos y 360 documentos UTF-8 BPB (60 documentos por dominio, ponderados por bytes):

| Modelo | KO5 (%) | KO4 (sin BoolQ) | COPA | SentiNeg | HAE-RAE | EN2 (%) | Ko Wiki BPB | Ko PDF BPB | Code BPB | Math BPB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Hana-0.2-500M-Base (16B Raw) | 46,49 | 45,69 | 59,90 | 57,43 | 22,24 | 40,55 | 0,8250 | 0,8900 | 0,3342 | 0,9119 |
| Hana-0.2-500M-Base (13,5B) | 45,96 | 45,02 | 56,60 | 60,20 | 21,28 | 37,45 | 0,9828 | 1,0413 | 0,4316 | 1,0133 |
| Hana-0.1-500M-Base (10B) | 44,22 | 42,85 | 60,50 | 49,62 | 20,89 | 39,40 | 0,9122 | 0,8225 | 0,6832 | 1,0159 |
| Qwen2.5-0.5B (Base) | 43,89 | 42,44 | 52,90 | 50,63 | 23,02 | 43,25 | 1,0914 | 1,1437 | 0,3624 | 0,6939 |

Pruebas estadisticas con bootstrap estratificado pareado (`B=10.000`): frente a `Hana-0.1-10B`, KO5 +2,27 puntos porcentuales (IC 95% [+0,97, +3,61], `p=0,0010`); frente a `Qwen2.5-0.5B`, KO5 +2,61 puntos porcentuales (IC 95% [+0,30, +4,90], `p=0,0296`) y Code BPB -0,0282 (IC 95% [-0,0433, -0,0124], `p=0,0004`). `SentiNeg` explica aproximadamente el 69% de la ganancia macro coreana de 0.1 a 0.2. KoBEST-BoolQ colapsa a la respuesta constante `"아니오"` (49,70%) bajo normalizacion por longitud en bytes en todos los modelos evaluados.

## Requisitos de hardware

- VRAM estimada en BF16: ~1 GB para pesos (998 MB de `model.safetensors`), mas cache KV y activaciones; con 4.096 tokens de contexto el consumo total es de aproximadamente 1,5-2 GB.
- Carga obligatoria en `bfloat16` o `float32`; evitar `float16` por el residual scaling `1/32` plegado en los pesos.
- GPU recomendadas: cualquier GPU con soporte BF16; cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100. Tambien es viable en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (referencia), vLLM y TGI (el repo declara `text-generation-inference` y `endpoints_compatible`), y llama.cpp/Ollama mediante la variante GGUF publicada por el autor (`Hana-0.2-500M-Instruct-GGUF`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KO5 (%) | EN2 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hana-0.2-500M-Base | 499,19M | 4.096 | 46,49 | 40,55 | Apache-2.0 | Hugging Face (pesos abiertos) |
| Hana-0.1-500M-Base | 499,19M | no disponible | 44,22 | 39,40 | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B (Base) | ~500M | 32.768 (segun ficha de Qwen; no verificado en esta fuente) | 43,89 | 43,25 | Apache-2.0 | Hugging Face |

Frente a Qwen2.5-0.5B, Hana-0.2-500M-Base mejora en tareas coreanas (KO5 +2,61 puntos porcentuales), Code BPB y BPB de Wikipedia coreana, pero queda por detras en ingles (EN2 40,55 frente a 43,25), matematicas (Math BPB 0,9119 frente a 0,6939) y HAE-RAE (22,24 frente a 23,02). Frente a su predecesor Hana-0.1, la ganancia se concentra en coreano (especialmente SentiNeg) y en BPB de codigo y Wikipedia coreana.

## Limitaciones y advertencias

- Es un checkpoint base: solo completion de texto, sin ajuste por instrucciones, sin tool calling y sin modo de razonamiento. Para dialogo debe usarse `Hana-0.2-500M-Instruct`.
- A 500M parametros y 16B tokens, las tareas en ingles, las matematicas de varios pasos y el recuerdo factual amplio quedan por detras de modelos mas grandes.
- El residual scaling `1/32` plegado en las proyecciones obliga a cargar en `bfloat16` o `float32`; el uso en `float16` degrada la calidad.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el corpus de entrenamiento y las listas detalladas de fuentes no se publican (politica OpenWeight); los futuros modelos con datos completamente abiertos se publicaran bajo `Hana-Open`.
- Riesgo de alucinacion y sesgos no cuantificados en la informacion disponible; al ser un modelo base, no hay filtros de seguridad de post-entrenamiento.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas sin tecnicas de recuperacion.
- El informe tecnico documenta colapso de tareas en evaluacion (KoBEST-BoolQ con respuesta constante bajo normalizacion por bytes), lo que advierte sobre la fiabilidad de las metricas de benchmark a esta escala.

## Enlaces

- Hugging Face (modelo base): https://huggingface.co/dokdo2013/Hana-0.2-500M-Base
- Modelo base predecesor: https://huggingface.co/dokdo2013/Hana-0.1-500M-Base
- Variante Instruct: https://huggingface.co/dokdo2013/Hana-0.2-500M-Instruct
- Cuantizaciones GGUF (Ollama / llama.cpp): https://huggingface.co/dokdo2013/Hana-0.2-500M-Instruct-GGUF
- Demo en navegador: https://try.hanalabs.kr
- Informe tecnico (EN): https://hanalabs.kr/en/research/hana-0-2-500m-technical-report
- Informe tecnico (KO): https://hanalabs.kr/ko/research/hana-0-2-500m-technical-report
- Codigo y evaluacion publica: https://github.com/dokdo2013/hana
