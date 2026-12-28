# losercheers/Qwen3.5-9B-Base-CPT-0.4newcoding-0.2newmath

## Resumen

Qwen3.5-9B-Base en un checkpoint derivado de la familia Qwen3.5 que el usuario losercheers publica en Hugging Face con el identificador `losercheers/Qwen3.5-9B-Base-CPT-0.4newcoding-0.2newmath`. El nombre sugiere un entrenamiento continuado (continual pre-training) sobre mezclas con pesos 0,4 de codigo nuevo y 0,2 de matematicas nuevas, aunque la model card disponible es la del modelo base original de Qwen Team y no documenta el proceso de especializacion. Se trata de un modelo multimodal de texto e imagen con aproximadamente 8.953.803.264 parametros activos de pesos completos, segun los metadatos del Hub.

El modelo emplea una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion con compuertas en un diseno de 32 capas, lo que busca alta eficiencia en inferencia con baja latencia. La ventana de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens. El repositorio ocupa 17,9 GB y se distribuye en formato safetensors compatible con Transformers, vLLM y SGLang, bajo licencia Apache 2.0.

Su relevancia radica en dos factores: por un lado, Qwen3.5 integra vision y lenguaje en un entrenamiento de fusion temprana que, segun la model card, iguala a Qwen3 en razonamiento, codigo y agentes y supera a Qwen3-VL en comprension visual; por otro lado, este checkpoint concreto es un experimento de la comunidad orientado a reforzar capacidades de codigo y matematicas. No obstante, el repositorio no tiene descargas ni valoraciones en el momento de la consulta y no publica evaluaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con encoder de vision; Transformer causal |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (la model card no indica configuracion MoE para esta variante de 9B, aunque menciona MoE disperso de forma generica) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en los metadatos del Hub; la model card de la familia Qwen3.5 declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Otros datos tecnicos de la model card: dimension oculta 4096; 32 capas; vocabulario de embeddings de 248.320 (con padding); distribucion de capas 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128; Gated Attention con 16 cabezas Q y 4 KV, dimension de cabeza 256, dimension RoPE 64; FFN con dimension intermedia 12.288; MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura combina un encoder de vision con un decodificador de lenguaje causal. El decodificador alterna bloques de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y bloques de Gated Attention convencional con proyecciones QKV reducidas (4 cabezas KV frente a 16 Q). Esta mezcla reduce el coste cuadratico de la atencion en secuencias largas manteniendo calidad en tareas de recuperacion de contexto. El entrenamiento de la familia Qwen3.5 se describe como un preentrenamiento multimodal con fusion temprana de tokens de imagen y texto, complementado con post-entrenamiento y escalado de aprendizaje por refuerzo en entornos de agentes. La model card menciona infraestructura asincrona de RL y eficiencia de entrenamiento multimodal cercana al 100 % respecto a texto puro.

Sobre el proceso especifico de este checkpoint, la informacion disponible no detalla el corpus de continual pre-training ni el numero de tokens empleados. El nombre del repositorio indica pesos de mezcla de 0,4 para codigo nuevo y 0,2 para matematicas nuevas, pero no hay verificacion publicada. Si se confirma el statement de la model card del base, los tokens de control `im_start` e `im_end` estarian entrenados para permitir PEFT tipo LoRA con la plantilla de chat oficial sin ajustar embeddings. No se documenta el uso de RLHF o DPO concreto en este repositorio.

## Capacidades

- Generacion de texto y razonamiento multi-paso en un modelo preentrenado (no ajustado para dialogo directo).
- Entrada de texto e imagen (`image-text-to-text`), con capacidad de comprension visual heredada de la familia Qwen3.5.
- Generacion de codigo y resolucion de problemas matematicos, presumiblemente reforzados por el continual pre-training segun el nombre del repositorio.
- Capacidad de usar como base para fine-tuning supervisado y PEFT/LoRA, incluyendo tokens de control pre-entrenados.
- Razonamiento de agente y tool calling: la family card declara mejoras en agentes, aunque este checkpoint base no incluye plantilla de funcion documentada.
- Contexto largo nativo de 262.144 tokens, util para repositorios y documentos extensos.
- Multilingue amplio a nivel de familia (201 idiomas) y aviso: no verificado en este checkpoint.
- Compatible con endpoints a traves de la libreria transformers y tags de inferencia.

## Casos de uso

- Especializacion en codigo: el modelo sirve como punto de partida para fine-tuning de tareas de generacion y reparacion de codigo en lenguajes especificos, aprovechando el posible reforzamiento de codigo nuevo y una ventana suficientemente amplia para revisar archivos completos.
- Asistente de matemticas con fine-tuning: al presentar pesos de mezcla para matematicas nuevas, es candidato a ajuste supervisado para problemas de razonamiento numerico con cadenas de solucion.
- Analisis de documentos con imagenes: su condicion de `image-text-to-text` permite tareas de extraccion de informacion de capturas, tablas o diagramas, cuando se ajusta sobre pares imagen-respuesta.
- Clasificacion y etiquetado de imagenes de dominio especifico: como base preentrenada multimodal, puede adaptarse con LoRA a datasets propios de baja cardinalidad mediante PEFT.
- Investigacion en atencion lineal: el diseno con Gated DeltaNet y atencion con compuertas es un objeto de estudio para medir degradacion con contextos largos y throughput en secuencias de hasta 262k tokens.
- Generacion de codigo en pipelines de CI/CD: integracion como evaluador de parches o generador de pruebas unitarias, con gestion de contexto larga para leer el diff y los archivos relacionados.
- Chat de dominio tras ajuste conversacional: los tokens de chat preentrenados facilitan adaptar el modelo a dialogos sin redimensionar el vocabulario de 248.320 entradas.
- Evaluacion comparativa de mezclas de preentrenamiento: su nombre especiifica pesos de mezcla, lo que lo convierte en objeto de實驗 de ablacion sobre datos de codigo y matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de este checkpoint en la informacion disponible. La model card de la familia Qwen3.5 declara mejoras genericas (paridad con Qwen3 y superioridad sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual), pero no incluye porcentajes concretos ni juegos de evaluacion para esta variante de 9B. No se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18 GB solo de pesos, mas activaciones; en la practica se recomienda una GPU de 40-80 GB para contextos largos.
- Cuantizacion a 8 bits: unos 9-10 GB de VRAM, viable en RTX 4090 (24 GB) y A6000 (48 GB).
- Cuantizacion a 4 bits: unos 5-6 GB de VRAM, viable en tarjetas consumer de 12-16 GB.
- GPU recomendadas: H100 o A100 80 GB para contextos de cientos de miles de tokens; A100 40 GB para bf16 con contexto moderado; RTX 4090/L40S para cuantizacion 8 o 4 bits.
- Despliegue: compatible con Transformers, vLLM y SGLang segun la model card; las categorias formatos GGUF, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Los mecanismos de atencion lineal de Gated DeltaNet estan planteados para reducir latencia en secuencias largas, pero no hay cifras de throughput o altura de token publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto nativo | Capacidad multimodal | Contexto extendido | Licencia | Benchmarks publicados para el checkpoint |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-Base (checkpoint original) | aprox. 9B | 262.144 | Si | Hasta 1.010.000 | Apache 2.0 | No disponibles en la informacion |
| losercheers/Qwen3.5-9B-Base-CPT-0.4newcoding-0.2newmath | 8.953.803.264 | 262.144 (heredado) | Si | Hasta 1.010.000 (heredado) | Apache 2.0 | No |
| Qwen3-VL (familia citada en la model card) | no disponible | no disponible en la informacion | Si | no disponible | Apache 2.0 / otros | Comparativa declarada por el autor, sin cifras |

No se dispone en la informacion proporcionada de comparativas cuantitativas con alternativas de 9B como Gemma, Llama o Mistral; se indica como no disponible.

## Limitaciones y advertencias

- Es un modelo base: la model card advierte explicitamente que su uso previsto es fine-tuning, aprendizaje en contexto e investigacion, no interaccion directa.
- No hay evaluaciones propias publicadas para este checkpoint, por lo que las mejoras derivadas de la mezcla de codigo y matematicas no estan verificadas.
- No se detallan el corpus ni el numero de tokens del continual pre-training; no se puede auditar la composicion del dataset ni el riesgo de contaminacion.
- El soporte documentado de 201 idiomas corresponde a la familia y no esta confirmado para este checkpoint.
- Riesgo de alucinacion esperable en un modelo preentrenado sin alineacion RLHF/DPO especifica.
- El repositorio tiene 0 descargas y 0 valoraciones, sin evidencia de comunidad ni revision independiente.
- La licencia Apache 2.0 permite uso comercial, pero el enlace de licencia apunta a la licencia del modelo base de Qwen; conviene verificar terminos concretos del uso de derivados.
- El tag `image-text-to-text` implica que se deben alinear protocolos de entrada multimodal especificos de Transformers para invocar el encoder de vision; no hay documentacion en el repo sobre el formato de prompt de imagen.
- Tamaño de repositorio de 17,9 GB; el almacenamiento y la descarga pueden ser costosos antes de cuantizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/losercheers/Qwen3.5-9B-Base-CPT-0.4newcoding-0.2newmath
- Modelo base referenciado en la licencia: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/main/LICENSE
