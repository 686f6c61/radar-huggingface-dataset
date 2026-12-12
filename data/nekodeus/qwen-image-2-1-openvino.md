# Nekodeus/qwen-image-2.1-openvino

## Resumen

Qwen-Image-2.1 OpenVINO es una conversión al formato OpenVINO IR del modelo Qwen/Qwen-Image-2.1, un modelo unificado de generación de imágenes a partir de texto y de edición de imágenes guiada por instrucciones. La conversión la ha realizado el usuario Nekodeus y aplica cuantización de solo pesos a INT4 mediante NNCF, con el objetivo de que el modelo quepa en una GPU de 8 GB de VRAM (Intel Arc A750) sin dejar de poder ejecutarse en CPU. El resultado es un repositorio de aproximadamente 4,6 GB de pesos que integra todos los componentes del pipeline (transformer, codificadores de texto para texto-a-imagen y para imagen-a-imagen, codificador y decodificador VAE, codificador visual para las entradas de edición, procesador y planificador).

El interés de esta ficha es doble: por un lado, documenta una ruta de despliegue de bajo coste para un modelo de difusión de gran tamano; por otro, sirve como ejemplo de cómo `optimum-cli` y OpenVINO GenAI permiten exportar pipelines de difusión completos a un formato de inferencia optimizado para hardware Intel y CPU genérica. La conversión se realizó íntegramente en un kernel de Kaggle sin GPU.

La información publicada por el autor es escasa: no hay datos de benchmarks, ni de composición del dataset de entrenamiento, ni de rendimiento medido. Esta ficha distingue de forma explícita entre los datos verificables del repositorio y los aspectos que quedan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión unificado (transformer + codificador de texto + VAE + codificador visual) exportado a OpenVINO IR |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Solo pesos INT4 (NNCF); activaciones según el trazado original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`), cuantización INT4 |
| Tamano del repositorio | ~4,6 GB |
| Componentes incluidos | transformer, text encoder T2I, text encoder I2I, VAE encoder/decoder, vision encoder, processor (tokenizer + detokenizer), scheduler |
| Librería | `openvino` (OpenVINO GenAI) |
| Herramientas de conversión | `optimum-intel 2.4.0`, `openvino 2026.5.1`, `transformers 5.15.1`, `diffusers 0.42.0` |
| Tarea declarada | `text-to-image` (incluye ruta image-to-image / edición) |
| Hardware objetivo | Intel Arc A750 (8 GB VRAM) y CPU genérica |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen-Image-2.1 es un modelo unificado de difusión que cubre tanto la generación texto-a-imagen como la edición de imágenes por instrucciones. El pipeline exportado incluye un transformer de difusión, dos codificadores de texto (uno para la ruta texto-a-imagen y otro para la ruta imagen-a-imagen), un codificador y decodificador VAE, un codificador visual que procesa las imágenes de entrada en la edición, un procesador con tokenizer y detokenizer, y un planificador de muestreo. Esta separación en submodelos es la que permite a OpenVINO GenAI orquestar las dos rutas con el mismo artefacto.

La conversión aplica cuantización de solo pesos a INT4 con NNCF, manteniendo las activaciones en la precisión del trazado original. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de su carácter unificado para generación y edición.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) con resolución configurable, por ejemplo 1024x1024.
- Edición de imágenes guiada por instrucciones (image editing), usando el codificador visual y el codificador de texto específico para imagen-a-imagen.
- Conversión imagen-a-imagen dentro del mismo pipeline exportado.
- Control del número de pasos de inferencia (`num_inference_steps`), lo que permite ajustar calidad frente a latencia.
- Ejecución en CPU mediante OpenVINO, con aceleración por GPU cuando está disponible.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- No se ha documentado el conjunto de idiomas soportados para los prompts.

## Casos de uso

- Generación de ilustraciones para prototipos: el pipeline permite crear imágenes de 1024x1024 a partir de prompts descriptivos en una GPU de 8 GB, útil para equipos con hardware de gama media que necesitan maquetas visuales rápidas.
- Edición de imágenes en local: la ruta imagen-a-imagen con codificador visual permite aplicar instrucciones de edición sobre una imagen existente sin enviar datos a servicios en la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- Despliegue en portátiles y equipos sin GPU dedicada: al poder ejecutarse solo en CPU mediante OpenVINO, el modelo sirve para demos y pruebas en entornos de desarrollo sin acelerador.
- Integración en aplicaciones de escritorio con hardware Intel: la combinación de OpenVINO con una Arc A750 permite incorporar generación de imágenes en herramientas locales con un presupuesto de VRAM ajustado.
- Evaluación comparativa de cuantización INT4: el repositorio sirve para medir la pérdida de calidad frente al modelo base en flotante, al ser una conversión reproducible con `optimum-cli`.
- Prototipado de pipelines de edición por instrucciones: el doble codificador de texto (T2I e I2I) facilita experimentar con flujos que alternan generación y edición sobre el mismo artefacto.
- Automatización de variaciones visuales por lotes: la API de OpenVINO GenAI permite generar múltiples imágenes con distintos prompts y pasos de inferencia en un mismo proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de calidad (FID, CLIP score), ni latencias, ni throughput medidos para esta conversión INT4.

## Requisitos de hardware

- VRAM estimada: el autor indica que la cuantización INT4 se eligió para caber en 8 GB de VRAM (objetivo Intel Arc A750). El tamano del repositorio es de ~4,6 GB, aunque el consumo en ejecución depende del componente cargado y de la resolución.
- GPU recomendadas: Intel Arc A750 (8 GB) como objetivo declarado; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en GPUs con 8 GB o más de VRAM según el autor; no se especifican modelos concretos de NVIDIA o AMD.
- CPU: ejecutable en cualquier CPU compatible con OpenVINO, sin GPU.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.Text2ImagePipeline`), con soporte de dispositivo "CPU" y aceleración GPU donde esté disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de esta conversión, por lo que la comparación se limita a características estructurales.

| Modelo | Tipo | Cuantización | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1 OpenVINO (esta ficha) | Difusión unificada T2I + edición | INT4 solo pesos | Apache 2.0 | OpenVINO IR | Objetivo 8 GB VRAM / CPU |
| Qwen/Qwen-Image-2.1 (base) | Difusión unificada T2I + edición | Flotante | Apache 2.0 (según repo) | Safetensors / diffusers | Referencia de calidad; sin datos de benchmarks en esta ficha |
| Otros modelos de difusión de la familia Qwen-Image | Difusión | Variable | Apache 2.0 (según repo) | Variable | No disponible en la información proporcionada |

No se han encontrado en la información proporcionada modelos comparables con datos de benchmarks verificables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad de la conversión INT4 frente al modelo base en flotante; la pérdida de fidelidad por cuantización es un riesgo no cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.
- No se documentan sesgos conocidos del modelo base ni del proceso de conversión.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o no fiel al prompt; no se han publicado métricas al respecto.
- Idiomas soportados para los prompts: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen-Image-2.1 y de los componentes incluidos, ya que esta ficha no los detalla.
- La conversión se realizó en un kernel de Kaggle sin GPU; no se documenta si se validó la calidad de las imágenes generadas tras la cuantización.
- Compatibilidad limitada al ecosistema OpenVINO; no hay artefactos GGUF ni safetensors en este repositorio.
- El autor no publica latencias ni requisitos de memoria medidos, solo el objetivo de 8 GB de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/qwen-image-2.1-openvino
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Documentación de OpenVINO GenAI: no disponible en la información proporcionada
- Documentación de optimum-intel: no disponible en la información proporcionada
- Paper del modelo base: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
