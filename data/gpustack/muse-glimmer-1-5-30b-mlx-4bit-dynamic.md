# gpustack/Muse-Glimmer-1.5-30B-MLX-4bit-dynamic

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit-dynamic es una cuantización dinámica de precisión mixta en formato MLX del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `gpustack`. El checkpoint está pensado para ejecutarse en Apple Silicon y se recomienda su uso con Genie, el motor de inferencia de un solo binario de gpustack, que carga automáticamente el drafter especulativo incluido.

La cuantización aplica empaquetado afín de MLX con `group_size = 64` (método RTN) y una política de precisión por módulo: 8 bits para `lm_head` y `embed_tokens`, 6 bits para las proyecciones de atención y MLP críticas (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`) y 4 bits para el resto. La torre de visión se conserva íntegra en BF16, lo que mantiene la calidad en tareas de imagen-texto.

El resultado pesa aproximadamente 20,46 GiB repartidos en 12 shards de safetensors, e incorpora en el subdirectorio `speculator/` el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` para decodificación especulativa. La licencia es Apache 2.0, tanto para el modelo objetivo como para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `muse_glimmer` multimodal, con torre de visión y adaptador de proyección) |
| Parametros totales | no disponible (etiqueta de 30B en el nombre; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, `group_size = 64`, método RTN; precisión mixta dinámica: 8 bits (`Q8G64`) en `lm_head` y `embed_tokens`, 6 bits (`Q6G64`) en 260 módulos de proyección, 4 bits (`Q4G64`) en el resto; torre de visión y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, alineados a cabecera de 64 bytes, 12 shards, ~20,46 GiB) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `meta-models/Muse-Glimmer-1.5-30B`, de arquitectura `muse_glimmer`, orientado a la tarea `image-text-to-text`. La información disponible no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni el volumen o composición de los datos de entrenamiento del modelo original; tampoco se documenta si hubo fases de RLHF o DPO.

La innovación principal de esta publicación es la propia cuantización: un esquema de precisión mixta con anulaciones por módulo declaradas en `config.json` (2 módulos a 8 bits, 260 a 6 bits y el resto a 4 bits), con empaquetado afín estándar de MLX y sin claves de relleno virtual. Se preservan en BF16 la torre de visión, el adaptador de proyección, las normas y cuatro RMSNorms de capa. Además, se incluye el modelo asistente `Muse-Glimmer-1.5-30B-assistant` bajo `speculator/` para habilitar decodificación especulativa, que Genie carga de forma automática.

## Capacidades

- Generación de texto en modo conversacional (`conversational`).
- Comprensión de imagen y texto combinados (`image-text-to-text`), gracias a la torre de visión conservada en BF16.
- Decodificación especulativa mediante el drafter incluido en `speculator/`, con ganancia potencial de latencia en inferencia autoregresiva.
- Ejecución nativa en Apple Silicon a través de MLX y del motor Genie, con kernels Metal / Metal 4 enrutados por hardware, dimensionado automático de contexto en memoria unificada y caché de prefijos radix sin copia.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo de razonamiento explícito: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imágenes y texto y responder en conversación; la torre de visión en BF16 evita la degradación típica de cuantizar el encoder, lo que lo hace adecuado para prototipos de análisis de capturas, documentos escaneados o diagramas sin salir del equipo.
- Inferencia privada en Apple Silicon: al ejecutarse con MLX y Genie sobre memoria unificada, permite desplegar un modelo de 30B cuantizado a ~20,46 GiB en un Mac con RAM suficiente, sin depender de servicios en la nube ni enviar datos sensibles a terceros.
- Servicio local con API compatible con OpenAI: `genie start --model-hf ...` levanta el modelo en segundo plano con endpoint y logs gestionados (`genie ps`, `genie logs -f`, `genie stop`), lo que facilita integrarlo como backend de una aplicación de escritorio o de un entorno de desarrollo.
- Generación de código asistida en el editor: el modelo puede atender peticiones de generación de código (el ejemplo de la model card es una función Fibonacci en Python) mediante `genie generate` o el endpoint local, con la ventaja de la decodificación especulativa para reducir la latencia percibida.
- Evaluación de cuantizaciones en pipelines de investigación: al exponer una política de precisión mixta documentada por módulo, sirve como referencia para comparar calidad frente al modelo base en BF16 en tareas de visión y lenguaje.
- Prototipado de agentes multimodales en local: la combinación de conversación, imagen y un drafter especulativo permite iterar sobre flujos de razonamiento multi-paso sin coste de API, aunque la ausencia de datos sobre tool calling obliga a validar esa capacidad empíricamente.
- Automatización de tareas de documentación técnica: descripción de figuras, extracción de información de capturas y resúmenes de material visual en un flujo por lotes ejecutado con `genie generate`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 20,46 GiB de pesos en 12 shards; el consumo real de memoria unificada será mayor por la caché KV, el contexto y el drafter incluido en `speculator/`. El tamaño del repo es de 27,5 GB.
- Plataforma: exclusivamente Apple Silicon. La model card indica macOS 14.0+ compatible y macOS 26.0+ recomendado, además de Node.js 18+ para instalar Genie.
- GPU recomendadas: no se especifican modelos concretos; al tratarse de MLX sobre memoria unificada, la viabilidad depende de la RAM del Mac. No aplica a GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para alojar ~20,46 GiB de pesos más el contexto y el drafter; el umbral exacto de RAM no está documentado.
- Opciones de despliegue: Genie (recomendado, con `genie serve`, `genie start` y `genie generate`), instalable vía `npm install -g --ignore-scripts @gpustack/genie`; también es compatible con el ecosistema MLX / `mlx-vlm` por su formato y etiquetas. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se espera mejora por la decodificación especulativa con el drafter incluido, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Muse-Glimmer-1.5-30B-MLX-4bit-dynamic | no disponible (etiqueta 30B) | no disponible | MLX 4-bit dinámica mixta (~20,46 GiB) | Apache 2.0 | Hugging Face, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B | no disponible (etiqueta 30B) | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | BF16 original (drafter) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a los tres checkpoints de la misma familia.

## Limitaciones y advertencias

- El recuento de parámetros está sin verificar; el sufijo "30B" del nombre no debe usarse para inferir el tamaño real de los pesos ni la VRAM necesaria.
- La cuantización a 4 bits en la mayor parte de las proyecciones puede degradar la calidad frente al modelo base en BF16; no se publican evaluaciones que cuantifiquen esa pérdida.
- El checkpoint está atado a Apple Silicon y al formato MLX; no es directamente utilizable en GPUs NVIDIA, AMD ni en servidores x86 convencionales.
- La model card recomienda Genie como motor principal; el uso con otras herramientas MLX no está documentado ni validado por el autor.
- No hay información sobre idiomas soportados, longitud de contexto, sesgos, riesgo de alucinación ni capacidades de tool calling; deben validarse antes de usar el modelo en producción.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base y del drafter, ambos también Apache 2.0 según la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint fue creado y actualizado el 2026-12-20; se trata de una publicación reciente sin validación comunitaria.
- El drafter especulativo añade consumo de memoria adicional al del modelo objetivo, que debe tenerse en cuenta al dimensionar el equipo.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Muse-Glimmer-1.5-30B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Genie: https://github.com/gpustack/genie
