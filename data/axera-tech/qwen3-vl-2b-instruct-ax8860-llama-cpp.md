# AXERA-TECH/Qwen3-VL-2B-Instruct-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3-VL-2B-Instruct-AX8860-llama.cpp es una distribución empaquetada del modelo Qwen3-VL-2B-Instruct de Alibaba Qwen, adaptada por Axera Semiconductor para ejecutarse sobre la NPU de cuatro núcleos del SoC AX8860 mediante llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos y un conjunto de kernels específicos de hardware que permiten inferencia multimodal (texto e imagen) en un chip de borde (edge) de bajo consumo. El paquete incluye los pesos GGUF cuantizados, los binarios de llama.cpp para aarch64, los kernels axmodel y scripts de ejecución y benchmark.

El modelo base Qwen3-VL-2B-Instruct es un transformer vision-language de aproximadamente 2.030 millones de parámetros (2,03 B) que combina una torre de lenguaje con un codificador visual ViT. En esta distribución, la torre de texto se cuantiza a NVFP4 (1,3 GB) mientras que el codificador visual se mantiene en BF16 (0,8 GB), lo que reduce el peso total del repositorio a unos 2,2 GB y hace viable el despliegue en un dispositivo de borde con memoria limitada.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo multimodal con capacidades de comprensión de imagen y servicio compatible con la API de OpenAI directamente sobre una NPU dedicada, sin GPU. Los datos publicados por el autor reportan 5583,9 tokens/s en prefill de prompt largo y 104,5 tokens/s en decodificación de texto, con un consumo de CMM de 3119 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (torre de lenguaje + codificador visual ViT), ejecutado con llama.cpp sobre NPU AX8860 |
| Parametros totales | 2.031.740.101 (2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 9216 celdas por defecto (configurable con `CTX=<n>`) |
| Tipos de cuantizacion | NVFP4 para la torre de texto; BF16 para el codificador visual |
| Idiomas soportados | no disponible (la model card no detalla la lista; el modelo base Qwen3-VL es multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen3vl2b-nvfp4.gguf`, `qwen3vl2b-mmproj-bf16.gguf`) más kernels axmodel |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, un transformer multimodal que empareja una torre de lenguaje con un codificador visual tipo ViT para tareas image-text-to-text. Esta distribución no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO), por lo que esos datos deben consultarse en la model card original de Qwen. La adaptación de Axera se limita a la conversión y optimización para el hardware: cuantización NVFP4 de la torre de texto, mantenimiento del codificador visual en BF16 y compilación de kernels específicos para los cuatro núcleos NPU del AX8860.

La innovación técnica principal es la integración de kernels axmodel dedicados: un kernel ViT de 4 núcleos, un kernel de prefill de 256 filas fijas y un kernel de decode de 1 fila. El prefill está fijado a 256 filas, por lo que debe mantenerse `-b 256 -ub 256`; lotes mayores se reenvían desde el host por paginación. La gestión de imágenes utiliza `--image-max-tokens 112 --mmproj-linear-pos`, parámetros ya incluidos en `run.sh`. El servidor está pensado para concurrencia única (`-np 1`) porque una sola petición ocupa los cuatro núcleos NPU.

## Capacidades

- Generación de texto conversacional en formato chat multi-turno.
- Comprensión de imágenes (image-text-to-text): descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Servicio compatible con la API de OpenAI mediante `llama-server`, lo que facilita la integración con clientes existentes.
- Ejecución de inferencia en NPU de borde sin GPU, con binarios aarch64 incluidos (`llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-perplexity`, `llama-bench`).
- Soporte de plantilla de chat mediante `chat_template.jinja`.
- Evaluación de perplejidad incluida (`ppl_zh.txt`, `llama-perplexity`).
- Capacidades multilingües: no detalladas en la información disponible; el modelo base Qwen3-VL es multilingüe, pero la model card de esta distribución no especifica la lista de idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Visión artificial en dispositivos de borde: el modelo puede describir o interpretar imágenes capturadas por cámaras conectadas al AX8860, procesando 112 tokens de imagen por petición con un prefill de 44,7 ms, adecuado para inspección visual en tiempo casi real.
- Asistencia conversacional embebida: con 104,5 tokens/s de decodificación y contexto de 9216 celdas, puede gestionar diálogos multi-turno en kioscos, electrodomésticos o terminales industriales sin conexión a la nube.
- Automatización documental con OCR visual: al aceptar imágenes y texto, puede extraer y resumir información de documentos escaneados o fotografías en un flujo local, evitando enviar datos sensibles a servidores externos.
- Servicio local compatible con OpenAI: mediante `llama-server` en el puerto configurado (por ejemplo 18700), se puede exponer el modelo a aplicaciones que ya usan la API de OpenAI, facilitando prototipado rápido en hardware de borde.
- Control de calidad en líneas de producción: la combinación de NPU de bajo consumo y comprensión de imagen permite clasificar o describir defectos visuales en tiempo real dentro de la propia planta.
- Evaluación y benchmarking de hardware: los scripts `bench.sh` y los binarios `llama-bench`/`llama-perplexity` permiten medir throughput, latencia y perplejidad del SoC AX8860 para comparativas de plataformas de inferencia en el borde.
- Asistentes de accesibilidad: descripción de escenas para personas con discapacidad visual en dispositivos portátiles, gracias al reducido consumo de memoria (3119 MB de CMM) y a la ejecución local.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con `sh bench.sh` en una AX8860 con decodificación greedy, `-b 256 -ub 256` y contexto de 9216 celdas:

| Metrica | Valor |
|---|---|
| Carga del servidor | 6 s |
| Prefill de prompt corto (14 tokens) | 32,1 ms hasta el primer token |
| Prefill de prompt largo (1592 tokens) | 285,1 ms (5583,9 tokens/s) |
| Decodificación de texto (prompt corto) | 104,5 tokens/s |
| Decodificación de texto (prompt largo) | 87,9 tokens/s |
| Petición con imagen (125 tokens de prompt, 112 de imagen) | prefill 44,7 ms (2796,6 tokens/s), decode 105,2 tokens/s |
| Ocupación de CMM | 3119 MB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Axera AX8860 con NPU de cuatro núcleos; requiere el runtime de placa en `/opt/lib` (mediciones realizadas con SDK V0.9.0).
- Memoria: aproximadamente 3119 MB de CMM ocupados durante la inferencia; el repositorio completo pesa 2,2 GB (1,3 GB de pesos NVFP4 + 0,8 GB de codificador visual BF16).
- GPU dedicadas: no aplica; esta distribución está compilada para la NPU AX8860, no para CUDA.
- GPU de consumo: no aplica para este paquete concreto; el modelo base Qwen3-VL-2B podría ejecutarse en GPUs de consumo mediante otras distribuciones GGUF, pero no es el propósito de esta.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI), `llama-cli`, `llama-completion`, `llama-mtmd-cli` (multimodal), todos incluidos como binarios aarch64 estáticamente enlazados salvo las bibliotecas del sistema de placa.
- Concurrencia: se recomienda `-np 1`, ya que una petición utiliza los cuatro núcleos NPU.
- Latencia y throughput: 6 s de carga, 32,1 ms hasta el primer token en prompt corto, 104,5 tokens/s de decodificación, 5583,9 tokens/s de prefill en prompt largo (según el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3-VL-2B-Instruct-AX8860-llama.cpp | 2,03 B | 9216 celdas | GGUF NVFP4/BF16 + kernels axmodel para NPU AX8860 | apache-2.0 | Optimizado para NPU de borde; throughput medido en AX8860 |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | 2,03 B | no disponible en esta ficha | safetensors (transformers) | apache-2.0 | Referencia de calidad; requiere GPU o CPU para inferencia |
| Otras distribuciones GGUF de Qwen3-VL-2B | 2,03 B | según configuración de llama.cpp | GGUF (diversas cuantizaciones) | apache-2.0 | Ejecutables en CPU/GPU convencionales; no aprovechan la NPU AX8860 |

No se dispone de datos de benchmarks de calidad para establecer una comparación numérica de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete está compilado exclusivamente para la NPU AX8860; no funciona en GPU convencionales ni en CPU genéricas sin recompilar.
- Requiere el runtime de placa en `/opt/lib` (SDK V0.9.0 según las mediciones); versiones distintas del SDK pueden alterar el rendimiento o la compatibilidad.
- Concurrencia limitada: al ocupar los cuatro núcleos NPU una sola petición, se recomienda `-np 1`; no es adecuado para servir cargas concurrentes altas.
- Restricción de batch en prefill: el kernel de prefill está fijado a 256 filas, por lo que hay que mantener `-b 256 -ub 256`; lotes mayores se reenvían desde el host con posible sobrecoste.
- Contexto máximo por defecto de 9216 celdas, configurable pero sujeto a la asignación de KV de llama.cpp y a la memoria disponible.
- Idiomas soportados no especificados en la model card de esta distribución; debe verificarse contra el modelo base antes de usarlo en producción multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje de 2 B de parámetros; la comprensión visual puede fallar en imágenes complejas o de baja calidad.
- Sesgos: no documentados en la información disponible; heredables del modelo base Qwen3-VL-2B-Instruct.
- Licencia apache-2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de llama.cpp incluidas.
- Los archivos descargados de Hugging Face pueden perder permisos de ejecución; el autor recomienda invocar los scripts con `sh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-VL-2B-Instruct-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de llama.cpp utilizado para la compilación: https://github.com/ZHEQIUSHUI/llama.cpp
- Axera Semiconductor (sitio corporativo): https://axera-tech.com/en
- Producto Axera M57: https://www.axera-tech.com/en/product/2826.html
