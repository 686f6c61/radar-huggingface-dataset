# FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF

## Resumen

POCKET-Qwen3.8-Flash-Next-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen3.8-Flash-Next, publicada por FINAL-Bench bajo la colección POCKET. El modelo base, desarrollado por Qwen (Alibaba), es un transformer de tipo mixture-of-experts con 176.943.899.520 parámetros totales (aproximadamente 180B) y unos 6B de parámetros activos por token, distribuidos en 512 expertos de los que se activan 10 por paso. La aportación de FINAL-Bench es un empaquetado orientado a ejecución local en hardware de consumo, con cuantización Q4_K_M y un tamaño de fichero de 111 GiB repartido en tres shards.

El interés de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de escala frontera en un portátil de consumo (RTX 5060 Laptop de 8 GB de VRAM y 32 GB de RAM) mediante memory-mapping de llama.cpp, con velocidades medidas de 4,17 ± 0,17 tok/s en generación. No es una velocidad apta para chat interactivo prolongado, pero sí para respuestas cortas en entornos privados sin conexión a la nube.

La licencia es Qwen Community 1.0, lo que condiciona el uso comercial. El repositorio tiene 219,3 GB de tamaño total (incluyendo múltiples cuantizaciones), 5.854 descargas y 61 likes en el momento de la consulta, con última actualización el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 512 expertos, 10 activos por token |
| Parametros totales | 176.943.899.520 (aprox. 180B) |
| Parametros activos | Aprox. 6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q4_K_M-v2 (variantes documentadas en la model card) |
| Idiomas soportados | no disponible (la model card incluye etiqueta `korean` y un ejemplo de prompt en coreano) |
| Licencia | Qwen Community 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (tres shards para Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos con 176.943.899.520 parámetros totales y aproximadamente 6B activos por token. Según la información del repositorio, se activan 10 de los 512 expertos en cada paso, lo que reduce el coste computacional por token en más de un orden de magnitud respecto a un modelo denso del mismo tamaño. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta ninguna innovación específica de atención o decodificación más allá de la propia arquitectura MoE.

La contribución técnica del repositorio es el empaquetado para llama.cpp: los pesos se distribuyen en formato GGUF con cuantización Q4_K_M, y la ejecución se apoya en memory-mapping para que solo las capas siempre activas residan en VRAM, mientras los expertos permanecen en RAM y en SSD NVMe. El autor documenta un hallazgo contraintuitivo medido: saturar la VRAM de 8 GB degrada el rendimiento (de 4,1 GB a 7,9 GB de VRAM usada, la velocidad cae de 3,10 a 1,75 tok/s) porque el driver empieza a paginar VRAM a RAM del sistema. La configuración recomendada usa `-ngl 99` con `-ot "exps=CPU"` para forzar los expertos a CPU.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.8-Flash-Next (no se detallan capacidades específicas en la model card).
- Ejecución local en dispositivo (`on-device`, `local-llm`), sin servidor ni servicios en la nube.
- Despliegue en GPU de consumo con offload parcial a CPU y SSD (`consumer-gpu`, `offload`).
- Soporte de coreano, evidenciado por la etiqueta `korean` y el prompt de ejemplo `안녕하세요`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración con APIs compatibles con llama.cpp.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia privada en portátil sin conexión: el modelo permite mantener conversaciones y resolver consultas sobre documentos sensibles sin enviar datos a la nube, gracias a que los 111 GiB de pesos se ejecutan íntegramente en local con llama.cpp.
- Procesamiento de texto en entornos con restricciones de red: en instalaciones aisladas (industria, defensa, investigación) donde no se permite tráfico saliente, el modelo ofrece capacidad de un modelo de 180B sin depender de APIs externas.
- Generación de respuestas cortas en herramientas de línea de comandos: con 4,17 tok/s en generación, encaja en flujos donde se piden salidas breves (resúmenes de una frase, clasificaciones, extracción de campos) y la latencia de prompt no es crítica.
- Prototipado y evaluación de modelos frontera en hardware de consumo: investigadores pueden comparar el comportamiento de un MoE de 180B con modelos más pequeños sin presupuesto de GPU de datacenter, usando la cuantización Q4_K_M como referencia reproducible.
- Traducción y asistencia en coreano: la etiqueta `korean` y el ejemplo de la model card sugieren uso para tareas de texto en ese idioma, aunque no se especifica la cobertura multilingüe completa.
- Experimentación educativa sobre arquitecturas MoE: el repositorio documenta con mediciones reales cómo funciona el offload de expertos, la paginación de VRAM y el impacto de los hilos de CPU, lo que lo convierte en material didáctico para entender el despliegue de MoE en local.
- Procesamiento por lotes de baja urgencia: dado el bajo throughput (1,02 tok/s en prompt processing con 8 hilos), es adecuado para trabajos que se ejecutan durante horas sin interacción humana, como anotación o generación de borradores.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares). Sí incluye mediciones de rendimiento de inferencia realizadas con llama-bench el 16 de septiembre de 2026, con dos repeticiones por configuración, en un Samsung Galaxy Book6 Ultra (RTX 5060 Laptop de 8 GB, 32 GB de RAM, Intel Core Ultra 7 356H de 16 núcleos, NVMe de 1,6 GB/s):

| Build | Hilos | Generación (tg256) | Prompt (pp64) | VRAM usada |
|---|---|---|---|---|
| Q4_K_M | 8 | 4,17 ± 0,17 tok/s | 1,02 ± 0,12 tok/s | 4,1 GB |
| Q4_K_M | 4 | 2,80 ± 0,56 tok/s | 1,18 ± 0,06 tok/s | 4,1 GB |
| Q4_K_M-v2 | 8 | 2,93 ± 1,92 tok/s | 1,21 ± 0,03 tok/s | 3,7 GB |
| Q4_K_M-v2 | 4 | 2,55 ± 0,14 tok/s | 2,32 ± 0,27 tok/s | 3,7 GB |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,1 GB con Q4_K_M y 8 hilos; 3,7 GB con Q4_K_M-v2. El autor advierte explícitamente de no llenar los 8 GB de VRAM, ya que el rendimiento cae de 3,10 a 1,75 tok/s al pasar de 4,1 a 7,9 GB por paginación del driver.
- RAM: 32 GB es el mínimo medido (31,4 GB utilizables). El fichero de 111 GiB es 3,5 veces la RAM del portátil, y funciona gracias al memory-mapping desde SSD NVMe. En una máquina de 64 GB, más parte del modelo permanece en RAM y debería ser más rápido (no medido por el autor).
- Almacenamiento: SSD NVMe con al menos 111 GiB libres para Q4_K_M; el autor mide 1,6 GB/s de lectura secuencial.
- GPU recomendadas: RTX 5060 Laptop de 8 GB es la configuración medida. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, parcialmente, con offload de expertos a CPU y SSD. No cabe entero en ninguna GPU de consumo.
- Opciones de despliegue: llama.cpp stock (llama-cli, llama-bench). El repositorio está etiquetado como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 4,17 tok/s de generación y 1,02 tok/s de procesamiento de prompt en la configuración medida. El autor califica la velocidad como "velocidad de lectura para respuestas cortas, no velocidad de chat para respuestas largas", y recomienda prompts breves.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| POCKET-Qwen3.8-Flash-Next-GGUF | 176,9B | Aprox. 6B | no disponible | Qwen Community 1.0 | GGUF, llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base) | 176,9B | Aprox. 6B | no disponible | Qwen Community 1.0 | Pesos originales en Hugging Face |
| POCKET-35B-GGUF (misma familia) | no disponible | no disponible | no disponible | no disponible | GGUF, llama.cpp |
| POCKET-26B-GGUF (misma familia) | no disponible | no disponible | no disponible | no disponible | GGUF, llama.cpp |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad con alternativas de la misma categoría. Las variantes POCKET-35B y POCKET-26B de la misma familia se ofrecen como builds más ligeros, pero la información proporcionada no detalla sus especificaciones.

## Limitaciones y advertencias

- Velocidad de inferencia muy baja: 4,17 tok/s en generación y 1,02 tok/s en prompt processing hacen inviable el chat interactivo con respuestas largas o prompts extensos.
- El procesamiento de prompt es especialmente lento; el autor recomienda mantener los prompts cortos.
- Riesgo de degradación por configuración incorrecta: llenar la VRAM empeora el rendimiento por paginación del driver; es necesario usar la configuración documentada (`-ngl 99 -ot "exps=CPU"`).
- Dependencia de SSD NVMe rápido: el modelo se apoya en memory-mapping desde disco; un almacenamiento más lento degradará aún más el throughput.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de seguridad en la información disponible.
- Cobertura de idiomas no especificada; solo hay evidencia de coreano por etiqueta y ejemplo.
- Longitud de contexto no disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- Licencia Qwen Community 1.0: es una licencia "other" con nombre propio, no una licencia open source estándar; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.
- El repositorio incluye múltiples builds y cuantizaciones; conviene verificar el shard correcto (`-00001-of-00003.gguf`) al lanzar llama-cli.
- Las mediciones provienen de una única máquina y dos repeticiones; la varianza en Q4_K_M-v2 con 8 hilos es alta (± 1,92 tok/s), lo que indica inestabilidad en esa configuración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Colección POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family-699987b1f652864af0122193
- Colección Aether Foundation: https://huggingface.co/collections/FINAL-Bench/aether-foundation-model-6a5c7f2fa1a4165c0414e53a
- Colección VKAE Accelerated: https://huggingface.co/collections/FINAL-Bench/vkae-accelerated-6a47231d7e7999dd8227675a
- Build POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Build POCKET-26B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- Build POCKET-KR-GGUF: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- Build POCKET-KR-MLX (iPhone): https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- Build POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Build POCKET-Image-Zimage: https://huggingface.co/FINAL-Bench/POCKET-Image-Zimage
- Build POCKET-Zimage-CPU: https://huggingface.co/FINAL-Bench/POCKET-Zimage-CPU
- Space POCKET-Zimage-CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-Zimage-CPU
- Modelo POCKET-Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Modelo Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- llama.cpp: https://github.com/ggml-org/llama.cpp
