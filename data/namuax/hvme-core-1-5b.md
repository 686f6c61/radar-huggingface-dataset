# namuax/hvme-core-1.5b

## Resumen

hvme-core-1.5b es un modelo de lenguaje causal de 1.515 millones de parametros, desarrollado por namuax (autor josh) como parte del toolkit de razonamiento causal hvme. Se trata de un modelo denso entrenado desde cero con arquitectura Qwen3 (`Qwen3ForCausalLM`), disenado especificamente para responder preguntas causales de tipo si/no en ingles y coreano mediante una cadena de pensamiento corta con formato de plantilla.

El modelo resuelve un problema muy acotado: la evaluacion de relaciones causales binarias en el estilo de los benchmarks CLadder y hvme Gym. No es un asistente general, sino una herramienta especializada que alcanza resultados competitivos (0.828 en CLadder, 0.899 en Gym v3.3) con solo 1.515 millones de parametros, lo que lo hace desplegable en hardware modesto.

Su relevancia actual radica en dos factores: por un lado, demuestra que un modelo pequeno entrenado con datos curados (200B tokens de FineWeb-Edu y FineWeb-2) y fine-tuning especifico puede igualar o superar a modelos mucho mayores en una tarea de razonamiento estructurado; por otro, su licencia Apache 2.0 y su compatibilidad con vLLM y TGI lo hacen directamente utilizable en produccion para pipelines de analisis causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (`Qwen3ForCausalLM`), hidden 2048, 20 capas, 16 cabezas (8 KV), FFN 6144, embeddings atados |
| Parametros totales | 1.515.281.408 (1.515B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extendida a 8.192 mediante `--hf-overrides` |
| Tipos de cuantizacion | No disponible (pesos almacenados en fp32; inferencia recomendada en bfloat16) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |
| Tokenizer | Qwen3.5, vocabulario 248.320 |
| Tamano del repo | 18.2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa: 20 capas, dimension oculta de 2048, 16 cabezas de atencion con 8 cabezas KV (GQA), FFN de 6144 y embeddings atados. El tokenizer es el Qwen3.5 con un vocabulario de 248.320 tokens, optimizado para ingles y coreano.

El preentrenamiento utilizo 200.000 millones de tokens, divididos al 50% entre FineWeb-2 coreano (`kor_Hang`, aproximadamente 1.4 epocas) y FineWeb-Edu (`sample/100BT`), con una longitud de secuencia de 4.096 tokens. El fine-tuning posterior empleo las soluciones de plantilla de hvme Gym v3.3 (50.000 ejemplos), las mismas preguntas traducidas automaticamente al coreano (unos 21.000) y el conjunto de entrenamiento KoCausal, con una tasa de aprendizaje de 8e-5 durante 2 epocas. Segun el autor, ni el short-answer RFT ni el weight averaging aportaron mejoras.

La innovacion tecnica principal no esta en la arquitectura, sino en el enfoque de entrenamiento: el modelo aprende a generar una cadena de pensamiento breve con formato de plantilla que termina en una linea `Final answer: yes/no`, lo que permite extraer la respuesta de forma determinista en evaluacion (temperatura 0, modo no-thinking).

## Capacidades

- Generacion de texto en ingles y coreano con modo de cadena de pensamiento corta orientada a respuestas si/no.
- Razonamiento causal binario: evaluacion de relaciones de causa-efecto en el estilo de CLadder y hvme Gym.
- Extraccion determinista de respuestas mediante la linea `Final answer: yes/no`.
- Soporte de modo no-thinking (desactivacion de etiquetas think mediante `chat_template_kwargs`).
- Compatibilidad con endpoints compatibles con TGI y con vLLM.
- No dispone de soporte de tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues limitadas a en y ko.

## Casos de uso

- Evaluacion automatizada de relaciones causales en investigacion: el modelo puede procesar conjuntos de preguntas del estilo CLadder (10.112 items en el benchmark original) y devolver respuestas si/no con una precision del 0.828, lo que permite automatizar experimentos de razonamiento causal sin intervencion humana.
- Pipeline de analisis causal en produccion: integrado via vLLM con contexto extendido a 8.192 tokens, puede procesar lotes de preguntas causales generadas por sistemas de extraccion de conocimiento y clasificarlas en tiempo real.
- Validacion de datasets en coreano: dado que el modelo maneja coreano nativamente y fue evaluado en KoCLadder (0.824), es adecuado para revisar y etiquetar automaticamente conjuntos de relaciones causales en coreano.
- Investigacion academica sobre modelos pequenos: su tamano de 1.515B y su licencia Apache 2.0 lo convierten en una linea base reproducible para estudiar el efecto del fine-tuning especifico en tareas de razonamiento estructurado.
- Despliegue en hardware modesto: al caber en una GPU consumer con cuantizacion o en bfloat16 en GPUs de 16-24 GB, permite ejecutar evaluaciones causales en entornos sin acceso a clusters.
- Generacion de explicaciones causales breves: la cadena de pensamiento con formato de plantilla produce justificaciones cortas y estructuradas que pueden registrarse para auditoria de decisiones en sistemas de analisis.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de 3 semillas de entrenamiento, modo no-thinking, temperatura 0, `max_tokens` 4096):

| Modelo | Gym v2 | Gym v3.3 | CLadder | KoCLadder ko | KoCLadder en |
|---|---|---|---|---|---|
| hvme-core-1.5b | 0.840 | 0.899 | 0.828 | 0.824 | 0.836 |

Detalle de los conjuntos de evaluacion:

| Benchmark | Items | Que mide |
|---|---|---|
| Gym v2 | 520 | Split de test de hvme Gym, plantillas originales |
| Gym v3.3 | 520 | Split de test con formas superficiales estilo CLadder |
| CLadder | 10.112 | CLadder (Jin et al., 2023), todos los niveles |
| KoCLadder ko / en | 501 / 501 | Conjunto estilo CLadder en coreano construido para hvme (verificado automaticamente, no revisado por humanos) y su contraparte en ingles |

El autor advierte que la dispersion entre semillas es notable para un modelo de este tamano: en CLadder los resultados oscilan entre 0.810 y 0.837. CLadder y KoCLadder se usaron solo para evaluacion, nunca para entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bfloat16 para los pesos (1.515B parametros x 2 bytes), mas overhead de KV cache; con contexto de 8.192 tokens y 8 cabezas KV, el KV cache anade varios cientos de MB.
- GPU recomendadas: NVIDIA B300 (hardware de entrenamiento segun el autor), aunque para inferencia basta con GPUs de 16-24 GB como RTX 4090, A10G o L4.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con margen amplio; tambien en GPUs de 16 GB en bfloat16.
- Opciones de despliegue: vLLM (comando recomendado por el autor con `--dtype bfloat16 --max-model-len 8192 --hf-overrides`), TGI (tag `text-generation-inference`), y endpoints compatibles. No se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El autor unicamente reporta los resultados propios frente a los benchmarks CLadder, Gym v2, Gym v3.3 y KoCLadder, sin incluir lineas base de modelos alternativos.

| Modelo | Parametros | Contexto | CLadder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hvme-core-1.5b | 1.515B | 4.096 (8.192 extendido) | 0.828 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente para preguntas causales si/no en el estilo CLadder / hvme Gym; no es un asistente general y las respuestas fuera de ese formato no estan evaluadas.
- La precision no es perfecta (0.828 en CLadder, con dispersion entre semillas de 0.810 a 0.837); no debe usarse para tomar decisiones sin verificacion.
- KoCLadder fue generado y verificado automaticamente, no revisado por humanos, por lo que una pequena parte de sus etiquetas puede ser incorrecta.
- Los scripts de evaluacion no son publicos todavia, lo que limita la reproducibilidad externa.
- El contexto de entrenamiento es de 4.096 tokens; la extension a 8.192 se logra mediante `--hf-overrides` y no fue parte del entrenamiento original.
- Idiomas limitados a ingles y coreano.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo no esta disenado para aplicaciones generales de produccion fuera del ambito causal.
- Los datos de preentrenamiento provienen de FineWeb-Edu y FineWeb-2, ambos bajo ODC-By 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/hvme-core-1.5b
- Repositorio hvme: https://github.com/namuax/hvme
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper CLadder (Jin et al., 2023): no disponible en la informacion proporcionada (referenciado en la model card como "CLadder (Jin et al., 2023)")
