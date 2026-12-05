# gabrielcosi/Muse-Glimmer-30B-NVFP4-GGUF

## Resumen

Muse-Glimmer-30B-NVFP4-GGUF es una conversión a formato GGUF del modelo multimodal Muse-Glimmer-30B, publicada por el usuario gabrielcosi. El modelo original lo desarrolla Meta Superintelligence Lab y se publicó en agosto de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29.600 millones de parámetros (27.854.795.072 según los safetensors del repositorio) con un encoder de percepción dedicado de unos 1.800 millones de parámetros, destilado de Muse Spark y orientado a tareas agénticas autónomas que puedan ejecutarse en hardware de consumo.

La relevancia de esta ficha concreta está en el formato: el repositorio redistribuye los pesos en NVFP4 (formato nativo de tensor cores en NVIDIA Blackwell, SM120) convertidos con llama.cpp desde RedHatAI/Muse-Glimmer-30B-NVFP4, junto con el proyector multimodal y el drafter de decodificación especulativa en k-quant. El resultado son tres ficheros que permiten un despliegue local completo con llama-server, incluyendo entrada intercalada de texto e imagen y contexto de 131.072 tokens o más.

Es importante advertir que la model card del conversor documenta un fallo conocido: las versiones estándar de llama.cpp cargan el fichero pero devuelven el mismo token para cualquier prompt, porque el grafo de muse-glimmer descarta las escalas por tensor NVFP4 en la puerta de atención y en las proyecciones FFN. El autor publica un parche de cuatro líneas y una imagen de contenedor con llama-server parcheado para Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | 27.854.795.072 (aprox. 29,6B incluyendo encoder de vision) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | NVFP4 convertido a GGUF Q8_0 (fichero principal); mmproj y dflash en k-quant |
| Idiomas soportados | Mas de 100 idiomas en entrenamiento (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors y NVFP4 |

Detalles adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atención [Local, Local, Local, Global] con ventana deslizante de 2048, atención con puerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 aplicado solo en capas locales. Vocabulario de 202.048 tokens (200.000 BPE mas 2.048 especiales). Encoder de percepción: ViT-G/14 de 50 capas, anchura 1536, patch 14, hasta 4.096 tokens visuales por imagen. Fecha de corte de conocimiento: 4 de enero de 2026.

Ficheros del repositorio (tamaño total del repo: 20,1 GB):

| Fichero | Tamano |
|---|---|
| Muse-Glimmer-30B-NVFP4-Q8_0.gguf | 15,9 GiB |
| Muse-Glimmer-30B-mmproj-kquant.gguf | 1,30 GiB |
| Muse-Glimmer-30B-dflash-kquant.gguf | 1,52 GiB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con atención híbrida local/global: tres capas de atención local con ventana deslizante de 2048 seguida de una capa global, patrón que se repite a lo largo de las 52 capas. Usa GQA con ratio 16:1 (32 cabezas de consulta frente a 2 de clave/valor), atención con puerta y SwiGLU en las FFN. El encoder de percepción es un ViT-G/14 de 50 capas y anchura 1536 que procesa hasta 4.096 tokens visuales por imagen, lo que permite razonar sobre capturas de pantalla, gráficos y documentos. La salida es exclusivamente texto.

El entrenamiento se realizó sobre contenido multimodal procedente de datos públicos, datos de terceros e información de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, y tampoco especifica si hubo RLHF, DPO u otra etapa de alineación posterior. El modelo se presenta como destilado de Muse Spark y está optimizado explícitamente para despliegue local: los pesos se comprimen a aproximadamente 4 bits para que el modelo de lenguaje quede por debajo de 20 GB y deje margen para la caché KV, el encoder de percepción y el drafter de decodificación especulativa dentro de un envelope de 24 o 32 GB de VRAM.

La innovación operativa más destacable de esta conversión es el soporte de decodificación especulativa mediante el drafter dflash (`--spec-type draft-dflash`, con `--spec-draft-n-max 15`), que acelera la generación sin cambiar la distribución de salida. El formato NVFP4 se ejecuta de forma nativa en tensor cores de NVIDIA Blackwell (SM120) y también cuenta con soporte en el backend de CPU.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Comprensión multimodal de entrada: texto e imágenes intercaladas (capturas de pantalla, gráficos, documentos), con salida solo de texto.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos prolongados.
- Recuperación de fallos: cuando una llamada a herramienta falla o devuelve un resultado inesperado, el modelo diagnostica el error y reintenta en lugar de detenerse.
- Finalización de tareas agénticas de extremo a extremo en scaffolds como OpenClaw, Hermes Agent y otros patrones de orquestación.
- Esfuerzo de razonamiento controlable: permite seleccionar el equilibrio entre calidad y velocidad.
- Capacidades multilingües: entrenado con datos de más de 100 idiomas.
- Escritura y depuración de código dentro de entornos agénticos (evaluado en SWE-Bench, según la model card).

## Casos de uso

- Agentes autónomos locales de resolución de tareas: el modelo puede ejecutar flujos completos de varios pasos con llamadas a herramientas y recuperación de errores, sin conexión a la nube, gracias a su contexto de 131.072 tokens y a su entrenamiento específico en DeepSearch QA, MCP-Atlas y τ3-Bench.
- Automatización de soporte técnico con capturas de pantalla: el encoder de percepción permite interpretar imágenes de errores o interfaces junto al texto de la conversación, lo que resulta adecuado para diagnóstico guiado en aplicaciones de escritorio.
- Agente de ingeniería de software: con soporte de tool calling y evaluación en SWE-Bench, puede integrarse en pipelines de CI/CD para leer trazas, proponer parches y depurar fallos dentro de un scaffold agéntico.
- Análisis de documentos y gráficos en local: extracción de conclusiones de informes con tablas o figuras, procesando hasta 4.096 tokens visuales por imagen, útil en entornos con requisitos de confidencialidad que impiden usar APIs externas.
- Orquestación de herramientas MCP: al manejar esquemas de funciones precisos y flujos extensos, encaja como motor de un servidor MCP-Atlas que encadene decenas de llamadas manteniendo coherencia.
- Asistente multilingüe de atención al cliente: el entrenamiento en más de 100 idiomas y la ventana de contexto larga permiten gestionar conversaciones multi-turno con historial extenso y documentación adjunta.
- Despliegue en estaciones de trabajo con GPU Blackwell: el formato NVFP4 y el drafter dflash permiten servir el modelo con llama-server en un envelope de 24-32 GB, con latencia reducida por decodificación especulativa.

## Benchmarks y rendimiento

La model card menciona que el modelo se entrena y evalúa en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no publica cifras numéricas de resultados en la información disponible. Tampoco se proporcionan datos de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal Q8_0 ocupa 15,9 GiB; sumando mmproj (1,30 GiB) y dflash (1,52 GiB) se superan los 18,7 GiB de pesos, a lo que hay que añadir la caché KV y overhead. La model card del modelo original indica que la versión de aproximadamente 4 bits cabe en un envelope de 24 o 32 GB.
- GPU recomendadas: NVIDIA Blackwell (SM120) para aprovechar NVFP4 de forma nativa en tensor cores; el backend de CPU de llama.cpp también soporta el formato. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: el modelo original está diseñado para ejecutarse en hardware de consumo dentro de 24-32 GB; esta conversión concreta, al estar en Q8_0 sobre NVFP4, requiere más memoria que una cuantización de 4 bits típica.
- Opciones de despliegue: llama.cpp / llama-server con el parche indicado, o la imagen `ghcr.io/gabrielcosi/containers/llama-server` para Blackwell. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles numéricamente; se indica que la decodificación especulativa con dflash (`--spec-draft-n-max 15`) reduce la latencia de generación.

Comando de referencia de la model card:

```
llama-server \
  --model Muse-Glimmer-30B-NVFP4-Q8_0.gguf \
  --mmproj Muse-Glimmer-30B-mmproj-kquant.gguf \
  --spec-type draft-dflash \
  --spec-draft-model Muse-Glimmer-30B-dflash-kquant.gguf \
  --spec-draft-n-max 15 \
  --jinja --flash-attn on --n-gpu-layers 99
```

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card cita el modelo base meta-models/Muse-Glimmer-30B y la versión NVFP4 de RedHatAI como referencias directas, pero sin cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-30B-NVFP4-GGUF (esta ficha) | 27,85B (29,6B con vision) | 131.072+ | Apache 2.0 | GGUF (Q8_0 sobre NVFP4) |
| meta-models/Muse-Glimmer-30B | aprox. 29,6B | 131.072+ | Apache 2.0 | safetensors |
| RedHatAI/Muse-Glimmer-30B-NVFP4 | aprox. 29,6B | 131.072+ | Apache 2.0 | NVFP4 |

## Limitaciones y advertencias

- Fallo crítico con llama.cpp estándar: el grafo de muse-glimmer descarta las escalas por tensor NVFP4 en la puerta de atención y en las proyecciones FFN (issue ggml-org/llama.cpp#27178), lo que provoca que el modelo devuelva el mismo token para cualquier prompt. Es obligatorio aplicar el parche de cuatro líneas o usar la imagen parcheada del autor.
- La cuantización Q8_0 sobre NVFP4 no equivale a una cuantización de 4 bits convencional: el fichero principal pesa 15,9 GiB, por encima de la cifra de "menos de 20 GB" del modelo original, lo que reduce el margen para caché KV en GPUs de 24 GB.
- El rendimiento óptimo de NVFP4 depende de NVIDIA Blackwell (SM120); en otras GPU o en CPU el comportamiento puede diferir en latencia y throughput.
- No se publican cifras de benchmarks en la información disponible, por lo que no es posible verificar cuantitativamente las capacidades declaradas (DeepSearch QA, MCP-Atlas, τ3-Bench, SWE-Bench).
- La model card no detalla la composición del dataset ni las etapas de alineación (RLHF/DPO), lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de recuperación de información y en la interpretación de imágenes.
- Entrada multimodal limitada a texto e imagen; no hay soporte de audio ni salida de imagen.
- Fecha de corte de conocimiento en enero de 2026: cualquier información posterior no está cubierta.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento de terceros citados en la model card.
- El repositorio tiene un volumen de descargas bajo (187) y ningún "like", lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrielcosi/Muse-Glimmer-30B-NVFP4-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Version NVFP4 de referencia: https://huggingface.co/RedHatAI/Muse-Glimmer-30B-NVFP4
- GGUF oficial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Issue de llama.cpp sobre las escalas NVFP4: https://github.com/ggml-org/llama.cpp/issues/27178
- Parche del autor: https://github.com/gabrielcosi/containers/blob/main/apps/llama-server/patches/0002-muse-glimmer-nvfp4-scales.patch
- Imagen de llama-server parcheada: https://github.com/gabrielcosi/containers/tree/main/apps/llama-server
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Referencia arXiv adicional citada en los tags: https://arxiv.org/abs/2602.06036
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
