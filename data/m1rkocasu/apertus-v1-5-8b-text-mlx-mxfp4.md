# m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp4

## Resumen

Apertus v1.5 8B text MLX MXFP4 es una conversión cuantizada a MXFP4 en formato MLX del modelo base swiss-ai/Apertus-v1.5-8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). Se trata de un modelo de lenguaje de 8.053.338.240 parámetros (unos 8,05B) orientado a generación de texto multilingüe, con una arquitectura transformer de 32 capas, tamaño oculto de 4096, 32 cabezas de atención y 8 cabezas clave-valor (GQA), y una ventana de contexto de hasta 262.144 tokens.

La relevancia de esta ficha concreta radica en que es una build solo de texto, cuantizada a 4 bits (MXFP4, con calibración GPTQ), pensada para ejecutarse localmente en Apple silicon mediante LM Studio, mlx-lm y oMLX. Los pesos ocupan aproximadamente 4,0 GiB en memoria unificada, lo que permite ejecutar un modelo de 8B con contexto largo en Macs de 16 GB y, con contextos más cortos, en equipos de 8 GB. La conversión es independiente del lanzamiento oficial de Apertus y se distribuye bajo licencia Apache 2.0.

El modelo incluye por defecto un modo de deliberación (etiquetas think) que se activa en la plantilla de chat y se desactiva automáticamente cuando se pasan herramientas, siguiendo la recomendación del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ApertusForCausalLM), 32 capas, hidden size 4096, 32 cabezas de atención, 8 cabezas KV (GQA), activación xIELU |
| Parametros totales | 8.053.338.240 (8,05B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (se recomienda 16K–32K en LM Studio para mantener baja la memoria de la caché KV) |
| Tipos de cuantizacion | MXFP4 (4 bits) con calibración GPTQ |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (tamaño de la build: 4,28 GB; tamaño del repo: 17,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder-only con 32 capas, dimensión oculta de 4096 y atención con 32 cabezas de consulta y 8 cabezas clave-valor (grouped-query attention), lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. La función de activación es xIELU y el vocabulario contiene 131.072 tokens de texto. Esta build concreta es una conversión cuantizada a MXFP4 con calibración GPTQ realizada de forma independiente por el autor m1rkocasu sobre el modelo base swiss-ai/Apertus-v1.5-8B.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card sí documenta una innovación de uso destacable: un modo de deliberación (etiquetas think) activado por defecto en la plantilla de chat, que se desactiva automáticamente al pasar herramientas (tool calling), siguiendo la recomendación del modelo original. También se menciona que la conversión está calibrada, aunque no se detalla el procedimiento de calibración ni el dataset empleado.

## Capacidades

- Generación de texto conversacional y de propósito general en modo chat.
- Modo de deliberación (etiquetas think) activado por defecto; puede desactivarse con `enable_thinking=False` en mlx-lm o añadiendo `{%- set enable_thinking = false %}` en la plantilla Jinja de LM Studio.
- Soporte de tool calling / function calling: al pasar herramientas, la deliberación se desactiva automáticamente, según la recomendación del modelo upstream.
- Capacidades multilingües (el modelo base está etiquetado como multilingüe; la lista exacta de idiomas no está disponible).
- Ventana de contexto larga de hasta 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Build solo de texto: no procesa imágenes ni audio. Para modalidades adicionales existe una build multimodal separada del mismo autor.
- Ejecución local en Apple silicon mediante LM Studio, mlx-lm (CLI, Python y servidor compatible con OpenAI) y oMLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm o LM Studio ocupando unos 4,0 GiB de memoria unificada, lo que permite tener un asistente de 8B con contexto de 16K–32K en equipos Apple silicon de 16 GB sin depender de la nube.
- Procesamiento de documentos largos: gracias a su ventana de hasta 262.144 tokens, puede resumir, extraer información o responder preguntas sobre contratos, informes o documentación técnica extensa en una sola pasada, siempre que la memoria disponible permita la caché KV correspondiente.
- Integración en pipelines con API compatible con OpenAI: el servidor `mlx_lm.server` expone un endpoint compatible con OpenAI, lo que facilita sustituir llamadas a APIs externas en prototipos y herramientas internas que ya hablan ese protocolo.
- Automatización con herramientas (tool calling): al pasar definiciones de funciones, el modelo desactiva la deliberación y puede invocar herramientas, lo que lo hace adecuado para agentes sencillos que consultan APIs o bases de datos locales.
- Desarrollo y pruebas sin conexión: al ser una build Apache 2.0 ejecutable en local, sirve para entornos con requisitos de privacidad o sin acceso a internet, como prototipado de chatbots internos o pruebas de prompts antes de desplegar en producción.
- Evaluación de cuantización MXFP4: investigadores interesados en el impacto de la cuantización de 4 bits calibrada (GPTQ + MXFP4) en un modelo de 8B pueden comparar esta build con el modelo base en tareas de razonamiento y generación.
- Aplicaciones multilingües en escritorio: el carácter multilingüe del modelo base permite construir asistentes de escritura o traducción asistida en Mac, aunque la lista exacta de idiomas no está documentada en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan aproximadamente 4,0 GiB en memoria unificada (build de 4,28 GB en disco). A esto hay que sumar la caché KV, que crece con la longitud de contexto; la model card recomienda usar 16K–32K tokens de contexto en LM Studio para mantenerla baja.
- Compatibilidad: funciona cómodamente en Macs Apple silicon de 16 GB y cabe en Macs de 8 GB con contextos más cortos.
- GPU: al ser una build MLX, está orientada a Apple silicon (memoria unificada). No se proporcionan requisitos para GPU NVIDIA/AMD ni estimaciones de VRAM para CUDA.
- Opciones de despliegue: LM Studio (runtime MLX), mlx-lm (CLI, Python y `mlx_lm.server` con API compatible con OpenAI) y oMLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Apertus v1.5 8B text MLX MXFP4 (esta build) | 8,05B | Hasta 262.144 tokens | MXFP4 (4 bits, GPTQ) en MLX | Apache 2.0 | Solo texto; ejecución local en Apple silicon |
| swiss-ai/Apertus-v1.5-8B (modelo base) | 8,05B | Hasta 262.144 tokens | Pesos originales (no cuantizados) | Apache 2.0 | Modelo upstream; incluye rama multimodal según la model card |
| Apertus v1.5 8B — MLX MXFP4 (build multimodal de m1rkocasu) | 8,05B | No disponible en la información | MXFP4 en MLX | Apache 2.0 | Incluye torres de visión y audio |
| Otros modelos de ~8B (p. ej. familias abiertas de 7–9B) | ~7–9B | Variable | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

La comparación con modelos de otras familias no puede cuantificarse porque no hay datos de benchmarks ni especificaciones de alternativas en la información disponible.

## Limitaciones y advertencias

- Build solo de texto: no admite entradas de imagen ni audio; para esas modalidades hay que usar la build multimodal del mismo autor.
- La cuantización a 4 bits (MXFP4 con calibración GPTQ) puede degradar la precisión respecto al modelo base en tareas sensibles, aunque no se han publicado mediciones en esta ficha.
- La deliberación está activada por defecto, lo que incrementa la latencia y el consumo de tokens; LM Studio no expone todavía un interruptor nativo para la arquitectura apertus y requiere editar la plantilla Jinja.
- Riesgo de alucinación inherente a los modelos de 8B; no se documentan evaluaciones de fiabilidad en la información disponible.
- La lista concreta de idiomas soportados no está disponible; la etiqueta multilingüe proviene del modelo base.
- El contexto de 262.144 tokens es nominal: en la práctica la memoria de la caché KV limita la longitud usable, especialmente en equipos de 8–16 GB.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- La conversión fue realizada de forma independiente al lanzamiento oficial de Apertus; conviene verificar su fidelidad frente al modelo base antes de usarla en producción.
- El recuento de parámetros de la plataforma no está verificado; el dato de 8,05B proviene de la model card.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Informe técnico (arXiv): https://arxiv.org/abs/2610.15542
- Web de Apertus: https://apertus-ai.org/
- Guía de LM Studio para Apertus: https://apertus-ai.org/docs/user/lmstudio/#installation
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- LM Studio: https://lmstudio.ai/
- Build multimodal MLX MXFP4: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4
