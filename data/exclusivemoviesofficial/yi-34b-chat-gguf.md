# ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF

## Resumen

Yi-34B-Chat-GGUF, publicado por ExclusiveMoviesOfficial, es una cuantización en formato GGUF a 4 bits (Q4_K_M) del modelo de lenguaje 01-ai/Yi-34B-Chat original. No se trata de un modelo entrenado ni ajustado por el autor del repositorio, sino de los mismos pesos re-codificados para reducir el espacio en disco y la memoria necesaria durante la inferencia. El archivo final ocupa 20,7 GB, frente a los 68,8 GB del original en precisión F16, lo que hace viable su ejecución en equipos con menos de 24 GB de VRAM o RAM.

El modelo base es un transformer denso de arquitectura `llama` con 60 bloques, dimensión de embedding 7168, longitud de feed-forward 20480, 56 cabezas de atención de dimensión 128 y 8 cabezas KV (GQA). Cuenta con 34.388.917.248 parámetros y una ventana de contexto configurada a 4096 tokens. La conversión se realizó con `llama.cpp` en una máquina de 1 vCPU y 1993 MB de RAM, por lo que el autor documenta el proceso de cuantización en detalle, incluyendo verificación de hashes SHA256 de los 15 shards originales contra el repositorio canónico.

La relevancia de esta ficha reside en la trazabilidad del proceso: el autor verifica la integridad de todos los archivos fuente antes de cuantizar, documenta los comandos exactos y las mediciones de memoria, y advierte explícitamente de que el archivo cuantizado no se ha ejecutado en esa máquina. Este nivel de documentación es poco común y facilita la auditoría del artefacto, aunque el archivo debe probarse en un entorno con memoria suficiente antes de usarse en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer denso, RoPE, GQA) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (4 bits por peso) |
| Idiomas soportados | en, zh |
| Licencia | proprietary-exclusive-movies-ltd (repositorio); pesos base Apache-2.0 |
| Formato de pesos | GGUF (un único archivo, `yi-34b-chat-q4_k_m.gguf`, 20.658.711.360 B) |

**Geometría del modelo (leída del f16 intermedio):** 60 bloques, embedding length 7168, feed-forward length 20480, 56 cabezas de atención de dimensión 128, 8 cabezas key/value, vocabulario 64000, contexto 4096, RoPE base 5.000.000.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de tipo `llama` con atención de consultas agrupadas (GQA, 56 cabezas Q frente a 8 KV), activación SwiGLU y RoPE con base 5.000.000. El vocabulario de 64.000 tokens cubre tanto inglés como chino. No se dispone de información sobre el dataset de preentrenamiento, el número de tokens, ni sobre técnicas de alineación como RLHF, DPO o instruction tuning, más allá de que el modelo base se denomina "Chat" y está etiquetado como conversacional en el Hub.

La contribución del repositorio analizado es exclusivamente el proceso de cuantización: conversión a F16 con `convert_hf_to_gguf.py` usando `CHUNK_TENSORS=1` y `CHUNK_TENSOR_BYTES=268435456`, seguida de `llama-quantize --max-buffer-size 256` para evitar mantener en memoria la matriz `output.weight` (64000 × 7168 en float32, 1,8 GB). Este flujo de trabajo en streaming permitió cuantizar un modelo de 68 GB en una máquina con menos de 2 GB de RAM. No se introdujo ninguna innovación en la arquitectura ni en el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a instrucciones (el modelo base es una variante chat).
- Generación de código y matemáticas (heredado del modelo base; no se documentan evaluaciones específicas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada; depende del modelo base y del runtime, no del proceso de cuantización.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad multilingüe: limitada a inglés y chino según las etiquetas del Hub.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- **Despliegue local en estaciones de trabajo con 24 GB de VRAM:** el archivo Q4_K_M de 20,7 GB permite cargar el modelo en una única GPU consumer de gama alta (RTX 4090, 24 GB) usando llama.cpp u Ollama, algo inviable con el F16 original de 68,8 GB.
- **Auditoría de integridad de artefactos cuantizados:** el repositorio documenta hashes SHA256 y comandos de conversión reproducibles, lo que lo hace adecuado como caso de estudio para pipelines de verificación de modelos en entornos con requisitos de trazabilidad.
- **Prototipado de aplicaciones conversacionales en inglés o chino:** con 4096 tokens de contexto y una arquitectura chat, es suficiente para asistentes de soporte de turnos cortos o medios, siempre que se acepte la ventana limitada.
- **Evaluación comparativa de cuantizaciones:** al estar producido con parámetros estándar (`CHUNK_TENSORS=1`, Q4_K_M), sirve como referencia controlada para medir degradación de calidad respecto al F16 del mismo modelo.
- **Reproducibilidad en entornos sin memoria abundante:** el procedimiento detallado permite a otros equipos reproducir la cuantización en servidores con 2 GB de RAM, útil para entornos de CI o contenedores pequeños.
- **Inferencia on-premise en entornos con restricciones de red:** un único archivo GGUF de 20,7 GB puede moverse aisladamente a máquinas sin acceso a Internet, facilitando despliegues air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor indica explícitamente que el archivo cuantizado no se ha ejecutado en la máquina de conversión por falta de memoria, por lo que no se aportan mediciones de perplejidad, MMLU, HumanEval, GSM8K ni latencia.

## Requisitos de hardware

- **VRAM estimada (Q4_K_M, 20,7 GB de archivo):** aproximadamente 21-24 GB de VRAM o RAM en inferencia, dependiendo del tamaño de la ventana de contexto activa y del runtime. Con 4096 tokens de contexto completo puede superar los 24 GB por la caché KV (8 cabezas KV × 128 dimensiones × 60 bloques × 4096 tokens).
- **GPU recomendadas:** RTX 4090 (24 GB) al límite; A100 40 GB, H100 80 GB o RTX A6000 48 GB con holgura. En GPU de 16 GB (RTX 4080, A4000) no cabe.
- **Offload a CPU:** viable con llama.cpp usando `--n-gpu-layers` parcial; requiere al menos 24-32 GB de RAM de sistema para una velocidad aceptable.
- **Opciones de despliegue:** llama.cpp (formato nativo GGUF), Ollama, llama-cpp-python y backends compatibles con GGUF. vLLM y TGI no consumen GGUF directamente sin conversión.
- **Latencia y throughput:** no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat-GGUF (este) | 34,4 B | 4096 | GGUF Q4_K_M | Repositorio propietario; pesos base Apache-2.0 | Cuantización verificada con hashes |
| 01-ai/Yi-34B-Chat | 34,4 B | 4096 | safetensors F16/BF16 | Apache-2.0 | Modelo base original, 68,8 GB |
| Qwen1.5-32B-Chat (GGUF) | ~32 B | 32.768 | GGUF | Apache-2.0 | Mayor contexto, misma categoría |
| Llama-2-34B (no existe; comparable: Llama-2-70B) | 70 B | 4096 | GGUF | Llama 2 License | Mayor tamaño, licencia con restricciones |

La comparativa se limita a características estructurales; no se dispone de resultados de benchmarks en la información proporcionada para comparar rendimiento numérico.

## Limitaciones y advertencias

- **Licencia ambigua:** el repositorio declara `proprietary-exclusive-movies-ltd`, pero la model card afirma que los pesos subyacentes siguen bajo Apache-2.0 y que la licencia propietaria aplica al "estate" del autor, no a este mirror. Antes de uso comercial conviene revisar el texto completo y consultar con asesoría legal, porque la coexistencia de ambas declaraciones puede generar incertidumbre.
- **Archivo no verificado en ejecución:** el propio autor advierte de que el GGUF cuantizado no se ha ejecutado; podría contener defectos de cuantización no detectados.
- **Ventana de contexto limitada:** 4096 tokens es reducido frente a modelos actuales con 32K-128K; no apto para tareas de contexto largo.
- **Solo inglés y chino:** no hay soporte declarado para castellano ni otros idiomas, con el riesgo de degradación de calidad en esos casos.
- **Riesgo de alucinación:** heredado del modelo base; no se han publicado evaluaciones de fiabilidad.
- **Sesgos:** no documentados en esta información; se recomienda evaluar antes de usar en aplicaciones sensibles.
- **Calidad tras cuantización Q4_K_M:** no se han publicado mediciones de perplejidad ni comparativas frente al F16.
- **Repositorio de terceros:** no es el repositorio oficial de 01-ai; aunque los hashes están verificados, la cadena de confianza depende del procedimiento descrito por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-34B-Chat
- Licencia del modelo base: https://huggingface.co/01-ai/Yi-34B-Chat/blob/main/LICENSE
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
