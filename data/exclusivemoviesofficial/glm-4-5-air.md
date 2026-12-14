# ExclusiveMoviesOfficial/GLM-4.5-Air

## Resumen

GLM-4.5-Air es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Zhipu AI (Z.ai) y distribuido en este repositorio de Hugging Face por el usuario ExclusiveMoviesOfficial. Con aproximadamente 110.500 millones de parametros totales y un subconjunto de parametros activos por token, esta disenado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia. Forma parte de la familia GLM-4.5, que incluye tambien la variante de mayor tamano GLM-4.5.

El modelo esta orientado a generacion de texto conversacional, razonamiento de multiples pasos, generacion de codigo y uso de herramientas (tool calling), con soporte nativo de los idiomas ingles y chino. Su publicacion se acompana del paper arXiv:2508.06471, que documenta la arquitectura y el proceso de entrenamiento de la familia GLM-4.5. El repositorio emplea el formato de pesos safetensors y la arquitectura `glm4_moe` implementada en la libreria transformers.

Es relevante ahora porque representa una alternativa abierta (licencia MIT) a modelos MoE propietarios de escala similar, con pesos publicados y compatibilidad con endpoints estandar de transformers. No obstante, el acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, tipo `glm4_moe` |
| Parametros totales | 110.468.824.832 (~110,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF/AWQ documentadas en la informacion) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mixture of Experts, identificada por el tipo `glm4_moe` en transformers. El numero total de parametros (unos 110.500 millones) corresponde al conjunto de expertos y pesos compartidos; sin embargo, en cada paso de inferencia solo se activa un subconjunto de expertos, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano. La informacion disponible no detalla el numero de expertos, el numero de expertos activos por token, la dimension oculta ni la longitud de contexto maxima.

El paper asociado (arXiv:2508.06471) documenta el entrenamiento de la familia GLM-4.5, que combina preentrenamiento a gran escala con etapas de ajuste supervisado y optimizacion por preferencias. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de las etapas de RLHF o DPO aplicadas especificamente a esta variante Air.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento de multiples pasos y resolucion de problemas.
- Generacion y comprension de codigo.
- Soporte de tool calling / function calling, segun los tags del repositorio (`endpoints_compatible`).
- Capacidad de operar como agente en flujos multi-paso (uso de herramientas encadenadas).
- Soporte de modo de razonamiento extendido (thinking mode) segun la familia GLM-4.5; la informacion disponible no confirma detalles especificos para esta variante.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de vision ni audio en este repositorio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino, manteniendo contexto entre turnos; su naturaleza MoE reduce el coste por token frente a alternativas densas de tamano similar.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD como asistente de revision o generacion de parches, apoyandose en tool calling para invocar linters o ejecutar tests.
- Agentes autonomos de investigacion: su capacidad de razonamiento multi-paso y de encadenar llamadas a herramientas lo hace adecuado para tareas de recuperacion y sintesis de informacion.
- Traduccion tecnica ingles-chino: el soporte nativo de ambos idiomas permite usarlo como motor de traduccion en documentacion tecnica y soporte interno.
- Asistentes de analisis de datos: combinado con herramientas de ejecucion de codigo, puede generar y explicar scripts de analisis, aunque requiere validacion humana.
- Chatbot de documentacion para desarrolladores: con contexto suficiente, puede responder preguntas sobre APIs y guias internas en ambos idiomas soportados.
- Prototipado rapido de aplicaciones conversacionales: al ser compatible con transformers y endpoints estandar, se puede desplegar en entornos de investigacion con infraestructura GPU moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 110,5 B de parametros totales, en precision FP16 se requieren aproximadamente 220 GB de VRAM; en BF16 similar. En cuantizacion de 8 bits, en torno a 110 GB; en 4 bits, aproximadamente 55-60 GB (estimaciones teoricas a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: para FP16/BF16, multiples A100 80 GB o H100 80 GB (al menos 3-4 GPUs). Para cuantizacion 4 bits, una o dos A100 40/80 GB o H100.
- Cabe en GPU de consumo: en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) solo con tecnicas de offloading parcial a CPU/RAM; no cabe completa en VRAM de consumo sin cuantizacion agresiva.
- Opciones de despliegue: transformers (soporte nativo `glm4_moe`), vLLM y TGI previsiblemente con soporte de la arquitectura; llama.cpp/Ollama requeririan conversion a GGUF, no documentada en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.5-Air (este) | ~110,5 B | no disponible | no disponible | MIT | Hugging Face (gated) |
| GLM-4.5 (variante mayor) | no disponible | no disponible | no disponible | MIT (segun familia) | Hugging Face |
| DeepSeek-V2/V3 (MoE comparable) | no disponible | no disponible | no disponible | MIT / otras | Hugging Face |
| Qwen2.5-72B (denso) | 72 B | 72 B (denso) | 128 K (segun variante) | Apache 2.0 / otras | Hugging Face |

Nota: los datos de los modelos comparativos no se han verificado en la informacion proporcionada y deben contrastarse con sus fichas oficiales antes de usarse en produccion.

## Limitaciones y advertencias

- Repositorio con acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.
- El repositorio pertenece a un usuario no oficial (ExclusiveMoviesOfficial); no es el repositorio canonico de Zhipu AI, por lo que conviene verificar la integridad de los pesos y preferir la fuente oficial si esta disponible.
- Solo se documentan ingles y chino; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento factual y codigo.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad para esta variante.
- La licencia MIT permite uso comercial, pero al tratarse de una redistribucion no oficial, la responsabilidad sobre los pesos recae en el publicador del repositorio.
- El tamano del repositorio (221 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga.
- No hay datos publicados de benchmarks ni de rendimiento en produccion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Paper de la familia GLM-4.5: https://arxiv.org/abs/2508.06471
- Repositorio oficial de Zhipu AI (referencia, no verificado en la informacion): https://huggingface.co/zai-org
