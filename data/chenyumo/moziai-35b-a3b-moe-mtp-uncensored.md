# chenyumo/moziAI-35B-A3B-MOE-MTP-Uncensored

## Resumen

MoziAier-35B V4.0 es una compilacion cuantizada de forma hibrida y con capa de protocolo del modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Alibaba Qwen con 35B parametros totales y 3B activos por token repartidos en 256 expertos. El autor de la ficha, chenyumo, publica esta variante con el identificador moziAI-35B-A3B-MOE-MTP-Uncensored, orientada a despliegue local en una sola GPU de consumo mediante cuantizacion por niveles guiada por calibracion imatrix y con decodificacion especulativa MTP integrada en el propio archivo GGUF.

Lo relevante de esta build es la combinacion de tres piezas: un archivo unico de 24,68 GiB (24,02 GiB de pesos efectivos) que carga en 16,49-16,64 GiB de VRAM con el resto de pesos residentes en memoria del sistema, un contexto de 256K por defecto sobre una ventana nativa de 1M tokens del modelo base, y una plantilla de chat incrustada que implementa un protocolo de tipado de tareas en tres niveles con razonamiento en siete dimensiones, recuperacion activa y autocorreccion Loop. Los pesos son PTQ puro: el comportamiento del protocolo proviene de la plantilla, no de entrenamiento adicional.

La ficha tecnica del autor declara licencia libre para uso comercial, heredada del base Apache-2.0, y cobertura multilingue segun la documentacion de Qwen, sin evaluacion independiente por parte del autor. El pipeline declarado es image-text-to-text e incluye proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), 256 expertos, con decodificacion especulativa MTP |
| Parametros totales | 56.376.690.560 (56,4B segun safetensors); el autor declara 35B totales para el base |
| Parametros activos | 3B por token |
| Longitud de contexto | 256K por defecto; 1M nativo del base; 500K-1M con 32 GB combinados VRAM + RAM |
| Tipos de cuantizacion | Hibrida por niveles (distinta precision por sensibilidad de tensor), guiada por imatrix; formato GGUF |
| Idiomas soportados | Ingles y chino declarados; cobertura multilingue adicional segun documentacion del base, no evaluada por el autor |
| Licencia | other (libre para uso comercial segun el autor; base Apache-2.0) |
| Formato de pesos | GGUF (llama-cpp) |
| Vision | Si, proyector de vision incluido |
| Tamano del repo | 104,7 GB |
| Tamano del archivo principal | 24,68 GiB (24,02 GiB de pesos efectivos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y 3B parametros activos por token sobre 35B totales. Esta build no entrena pesos: aplica cuantizacion post-entrenamiento (PTQ) con precision diferenciada por tensor segun su sensibilidad, calibrada con imatrix, y empaqueta todo en un unico GGUF de 24,68 GiB. La decodificacion especulativa MTP (multi-token prediction) viene integrada en el archivo principal y activada por defecto, lo que explica las tasas de decodificacion declaradas de aproximadamente 100 t/s a 256K y 60,18 t/s a 500K.

La innovacion propia del autor no esta en los pesos sino en la plantilla de chat incrustada, que implementa un protocolo de tres niveles: preguntas simples reciben una dimension de razonamiento y respuesta directa; preguntas analiticas se expanden a 3-5 dimensiones; tareas complejas activan las siete dimensiones (comprender intencion, recuperar informacion, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, verificacion cruzada). Sobre esa base se anaden descomposicion de tareas multi-etapa, recuperacion activa para preguntas sensibles al tiempo (el modelo declara intencion de busqueda y emite una consulta en lugar de responder desde memoria) y un bucle Loop de autocorreccion con marcador de finalizacion. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO del base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (256K por defecto, hasta 1M nativo).
- Razonamiento estructurado mediante protocolo de tres niveles y siete dimensiones incrustado en la plantilla.
- Descomposicion de tareas complejas en pasos ejecutables antes de responder.
- Recuperacion activa: emite consultas de busqueda para informacion reciente en lugar de responder desde entrenamiento.
- Autocorreccion Loop con ciclos ejecutar, evaluar, ajustar y verificar, y marcador de conclusion.
- Capacidades de vision mediante proyector incluido (pipeline image-text-to-text).
- Decodificacion especulativa MTP activada por defecto para acelerar la generacion.
- Soporte de ingles y chino declarado; cobertura multilingue adicional segun el base, no evaluada.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue via llama-cpp.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 20-24 GB: el modelo carga en 16,5-16,6 GiB de VRAM a 256K y derrama el resto a RAM del sistema, lo que permite trabajar con un MoE de clase 35B en una sola tarjeta de consumo sin infraestructura de servidor.
- Analisis de documentos largos: con 256K tokens de contexto por defecto se pueden procesar contratos, informes o bases de codigo extensas en una sola pasada, y con 32 GB combinados se alcanza el rango de 500K-1M para corpus de mayor tamano.
- Asistentes con recuperacion activa: el protocolo incrustado hace que el modelo declare intencion de busqueda y emita una consulta ante preguntas sensibles al tiempo, lo que encaja en pipelines RAG donde el orquestador ejecuta la busqueda y devuelve resultados.
- Tareas de razonamiento multi-etapa: la descomposicion y el bucle Loop de autocorreccion resultan utiles en planificacion de proyectos, analisis de riesgo o diagnostico tecnico donde se requiere trazabilidad del proceso.
- Procesamiento de imagenes con texto: al incluir proyector de vision, sirve para extraer informacion de capturas, diagramas o documentos escaneados y combinarla con razonamiento sobre el texto.
- Generacion de codigo y explicacion tecnica en ingles o chino: el modelo base Qwen4-35B-A3B esta orientado a codigo, y esta build mantiene esas capacidades con la ventaja de ejecucion local y sin coste por token.
- Prototipado de agentes conversacionales: la plantilla incrustada funciona sin flags adicionales, lo que simplifica la integracion en frameworks de agentes que solo necesitan apuntar a un endpoint compatible.

## Benchmarks y rendimiento

El autor reporta unicamente metricas de su propio conjunto de 120 preguntas sobre el protocolo, sin benchmarks estandar de razonamiento, codigo o matematicas:

| Metrica | Resultado |
|---|---|
| Protocolo propio (120 preguntas) | 92% |
| VRAM a 256K | 16,49-16,64 GiB |
| VRAM instantanea a 512K | 17,99 GiB (solo asignacion verificada) |
| VRAM pico a 500K (cold start, 509.740 tokens) | 22,65 GiB |
| Decodificacion a 256K | ~100 t/s |
| Decodificacion a 500K | 60,18 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,49-16,64 GiB para 256K; 22,65 GiB de pico medido para 500K; 24 GB o mas recomendado para 500K; 32 GB y mas holgado pero no imprescindible.
- GPU recomendadas: RTX 4090 (24 GB) para 500K; RTX 3090 (24 GB) equivalente; tarjetas de 20 GB como RTX 3080 Ti o A4500 para 256K; A100 y H100 sobradas para contexto completo y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 20 GB o mas; el resto de pesos se derrama a memoria del sistema de forma adaptativa.
- Memoria del sistema: se recomienda 32 GB o mas para alcanzar 500K-1M combinando VRAM y RAM.
- Opciones de despliegue: llama.cpp y cualquier frontend compatible con GGUF (Ollama, llama-cpp-python, LM Studio); el tag endpoints_compatible sugiere integracion con APIs compatibles con OpenAI.
- Latencia y throughput: aproximadamente 100 t/s de decodificacion a 256K y 60,18 t/s a 500K segun mediciones del autor; no se reporta latencia de prefill ni throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoziAier-35B V4.0 (esta build) | 35B (56,4B en safetensors) | 3B | 256K por defecto, 1M nativo | other (comercial libre) | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | Pesos originales en HF |
| Alternativas MoE de clase 30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. La comparacion con el base es directa en arquitectura y contexto, pero esta build anade cuantizacion hibrida, MTP y protocolo de plantilla, por lo que el rendimiento en tareas estandar puede diferir del original sin que el autor lo cuantifique.

## Limitaciones y advertencias

- Los pesos son PTQ puro: el comportamiento del protocolo depende de la plantilla de chat, no de entrenamiento; un template mal aplicado anula las capacidades de razonamiento estructurado.
- El nombre incluye "Uncensored", pero la model card no documenta que se hayan eliminado filtros de seguridad; no se debe asumir ausencia de sesgos ni de contenido danino.
- Riesgo de alucinacion inherente al base y agravado por la recuperacion activa: si el orquestador no ejecuta la consulta emitida, el modelo puede responder con informacion desactualizada.
- La cobertura multilingue no ha sido evaluada por el autor; solo ingles y chino estan declarados, y el castellano no figura entre los idiomas soportados.
- El contexto de 1M es el techo nativo del base y no ha sido probado; 500K se midio en cold start y 512K solo con asignacion verificada, sin prueba de saturacion.
- La licencia es "other": el autor afirma uso comercial libre heredado de Apache-2.0, pero conviene verificar los terminos exactos antes de integrar en producto.
- El rendimiento medido (t/s y VRAM) corresponde a un hardware concreto no especificado; en tarjetas distintas los valores pueden variar.
- El repo ocupa 104,7 GB, lo que exige espacio en disco considerable aunque el archivo principal sea de 24,68 GiB.
- La discrepancia entre los 35B declarados y los 56,4B de safetensors conviene tenerla en cuenta al planificar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-A3B-MOE-MTP-Uncensored
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de la build (referenciado en la model card): Qwen4-35B-A3B-GGUF, MoziSmartBit, MoziAier
- No se han encontrado enlaces adicionales a papers, blogs o demos en la informacion disponible.
