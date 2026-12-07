# AutomatosX/AX-Clef-27B-MLX-AXQ-MXFP4

## Resumen

AX-Clef-27B-MLX-AXQ-MXFP4 es un checkpoint cuantizado en formato MLX del modelo Cloudflare/clef, publicado por AutomatosX dentro de su familia de packs AXQuant (AXQ). Se trata de una conversión directa desde los pesos BF16 originales a un esquema de precisión mixta pensado para ejecución en Apple Silicon mediante MLX-LM. El modelo base pertenece a la familia qwen3.8 y usa la arquitectura `Qwen3_5ForConditionalGeneration` en variante densa, con 27.360 millones de parámetros lógicos y una ventana de contexto configurada de 262.144 tokens.

El pack aplica cuantización solo al camino de texto, mientras que la torre de visión se conserva en BF16 como sidecar protegido. El presupuesto de almacenamiento medido es de 5,1927 bits por peso (BPW) en el modelo principal, lo que da un tamaño de safetensors de 17,76 GB y una descarga completa de aproximadamente 17,78 GB. La distribución real de precisión combina un 89,01% de parámetros en 4 bits, un 4,65% en 8 bits y un 6,34% en BF16, con métodos affine, mxfp4 y bf16 y tamaños de grupo de 32 y 64.

Es relevante ahora porque permite ejecutar un modelo multimodal de 27B en hardware Apple Silicon con un consumo de almacenamiento contenido, aunque el propio autor lo etiqueta explícitamente como evidencia de desarrollo y no como un release certificado: no publica métricas de calidad, de contexto largo ni de velocidad de kernels, y el pack está anunciado para ser reconstruido con una versión mejorada del toolkit AXQuant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (dense), camino de texto optimizado |
| Parametros totales | 27.356.723.952 (27,36B lógicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico dependiente de memoria unificada |
| Tipos de cuantizacion | Precisión mixta AXQuant: 4bit (89,01%, 24,35B), 8bit (4,65%, 1,27B), BF16 (6,34%, 1,73B); métodos affine, bf16, mxfp4; grupos de 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 5,1927 |
| BPW total medido | 5,1927 |
| Tamano de safetensors | 17,76 GB |
| Descarga completa aproximada | 17,78 GB |
| Sidecar de vision | 333 tensores, 460,73M parámetros, 0,92 GB, BF16 |
| MTP | no incluido (`False`) |
| Audio | no disponible (`False`) |
| Cuantizador | AXQuant 2.1.0 |
| Runtime principal | MLX-LM (registrado con MLX 0.32.1 y MLX-LM 0.31.3) |
| Revision del modelo base | `0b331204bb13fbd2ca93a64df1956f5b55478ce5` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia qwen3.8 con arquitectura `Qwen3_5ForConditionalGeneration`, que combina un camino de texto y una torre de visión. Este repositorio no entrena el modelo: es una conversión de cuantización sobre los pesos BF16 de Cloudflare/clef. Por tanto, no hay datos propios sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no está disponible en la documentación proporcionada.

La innovación técnica del pack es el esquema AXQuant de precisión mixta. La asignación de precisión se basa en priors de arquitectura (`architecture_prior`), sin calibración, y protege determinados tensores a 8 bits o BF16 mientras el grueso del camino de texto queda en 4 bits. La ejecución de cuantización registró 497 de 497 conversiones de módulos correctas, sin fallbacks. La torre de visión se mantiene íntegra en BF16 como sidecar, y no se incluye sidecar MTP, por lo que no hay decodificación multi-token especulativa asociada a este pack. El autor advierte que MLX-LM puede ignorar los metadatos de runtime de AXQuant y los sidecars opcionales, de modo que la ejecución estándar cubre inferencia de texto/backbone y no garantiza calidad visión-lenguaje ni aceleración MTP.

## Capacidades

- Generación de texto y conversación multi-turno con el camino de backbone cuantizado.
- Razonamiento y respuesta a instrucciones heredados del modelo base qwen3.8 (sin métricas publicadas en este pack).
- Capacidad de visión potencial a través de la torre BF16 incluida como sidecar, aunque el autor no certifica calidad visión-lenguaje con el runtime MLX-LM estándar.
- Contexto largo de hasta 262.144 tokens configurados, sujeto a la memoria unificada disponible en el equipo.
- Ejecución nativa en Apple Silicon mediante MLX-LM.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio o MTP: no disponibles (audio y MTP marcados como ausentes).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el pack está diseñado para MLX-LM y ocupa unos 17,78 GB, por lo que encaja en equipos con memoria unificada suficiente para cargar el modelo y parte del contexto; útil para prototipado y experimentación sin GPU dedicada.
- Procesamiento de documentos largos: con 262.144 tokens de contexto configurados, se puede usar para resumir o extraer información de contratos, informes o codebases extensos, siempre que la memoria unificada permita mantener la ventana activa.
- Análisis de imágenes con texto: la torre de visión en BF16 permite experimentar con tareas imagen-texto, aunque el autor no certifica la calidad en el runtime MLX-LM estándar y conviene validar el pipeline antes de usarlo en producción.
- Asistente conversacional de escritorio: al ejecutarse en local con MLX, es adecuado para asistentes privados que no envían datos a la nube, con conversaciones multi-turno sobre el backbone de texto.
- Evaluación de cuantización en investigación: sirve como artefacto de referencia para estudiar el impacto de la precisión mixta AXQuant (5,1927 BPW) frente a los hermanos 4bit y 6bit del mismo modelo base.
- Generación de código y explicaciones técnicas en local: el modelo base de la familia qwen3.8 está orientado a texto y código; este pack permite probar ese tipo de tareas en un Mac sin depender de servicios externos, con la cautela de que no hay benchmarks publicados para esta conversión.
- Despliegue reproducible con pin de commit: al ser un artefacto con revisión fijada del modelo base y pesos safetensors, se puede integrar en entornos de desarrollo que requieran versiones inmutables, aunque el autor avisa de que el pack será reconstruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no publica evidencia de retención de calidad frente a BF16 ni frente a líneas base uniformes, ni mediciones de contexto largo, de velocidad de kernels o de velocidad MTP. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos ~18 GB solo para los pesos; con contexto largo (262.144 tokens) el requisito de memoria unificada crece de forma significativa y depende de la implementación de atención y del tamaño de la caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada; el formato MLX no está pensado para GPUs NVIDIA ni para CPU x86 convencional.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente, ya que el repositorio solo contiene pesos MLX safetensors y no incluye GGUF ni PyTorch.
- Cabe en consumer hardware Apple: sí, en equipos con memoria unificada suficiente (orientativamente 24 GB o más para pesos y contexto moderado; más para ventanas muy largas).
- Opciones de despliegue: MLX-LM como runtime principal (`mlx_lm.generate`). No hay manifiesto nativo validado para AX Engine, por lo que la ejecución nativa en AX Engine no está establecida. No se ofrecen pesos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Clef-27B-MLX-AXQ-MXFP4 | 27,36B densos | 262.144 tokens | Mixta, 5,1927 BPW, 17,76 GB | apache-2.0 | MLX safetensors en Hugging Face |
| AX-Clef-27B-MLX-AXQ-4bit (hermano) | 27,36B densos | 262.144 tokens (mismo base) | Presupuesto 4bit; BPW exacto no disponible | apache-2.0 | MLX safetensors en Hugging Face |
| AX-Clef-27B-MLX-AXQ-6bit (hermano) | 27,36B densos | 262.144 tokens (mismo base) | Presupuesto cercano a 6 BPW; BPW exacto no disponible | apache-2.0 | MLX safetensors en Hugging Face |
| Cloudflare/clef (modelo base) | 27,36B densos | 262.144 tokens | BF16 | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos packs ni frente a alternativas de otros autores; el autor no publica métricas de calidad ni de velocidad.

## Limitaciones y advertencias

- Evidencia de desarrollo, no release certificado: el pack no publica retención de calidad, comportamiento en contexto largo, velocidad de kernels ni velocidad MTP. No debe interpretarse la etiqueta AXQ como una afirmación de benchmark.
- Reconstrucción anunciada: el autor avisa de que el pack se reconstruirá con el toolkit AXQuant mejorado y se reemplazará como nueva revisión; conviene fijar un commit para despliegues reproducibles.
- Sin calibración: la asignación de precisión se basa en priors de arquitectura, no en datos de calibración, lo que puede afectar a la calidad en dominios específicos.
- Visión no certificada: aunque la torre de visión BF16 está incluida, MLX-LM puede ignorar los sidecars y no se garantiza calidad visión-lenguaje con el comando estándar.
- AX Engine no validado: no hay `model-manifest.json` nativo, por lo que la ejecución en AX Engine no está establecida.
- Idiomas no documentados: la información disponible no especifica la cobertura lingüística del modelo base.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en este pack; deben asumirse los riesgos habituales de un modelo generativo de 27B sin datos específicos de sesgo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Cloudflare/clef antes de producción.
- Formato cerrado a MLX: no hay pesos GGUF ni PyTorch, lo que limita el despliegue fuera del ecosistema Apple Silicon.
- Tool calling, agentes y multilingüismo: no documentados en la información disponible; no deben asumirse en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Clef-27B-MLX-AXQ-MXFP4
- Modelo base Cloudflare/clef (revisión fijada): https://huggingface.co/Cloudflare/clef/tree/0b331204bb13fbd2ca93a64df1956f5b55478ce5
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Clef-27B-MLX-AXQ-4bit
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Clef-27B-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
