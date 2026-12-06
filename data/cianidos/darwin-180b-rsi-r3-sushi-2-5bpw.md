# Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw

## Resumen

Darwin-180B-RSI-R3-Sushi-2.5bpw es un pack cuantizado en formato Sushi del modelo Darwin-180B-RSI-R3, publicado por el usuario Cianidos. El modelo base lo desarrolla FINAL-Bench y se distribuye como un modelo de mezcla de expertos (MoE) con capacidades de razonamiento, vision-lenguaje y contexto largo. Esta version concreta no es un checkpoint nativo de ExLlamaV3, GGUF ni Transformers: es un pack especifico para el runtime Sushi, disenado para inferencia local en Apple Silicon con streaming de expertos desde SSD.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano en hardware de consumo Apple (probado en un M5 Pro con 48 GiB de memoria unificada), algo que seria inviable con los pesos BF16 originales. La cuantizacion combina expertos enrutados a 2,5 bits por peso (EXL3 K2.5) con un tronco denso en 8 bits (MLX affine), manteniendo los 512 expertos por capa y el enrutamiento top-10 intacto.

El pack incluye la tabla n-gram, los pesos de vision y la cabeza MTP nativa, y preserva el contexto nativo de 262.144 tokens. Su licencia es qwen-community-1.0, heredada del modelo base, y los idiomas declarados son ingles, coreano, chino, japones y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con vision-lenguaje y cabeza MTP; cuantizacion EXL3 para expertos enrutados y MLX affine para el tronco denso |
| Parametros totales | 24.995.626.899 (segun safetensors del repo) |
| Parametros activos | no disponible (enrutamiento top-10 declarado, sin cifra de parametros activos) |
| Longitud de contexto | 262.144 tokens nativos (prompt + respuesta); sin extension a 1M |
| Tipos de cuantizacion | Expertos enrutados EXL3 K2.5 con codebook MCG y ventana 15; tronco denso MLX affine 8-bit, group size 64; tabla n-gram affine 4-bit, group size 32; KV cache cuantizable a 8 bits |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | Sushi pack (52 shards de safetensors indexados + `ngram_table.bin`); no es GGUF ni checkpoint Transformers nativo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 512 expertos por capa y enrutamiento top-10, segun los parametros de conversion descritos. Esta version cuantizada conserva todos los expertos (sin poda) y aplica EXL3 K2.5 con codebook MCG y ventana 15 a los expertos enrutados, incluyendo el banco de expertos de la cabeza MTP. El tronco denso se cuantiza en MLX affine 8-bit con group size 64. La calibracion usa la mezcla por defecto de Sushi de 65.536 tokens de prosa y codigo, con 16 expertos por lote y factorizacion de Hessiano en float64.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo fases de RLHF o DPO. El pack incluye innovaciones tecnicas destacables: decodificacion especulativa mediante cabeza MTP nativa, tabla n-gram en disco para acelerar la generacion, y soporte de vision. La conversion se realizo con Sushi v1.3.0 sobre MLX 0.32.3 con NAX activado, y tardo aproximadamente 3 h 54 min en un M5 Pro.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento de varios pasos y modo de razonamiento (etiquetas think segun los tags del modelo).
- Procesamiento de imagen y texto (pipeline image-text-to-text) con pesos de vision incluidos en el pack.
- Capacidades multilingues en ingles, coreano, chino, japones y otros idiomas.
- Decodificacion especulativa mediante cabeza MTP nativa para acelerar la inferencia.
- Aceleracion por tabla n-gram almacenada en disco.
- API compatible con OpenAI (`/v1`) y con Anthropic en el servidor Sushi.
- Streaming de expertos desde SSD para reducir la residencia en memoria.
- Soporte de cache de prefijo en memoria y en disco para reutilizacion de contexto.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede mantener dialogos multi-turno con contexto de hasta 262K tokens usando Sushi sobre un Mac con 48 GiB, adecuado para usuarios que requieren privacidad total sin enviar datos a la nube.
- Analisis de documentos largos con imagenes: gracias a la ventana nativa de 262.144 tokens y a los pesos de vision, se pueden procesar informes extensos con graficos o capturas y hacer preguntas sobre ellos en una sola pasada.
- Desarrollo de prototipos de agentes con API compatible: el servidor Sushi expone endpoints compatibles con OpenAI y Anthropic, lo que permite integrar el modelo en frameworks de agentes existentes sin adaptadores adicionales.
- Investigacion en cuantizacion extrema: el pack sirve como referencia reproducible para estudiar el impacto de EXL3 K2.5 en expertos enrutados frente a otras estrategias, con parametros de calibracion documentados y hash de tokens.
- Generacion de codigo asistida en local: la mezcla de calibracion incluye codigo y el modelo soporta razonamiento multi-paso, util para autocompletado y revision en entornos sin conexion.
- Despliegue de bajo consumo en hardware de consumo: el streaming desde SSD con presupuesto de 22 GiB permite ejecutar un modelo de gran tamano en un solo equipo, sin GPUs de datacenter.
- Experimentacion multilingue en asiatico oriental: los idiomas declarados (ko, zh, ja) permiten tareas de traduccion y generacion en esos idiomas sin modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la tarjeta upstream describe los resultados de los publicadores originales de Darwin y no la calidad medida de esta cuantizacion. No se deben atribuir cifras de MMLU, HumanEval u otras al pack sin medicion propia.

## Requisitos de hardware

- VRAM o memoria unificada: probado en Apple M5 Pro con 48 GiB de memoria unificada. Configuracion de texto medida con presupuesto de streaming de 22 GiB y contexto de 32K. Configuracion maxima con vision y contexto completo usa presupuesto de 28 GiB y limite de memoria cableada de GPU de 40 GiB.
- GPU recomendadas: Apple Silicon exclusivamente (M5 Pro probado); no hay soporte documentado para GPUs NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 48 GiB de memoria unificada; no se documenta funcionamiento en configuraciones menores.
- Opciones de despliegue: Sushi v1.3.0 (runtime especifico, no compatible con vLLM, llama.cpp, Ollama ni TGI). Requiere macOS 26.2 o superior.
- Almacenamiento: descarga completa de aproximadamente 77,36 GB decimales (72,05 GiB), incluyendo 52 shards de pesos (45,33 GB) y tabla n-gram de 32 GB.
- Latencia y throughput: no disponibles. La conversion reporto un pico de 16,88 GB de huella fisica durante el proceso, dato que no representa el requisito de memoria de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-2.5bpw (este) | 24.995.626.899 | 262.144 | Sushi pack | qwen-community-1.0 | Hugging Face, 215 descargas |
| FINAL-Bench/Darwin-180B-RSI-R3 (base) | no disponible | no disponible | BF16 | qwen-community-1.0 | Hugging Face |
| Alternativas de cuantizacion para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La model card menciona que este pack no es una reproduccion del build EXL3 SC de scorpoon ni de las recetas oficiales de Sushi, pero no ofrece datos de rendimiento comparativo.

## Limitaciones y advertencias

- Formato propietario: solo funciona con Sushi 1.3.0; otras versiones no han sido probadas y no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Plataforma restringida: requiere Apple Silicon y macOS 26.2 o superior; no hay soporte para GPUs de otros fabricantes.
- La etiqueta `2.5bpw` se refiere unicamente a la tasa de codificacion de los expertos enrutados, no al promedio de todos los tensores ni al tamano total de descarga.
- El ajuste `iogpu.wired_limit_mb=40960` es un parametro de sistema que puede presionar la memoria de otras aplicaciones y macOS; no debe copiarse a equipos con menos memoria.
- Un prompt completo de 262K tokens combinado con imagenes no ha sido sometido a pruebas de estres, segun la propia model card.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion para esta cuantizacion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio para confirmar las restricciones de uso comercial antes de desplegar en produccion.
- El modelo base BF16 no es necesario para ejecutar el pack, pero debe descargarse la tabla n-gram completa (`ngram_table.bin`), que no es un shard de safetensors y puede omitirse por error.
- La calidad de la cuantizacion no esta medida: la model card advierte que los resultados upstream no reflejan el rendimiento de este pack.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Revision fijada del modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3/tree/15495159641ac68386ccf446e34e01fb1ad86b53
- Runtime Sushi: https://github.com/beamivalice/sushi
- Release Sushi v1.3.0: https://github.com/beamivalice/sushi/releases/tag/v1.3.0
- Paper referenciado (arXiv 2605.14386): https://arxiv.org/abs/2605.14386
- Paper referenciado (arXiv 2609.20269): https://arxiv.org/abs/2609.20269
