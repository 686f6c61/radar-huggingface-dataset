# clecho52/NikeLLM

## Resumen

NikeLLM (etiquetado internamente como "Bulgarian GPT ~700M") es un modelo de lenguaje causal decoder-only desarrollado por el usuario clecho52, orientado a la generacion de texto en bulgaro e ingles. Se distribuye a traves de Hugging Face con un repositorio de 5,7 GB y una arquitectura PyTorch personalizada que no es compatible con `AutoModelForCausalLM` ni con el tokenizador estandar de GPT-2, sino que requiere el runner de inferencia incluido en el propio repositorio.

La propuesta tecnica mas singular es la incorporacion de "recurrent depth" con compuertas en los bloques intermedios del transformer: nueve bloques centrales comparten pesos a traves de pasadas repetidas, de modo que el modelo puede ejecutar entre 22 y 49 bloques segun el numero de pasadas configurado, sin anadir parametros nuevos. El tokenizador parte de la codificacion GPT-2 (50.257 tokens) y anade hasta 8.192 subpalabras especificas del bulgaro, manteniendo los IDs originales.

El modelo resuelve el problema de dotar de capacidades de generacion e instruccion en bulgaro a un tamano compacto (~700M parametros), un idioma con poca cobertura en modelos abiertos. Es relevante por su enfoque experimental de profundidad recurrente en un modelo pequeno y por su mezcla de datos que incluye corpus bulgaros, FineWeb, FineWeb-Edu, UltraChat y datos de traduccion bidireccional. No obstante, el autor no aporta resultados de benchmarks ni metricas de entrenamiento verificadas, y la licencia no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion por ventana deslizante y profundidad recurrente con compuertas (recurrent depth) en bloques intermedios |
| Parametros totales | ~700M (aproximado, segun el autor) |
| Parametros activos | No aplica (no es MoE); las pasadas recurrentes no anaden parametros |
| Longitud de contexto | 4.096 tokens de entrenamiento; ventana de atencion deslizante de 2.048 |
| Tipos de cuantizacion | No disponible (solo se documentan BF16/FP16 en CUDA y FP32 en CPU) |
| Idiomas soportados | Bulgaro (bg) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (repositorio de 5,7 GB); no se mencionan safetensors ni GGUF |
| Bloques del transformer | 22 |
| Dimension oculta | 1.536 |
| Cabezas de atencion | 24 (dimension por cabeza de 64) |
| Dimension intermedia SwiGLU | 4.096 |
| Normalizacion | RMSNorm |
| Codificacion posicional | RoPE (theta 10.000) |
| Vocabulario | 50.257 + hasta 8.192 subpalabras bulgaras |
| Embeddings | Entrada y salida atados (tied) |
| Bloques recurrentes | 9 (bloques 8 a 16, indexados desde 1) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 22 bloques con atencion multi-cabeza (24 cabezas de 64 dimensiones), SwiGLU de dimension intermedia 4.096, RMSNorm y RoPE con theta 10.000. La innovacion principal es la seccion recurrente central: los bloques 8 a 16 comparten pesos entre pasadas repetidas, y compuertas sigmoideas aprendidas interpolan entre la entrada y la salida de cada pasada. Con `middle-loops 0` se ejecuta cada bloque una vez (22 ejecuciones totales); con 1, la seccion central se ejecuta dos veces (31 bloques); con 2 y 3 se alcanzan 40 y 49 ejecuciones respectivamente. La atencion usa una ventana deslizante de 2.048 tokens sobre una longitud de entrenamiento de 4.096.

El entrenamiento combina entropia cruzada causal ordinaria con ejemplos supervisados en tokens del asistente. La configuracion de fuentes por defecto incluye FineWeb, FineWeb-Edu, Bulgarian Corpus 33B, UltraChat 200K, Bulgarian Aya, FineMath, codigo educativo de Python, FineWiki bilingue y traduccion bidireccional de subtitulos; Aya emplea barajas de tareas equilibradas y barajadas (dialogo, vinculacion de eventos, generacion, identificacion de parafrasis, respuesta a preguntas, resumen y simplificacion). El tokenizador preserva los IDs de GPT-2, empareja de forma codiciosa subpalabras bulgaras y separa los digitos ASCII individualmente. El autor advierte que las revisiones de dataset, el numero de tokens, la duracion del entrenamiento y la mezcla final no han sido verificados de forma independiente.

## Capacidades

- Generacion de texto causal en bulgaro e ingles.
- Modo instruccion/chat con formato de prompt `### User` / `### Assistant` y seccion opcional `### System`.
- Conversaciones multi-turno mediante listas de mensajes con roles.
- Traduccion bidireccional bulgaro-ingles (entrenado con subtitulos paralelos).
- Respuesta a preguntas, resumen y simplificacion (via datos de Bulgarian Aya).
- Generacion de codigo Python basico (datos de codigo educativo).
- Razonamiento matematico limitado (via FineMath).
- Decodificacion configurable: temperatura, top-k, top-p y semilla.
- Profundidad de computo ajustable en inferencia mediante `middle-loops` (0 a 3).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de texto en bulgaro: el modelo puede completar textos y redactar parrafos en bulgaro gracias a su tokenizador extendido con hasta 8.192 subpalabras del idioma, algo poco comun en modelos de este tamano.
- Traduccion bulgaro-ingles: el entrenamiento con subtitulos paralelos bidireccionales permite usar el modo chat con instrucciones como "Преведи на английски: ..." para traduccion de frases y parrafos cortos.
- Asistente conversacional de prototipo: el formato de roles `### System` / `### User` / `### Assistant` y el soporte multi-turno permiten construir demos de chatbot en entornos de investigacion con presupuesto de hardware minimo.
- Experimentacion academica con profundidad recurrente: al permitir ejecutar entre 22 y 49 bloques sin anadir parametros, sirve para estudiar el equilibrio entre coste computacional y calidad en modelos pequenos.
- Generacion de codigo Python educativo: los datos de codigo educativo permiten autocompletar fragmentos y explicar conceptos basicos de programacion en ingles.
- Resumen y simplificacion de textos: los datos de Aya cubren tareas de resumen y simplificacion, utiles para preprocesar documentos en bulgaro antes de pasarlos a modelos mayores.
- Fine-tuning ligero en hardware de consumo: con ~1,4 GB en BF16 para los pesos, es viable ajustar el modelo en una GPU consumer para tareas especificas del bulgaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama resultados de evaluacion de rendimiento ni de seguridad para esta version.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB para los pesos en BF16 y 2,8 GB en FP32, excluyendo memoria de runtime y overhead de carga; el consumo real crece con la longitud de contexto y el numero de pasadas recurrentes.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en BF16; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien soporta inferencia en CPU.
- Opciones de despliegue: el runner propio `inference.py` del repositorio (API `Generator`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que no funciona con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles. La implementacion de referencia recalcula el contexto en cada paso (sin KV cache) y trunca al contexto configurado, por lo que no es un motor de servido de alto rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NikeLLM (clecho52) | ~700M | 4.096 (ventana 2.048) | bg, en | No disponible | Arquitectura personalizada con profundidad recurrente; sin benchmarks publicados |
| GPT-2 (OpenAI) | 774M | 1.024 | en (principalmente) | MIT | Tokenizador base del que parte NikeLLM; sin soporte nativo de bulgaro |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue (incluye bg parcial) | Apache 2.0 | Compatible con ecosistema estandar (vLLM, GGUF); con benchmarks publicados |
| SmolLM2-360M | 362M | 8.192 | en (principalmente) | Apache 2.0 | Modelo pequeno con evaluaciones publicadas; sin cobertura especifica de bulgaro |

La comparativa es orientativa: no se dispone de resultados de benchmarks de NikeLLM que permitan contrastar calidad frente a estas alternativas.

## Limitaciones y advertencias

- El autor advierte de posible texto inexacto, repetitivo, sesgado o inseguro, y de seguimiento de instrucciones y traduccion inconsistentes.
- Riesgo de alucinacion: el modelo no esta disenado para decisiones de alto impacto ni para verificacion factual.
- Sin benchmarks ni evaluaciones de seguridad publicadas; el rendimiento real es desconocido.
- Los datos de entrenamiento (revisiones de dataset, numero de tokens, duracion y mezcla final) no han sido verificados de forma independiente.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- La implementacion de referencia no usa KV cache, lo que limita el throughput en contextos largos.
- No es compatible con herramientas estandar (`AutoModelForCausalLM`, tokenizadores GPT-2 o Llama); requiere el runner y el tokenizador propios.
- Cobertura limitada a bulgaro e ingles; el resto de idiomas no esta soportado de forma declarada.
- El ajuste de `middle-loops` en inferencia puede degradar la calidad si se desvia de la profundidad del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clecho52/NikeLLM
- Dataset Bulgarian Corpus 33B: https://huggingface.co/datasets/hasankursun/bulgarian-corpus-33b
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraChat 200K: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset en-bg-os-full-50m: https://huggingface.co/datasets/zantag/en-bg-os-full-50m
