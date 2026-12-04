# latentport/LPCombine-Qwen4-35B-A3B

## Resumen

LPCombine-Qwen4-35B-A3B es un artefacto de la librería LatentPort desarrollado por Simon P. Villani (LatentPort) que implementa una técnica de combinación de estados latentes sobre el modelo base Qwen4-35B-A3B. No se trata de un modelo de lenguaje entrenado de forma independiente, sino de un complemento que permite unir dos estados de texto capturados de forma separada y reproducir el resultado combinado a través de la caché KV, sin necesidad de volver a procesar el texto completo.

El problema que resuelve es la reutilización y composición de estados de inferencia: en lugar de concatenar prompts y recalcular la caché KV desde cero, LPCombine toma dos capturas de estado (izquierda y derecha) del mismo modelo y las une en orden, recuperando los tokens del estado derecho y reproduciéndolos sobre el estado izquierdo. Esto resulta relevante para escenarios de agentes, memoria persistente y composición modular de contexto, donde se quiere evitar el coste de reprocesar prefijos largos.

El repositorio contiene únicamente un artefacto de lectura en BF16 (`model.safetensors`, con 4.198.400 parámetros reales según safetensors) y una configuración de perfil; los pesos del modelo base Qwen4-35B-A3B deben descargarse por separado. La licencia es Apache-2.0 tanto para el readout como para el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de combinación de estados sobre transformer MoE (modelo base Qwen4-35B-A3B); readout BF16 sobre la primera capa de atención completa |
| Parametros totales | 4.198.400 (artefacto safetensors); el modelo base Qwen4-35B-A3B se distribuye aparte |
| Parametros activos | no disponible (dato del modelo base, no del artefacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NF4 y GGUF (soportados por el runtime LatentPort) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (readout BF16); el modelo base en BF16 y GGUF por separado |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo: es un readout entrenado en BF16 que se aplica sobre las claves y valores de la primera capa de atención completa del modelo base. LPCombine une dos estados capturados del mismo modelo en orden izquierda-derecha; la combinación cache-only recupera los tokens del estado derecho y los reproduce a través del estado izquierdo. Los tres backends (BF16, NF4 y GGUF) pueden recuperar tokens desde los canales de embedding de entrada guardados con cada estado recién capturado; los estados BF16 más antiguos usan el readout entrenado. El método `tokens` emplea el historial de tokens retenido cuando está disponible.

El runtime NF4 empaqueta las proyecciones densas elegibles y transmite las proyecciones de expertos en NF4 según necesidad, lo que sugiere una arquitectura MoE en el modelo base. El backend GGUF usa por defecto una build de CPU para Windows o Linux x64 y permite offload a GPU mediante la librería llama.cpp b12977 y `gpu_layers` a través de `lp.NativeOptions`. La configuración del perfil registra el checksum del readout, el tamaño de entrenamiento y el checkpoint base fijado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Combinación de estados latentes: une dos capturas de estado del mismo modelo Qwen4 en orden izquierda-derecha mediante `method="cache"`.
- Recuperación de tokens: extrae tokens desde los canales de embedding de entrada de cada estado capturado, o mediante un readout entrenado sobre claves y valores de la primera capa de atención completa en estados BF16 antiguos.
- Persistencia de estados combinados: permite guardar, recargar y continuar un estado combinado, según la evaluación descrita en la model card.
- Compatibilidad multi-backend: BF16, NF4 (cuantización en runtime) y GGUF (incluido GGUF dividido en shards).
- Offload a GPU en el backend GGUF mediante llama.cpp b12977 y `gpu_layers`.
- Sesiones de consulta sobre estados combinados: la API `model.session(joined)` permite formular preguntas sobre el estado unido.
- No se documentan en la información disponible capacidades de generación autónoma, tool calling, agentes, visión, audio ni multilingüismo propias del artefacto.

## Casos de uso

- Memoria persistente en agentes: capturar el estado de una conversación o de un documento y combinarlo con el estado de una nueva tarea, evitando reprocesar el prefijo completo en cada turno.
- Composición modular de contexto: unir el estado de un bloque de conocimiento (por ejemplo, una ficha de cliente) con el estado de una consulta, y consultar el resultado mediante una sesión.
- Caché compartida entre peticiones: precalcular estados de prefijos comunes (instrucciones de sistema, políticas) y combinarlos con estados específicos de cada usuario.
- Recuperación aumentada con estados: en lugar de insertar documentos largos en el prompt, capturar su estado y combinarlo con el estado de la pregunta para reducir el coste de prefill.
- Depuración y auditoría de caché KV: comparar la combinación cache-only frente al append nativo con los mismos pesos y backend, usando los receipts de validación del repositorio.
- Despliegue en entornos con recursos limitados: usar el backend NF4 o GGUF para reducir el coste de memoria del modelo base y combinar estados en hardware consumer o CPU.
- Pipelines de evaluación de estados: guardar, recargar y continuar estados combinados para verificar la consistencia de logits tras la persistencia.

## Benchmarks y rendimiento

La model card describe una evaluación que compara la combinación cache-only frente al append nativo usando el mismo backend y los mismos pesos, eliminando el texto y los metadatos de tokens del estado derecho y comparando logits tras el append y tras guardar, recargar y continuar un estado combinado. Los resultados se publican en `runtime-validation.json` (BF16) y `quantized-runtime-validation.json` (NF4 y GGUF), pero no se incluyen cifras numéricas en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto; depende del modelo base Qwen4-35B-A3B y del backend elegido.
- GPU recomendadas: no disponible de forma específica; el backend GGUF permite offload a GPU mediante llama.cpp b12977 y `gpu_layers`.
- Cabe en GPU consumer: no disponible; el backend NF4 está pensado para reducir el coste de memoria del modelo base, pero no se detallan cifras.
- Opciones de despliegue: runtime LatentPort con backends BF16, NF4 y GGUF; el backend GGUF usa por defecto una build de CPU para Windows o Linux x64.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de combinación de estados latentes o caché KV con las que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere el modelo base Qwen4-35B-A3B descargado por separado y el runtime LatentPort.
- Ambos estados deben compartir la misma identidad de modelo; no se pueden combinar estados de modelos distintos.
- La combinación es en orden izquierda-derecha; no se documenta soporte para otros órdenes o composiciones arbitrarias.
- El artefacto safetensors contiene solo el readout BF16 (4.198.400 parámetros), no los pesos del modelo base.
- El backend GGUF depende de la build de CPU incluida por defecto y de la librería llama.cpp b12977 para offload a GPU; versiones distintas pueden no ser compatibles.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas del artefacto; estos dependerán del modelo base.
- La licencia Apache-2.0 cubre el readout y el runtime, pero el uso comercial del modelo base queda sujeto a la licencia de Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB; conviene verificar la integridad de los artefactos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- LatentPort (producto): https://latentport.com/#combine
- Repositorio fuente: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Perfil de Simon P. Villani: https://au.linkedin.com/in/simon-villani
- Resultados BF16: runtime-validation.json (en el repositorio de Hugging Face)
- Resultados NF4 y GGUF: quantized-runtime-validation.json (en el repositorio de Hugging Face)
- Configuración del perfil: config.json (en el repositorio de Hugging Face)
