# Jfish123/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta version concreta, publicada por el usuario Jfish123, reproduce sin cambios los pesos cuantizados y el ajuste "uncensored" realizados por AtomicChat sobre el modelo base, y anade configuraciones probadas de llama.cpp para ejecutarlo en GPUs de consumo. La relevancia de esta ficha radica en que documenta un artefacto practico de despliegue local, no un modelo nuevo.

El modelo pertenece a la familia Qwen4 y emplea una arquitectura MoE con 35B de parametros nominales (A3B indica aproximadamente 3B parametros activos por token). El repositorio incluye una unica cuantizacion IQ2_XS de 24,2 GB que, gracias a la colocacion de capas de expertos en RAM del sistema mediante `-ncmoe`, mantiene los pesos en GPU por debajo de 10 GB y permite 128k de contexto en una RTX 5080 de 16 GB. Es, por tanto, un ejemplo de inferencia de un MoE grande en hardware de consumo.

La licencia declarada es Apache 2.0 y el pipeline es text-generation. El autor advierte de que se han eliminado los rechazos del modelo, lo que traslada toda la responsabilidad de uso al operador. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (dato real de safetensors); nominal 35B segun nombre del modelo |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | 128k tokens (configuracion probada); existe variante de 256k en otro repositorio |
| Tipos de cuantizacion | IQ2_XS (unica incluida en el repo); KV cache en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 47,4 GB |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF; original Qwen/Qwen4-35B-A3B |
| Biblioteca | gguf / llama.cpp |
| Descargas | 1.668 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B. El dato de parametros totales reportado por safetensors (56.376.690.560) es superior al nominal de 35B, lo que sugiere que el conteo incluye tablas de embeddings u otros componentes no activos por token; no se dispone de desglose detallado. El modelo incorpora una tabla de embedding por capa (per-layer embedding, PLE) de aproximadamente 11,5 GB que el autor recomienda mantener en CPU y leer desde disco bajo demanda.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO en el modelo base. El ajuste "uncensored" realizado por AtomicChat consiste, segun la descripcion, en la eliminacion de los rechazos del modelo, pero no se detalla la metodologia (fine-tuning, ablacion de direcciones de rechazo u otra). La innovacion practica documentada en este repositorio no es arquitectonica sino de despliegue: la combinacion de `-ncmoe` con `-ot per_layer_token_embd=CPU` para mantener los pesos en GPU por debajo de 10 GB.

## Capacidades

- Generacion de texto conversacional y multi-turno, con contexto de hasta 128k tokens en la configuracion probada.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4 (no verificados con benchmarks en la informacion disponible).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Inferencia local en hardware de consumo gracias a la cuantizacion IQ2_XS y a la colocacion parcial de expertos en RAM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": ausencia de rechazos en las respuestas, segun el autor.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking.

## Casos de uso

- Despliegue local de un MoE de gran tamano en una GPU de 16 GB: el modelo permite ejecutar una ventana de 128k tokens con unos 12,6 GB de VRAM total usando la configuracion documentada, adecuado para estaciones de trabajo con RTX 5080 o similares.
- Experimentacion con modelos sin filtros de rechazo: util para investigacion sobre comportamiento de modelos y evaluacion de sesgos, siempre bajo responsabilidad del operador.
- Procesamiento de documentos largos: la ventana de 128k tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con la KV cache cuantizada a q8_0 para reducir memoria.
- Asistentes conversacionales autoalojados: la plantilla de chat con `--jinja` y los parametros de muestreo documentados (temp 1.0, top-p 0.95, top-k 20) permiten montar un servidor llama.cpp compatible con endpoints.
- Generacion de codigo en entornos aislados: el modelo puede integrarse en pipelines locales donde no se desea enviar datos a APIs externas, manteniendo los pesos en disco y GPU.
- Pruebas de estres de inferencia MoE: sirve como banco de pruebas para medir throughput (~93 tok/s reportados) y latencia con distintas configuraciones de `-ncmoe` y cuantizacion de KV cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de inferencia, medido por el autor en una RTX 5080 (16 GB):

| Metrica | Valor |
|---|---|
| Fichero | Qwen4-35B-A3B-Uncensored-AD-IQ2_XS.gguf (24,2 GB) |
| Pesos en GPU | 9,65 GB (`-ncmoe 9`) |
| Contexto | 128k, KV cache q8_0 |
| VRAM total | 12,6 GB |
| Velocidad | ~93 tok/s |

## Requisitos de hardware

- VRAM estimada: 12,6 GB totales con la configuracion documentada (9,65 GB de pesos en GPU mas KV cache q8_0 para 128k).
- GPU recomendada segun el autor: RTX 5080 de 16 GB; en GPUs con menos memoria debe aumentarse `-ncmoe` (cada paso mueve aproximadamente 0,2 GB a RAM).
- Cabe en GPU de consumo: si, con al menos 16 GB de VRAM y suficiente RAM del sistema para las capas de expertos desplazadas.
- Almacenamiento: imprescindible SSD rapido, ya que la tabla PLE de ~11,5 GB se lee desde disco bajo demanda.
- Opciones de despliegue: llama.cpp (version b12969 o superior) mediante `llama-server`; el autor incluye un lanzador de Windows (`start-qwen4-uncensored.cmd`).
- Parametros de ejecucion clave: `-ngl 999 -fit off -ot per_layer_token_embd=CPU --lazy-mode auto -ncmoe 9 -c 131072 -ctk q8_0 -ctv q8_0 -np 1 --jinja -fa on`.
- Throughput estimado: ~93 tok/s en RTX 5080 con la configuracion anterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. La comparacion se limita a la relacion con el modelo base y sus variantes:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jfish123/Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B nominales / ~3B activos | 128k | GGUF IQ2_XS | Apache 2.0 | Configuracion para 16 GB VRAM |
| Jfish123/Qwen4-35B-A3B-Uncensored-256k-GGUF | 35B nominales / ~3B activos | 256k | GGUF | Apache 2.0 | Variante de contexto extendido |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B nominales / ~3B activos | no disponible | GGUF | Apache 2.0 | Origen de los pesos y cuantizaciones |
| Qwen/Qwen4-35B-A3B | 35B nominales / ~3B activos | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los rechazos; puede generar contenido danino, ilegal o inseguro. El autor declara explicitamente que la responsabilidad de uso recae en el operador.
- La cuantizacion IQ2_XS es muy agresiva (2 bits por peso aproximadamente); es previsible una perdida de calidad frente al modelo en precision completa, aunque no se aportan mediciones.
- El conteo de parametros de safetensors (56,4B) no coincide con el nominal de 35B; conviene verificar el desglose antes de planificar recursos.
- Requiere SSD rapido y suficiente RAM del sistema; la tabla PLE de ~11,5 GB se lee desde disco y puede degradar la latencia si el almacenamiento es lento.
- Dependencia de una version concreta de llama.cpp (b12969 o superior); versiones anteriores pueden no soportar los flags empleados.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede incumplir politicas de plataformas o normativa sectorial; se recomienda revision legal antes de produccion.
- Solo se incluye una cuantizacion en el repositorio; no hay alternativas de mayor precision para comparar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Uncensored-GGUF
- Variante de 256k: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Uncensored-256k-GGUF
- Repositorio de origen (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
