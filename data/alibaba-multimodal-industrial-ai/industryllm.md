# alibaba-multimodal-industrial-ai/IndustryLLM

## Resumen

IndustryLLM es un modelo de lenguaje de pesos abiertos especializado en el dominio industrial y de compras B2B, desarrollado por el equipo de IA multimodal e industrial de Alibaba. Se construye a partir de Qwen/Qwen3.5-35B-A3B-Base mediante preentrenamiento continuado y ajuste supervisado de todos los parametros, y esta disenado para interpretar consultas de compradores expresadas en jerga coloquial, normalizar especificaciones tecnicas y detectar conflictos o carencias de parametros antes de enviar una peticion al catalogo de productos.

El modelo emplea una arquitectura de mezcla de expertos con atencion hibrida (Qwen3_5MoeForConditionalGeneration), con 35.107 millones de parametros totales y aproximadamente 3.000 millones activados por token (8 expertos enrutados mas 1 compartido sobre un total de 256). Su ventana de contexto arquitectonica alcanza los 262.144 tokens, aunque el ajuste fino se realizo sobre secuencias empaquetadas de 12.288 tokens. La licencia Apache 2.0 y el formato BF16 safetensors facilitan su integracion en entornos de produccion.

La relevancia actual del modelo reside en su enfoque de reconstruccion de datos guiada por fallos: el corpus de entrenamiento incorpora unos 100.000 millones de tokens, de los cuales 5.000 millones corresponden a normas nacionales (por ejemplo GB/T) y especificaciones tecnicas, y 10.000 millones a registros reales de transacciones y consultas B2B. Ademas, ofrece dos modos de inferencia (razonamiento y respuesta directa) que permiten ajustar la latencia a los requisitos de cada pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos con atencion hibrida (Qwen3_5MoeForConditionalGeneration) |
| Parametros totales | 35.107.181.936 (35,1B) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens (limite arquitectonico); ajuste fino sobre secuencias empaquetadas de 12.288 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (16 shards), repo de 70,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B-Base, un transformer de mezcla de expertos con atencion hibrida. IndustryLLM adapta los parametros del modelo de lenguaje mediante preentrenamiento continuado (CPT) y ajuste supervisado de todos los parametros con objetivos de profesor filtrados por tarea. El torre de vision y los modulos de proyeccion multimodal del modelo base permanecen congelados, de modo que la adaptacion se concentra en el razonamiento text-based sobre ingenieria y compras.

El corpus de entrenamiento suma aproximadamente 100.000 millones de tokens: 5.000 millones de normas nacionales (GB/T y similares) y especificaciones tecnicas, 10.000 millones de registros autenticos de transacciones y consultas B2B, y 60.000 millones de tokens de replay general. La innovacion principal es la reconstruccion de datos guiada por fallos, que combina reescritura multi-registro en 10 generos y 8 estilos de escritura, edicion factual minima enrutada por confianza y sintesis de QA dirigida a errores. Esto corrige el desajuste de registro entre la jerga del comprador y el lenguaje tecnico, y reduce la fragilidad factual ante codigos de norma truncados o errores foneticos (por ejemplo, resolver `42络钼` a `42CrMo` y `16674` a `GB/T 16674`).

## Capacidades

- Generacion de texto y razonamiento tecnico en el dominio industrial y de aprovisionamiento.
- Estructuracion de consultas de compra: normalizacion de parametros, unidades y codigos de norma.
- Deteccion de conflictos y carencias en especificaciones geometricas antes del envio al catalogo.
- Resolucion de jerga coloquial, errores foneticos y codigos de estandar truncados.
- Modo de razonamiento (`Think`) con trazas de cadena de pensamiento multi-paso para tareas analiticas y de satisfaccion de restricciones.
- Modo de respuesta directa (`No-Think`) que elimina la cadena de pensamiento intermedia para entornos con SLA inferior a 2 segundos.
- Plantillas de chat nativas de Qwen3.5 para ambos modos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: la arquitectura hereda los pesos multimodales del modelo base, pero el codificador visual esta congelado y no se evalua para planos, CAD ni clasificacion de imagenes de defectos.

## Casos de uso

- Estructuracion de consultas de compra en portales B2B: el modelo recibe la peticion en lenguaje coloquial del comprador y devuelve parametros normalizados con unidades y codigos de norma, lo que permite integrarla directamente en el motor de catalogo.
- Deteccion temprana de conflictos de especificacion: ante una consulta con medidas contradictorias (por ejemplo, M10*35 con longitud 50), el modelo identifica la incompatibilidad y la senala antes de despachar la busqueda, evitando resultados erroneos.
- Normalizacion de codigos de estandar truncados: convierte referencias parciales como `16674` en `GB/T 16674`, lo que reduce los fallos de coincidencia en bases de datos de productos.
- Atencion al cliente tecnica en aprovisionamiento industrial: gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens, manteniendo el hilo de especificaciones entre mensajes.
- Analisis de ingenieria con modo de razonamiento: para evaluar restricciones de diseno o comparar alternativas de material, el modo `Think` genera trazas multi-paso que el equipo tecnico puede auditar.
- Integracion en pipelines de baja latencia: el modo `No-Think` permite respuestas por debajo de 2 segundos, adecuado para APIs de normalizacion de consultas en tiempo real.
- Generacion de fichas tecnicas y resumenes de especificaciones: el modelo puede redactar descripciones normalizadas a partir de registros de transaccion e inquietudes de compradores.
- Control de calidad de datos de catalogo: deteccion de campos incompletos o incoherentes en registros de producto antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos, mas memoria para cache KV; se recomienda un minimo de 80 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism.
- Cuantizacion: no se documentan tipos de cuantizacion en la informacion disponible; para ejecucion en GPU de consumo seria necesario cuantizar a 8 o 4 bits, lo que reduciria los requisitos a rangos de 18-36 GB, aunque no hay validacion publicada.
- GPU de consumo: el modelo completo en BF16 no cabe en una RTX 4090 (24 GB); con cuantizacion agresiva podria ser viable, pero no hay datos confirmados.
- Opciones de despliegue: transformers >= 5.2.0 con soporte nativo de Qwen3.5 MoE y accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia: el modo `No-Think` esta disenado para SLA inferior a 2 segundos en estructuracion de consultas; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| IndustryLLM | 35,1B | ~3B | 262.144 tokens | Apache 2.0 | Industrial y compras B2B |
| Qwen/Qwen3.5-35B-A3B-Base | 35B (aproximado) | ~3B | No disponible | No disponible | Base generalista multimodal |
| Alternativas especializadas en dominio industrial | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con otros modelos especializados en dominio industrial no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base Qwen3.5-35B-A3B-Base, del que IndustryLLM hereda arquitectura y tamano, y al que anade el corpus industrial, la reconstruccion de datos y los modos de inferencia.

## Limitaciones y advertencias

- Adaptacion solo textual: aunque hereda pesos multimodales del modelo base, el codificador visual esta congelado y el modelo no se ha evaluado para planos de ingenieria, archivos CAD ni clasificacion de imagenes de defectos.
- Operaciones criticas de seguridad: las salidas no deben tomarse como garantia de ingenieria certificada para equipos de alto riesgo (recipientes a presion, sellos de gas explosivo) sin validacion experta independiente y certificados oficiales del fabricante.
- Frontera de sistema: la relevancia de categoria no equivale a elegibilidad de producto; la elegibilidad fisica final debe evaluarse aguas abajo mediante una puerta de evidencia con logica de tres valores (`Satisfied`, `Unknown`, `Violated`), donde la evidencia no verificada se evalua como `unknown` y no como `satisfied`.
- Riesgo de alucinacion: no se documentan tasas de alucinacion en la informacion disponible; el enfoque de edicion factual minima reduce la fragilidad, pero no la elimina.
- Idiomas soportados: no disponibles; la model card y los ejemplos estan en chino, y no se confirma el rendimiento en castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que conviene revisar antes de desplegar.
- Contexto de ajuste fino: aunque el limite arquitectonico es de 262.144 tokens, el ajuste se realizo sobre secuencias de 12.288 tokens, por lo que el rendimiento mas alla de esa longitud no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alibaba-multimodal-industrial-ai/IndustryLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Informe tecnico (PDF): https://huggingface.co/alibaba-multimodal-industrial-ai/IndustryLLM/resolve/main/IndustryLLM_paper.pdf
- Paper en arXiv: https://arxiv.org/abs/2609.31871
- Equipo de IA multimodal e industrial de Alibaba: https://huggingface.co/alibaba-multimodal-industrial-ai
