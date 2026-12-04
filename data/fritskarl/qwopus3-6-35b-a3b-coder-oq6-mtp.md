# fritskarl/Qwopus3.6-35B-A3B-Coder-oQ6-mtp

## Resumen

Qwopus3.6-35B-A3B-Coder-oQ6-mtp es una cuantizacion en 6 bits del modelo Qwopus3.6-35B-A3B-Coder, un modelo de arquitectura MoE (mixture of experts) orientado a generacion de codigo y derivado de la familia Qwen 3.5. El artefacto lo publica el usuario fritskarl mediante la herramienta oQ (oMLX v0.4.5.dev1), que aplica cuantizacion de precision mixta. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos pensada para ejecucion en hardware Apple mediante la libreria MLX.

El modelo base declara 35.951.822.704 parametros totales en safetensors (aproximadamente 35,9 mil millones), con un diseno MoE que segun el nombre activa unos 3 mil millones de parametros por token (el sufijo "A3B"). El sufijo "mtp" sugiere soporte de multi-token prediction, aunque la model card no lo detalla.

Su relevancia practica es acotada: se trata de un artefacto de cuantizacion con 17 descargas y sin likes, sin model card tecnica completa, sin licencia declarada y sin benchmarks publicados. Resulta util unicamente para quien necesite ejecutar el modelo base en Mac con MLX a 6 bits y grupo de 64, asumiendo los riesgos de trazabilidad que implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (clase `qwen3_5_moe`), con posible multi-token prediction |
| Parametros totales | 35.951.822.704 (~35,9 B) |
| Parametros activos | ~3 B por token (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64, precision mixta (oQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 30,1 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la clase `qwen3_5_moe`, es decir, un transformer con capas de mezcla de expertos dispersa. El nombre indica 35,9 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, un patron habitual en modelos MoE eficientes en inferencia. El sufijo "mtp" apunta a multi-token prediction, una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la generacion, aunque la model card no aporta detalles sobre su implementacion.

No hay informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, fases de RLHF o DPO, ni innovaciones de atencion. La model card del artefacto solo documenta el proceso de cuantizacion: oQ (oMLX v0.4.5.dev1) con 6 bits, group size 64 y formato MLX safetensors. Se desconoce que capas reciben mayor o menor precision dentro del esquema de precision mixta.

## Capacidades

- Generacion de codigo: el sufijo "Coder" indica un ajuste orientado a programacion, aunque no hay evaluacion publicada que lo respalde.
- Razonamiento y generacion de texto general, heredados del modelo base Qwen 3.5.
- Posible decodificacion acelerada por multi-token prediction (sufijo "mtp"), sin confirmacion tecnica.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con MLX: el formato safetensors MLX y la cuantizacion a 6 bits permiten cargar el modelo en equipos Apple Silicon con memoria unificada amplia, usando la libreria mlx y mlx-lm.
- Asistencia de programacion en el editor: al estar orientado a codigo, puede integrarse en flujos locales de autocompletado o generacion de funciones, siempre que se valide su calidad con pruebas propias dado que no hay benchmarks.
- Prototipado de agentes de codigo en local: util para experimentar con pipelines de generacion y revision de parches sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de oQ a 6 bits frente al modelo base en tareas de codigo.
- Procesamiento por lotes de refactorizacion: con 35,9 B totales y ~3 B activos, el coste por token es contenido, lo que facilita tareas de volumen moderado en hardware de escritorio.
- Investigacion sobre MoE y decodificacion especulativa: permite reproducir experimentos de multi-token prediction en un entorno MLX si se confirma esa capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 30,1 GB en 6 bits, por lo que se necesita al menos unos 32 GB de memoria unificada para cargar los pesos, mas margen para KV cache y contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 32-64 GB de memoria unificada; no en GPUs NVIDIA de 24 GB por el tamano de los pesos.
- Opciones de despliegue: mlx y mlx-lm (libreria declarada); llama.cpp, vLLM, Ollama o TGI no soportan directamente este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwopus3.6-35B-A3B-Coder-oQ6-mtp | 35,9 B totales, ~3 B activos | no disponible | MLX safetensors 6 bits | no disponible | Cuantizacion oQ, orientada a MLX |
| Modelo base Qwopus3.6-35B-A3B-Coder | 35,9 B totales | no disponible | safetensors | no disponible | Referencia sin cuantizar |
| Qwen 3.5 MoE de tamano equivalente | no disponible | no disponible | safetensors | no disponible | Familia de origen segun la clase `qwen3_5_moe` |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantia de uso comercial; debe contactarse con el autor o consultarse la licencia del modelo base antes de produccion.
- Artefacto de cuantizacion: la perdida de calidad respecto al modelo base no esta medida ni documentada.
- Sin benchmarks ni evaluaciones: no hay evidencia publicada de rendimiento en codigo, matematicas o razonamiento.
- Sin model card tecnica del modelo base: se desconocen datos de entrenamiento, sesgos y composicion del dataset.
- Riesgo de alucinacion: inherente a los modelos generativos y no cuantificado en este artefacto.
- Dependencia de MLX: no es portable a ecosistemas CUDA sin reconversion, lo que limita su uso en servidores.
- Baja traccion (17 descargas, 0 likes): sin comunidad que valide el artefacto ni reporte problemas.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni ventanas largas.
- El sufijo "mtp" no esta explicado en la model card: la capacidad de multi-token prediction es una inferencia, no un dato confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Qwopus3.6-35B-A3B-Coder-oQ6-mtp
- Perfil del autor: https://huggingface.co/fritskarl
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Perfil en X del autor: https://x.com/FritsKarl
