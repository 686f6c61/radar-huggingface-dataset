# Majipa/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es una cuantización en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por el usuario Majipa para permitir la ejecución local del modelo mediante llama.cpp. El modelo base es un transformer de 1.728.801.600 parámetros desarrollado por Liquid AI, orientado a inferencia en el borde (edge) y con una ventana de contexto que el editor del modelo base destaca hasta 32K tokens en sus pruebas de velocidad y memoria. Esta ficha describe la cuantización Q4_K_M, que es el único archivo publicado en el repositorio.

La relevancia de esta publicación es práctica: reduce el modelo base a un único archivo GGUF de 1048,7 MiB (aproximadamente 1,02 GiB de descarga) que puede ejecutarse en hardware de consumo con llama.cpp, sin necesidad de infraestructura de GPU profesional. Al tratarse de una cuantización independiente, los pesos han sido modificados respecto al original en BF16, por lo que las métricas de rendimiento del editor del modelo base no son necesariamente extrapolables a este archivo.

El repositorio no incluye información sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks propios. La licencia es la LFM Open License v1.0, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K tokens segun las pruebas del editor del modelo base; no confirmado para este archivo |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B: no se especifica si emplea atención lineal, mezcla de expertos, capas híbridas o un transformer convencional, ni se documentan el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo único verificable es el recuento de parámetros (1.728.801.600) y que el modelo base se distribuye en safetensors y en una versión BF16 en GGUF.

Respecto a esta publicación concreta, se trata de una cuantización independiente generada con llama.cpp (revisión `dee6fc6a418d9083927f0d525787213f535c8971`) a partir de la revisión `f382538cba9c99c6706a608e91c567c7b530b751` del modelo base. El archivo resultante aplica cuantización Q4_K_M, un esquema de bloques de 4 bits con escalas de 6 bits para los tensores más sensibles, lo que reduce el tamaño a 1048,7 MiB. Al haberse modificado los pesos, el comportamiento puede diferir del original en BF16.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y la etiqueta conversational sugiere uso en diálogo multi-turno.
- Ejecución local mediante llama.cpp, con compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad de contexto largo: el editor del modelo base prueba hasta 32K tokens, lo que habilita tareas de resumen y conversación con documentos extensos, sujeto a la ventana efectiva del archivo cuantizado.
- Razonamiento y código: no disponible en la información proporcionada; no se documentan capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el archivo Q4_K_M de ~1 GiB puede ejecutarse en un portátil con llama.cpp para mantener conversaciones multi-turno sin conexión, aprovechando la ventana de contexto del modelo base para recordar el historial de la sesión.
- Prototipado rápido en estaciones de trabajo sin GPU dedicada: al caber en memoria RAM convencional, permite validar prompts y flujos conversacionales antes de migrar a una versión mayor o a infraestructura en la nube.
- Generación de texto en dispositivos de borde: el tamaño reducido y el formato GGUF lo hacen adecuado para integrarse en aplicaciones de escritorio o embebidas que requieran generación de texto con latencia baja y sin dependencia de red.
- Procesamiento de documentos largos en local: con la ventana de hasta 32K tokens del modelo base, puede emplearse para resumir o extraer información de contratos, informes o artículos sin enviar datos a terceros, siempre que se valide el comportamiento tras la cuantización.
- Base para fine-tuning ligero o evaluación comparativa: sirve como punto de partida para medir la degradación de calidad introducida por Q4_K_M frente al BF16 y decidir si la cuantización es suficiente para un caso concreto.
- Integración en pipelines de CI/CD para pruebas de humo: al ser un único archivo y descargarse en ~1 GiB, puede incluirse en entornos de integración para verificar que las aplicaciones que consumen el modelo arrancan y responden correctamente.
- Chatbot de atención al cliente en entornos con requisitos de privacidad: desplegado en servidores propios mediante llama.cpp, evita la exposición de conversaciones a APIs externas, aunque requiere revisar la licencia antes de un uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparativa de velocidad y memoria del editor del modelo base (Liquid AI) medida con su propio modelo Q4_0 a 32K de contexto y con offload a GPU, pero el propio autor advierte que no son mediciones de los archivos de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1048,7 MiB; con overhead de contexto y KV cache, se recomienda al menos 2-3 GB de memoria disponible para ventanas moderadas, y más para contextos cercanos a 32K.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder alojar el modelo con offload parcial o total.
- ¿Cabe en GPU consumer? Sí, previsiblemente en tarjetas de gama media y alta (por ejemplo, RTX 3060 en adelante), aunque no hay mediciones publicadas para este archivo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, otros runners que lo soporten (Ollama, LM Studio, etc., no confirmados explícitamente).
- Latencia y throughput estimados: no disponibles para este archivo; las cifras del editor corresponden al modelo base en Q4_0 y no son extrapolables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Majipa/LFM3-1.7B-GGUF (esta ficha) | 1,73B | hasta 32K (modelo base) | GGUF Q4_K_M | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73B | hasta 32K | safetensors / BF16 GGUF | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-GGUF (BF16 de referencia) | 1,73B | hasta 32K | GGUF BF16 | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Otras alternativas de tamaño similar (por ejemplo, modelos de ~1-2B parámetros de otros editores) no se detallan aquí por falta de datos verificables en la información disponible.

## Limitaciones y advertencias

- La cuantización Q4_K_M modifica los pesos: puede producir degradación de calidad respecto al BF16 original, especialmente en tareas de razonamiento o generación de código, sin que se hayan publicado evaluaciones que lo cuantifiquen.
- No hay información sobre sesgos conocidos, idiomas soportados ni comportamiento multilingüe; no debe asumirse cobertura de castellano sin validación previa.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño; no se documentan mitigaciones específicas.
- La licencia LFM Open License v1.0 está etiquetada como "other" en Hugging Face y puede imponer restricciones al uso comercial; es imprescindible leer el archivo LICENSE del repositorio antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con validación de la comunidad; conviene verificar la integridad del archivo con SHA256SUMS.
- El autor no ofrece garantías sobre el rendimiento ni sobre la equivalencia funcional con el modelo base.
- La ventana de 32K procede de las pruebas del editor del modelo base; el contexto efectivo del archivo cuantizado no está confirmado.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Majipa/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Versión GGUF BF16 de referencia del editor: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Sección de inferencia en el borde del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B#edge-inference
- Licencia (archivo en el repositorio): https://huggingface.co/Majipa/LFM3-1.7B-GGUF/blob/main/LICENSE
- Sumas de verificación: https://huggingface.co/Majipa/LFM3-1.7B-GGUF/blob/main/SHA256SUMS
