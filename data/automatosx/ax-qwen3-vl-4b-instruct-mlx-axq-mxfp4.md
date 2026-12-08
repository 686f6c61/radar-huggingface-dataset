# AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP4

## Resumen

AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP4 es un checkpoint cuantizado de precisión mixta para Apple Silicon derivado del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, desarrollado por AutomatosX mediante su toolkit propietario AXQuant (AXQ). Convierte directamente los pesos BF16 originales a formato MLX Safetensors, aplicando cuantización solo a la ruta de lenguaje mientras preserva el vision tower en BF16. El resultado es un paquete de 3,17 GB con un BPW medido de 5,7229 sobre los pesos principales.

El modelo base, Qwen3-VL-4B-Instruct, es un transformer denso de la familia Qwen3-VL con arquitectura Qwen3VLForConditionalGeneration, capacitado para tareas image-text-to-text, razonamiento, generación de código y comprensión visual. Esta versión AXQ mantiene la ventana de contexto configurada de 262.144 tokens del modelo original, aunque los límites prácticos dependen de la memoria unificada disponible en el hardware Apple.

La relevancia de este paquete es operativa: permite ejecutar un modelo visión-lenguaje de 4,44B parámetros lógicos en hardware Apple Silicon con MLX-VLM ocupando apenas 3,19 GB de descarga. Conviene señalar que el autor lo etiqueta explícitamente como "evidencia de desarrollo, no certificado de calidad", y que el repositorio tiene un aviso de reconstrucción pendiente con el toolkit AXQuant mejorado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer denso multimodal) |
| Parametros totales | 4.437.815.808 (4,44B lógicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico según memoria unificada |
| Tipos de cuantizacion | Precisión mixta: 4bit (81,87% de parámetros), 8bit (8,76%), BF16 (9,36%); métodos affine, bf16 y mxfp4; group sizes 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medido (pesos principales) | 5,7229 |
| BPW medido (total) | 5,7229 |
| Tamano de pesos safetensors | 3,17 GB |
| Descarga completa aproximada | 3,19 GB |
| Vision tower | Presente, preservado en BF16 dentro de los shards principales |
| Audio | No presente |
| MTP (multi-token prediction) | No presente |
| Cuantizador | AXQuant 1.9.0 |
| Runtime principal | MLX-VLM (MLX 0.32.1 registrado) |
| AX Engine nativo | No establecido; sin model-manifest.json validado |
| Clase de presupuesto Hub | MXFP4 |
| Clase de precisión base AXQ | 8bit |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso multimodal de la familia Qwen3-VL, con una torre de visión acoplada a un decodificador de lenguaje. La arquitectura de origen es Qwen3VLForConditionalGeneration, que procesa entradas image-text-to-text y genera texto condicionado por imágenes. Esta versión AXQ no reentrena el modelo: parte de la revisión `ebb281ec70b05090aa6165b016eac8ec08e71b17` del modelo BF16 original y aplica un pipeline de cuantización post-entrenamiento.

La innovación técnica reside en el esquema de cuantización de precisión mixta de AXQuant. El alcance de optimización se limita a la ruta de texto (`text-path`), mientras que los pesos de visión se protegen en BF16 dentro de los shards principales. La distribución resultante asigna 4 bits al 81,87% de los parámetros, 8 bits al 8,76% y BF16 al 9,36%, con group sizes de 32 y 64 y una combinación de métodos affine, bf16 y mxfp4. La nomenclatura MXFP4 describe una clase de producto de presupuesto de almacenamiento, no una precisión uniforme aplicada a todos los tensores.

No se publican en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO del modelo base. El autor tampoco aporta evidencia de calidad, contexto largo, velocidad de kernel ni exactitud MTP para este paquete cuantizado. No incluye sidecar MTP ni sidecar de visión; la torre de visión va embebida en BF16 en los shards principales. El artefacto no incorpora un `model-manifest.json` nativo validado, por lo que la ejecución mediante AX Engine no está establecida y debe usarse la ruta MLX-VLM.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text: acepta imágenes y prompts textuales y produce descripciones o respuestas condicionadas por la imagen.
- Comprensión visual: la torre de visión se conserva en BF16, por lo que las capacidades visuales del modelo base no se degradan por la cuantización del decodificador.
- Razonamiento y generación de código: heredadas del modelo base Qwen3-VL-4B-Instruct (capacidades del base, no verificadas específicamente en este pack).
- Contexto largo: ventana configurada de 262.144 tokens, sujeta a la memoria unificada del equipo Apple.
- Ejecución nativa en Apple Silicon mediante MLX-VLM, con carga conjunta de la torre de visión protegida y el decodificador AXQ.
- Soporte de tool calling / function calling: no verificado en la información disponible para este pack.
- Soporte de agentes y razonamiento multi-paso: no verificado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Descripción y etiquetado de imágenes en local sobre Mac: el modelo acepta una imagen y un prompt y genera descripciones en un solo paso, con un consumo de disco de 3,19 GB, lo que permite procesar lotes de imágenes en un portátil Apple sin GPU dedicada.
- Asistente visual para documentación técnica: dado un diagrama o captura de pantalla, el modelo puede generar explicaciones textuales, aprovechando la torre de visión en BF16 y la ventana de contexto amplia para incluir texto adicional de referencia.
- Prototipado rápido de aplicaciones VLM en Apple Silicon: con MLX-VLM y un único comando de descarga, un desarrollador puede validar flujos image-text-to-text antes de migrar a infraestructura mayor.
- Extracción de información de capturas y formularios: el modelo puede recibir una imagen de un formulario o tabla y devolver texto estructurado, adecuado para pipelines de digitalización en entornos sin conectividad.
- Evaluación comparativa de esquemas de cuantización: al existir hermanos 4bit y 6bit del mismo base, este pack MXFP4 sirve para medir el equilibrio entre tamaño (3,19 GB) y fidelidad del decodificador en tareas de visión.
- Pruebas de integración con MLX-VLM en CI: el paquete permite fijar un commit del Hub y ejecutar smoke tests de carga y generación en runners macOS con Apple Silicon, verificando la compatibilidad del contenedor de cuantización.
- Investigación sobre cuantización post-entrenamiento: el layout documentado (4bit/8bit/BF16 con group sizes 32 y 64) permite analizar el impacto de proteger tensores específicos en modelos multimodales pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 3,19 GB para los pesos; en la práctica se necesita margen adicional para el contexto KV y el runtime MLX, por lo que se recomienda un mínimo de 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (serie M). El paquete está etiquetado como `apple-silicon` y usa la librería MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato es MLX Safetensors y no incluye pesos PyTorch ni GGUF para esas plataformas.
- Cabe en GPU consumer Apple: sí, en equipos con memoria unificada suficiente (M1/M2/M3/M4 con 8 GB o más).
- Despliegue: MLX-VLM es el runtime principal documentado. AX Engine nativo no está establecido por falta de manifest validado. No se soportan vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP4 | 4,44B | 262.144 | MLX Safetensors (5,72 BPW) | Apache 2.0 | Hugging Face, 46 descargas |
| AX-Qwen3-VL-4B-Instruct-MLX-AXQ-4bit (hermano) | 4,44B | 262.144 | MLX Safetensors | Apache 2.0 | Hugging Face |
| AX-Qwen3-VL-4B-Instruct-MLX-AXQ-6bit (hermano) | 4,44B | 262.144 | MLX Safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base BF16) | 4,44B | 262.144 | Safetensors BF16 | Apache 2.0 | Hugging Face |

Los tres packs AXQ comparten base y licencia; difieren en el presupuesto de almacenamiento y precisión media. El pack 4bit busca menor tamaño, el 6bit mayor precisión media cerca del presupuesto de 6 BPW, y este MXFP4 se sitúa en 5,72 BPW medidos. El modelo base BF16 ocupa sustancialmente más espacio y requiere más memoria, pero no ha pasado por cuantización post-entrenamiento. No se dispone de datos de rendimiento comparado entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El autor califica el paquete como "evidencia de desarrollo, no certificado de calidad"; no hay evidencia publicada de calidad, contexto largo, velocidad ni exactitud MTP.
- Existe un aviso de reconstrucción (2026-11-25): el pack será reconstruido con el toolkit AXQuant mejorado y reemplazado como nueva revisión. Los archivos actuales permanecen en el historial; se recomienda fijar un commit.
- La ejecución mediante AX Engine no está establecida: no hay `model-manifest.json` nativo validado. Los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad previsto, no evidencia observada.
- Solo funciona con MLX-VLM en Apple Silicon; no hay pesos PyTorch ni GGUF, por lo que no es desplegable en vLLM, llama.cpp, Ollama o TGI.
- El contexto de 262.144 tokens es una configuración teórica; el límite práctico depende de la memoria unificada del equipo y no se ha validado.
- La cuantización del decodificador a una media de 5,72 BPW puede introducir degradación en tareas de razonamiento o generación de código respecto al base BF16; no se aportan mediciones.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática específica de este pack; deben asumirse los del modelo base Qwen3-VL-4B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y citar correctamente la procedencia.
- El paquete no incluye sidecar MTP ni sidecar de visión independiente; la torre de visión va embebida en BF16 en los shards principales.
- El número de descargas (46) y likes (0) es bajo, lo que reduce la evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-4bit
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
- Runtime audit (referenciado en la model card): `runtime_audit.json` dentro del repositorio
