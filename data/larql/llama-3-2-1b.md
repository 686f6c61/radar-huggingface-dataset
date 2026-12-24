# larql/llama-3.2-1b

## Resumen

llama-3.2-1b es un contenedor VINDEX3 publicado por el usuario larql que empaqueta los pesos BF16 sin modificar de meta-llama/Llama-3.2-1B junto con la estructura del modelo como un grafo ejecutable e inspeccionable. No se trata de un fine-tuning ni de una variante entrenada por larql: el modelo base y sus capacidades son las del Llama 3.2 de 1.000 millones de parametros de Meta, simplemente reempaquetado para el runtime LARQL.

El objetivo del contenedor es habilitar la inspeccion y la intervencion sobre las activaciones internas mediante LQL (capture e interventions) sin salir del ecosistema LARQL, algo que un checkpoint estandar en safetensors no ofrece de forma directa. Requiere LARQL v0.7.0 o superior y puede ejecutarse en CPU o con `larql run --metal` en Apple Silicon.

Su relevancia es acotada: se trata de una publicacion reciente (diciembre de 2026) con 0 descargas y 0 likes, orientada a experimentacion con interpretabilidad y analisis mecanicista de un modelo pequeno, no a despliegue en produccion. El repo ocupa 2,5 GB, coherente con pesos BF16 de un modelo de 1B parametros mas metadatos del grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1B (segun el modelo base meta-llama/Llama-3.2-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de este contenedor |
| Tipos de cuantizacion | no disponible (el contenedor incluye los pesos originales en BF16, sin modificar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | VINDEX3 (contenedor de LARQL con pesos BF16 originales mas grafo estructural); no disponible en safetensors o GGUF |

## Arquitectura y entrenamiento

El contenedor no define una arquitectura nueva: reproduce la de Llama 3.2 1B, un transformer decoder-only, con los pesos BF16 exactos del checkpoint `meta-llama/Llama-3.2-1B` en la revision `4e20de362430cd3b72f300e6b0f18e50e7166e08`. Lo anadido por larql es la representacion del modelo como grafo ejecutable e inspeccionable dentro del formato VINDEX3, lo que permite lanzar capturas e intervenciones LQL sobre las activaciones.

No se aporta informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni fases de RLHF o DPO de este contenedor, ni se documenta ninguna innovacion de inferencia (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia ejecucion en CPU y en Metal. La verificacion de integridad y los digests del repackaging estan documentados en PROVENANCE.md.

## Capacidades

- Generacion de texto autoregresiva en modo base: es un modelo base, completa texto y no dispone de plantilla de chat.
- Capturas e intervenciones LQL sobre las activaciones internas mediante el runtime LARQL, orientadas a analisis de representaciones y edicion de comportamiento.
- Ejecucion en CPU y aceleracion en Apple Silicon mediante `larql run --metal`, con un error maximo de log-probabilidad de 2,7e-05 en Metal frente a 3,7e-05 en CPU sobre mas de 300 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada para este contenedor.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponibles; no se documentan en la model card y no son propios de un modelo base de 1B sin ajuste de instrucciones.

## Casos de uso

- Interpretabilidad mecanicista: ejecutar `larql run hf://larql/llama-3.2-1b` y lanzar capturas LQL sobre capas concretas para estudiar que componentes codifican una prediccion determinada en un modelo de 1B.
- Intervenciones controladas sobre activaciones: modificar direcciones internas mediante LQL y medir el efecto sobre la distribucion de salida, con un error de log-probabilidad controlado (2,7e-05 en Metal).
- Investigacion reproducible con pesos sin alterar: al incluir los BF16 originales con digests en PROVENANCE.md, permite auditar que el comportamiento observado proviene del checkpoint de Meta y no de un reempaquetado lossy.
- Experimentos en portatiles Apple Silicon: la ejecucion con `--metal` permite iterar sobre un modelo de 1B sin depender de GPU dedicada ni de servidores.
- Validacion de runtimes alternativos: comparar la salida de LARQL frente a otros motores (llama.cpp, vLLM) sobre el mismo checkpoint base para medir discrepancias numericas.
- Material didactico de analisis de transformers: el grafo inspeccionable sirve para ensenar estructura interna de un transformer pequeno en cursos o talleres.
- Generacion de texto sin plantilla de chat: completados de prompts en tareas de prototipado donde no se necesita ajuste instruccional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico reportado es la fidelidad de la implementacion en Metal frente a CPU: error maximo de log-probabilidad de 2,7e-05 en Metal y 3,7e-05 en CPU, medido sobre secuencias de mas de 300 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,5 GB y los pesos estan en BF16, por lo que cabe esperar una huella de memoria en el entorno de los 2-3 GB solo para pesos, sin datos confirmados.
- GPU recomendadas: no se documentan GPU CUDA; la model card solo menciona CPU y Apple Silicon con `larql run --metal`.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de memoria si se confirma el requisito real de VRAM, aunque el dato no esta publicado en la informacion disponible.
- Opciones de despliegue: exclusivamente LARQL v0.7.0 o superior (`larql run hf://larql/llama-3.2-1b "..."`). vLLM, llama.cpp, Ollama y TGI no estan soportados segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/llama-3.2-1b | 1B | no disponible | VINDEX3 (LARQL) | Llama 3.2 Community License | Pesos BF16 sin modificar mas grafo inspeccionable; requiere LARQL v0.7.0+; CPU y Metal |
| meta-llama/Llama-3.2-1B | 1B | no disponible | safetensors | Llama 3.2 Community License | Checkpoint original de Meta; soportado por vLLM, llama.cpp, Ollama y TGI |
| meta-llama/Llama-3.2-1B-Instruct | 1B | no disponible | safetensors | Llama 3.2 Community License | Variante ajustada para instrucciones con plantilla de chat |
| Transformers VINDEX3 de otro modelo | no disponible | no disponible | VINDEX3 | no disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat ni ajuste de instrucciones, por lo que responde como completador de texto y no como asistente.
- El contenedor solo se ejecuta con LARQL v0.7.0 o superior; no es compatible de forma directa con ecosistemas estandar como transformers, vLLM, llama.cpp, Ollama o TGI.
- No se documentan idiomas soportados, datos de entrenamiento ni evaluaciones de calidad; cualquier afirmacion sobre rendimiento linguistico o sesgos requiere verificacion externa sobre el modelo base.
- Riesgo de alucinacion: heredado del Llama 3.2 1B base, y ampliado por la ausencia de ajuste de instrucciones y de plantilla de chat.
- Uso comercial sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta, incluidos requisitos de atribucion ("Built with Llama") y restricciones de la licencia comunitaria.
- Al ser un repackaging de pesos de Meta, la responsabilidad sobre el modelo subyacente recae en el checkpoint original; conviene revisar PROVENANCE.md y los digests antes de confiar en la integridad del contenido.
- Publicacion con 0 descargas y 0 likes y fecha de creacion 2026-12-24: no hay evidencia de uso en produccion ni de soporte comunitario.
- No se proporcionan datos de latencia ni de throughput, por lo que no puede estimarse su idoneidad para cargas concurrentes sin medirlo.

## Enlaces

- Hugging Face: https://huggingface.co/larql/llama-3.2-1b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Ficheros de licencia y avisos incluidos en el repo: LICENSE.txt, NOTICE.txt, USE_POLICY.md, PROVENANCE.md (relativos a la raiz del repositorio en Hugging Face)
