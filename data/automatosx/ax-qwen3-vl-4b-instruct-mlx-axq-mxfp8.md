# AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP8

## Resumen

AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP8 es un checkpoint cuantizado en formato MLX para Apple Silicon, derivado del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen. Lo publica AutomatosX dentro de su familia de paquetes AXQuant (AXQ), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX. El paquete no entrena un modelo nuevo: convierte directamente los pesos BF16 originales a un presupuesto de almacenamiento de clase MXFP8, manteniendo la torre de vision en BF16 y cuantizando la ruta de lenguaje.

El modelo base es un transformer denso de tipo `Qwen3VLForConditionalGeneration`, con 4.437.815.808 parametros logicos y una ventana de contexto configurada de 262.144 tokens. La relevancia de este paquete es practica: permite ejecutar un modelo vision-lenguaje de 4B en Macs con memoria unificada mediante MLX-VLM, con un tamano de descarga de aproximadamente 5 GB y un BPW medido de 8,9759 en el modelo principal.

Conviene subrayar que el propio autor lo etiqueta como evidencia de desarrollo, no como release certificado. No se publican mediciones de calidad, de contexto largo, de velocidad de kernels ni de exactitud MTP, y ademas hay un aviso de reconstruccion prevista con una version mejorada del toolkit. Es, por tanto, un artefacto util para experimentacion en Apple Silicon, no una base recomendada sin validacion propia para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal `Qwen3VLForConditionalGeneration` (ruta de texto optimizada, torre de vision en BF16) |
| Parametros totales | 4.437.815.808 (4,44B logicos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; el limite practico depende de la memoria unificada |
| Tipos de cuantizacion | Precision mixta AXQuant: 90,64% de pesos en 8 bits (afin, grupos de 32) y 9,36% en BF16; BPW medido 8,9759 (clase de presupuesto MXFP8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (no incluye pesos PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con codificador de vision acoplado, disenado para tareas image-text-to-text. La conversion AXQ no altera la topologia: aplica cuantizacion afin con tamano de grupo 32 sobre la ruta de lenguaje (4,02B parametros en 8 bits, el 90,64%) y preserva la torre de vision y el resto de tensores protegidos en BF16 (415,54M parametros, el 9,36%). El checkpoint no incluye sidecar MTP ni sidecar de vision separado; los pesos de vision van protegidos en BF16 dentro de los shards principales.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de la mezcla ni las fases de alineacion (RLHF/DPO) en la documentacion proporcionada. El unico detalle tecnico verificable del proceso de cuantizacion es el uso de AXQuant 1.9.0, con un BPW planificado ajustado por almacenamiento de 9,6555 frente al BPW medido de 8,9759. El autor advierte explicitamente que la etiqueta de producto AXQ describe una clase de presupuesto de almacenamiento, no una precision uniforme por tensor, y que los tensores protegidos elevan la precision media por encima de lo que sugiere el nombre del paquete.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat instructiva.
- Comprension de imagen y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-VL-4B-Instruct.
- Capacidades multilingues: no verificadas en la informacion disponible; dependen del modelo base.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Modo thinking: no documentado en la informacion proporcionada.
- Audio: no soportado (`Audio present: False`).
- MTP (multi-token prediction): no presente (`MTP present: False`), sin sidecar asociado.

## Casos de uso

- Prototipado de asistentes visuales en Mac: cargar el paquete con MLX-VLM y ejecutar inferencia local sobre imagenes para descripcion, OCR aproximado o analisis de capturas, aprovechando que la torre de vision se mantiene en BF16 y la descarga cabe en unos 5 GB.
- Desarrollo de aplicaciones de escritorio para Apple Silicon: integrar el modelo como backend local de un asistente que procesa imagenes y texto sin depender de la nube, usando el runtime MLX nativo del ecosistema.
- Evaluacion comparativa de tecnicas de cuantizacion: usar este paquete junto a los hermanos 4bit y 6bit de la misma familia para medir el impacto del BPW en calidad y latencia sobre el mismo modelo base.
- Analisis de documentos con imagenes embebidas: alimentar paginas escaneadas o diagramas y obtener respuestas textuales, con la ventana de 262.144 tokens como margen teorico para lotes grandes, sujeto a la memoria unificada disponible.
- Investigacion en eficiencia de inferencia: estudiar el comportamiento de la cuantizacion afin con grupos de 32 y la preservacion selectiva en BF16 sobre un modelo denso de 4B, registrando el consumo de memoria y el rendimiento real en distintos chips de la serie M.
- Entornos educativos y de demostracion: desplegar un modelo multimodal pequeno en portatiles Mac para talleres o pruebas de concepto, dado el bajo coste de descarga y la licencia Apache 2.0.
- Preprocesado de datos visuales en pipelines locales: generar descripciones o etiquetas de imagenes antes de indexarlas, ejecutando el modelo en el propio equipo del investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no publica evidencia medida de calidad, de contexto largo, de velocidad de kernels ni de velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,00 GB en disco y los pesos safetensors suman 4,98 GB; la inferencia en MLX requiere ademas memoria para el estado de activaciones y la cache KV, que crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon con MLX (chips de la serie M). El autor no especifica modelos de chip concretos ni cantidades minimas de memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que el paquete contiene pesos MLX y no pesos PyTorch ni GGUF.
- Opciones de despliegue: MLX-VLM es el runtime primario documentado, con el comando `python -m mlx_vlm.generate`. No se incluye un `model-manifest.json` nativo validado, por lo que la ejecucion mediante AX Engine no esta establecida en esta release. vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP8 | 4,44B | 262.144 | Safetensors MLX (8,9759 BPW) | Apache 2.0 | Paquete cuantizado para Apple Silicon; evidencia de desarrollo |
| Qwen/Qwen3-VL-4B-Instruct | 4,44B (aprox.) | 262.144 | Safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere mas memoria |
| AX-Qwen3-VL-4B-Instruct-MLX-AXQ-4bit | No disponible | 262.144 | Safetensors MLX | Apache 2.0 | Hermano de menor presupuesto de almacenamiento |
| AX-Qwen3-VL-4B-Instruct-MLX-AXQ-6bit | No disponible | 262.144 | Safetensors MLX | Apache 2.0 | Hermano de mayor precision media |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete marcado por el autor como evidencia de desarrollo, no como release certificado de AXQuant; no debe tratarse como certificado de calidad.
- Aviso de reconstruccion: el paquete sera reconstruido con una version mejorada del toolkit y reemplazado como nueva revision; se recomienda fijar un commit concreto en despliegues reproducibles.
- La ejecucion mediante AX Engine no esta establecida: no hay `model-manifest.json` nativo validado y los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad previsto, no evidencia observada.
- Sin mediciones publicadas de calidad, contexto largo, velocidad de kernels ni exactitud MTP; el BPW y la integridad del artefacto no equivalen a una validacion funcional.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad en esta ficha.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados no declarados; el rendimiento fuera de los idiomas principales del modelo base no esta verificado.
- El contexto de 262.144 tokens es una configuracion teorica; el limite practico depende de la memoria unificada del equipo y puede degradar el rendimiento con contextos muy largos.
- La cuantizacion de la ruta de lenguaje puede introducir perdida de calidad respecto al BF16 original; no se aporta evidencia cuantitativa de dicha perdida.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe validar por su cuenta la idoneidad del artefacto cuantizado para su caso concreto.
- Formato exclusivo MLX: no reutilizable en GPUs NVIDIA ni en runtimes como vLLM, llama.cpp u Ollama sin reconversion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-MXFP8)
- [Modelo base Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17)
- [Hermano 4bit](https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-4bit)
- [Hermano 6bit](https://huggingface.co/AutomatosX/AX-Qwen3-VL-4B-Instruct-MLX-AXQ-6bit)
- [Colecciones de AutomatosX](https://huggingface.co/AutomatosX/collections)
- [Indice completo del catalogo MLX de AutomatosX](https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog)
