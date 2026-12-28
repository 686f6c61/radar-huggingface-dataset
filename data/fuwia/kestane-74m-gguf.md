# Fuwia/kestane-74m-GGUF

## Resumen

Kestane 74M V5 GGUF es una version cuantizada en formato GGUF del modelo de generacion de texto Fuwia/kestane-74m, un modelo de 73.927.699 parametros (~74M) desarrollado por Fuwia y orientado a turco e ingles. Se trata de un modelo conversacional minimo (tiny-model) pensado para ejecutarse en CPU y en hardware muy limitado, con una ventana de contexto efectiva de 2.048 tokens en las pruebas publicadas por el autor.

La relevancia de esta variante radica en que el autor publica tres cuantizaciones (F16, Q8_0 y Q4_K_M) generadas a partir de los mismos pesos V5 en safetensors, con un tokenizer turco de 34.064 entradas y plantilla de chat. El repositorio ocupa 0,3 GB en total. El modelo emplea una arquitectura denominada "superintelligence" por el autor, que no corresponde a una arquitectura estandar de llama.cpp y requiere una bifurcacion concreta del proyecto para cargar los pesos.

Un punto critico para evaluar el modelo: el propio autor advierte que la metrica de coincidencia exacta con las respuestas FP32 (98/100 en F16, 86/100 en Q8_0, 32/100 en Q4_K_M) no puede interpretarse como tasa de acierto, porque una respuesta incorrecta tambien puede coincidir literalmente. No se publican benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la denomina "superintelligence"; no es una arquitectura reconocida por llama.cpp estandar) |
| Parametros totales | 73.927.699 (~74M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (valor usado en las pruebas del autor; no se especifica el maximo nativo) |
| Tipos de cuantizacion | F16 (148,7 MB), Q8_0 (79,5 MB), Q4_K_M (51,7 MB, mixta: 10 de las 20 matrices ffn_down de anchura 1.408 en Q5_0 y 10 en Q8_0) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 (licencia del modelo; el tokenizer tiene licencia propia documentada en TOKENIZER-LICENSE) |
| Formato de pesos | GGUF (safetensors en el modelo base Fuwia/kestane-74m) |

## Arquitectura y entrenamiento

El autor describe la arquitectura como "superintelligence" y remite a la seccion de "Kaynaklar ve surumler" (recursos y versiones) de la model card del modelo base. No se publica informacion detallada en los datos disponibles sobre el numero de capas, dimensiones de atencion, tipo de atencion ni mecanismo de mezcla de tokens. Los pesos originales estan en safetensors en el repositorio Fuwia/kestane-74m y fueron convertidos a GGUF F16 mediante el script convert_hf_to_gguf.py de la bifurcacion CyberTofue/llama.cpp (rama superintelligence, commit 05b0251a47c0bfb660ed71246c789eb80cdaadfa). Q8_0 y Q4_K_M se generaron por separado a partir del F16.

No hay datos disponibles sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas de inferencia. El tokenizer es especifico para turco con 34.064 entradas y una plantilla de chat incluida en el archivo GGUF. Las pruebas comparativas del autor se hicieron en CPU con temperatura 0, muestreo greedy por paso de generacion, limites de 80 tokens nuevos y ventana de 2.048 tokens, limpiando la cache entre preguntas y conservando el historial de conversacion.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Plantilla de chat integrada (formato Jinja compatible con llama.cpp, uso de --jinja en los comandos documentados).
- Ejecucion en CPU con baja exigencia de memoria, al estar cuantizado en GGUF.
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- Instruccion/estilo conversacional simple: en el ejemplo publicado, ante una queja cotidiana en turco el modelo responde de forma breve.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Tamano y calidad de salida muy limitados: el propio autor limita la generacion de forma experimental a 80 tokens nuevos.

## Casos de uso

- Pruebas y desarrollo de tooling de tokenizer turco: util como banco de pruebas para validar tokenizacion en turco (34.064 entradas) e integracion con plantillas de chat en entornos de CI.
- Prototipos aislados de chat en entornos sin GPU: con Q8_0 (79,5 MB) o Q4_K_M (51,7 MB) se puede ejecutar en cualquier portatil o incluso en Raspberry Pi para validar flujos antes de escalar a modelos mayores.
- Clasificacion/clasificacion ligera mediante generacion corta: dado el limite de 80 tokens y el bajo coste de inferencia, se puede usar para respuestas cortas o etiquetado tosco en turco, siempre que se valide la tasa de acierto.
- Investigacion de cuantizacion: comparar F16, Q8_0 y Q4_K_M de un mismo modelo de 74M en un entorno controlado (CPU, contexto 2.048, greedy) para estudiar la degradacion de calidad de cada esquema.
- Entornos educativos: el repositorio incluye scripts de generacion, evaluacion y conversion, y sirve para explicar el flujo completo de cuantizacion GGUF a partir de safetensors.
- Carga muy ligera en microservicios de borde con requisitos de memoria minimos (decenas de MB de peso) en turco, como asistente de pruebas; no apto para tareas de produccion que requieran razonamiento o fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unica metrica publicada por el autor (coincidencia literal con la respuesta FP32 del modelo base en 100 preguntas en turco, generacion greedy con contexto 2.048, maximo 80 tokens nuevos, en CPU):

| Variante | Tamano del archivo | Respuestas identicas a FP32 (de 100) |
|---|---|---|
| F16 | 148,7 MB | 98 |
| Q8_0 | 79,5 MB | 86 |
| Q4_K_M | 51,7 MB | 32 |

Advertencia del propio autor: la coincidencia exacta no equivale a respuesta correcta, por lo que estas cifras no representan precision. La comparativa de rendimiento frente a otros modelos no esta disponible.

## Requisitos de hardware

- VRAM o RAM para inferencia: 148,7 MB de pesos en F16, 79,5 MB en Q8_0 y 51,7 MB en Q4_K_M, mas el espacio de cache KV. El autor indica que se necesita memoria adicional en tiempo de ejecucion.
- Cabe holgadamente en cualquier GPU de consumo (p. ej. RTX 3090, RTX 4090) y en CPU. No requiere accelerates especiales.
- Recomendacion practica: ejecutar en CPU con llama.cpp; los comandos del autor usan 2 hilos (-t 2).
- Opciones de despliegue: la bifurcacion CyberTofue/llama.cpp rama superintelligence (commit 05b0251a47c0bfb660ed71246c789eb80cdaadfa) con el binario llama-completion. Con llama.cpp estandar, Ollama, vLLM, TGI o LM Studio es probable un error "unknown model architecture", segun el propio autor.
- Latencia y throughput: no publicados. Las pruebas se hicieron en CPU con contexto de 2.048, temperatura 0 y limite de 80 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Kestane 74M V5 GGUF (Fuwia) | ~74M | 2.048 en pruebas | tr, en | Apache 2.0 (tokenizer con licencia propia) | GGUF | Sin benchmarks publicados |
| Gemma 2 2B (Google) | 2B | 8.192 | multilingue | Gemma license | safetensors, GGUF | Benchmarks publicados |
| Qwen2.5 0.5B (Alibaba) | 0,5B | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF | Benchmarks publicados |
| SmolLM2 135M (Hugging Face) | 135M | 8.192 | mayoritariamente en | Apache 2.0 | safetensors, GGUF | Benchmarks publicados |

Los modelos de la comparativa no estan documentados en la informacion proporcionada para este articulo; los datos de la tabla son referencia general y no se han contrastado en las fuentes del modelo.

## Limitaciones y advertencias

- No se publica informacion de entrenamiento, composicion del dataset ni sesgos conocidos; el riesgo de sesgo en turco es alto por el tamano del modelo y la falta de datos de evaluacion.
- La metrica de coincidencia exacta con FP32 no mide correccion: una respuesta erronea tambien puede coincidir literalmente. No hay evaluacion de precision publicada.
- Tamano muy pequeno (74M): capacidades de razonamiento, matematicas y conocimiento muy limitadas.
- Ventana de contexto efectiva documentada de 2.048 tokens en las pruebas; el maximo nativo no se especifica.
- Idiomas: solo turco e ingles. No hay garantia de comportamiento en castellano.
- Requiere una bifurcacion concreta de llama.cpp (rama superintelligence); la version estandar puede fallar con error "unknown model architecture".
- La cuantizacion Q4_K_M solo coincide con el 32% de respuestas frente al FP32, lo que sugiere perdida notable de fidelidad en ese esquema para este modelo.
- Licencia Apache 2.0 para el modelo; el tokenizer tiene su propia licencia en TOKENIZER-LICENSE, que debe revisarse antes de uso comercial.
- El modelo esta etiquetado como conversacional y su uso esta documentado con sampling greedy; no hay informacion sobre tolerancia a temperatura alta ni a prompts largos.
- Repositorio recien publicado (0 descargas, 0 likes en el momento de la consulta) y con soporte limitado a la documentacion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fuwia/kestane-74m-GGUF
- Modelo base (safetensors, card detallada): https://huggingface.co/Fuwia/kestane-74m
- Pesos base V5: https://huggingface.co/Fuwia/kestane-74m/blob/f9d33bba4edcfa8c5bdbf73e2f472e5e9eeb4a6a/model.safetensors
- Evaluacion 100 preguntas turco: https://huggingface.co/Fuwia/kestane-74m/blob/main/evaluation/eval_final100.jsonl
- Puntuaciones mapeadas FP32: https://huggingface.co/Fuwia/kestane-74m/blob/main/evaluation/mapped_scores.json
- Script de generacion: https://huggingface.co/Fuwia/kestane-74m/blob/main/generate_native.py
- Licencia del modelo: https://huggingface.co/Fuwia/kestane-74m/blob/main/LICENSE
- Licencia del tokenizer: https://huggingface.co/Fuwia/kestane-74m/blob/main/TOKENIZER-LICENSE
- Lineage y versiones: https://huggingface.co/Fuwia/kestane-74m/blob/main/lineage.json
- Fork de llama.cpp (rama superintelligence, commit 05b0251a47c0bfb660ed71246c789eb80cdaadfa): https://github.com/CyberTofue/llama.cpp/tree/05b0251a47c0bfb660ed71246c789eb80cdaadfa
- Descarga F16: https://huggingface.co/Fuwia/kestane-74m-GGUF/resolve/main/Kestane-74M-V5-F16.gguf?download=true
- Descarga Q8_0: https://huggingface.co/Fuwia/kestane-74m-GGUF/resolve/main/Kestane-74M-V5-Q8_0.gguf?download=true
- Descarga Q4_K_M: https://huggingface.co/Fuwia/kestane-74m-GGUF/resolve/main/Kestane-74M-V5-Q4_K_M.gguf?download=true
- Sumas SHA-256: https://huggingface.co/Fuwia/kestane-74m-GGUF/resolve/main/SHA256SUMS?download=true
