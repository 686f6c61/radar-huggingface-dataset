# kimhyunwoo/Spark-35B-A3B-Ko

## Resumen

Spark-35B-A3B-Ko es una cuantizacion GGUF en formato llama.cpp de un modelo de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, pasando por una version intermedia sin censura de AtomicChat. El autor de la ficha es el usuario kimhyunwoo y el modelo esta orientado a conversacion y tool calling en coreano e ingles, con enfasis declarado en el dominio de vehiculos segun los tags del repositorio.

El modelo declara 56.376.690.560 parametros totales en los metadatos del Hub (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token en la nomenclatura del modelo base). Se distribuye unicamente en formato GGUF con cuantizacion generada mediante imatrix, lo que permite ejecucion en llama.cpp y en endpoints compatibles con la API de OpenAI. La licencia es Apache 2.0 y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia radica en combinar una arquitectura MoE de bajo coste de inferencia con soporte de tool calling y un ajuste orientado al idioma coreano, un nicho con menos oferta de modelos abiertos que el ingles o el chino. No obstante, el repositorio no publica model card detallada ni resultados de evaluacion, por lo que gran parte de las especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 38,8 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura de mezcla de expertos (MoE) heredada de Qwen4-35B-A3B, con 56.376.690.560 parametros totales registrados en los metadatos del Hub. El repositorio se presenta como una cuantizacion GGUF del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez deriva de Qwen/Qwen4-35B-A3B. La cuantizacion se ha realizado con la tecnica imatrix de llama.cpp, que calibra los factores de cuantizacion con datos de activacion para reducir la perdida de calidad en modelos MoE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas del modelo base. El ajuste declarado en los tags se orienta a conversacion y tool calling en coreano e ingles, con una especializacion indicada en el dominio de vehiculos, pero no se documenta el procedimiento de ajuste ni los datos empleados.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Soporte de tool calling y function calling, segun los tags del repositorio.
- Capacidad de razonamiento multi-paso y uso en agentes, inferida del soporte de tool calling, sin documentacion adicional.
- Ejecucion en llama.cpp y en endpoints compatibles con la API de OpenAI (tag endpoints_compatible).
- Especializacion declarada en el dominio de vehiculos (tag vehicle), sin detalle sobre el alcance de dicha especializacion.
- Capacidades multilingues limitadas a coreano e ingles; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano e ingles con soporte de tool calling, lo que permite conectarlo a sistemas de consulta de pedidos o incidencias. La ventana de contexto no esta documentada, por lo que habria que validarla antes de desplegarlo en produccion.
- Asistente de dominio automovilistico: el tag vehicle sugiere un ajuste para consultas sobre vehiculos; podria emplearse en concesionarios o talleres para responder dudas tecnicas y consultar fichas de producto mediante function calling.
- Integracion en pipelines de agentes: al ser compatible con endpoints de la API de OpenAI, puede sustituir a modelos propietarios en orquestadores de agentes que ya usen ese formato, con la ventaja de ejecucion local en llama.cpp.
- Despliegue en infraestructura propia: el formato GGUF y la cuantizacion imatrix permiten servir el modelo en servidores sin GPU de gama alta, reduciendo costes frente a APIs externas.
- Prototipado de asistentes bilingues coreano-ingles: util para equipos que necesitan un modelo abierto con licencia Apache 2.0 para experimentar en entornos de investigacion o desarrollo interno.
- Generacion de respuestas en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen de la infraestructura, lo que encaja en casos con datos sensibles de clientes o vehiculos.
- Evaluacion comparativa de cuantizaciones MoE: el uso de imatrix lo convierte en un candidato para estudiar la degradacion de calidad de cuantizaciones GGUF en arquitecturas MoE, siempre que se disponga de un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 38,8 GB en disco, por lo que la cuantizacion completa requiere al menos ~40 GB de VRAM o memoria unificada para cargar todos los pesos; con cuantizaciones mas agresivas (no documentadas) el requisito podria reducirse.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 24 GB en configuracion multi-GPU para la cuantizacion publicada. En GPU de consumo, una RTX 4090 de 24 GB no puede cargar el repositorio completo tal cual, aunque podria ejecutar variantes mas cuantizadas si el autor las publica.
- Cabe en GPU de consumo: no con la cuantizacion publicada de 38,8 GB; si con cuantizaciones de menor precision no disponibles en la ficha.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con la API de OpenAI (tag endpoints_compatible), Ollama si se importa el GGUF, y vLLM o TGI solo si se dispone de pesos en safetensors, que no se ofrecen en este repositorio.
- Latencia y throughput estimados: no disponibles. Al tratarse de una arquitectura MoE con aproximadamente 3B de parametros activos segun la nomenclatura, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-35B-A3B-Ko | 56,4B totales (MoE, ~3B activos segun nomenclatura) | No disponible | Apache 2.0 | GGUF | Ajuste coreano-ingles, tool calling, acceso gated |
| Qwen4-35B-A3B (base) | ~35B totales (MoE) | No disponible | No disponible en la ficha | No disponible | Modelo original del que deriva |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | ~35B totales (MoE) | No disponible | No disponible en la ficha | GGUF | Version intermedia sin censura |
| Alternativas MoE abiertas de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear automatizaciones y pipelines de CI.
- Procedencia sin censura: el modelo deriva de una version "Uncensored", lo que implica que las salvaguardas de contenido del modelo original pueden estar reducidas o eliminadas; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Sin model card detallada: no hay documentacion sobre datos de entrenamiento, sesgos, evaluaciones ni procedimiento de ajuste, lo que dificulta la auditoria.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser un ajuste conversacional sin benchmarks, el riesgo debe considerarse no cuantificado.
- Cobertura linguistica limitada: solo coreano e ingles; el rendimiento en castellano no esta documentado ni es un objetivo declarado.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperacion sobre documentos extensos.
- Requisitos de memoria elevados: 38,8 GB de pesos en disco limitan el despliegue a servidores con GPU de 40 GB o superiores, o a configuraciones multi-GPU.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B no se detalla en la ficha y conviene verificarla antes de un despliegue comercial.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/kimhyunwoo/Spark-35B-A3B-Ko
- Modelo base intermedio: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
