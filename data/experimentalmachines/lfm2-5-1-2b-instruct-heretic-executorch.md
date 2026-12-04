# experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-heretic-ExecuTorch es una exportación en formato ExecuTorch del modelo experimentalmachines/LFM2.5-1.2B-Instruct-heretic, una variante "heretic" (sin las capas de rechazo alineadas) del modelo LFM2.5 de 1.200 millones de parámetros de Liquid AI. El artefacto lo publica el usuario experimentalmachines y está pensado exclusivamente para inferencia en dispositivo (on-device), principalmente en teléfonos Android, con backends XNNPACK (CPU), Vulkan (GPU) y MediaTek NeuroPilot (NPU).

El modelo base es un transformer de 1,2B parámetros derivado de la familia LFM2.5, cuantizado a 8 bits en pesos y 4 bits en activaciones (esquema 8da4w) con GPTQ para las variantes XNNPACK, y a pesos de 4 u 8 bits con activaciones de 16 bits para las variantes NeuroPilot. La ventana de contexto es fija por fichero (desde 512 hasta 32.768 tokens según el artefacto), porque el runtime reserva la totalidad de la caché KV al cargar el modelo.

La relevancia de esta ficha radica en que es un ejemplo práctico de despliegue de un LLM pequeño en hardware móvil de consumo, con artefactos listos para ejecutarse en cualquier runtime ExecuTorch 1.4.0 (CPU/GPU) o en el runner específico de MediaTek para NPU. No obstante, se trata de una cuantización de terceros, no de un modelo oficial de Liquid AI, y la model card no documenta capacidades, benchmarks ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5 de Liquid AI); exportado a ExecuTorch |
| Parametros totales | 1.200 millones (1,2B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | Fija por fichero: 512, 2.048, 4.096, 8.192, 16.384 o 32.768 tokens |
| Tipos de cuantizacion | XNNPACK: 8da4w GPTQ (pesos 8 bits, activaciones 4 bits). NeuroPilot MT6989: a16w4kv8 GPTQ. NeuroPilot MT6991: a16w8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia de Liquid AI, enlazada en la model card) |
| Formato de pesos | .pte (ExecuTorch); no se incluyen safetensors ni GGUF |
| Tamano del repo | 13,8 GB (incluye todas las variantes y ventanas) |
| Tamano por fichero | 0,80–0,83 GB (XNNPACK); 0,13–0,41 GB por chunk (NeuroPilot) |
| Backends | XNNPACK (CPU arm64), Vulkan (GPU), MediaTek NeuroPilot (NPU) |
| Runtime requerido | ExecuTorch 1.4.0 (CPU/GPU); runner especifico de MediaTek para NPU |
| Modelo base | experimentalmachines/LFM2.5-1.2B-Instruct-heretic (revisions 300a0717dd75 y 435177079cc7) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LFM2.5 de Liquid AI, un transformer de 1,2B parámetros. Esta exportación no aporta información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO); la model card se limita a describir el proceso de exportación y cuantización. La variante "heretic" implica que el modelo base ha sido modificado para reducir o eliminar los comportamientos de rechazo típicos de los modelos alineados, aunque no se detalla la metodología empleada.

La innovación técnica de esta publicación es el pipeline de exportación a ExecuTorch: cuantización GPTQ a 8da4w para XNNPACK, empaquetado en chunks de aproximadamente 0,13–0,41 GB para NeuroPilot, y fijación de la ventana de contexto en tiempo de compilación. El runtime asigna toda la caché KV al cargar el modelo, de modo que cada fichero corresponde a una ventana concreta y no es posible ampliarla en ejecución. La carpeta de cada variante incluye un `config.json` con un campo `fits_phone_budget` que estima si el artefacto cabe en un presupuesto de 5 GB de memoria del dispositivo.

## Capacidades

- Generación de texto conversacional e instructiva, heredada del modelo base LFM2.5-1.2B-Instruct.
- Ejecución en dispositivo sin conexión a red, sobre CPU arm64, GPU Vulkan o NPU MediaTek.
- Ventanas de contexto seleccionables entre 512 y 32.768 tokens según el artefacto elegido.
- Variante "heretic": menor probabilidad de rechazos ante peticiones que el modelo alineado rechazaría.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en Android: el artefacto XNNPACK de 2k u 8k se integra en la app openweights y permite generar respuestas sin conexión, con un peso de 0,80 GB y un consumo de memoria predecible gracias a la caché KV preasignada.
- Autocompletado y redacción en el teclado del teléfono: la variante de 512 tokens de NeuroPilot MT6991 (0,27–0,41 GB por chunk) ofrece la latencia más baja para sugerencias cortas en el propio dispositivo.
- Procesamiento de documentos largos en móvil: la variante XNNPACK de 32k tokens (0,83 GB) permite resumir o extraer información de textos extensos sin salir del dispositivo.
- Filtrado y clasificación de contenido sensible en local: la variante heretic reduce los rechazos, lo que resulta útil para tareas de moderación o análisis que requieren respuestas directas sobre material delicado.
- Prototipado de aplicaciones ExecuTorch: los ficheros XNNPACK corren en cualquier runtime ExecuTorch 1.4.0 sobre arm64, lo que sirve como banco de pruebas para pipelines de inferencia móvil antes de portar a NPU.
- Investigación sobre alineación y comportamiento: al comparar esta variante heretic con el modelo base alineado, se pueden estudiar diferencias de rechazo y sesgo en un modelo pequeño y desplegable en hardware de consumo.
- Demos y pruebas de concepto en ferias o entornos sin conectividad: el modelo cabe en un teléfono de gama alta y no requiere infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta un smoke test cualitativo ("Paris") superado en todas las variantes XNNPACK; las variantes NeuroPilot solo han pasado una comprobación estructural, ya que el autor no dispone de runtime NPU en el host.

## Requisitos de hardware

- VRAM/RAM estimada: 0,80–0,83 GB para los ficheros XNNPACK (CPU); 0,13–0,41 GB por chunk para NeuroPilot, con cuatro chunks por variante. El presupuesto de referencia de la model card es de 5 GB de memoria del dispositivo.
- CPU: cualquier dispositivo arm64 con runtime ExecuTorch 1.4.0 (XNNPACK).
- GPU: cualquier GPU compatible con Vulkan y ExecuTorch 1.4.0.
- NPU: MediaTek Dimensity 9300 (MT6989) para las variantes a16w4kv8; MediaTek Dimensity 9400 (MT6991) para las variantes a16w8. Requieren el runner específico de MediaTek, no el runtime genérico.
- GPU de escritorio (A100, H100, RTX 4090): no aplica; este artefacto está orientado a inferencia móvil. Para servir el modelo base en servidor habría que usar los pesos originales, no estos ficheros .pte.
- Cabe en GPU de consumo: no aplica en el formato .pte; el modelo base de 1,2B sí cabría en GPUs de consumo con cuantización adecuada, pero eso queda fuera del alcance de esta publicación.
- Opciones de despliegue: app openweights para Android, runtime ExecuTorch 1.4.0 (CPU/GPU) y runner de MediaTek NeuroPilot para NPU. No se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Orientacion |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-heretic-ExecuTorch (este) | 1,2B | 512–32.768 (fijo por fichero) | .pte (ExecuTorch) | lfm1.0 | On-device Android (CPU/GPU/NPU) |
| experimentalmachines/LFM2.5-1.2B-Instruct-heretic | 1,2B | no disponible | safetensors (presumiblemente) | lfm1.0 | Modelo base sin exportar |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | no disponible | lfm1.0 | Modelo oficial alineado |
| Gemma 3 1B (referencia de categoria) | ~1B | no disponible | GGUF, safetensors | Gemma Terms | On-device y servidor |

La comparación con alternativas de la misma categoría (LLMs de aproximadamente 1B parámetros para móvil) no puede completarse con datos de rendimiento porque no se han publicado benchmarks para este artefacto. La diferencia principal frente al modelo base es el formato: .pte cuantizado y con ventana fija, listo para ExecuTorch, frente a pesos estándar que requieren otro runtime.

## Limitaciones y advertencias

- Es una cuantización de terceros (experimentalmachines), no una publicación oficial de Liquid AI; la calidad puede diferir de la del modelo base.
- La variante heretic reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido dañino, inexacto o inapropiado; no es adecuada para producción sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 1,2B parámetros; no se han publicado evaluaciones de fidelidad.
- La ventana de contexto es fija por fichero y no se puede ampliar en ejecución; elegir una ventana grande incrementa la memoria reservada al cargar.
- Las variantes NeuroPilot solo han pasado una comprobación estructural, no un smoke test funcional; su correcto funcionamiento en NPU no está verificado por el autor.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- La licencia lfm1.0 puede imponer restricciones al uso comercial; es necesario revisar el texto enlazado en la model card antes de desplegar.
- El repositorio ocupa 13,8 GB por la acumulación de variantes; la descarga completa no es necesaria si solo se usa un backend.
- No se ofrecen artefactos para servidores (vLLM, TGI) ni formatos GGUF; el uso queda limitado al ecosistema ExecuTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch
- Modelo base: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic
- Modelo oficial de referencia: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- App openweights para Android: https://github.com/alpharomercoma/openweights
- ExecuTorch (documentación y runtime): no disponible en la información proporcionada.
