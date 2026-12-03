# ndk1973/gpt2-reuters-scratch

## Resumen

GPT-2 trained from scratch on Reuters es un modelo de lenguaje de tipo GPT-2 entrenado desde cero (sin inicializar con pesos preentrenados) por el usuario ndk1973 sobre articulos de noticias de Reuters. Se trata de un ejercicio de entrenamiento de un transformer decoder-only de pequeno tamano, con 16,5 millones de parametros, disenado especificamente para modelar el estilo y el vocabulario del corpus periodistico de Reuters en ingles.

El modelo emplea una configuracion reducida de GPT-2: 4 capas, dimension de embedding de 256, 4 cabezas de atencion y una longitud de contexto de 256 tokens. Utiliza un tokenizador propio entrenado sobre el mismo corpus (ingeniumacademy/gpt2-reuters-tokenizer) con un vocabulario de 52.000 tokens, lo que lo aleja del tokenizador estandar de GPT-2 (50.257 tokens) y lo especializa para el dominio periodistico.

Su relevancia es limitada pero clara: sirve como modelo de referencia para experimentos de entrenamiento desde cero en dominios concretos, para estudiar el comportamiento de modelos pequenos en generacion de texto periodistico y como base para tareas de continuacion de texto en ingles dentro del dominio Reuters. No es un modelo de proposito general ni compite con modelos de gran escala; su interes es educativo y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 16.537.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32/fp16; no se publican variantes GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 52.000 tokens |
| Dimension de embedding | 256 |
| Capas | 4 |
| Cabezas de atencion | 4 |
| Tokenizador | ingeniumacademy/gpt2-reuters-tokenizer |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2: un transformer decoder-only con atencion causal multi-cabeza, normalizacion previa a la atencion y a la MLP, y embeddings posicionales aprendidos. La configuracion es muy reducida (4 capas, 256 dimensiones, 4 cabezas), lo que da lugar a un modelo de 16,5 millones de parametros, aproximadamente dos ordenes de magnitud menor que GPT-2 small (124 millones).

El entrenamiento se realizo desde cero, sin inicializacion con pesos preentrenados, durante 5 epocas sobre articulos de noticias de Reuters. Se uso una tasa de aprendizaje de 0,0005, weight decay de 0,01, batch size de 8 y un scheduler coseno. No se menciona el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de ajuste fino con RLHF o DPO. El tokenizador se entreno de forma independiente sobre el corpus Reuters y se publica como artefacto separado.

## Capacidades

- Generacion de texto en ingles: continuacion de articulos periodisticos y textos de estilo Reuters.
- Modelado de lenguaje: calculo de perplejidad y puntuaciones de verosimilitud sobre texto en ingles.
- Generacion condicionada por prompt: el modelo puede continuar un fragmento de noticia dado un contexto inicial.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking mode), vision, audio ni otras modalidades.
- No se documentan capacidades de codigo ni matematicas.

## Casos de uso

- Continuacion de texto periodistico: dado un titular o un parrafo inicial de una noticia, el modelo genera una continuacion plausible en el estilo de Reuters. Es adecuado por su entrenamiento especifico sobre ese corpus y su vocabulario de 52.000 tokens adaptado al dominio.
- Generacion de datos sinteticos de noticias: puede producir textos de relleno con estructura periodistica para aumentar datasets de entrenamiento o pruebas de pipelines de NLP, aunque con calidad limitada por su tamano.
- Experimentos educativos de entrenamiento desde cero: sirve como referencia reproducible para comparar configuraciones de GPT-2 pequenas, tasas de aprendizaje y tokenizadores en un dominio concreto.
- Evaluacion de tokenizadores de dominio: al publicarse junto a su tokenizador Reuters, permite estudiar el efecto del vocabulario en la perplejidad y en la generacion sobre texto periodistico.
- Pruebas de integracion en pipelines de transformers: su tamano reducido (0,1 GB) permite validar flujos de carga, inferencia y despliegue con text-generation-inference o endpoints compatibles sin coste de GPU significativo.
- Baseline para comparativas de modelos pequenos: util como linea base de perplejidad (85,99 en validacion, 70,80 en test) frente a modelos entrenados con mas datos o mayor capacidad en el mismo dominio.
- Generacion de titulares o resumenes muy cortos: con contexto de 256 tokens, puede emplearse para tareas de generacion de frases cortas dentro del dominio informativo, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de perplejidad del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Perplejidad de validacion | 85,99 |
| Perplejidad de test | 70,80 |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,5 M de parametros equivalen a unos 66 MB de pesos); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga directa con GPT2LMHeadModel), text-generation-inference (el repo es endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos en ese formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para secuencias de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ndk1973/gpt2-reuters-scratch | 16,5 M | 256 | MIT | Hugging Face | Entrenado desde cero en Reuters, solo ingles |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face | Preentrenado generalista en ingles, mucho mayor |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | Hugging Face | Preentrenado generalista, mayor capacidad |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Hugging Face | Destilado de GPT-2, orientado a eficiencia |

La comparativa se basa en caracteristicas publicas de modelos de la misma familia; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. El modelo de ndk1973 es notablemente mas pequeno y especializado que las alternativas, con un contexto mucho mas corto.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre noticias de Reuters, puede reproducir sesgos editoriales, geograficos y tematicos presentes en ese corpus; no se documenta ningun proceso de mitigacion.
- Riesgo de alucinacion: alto en relacion con su capacidad; un modelo de 16,5 M de parametros con perplejidad de validacion de 85,99 genera texto frecuentemente incoherente o factualmente incorrecto.
- Limitacion de contexto: ventana de solo 256 tokens, insuficiente para articulos completos o conversaciones multi-turno.
- Limitacion de idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias sobre el modelo.
- Caveat para produccion: no es adecuado para tareas de produccion que requieran precision factual, razonamiento o generacion extensa; su uso recomendado es experimental y educativo.
- No se documentan datos sobre el volumen de entrenamiento, la composicion del dataset ni posibles duplicados o contaminacion, lo que limita la reproducibilidad.
- El tokenizador es propio y distinto del de GPT-2 estandar; hay que cargarlo explicitamente para evitar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ndk1973/gpt2-reuters-scratch
- Tokenizador asociado: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
