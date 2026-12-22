# 3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-3MPER0RR-Abliterated-GGUF

## Resumen

NemoChonk Nano 95B A7B Abliterated (GGUF) es una conversión a formato GGUF del modelo MoE NemoChonk Nano 95B A7B de Mistral AI, pasada por un proceso de "abliteration" (eliminación de rechazos) realizado por KitaniAI y empaquetada por 3MPER0RR. El modelo original pertenece a la familia Mistral 5 NemoChonk y emplea una arquitectura de mezcla de expertos con 95,2B parámetros totales y 6,7B activos por token, junto con 512 expertos latentes y una ventana de contexto anunciada de hasta 1M tokens.

La contribución de este repositorio es doble: por un lado, ofrece el checkpoint abliterado en GGUF listo para llama.cpp; por otro, conserva los tensores expertos originales en formato MXFP4 (58 tensores que representan el 82,88% del almacenamiento) mientras exporta el resto en BF16/F32 o Q4_K_M. Esta conversión híbrida permite ejecutar un modelo de ~95B con huella de memoria muy reducida en comparación con una cuantización uniforme, lo que resulta relevante para despliegues locales en hardware con VRAM limitada.

El modelo hereda las especificaciones de Mistral 5 Nano Preview (tokenizer Tekken, multimodalidad texto+imagen de entrada, salida de texto) y está orientado a uso conversacional sin filtros de contenido, lo que lo hace interesante para investigación sobre alineación y para casos donde los rechazos del modelo base son un obstáculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemoChonk (Mixture of Experts, familia Mistral 5) |
| Parametros totales | 95,2B (98.492.739.727 segun metadatos del Hub) |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 1M tokens (especificacion upstream; depende del backend) |
| Tipos de cuantizacion | MXFP4 (expertos originales), BF16, F32, Q4_K_M (hibrida) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (dos variantes: BF16+MXFP4 y Q4_K_M+MXFP4) |
| Expertos latentes | 512 |
| Tokenizer | Mistral Tekken |
| Modalidades de entrada | Texto e imagen |
| Modalidad de salida | Texto |
| Precision original | MXFP4 |
| Formato original | Safetensors |
| Tamano del repo | 112,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemoChonk de Mistral AI, un transformer de mezcla de expertos con 512 expertos latentes, 95,2B parámetros totales y 6,7B activos por token. Los pesos originales se distribuyen en precisión MXFP4, un formato de coma flotante de 4 bits con escala de bloque, lo que reduce drásticamente el espacio de almacenamiento de los expertos. El tokenizer es Mistral Tekken, el mismo empleado en la familia Mistral reciente.

Sobre el entrenamiento del modelo base no se dispone de información en la model card ni en los metadatos del Hub: no se detalla el número de tokens, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card únicamente indica que las especificaciones se heredan de Mistral 5 Nano Preview. El checkpoint ha sido modificado mediante "abliteration" (técnica que elimina o atenúa las direcciones de activación asociadas al rechazo) por KitaniAI antes de su conversión a GGUF. La conversión a Q4_K_M se realizó directamente desde el GGUF BF16+MXFP4, con sobrescrituras por tensor para preservar los 58 tensores MXFP4 originales y sin habilitar `--allow-requantize`, evitando una doble cuantización.

## Capacidades

- Generación de texto conversacional en modo chat.
- Razonamiento y matemáticas (capacidad heredada del modelo base, sin benchmarks publicados).
- Generación y edición de código (heredada del modelo base, sin datos concretos).
- Procesamiento de imágenes como entrada (image-text-to-text), con salida de texto.
- Capacidad multilingüe: no documentada explícitamente en la información disponible.
- Comportamiento "uncensored/abliterated": el modelo no aplica los filtros de rechazo del modelo original.
- Soporte de tool calling y agentes: no documentado en la información disponible.
- Modo "thinking" o razonamiento extendido: no documentado.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint abliterado permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE de 95B y evaluar el impacto de eliminarlas, algo útil para equipos que analizan técnicas de abliteration.
- Despliegue local de un MoE grande en hardware limitado: gracias a la conservación de los expertos en MXFP4 y a la cuantización Q4_K_M del resto, el modelo puede ejecutarse con llama.cpp en estaciones con 48-64 GB de VRAM o RAM, algo inviable con una cuantización uniforme de 95B.
- Generación de texto creativo sin restricciones editoriales: para casos donde los rechazos del modelo base interrumpen la generación (ficción, guiones, contenido sensible legítimo), el checkpoint abliterado ofrece continuidad sin negativas.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite pasar una imagen y obtener descripciones, resúmenes o respuestas en lenguaje natural, útil en prototipos de visión por computador.
- Evaluación comparativa de cuantizaciones híbridas: el repositorio publica dos variantes (BF16+MXFP4 y Q4_K_M+MXFP4) con auditoría de tensores, lo que permite medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo.
- Chat multi-turno con contexto largo: la ventana anunciada de hasta 1M tokens (sujeta al backend) permite mantener conversaciones extensas o procesar documentos largos, aunque el rendimiento real depende de la implementación de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para BF16+MXFP4: ~55,8 GiB de almacenamiento GGUF; en inferencia se necesita esa cifra más overhead de contexto KV, por lo que se recomienda al menos 64 GB de VRAM o RAM combinada.
- VRAM estimada para Q4_K_M+MXFP4: ~49,4 GiB de almacenamiento GGUF; con contexto KV se recomienda al menos 56-64 GB.
- GPU recomendadas: H100 (80 GB), A100 (80 GB), RTX 6000 Ada (48 GB con offload parcial), o configuraciones multi-GPU con 2x RTX 4090 (48 GB totales) usando offload a RAM.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin offload agresivo a RAM del sistema; con 128 GB de RAM es viable ejecutarlo con llama.cpp en modo CPU+GPU.
- Opciones de despliegue: llama.cpp (soporte de arquitectura NemoChonk en versiones recientes), llama-cli, llama-server; no se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Abliterated (este) | 95,2B | 6,7B | 1M (upstream) | mistral-5-ecosystem-open-weight-license | GGUF (BF16+MXFP4, Q4_K_M+MXFP4) |
| NemoChonk Nano 95B A7B Preview (Mistral AI) | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Safetensors (MXFP4) |
| KitaniAI NemoChonk Nano 95B A7B Abliterated | 95,2B | 6,7B | 1M | no disponible | Safetensors (checkpoint base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Las alternativas de la misma categoría (MoE de ~95B con ~7B activos) no están documentadas en la búsqueda.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el proceso de abliteration puede degradar la coherencia en tareas sensibles.
- Sesgos: el modelo hereda los sesgos del base Mistral 5 Nano Preview, y la eliminación de rechazos puede aumentar la probabilidad de generar contenido ofensivo o incorrecto.
- Idiomas: no se documenta qué idiomas soporta; no asumir cobertura multilingüe sin verificar.
- Licencia: la licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como "other") impone condiciones específicas de uso comercial; es obligatorio revisar el LICENSE.md del repositorio antes de un despliegue en producción.
- Contexto: la ventana de 1M tokens es una especificación upstream; el contexto real depende del backend (llama.cpp) y del consumo de memoria KV.
- Multimodalidad: aunque el pipeline es image-text-to-text, la model card advierte que el funcionamiento multimodal real depende de la implementación del backend; no está garantizado en todas las versiones de llama.cpp.
- Cuantización híbrida: la variante Q4_K_M no cuantiza todos los tensores a 4 bits; algunos usan tipos de fallback (Q6_K, etc.), por lo que el rendimiento puede variar respecto a una cuantización uniforme.
- Requiere una versión reciente de llama.cpp con soporte explícito de la arquitectura NemoChonk; versiones antiguas fallarán al cargar el GGUF.
- El modelo es "uncensored/abliterated": no es apto para aplicaciones donde se requieran salvaguardas de contenido sin capas adicionales de moderación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-3MPER0RR-Abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo original Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
