# AndrPixel/agentica-org_DeepCoder-14B-Preview-GGUF-mirror

## Resumen

DeepCoder-14B-Preview es un modelo de lenguaje especializado en generación de código y razonamiento, desarrollado originalmente por Agentica en colaboración con Together AI. Este repositorio concreto es un espejo no oficial publicado por el usuario AndrPixel que contiene una copia byte a byte de la cuantización Q4_K_M generada por bartowski a partir del modelo original. No se trata por tanto de una publicación del desarrollador, sino de una réplica íntegra de un artefacto ya existente, verificada mediante hash SHA-256.

El modelo base cuenta con 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) y está orientado a tareas de programación, con especial énfasis en razonamiento multi-paso y resolución de problemas algorítmicos. La versión aquí distribuida está en formato GGUF, pensada para inferencia en CPU o GPU mediante llama.cpp y herramientas compatibles, con una cuantización Q4_K_M que reduce el peso a unos 9 GB.

La relevancia de este repositorio es limitada y muy específica: sirve como espejo de descarga para probar aplicaciones que consumen modelos GGUF desde Hugging Face, no como fuente canónica del modelo. Para uso en producción se recomienda acudir al repositorio original de Agentica o a la cuantización de bartowski, que incluyen documentación completa, model card detallada y soporte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer decoder-only, segun el modelo original) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) en la informacion proporcionada. El modelo base DeepCoder-14B-Preview es un transformer decoder-only de aproximadamente 14,8 mil millones de parametros, segun el recuento de safetensors del modelo original, pero este repositorio no incluye model card tecnica ni detalles de entrenamiento.

La unica informacion tecnica verificable en este repositorio es que se trata de una copia byte a byte de la cuantizacion Q4_K_M de bartowski, con SHA-256 `38f0f777de3116ca27d10ec84388b3290a1bf3f7db8c5bdc1f92d100e4231870`, generada con la tecnica de imatrix (segun los tags del repositorio). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo y razonamiento algorítmico, segun la orientacion del modelo base DeepCoder.
- Conversacion multi-turno (tag "conversational" en el repositorio).
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- No se documentan en este repositorio capacidades de vision, audio, tool calling ni modo de razonamiento explicito; deben consultarse en la model card del modelo original.

## Casos de uso

- Pruebas de integracion de aplicaciones cliente de Hugging Face: el espejo permite validar flujos de descarga y carga de GGUF sin depender del repositorio original.
- Evaluacion local de modelos de codigo en entornos sin GPU dedicada: la cuantizacion Q4_K_M (~9 GB) permite ejecutar el modelo en llama.cpp sobre CPU o GPU consumer con VRAM suficiente.
- Prototipado de asistentes de programacion en entornos de desarrollo: el modelo base esta orientado a generacion de codigo, por lo que sirve para autocompletado y explicacion de fragmentos.
- Reproducibilidad de experimentos: al ser una copia byte a byte con hash verificado, garantiza que los resultados obtenidos coinciden con los del artefacto original de bartowski.
- Despliegue en entornos aislados o air-gapped: al estar el artefacto replicado, puede copiarse a infraestructura interna sin depender de la disponibilidad del repositorio de origen.
- Validacion de pipelines de cuantizacion: util para comparar el comportamiento de la Q4_K_M frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB para el archivo Q4_K_M, mas overhead de contexto (tipicamente 1-2 GB adicionales segun longitud de contexto).
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para inferencia comoda; tambien viable en CPU con llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; requeririan convertir a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepCoder-14B-Preview (este espejo, Q4_K_M) | 14,8 B | no disponible | MIT | GGUF | Espejo no oficial |
| DeepCoder-14B-Preview (bartowski, original) | 14,8 B | no disponible | MIT | GGUF (multiples cuantizaciones) | Repositorio canonico de cuantizacion |
| DeepCoder-14B-Preview (Agentica, original) | 14,8 B | no disponible | MIT | safetensors | Repositorio oficial del desarrollador |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no cuenta con el respaldo del desarrollador original ni de bartowski, y puede desaparecer sin aviso.
- Solo incluye una cuantizacion (Q4_K_M); no hay versiones en safetensors, FP16 ni otras cuantizaciones.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en FP16/BF16, lo que puede afectar a tareas de razonamiento complejo.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en este repositorio; deben consultarse en la model card del modelo original.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base original y citar correctamente a Agentica y bartowski.
- No apto como fuente de referencia para citas academicas: debe citarse el repositorio original.
- El tag "endpoints_compatible" sugiere compatibilidad con la Inference API, pero no se garantiza el soporte a largo plazo al ser un espejo.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/AndrPixel/agentica-org_DeepCoder-14B-Preview-GGUF-mirror
- Repositorio de cuantizacion original (bartowski): https://huggingface.co/bartowski/agentica-org_DeepCoder-14B-Preview-GGUF
- Repositorio del modelo base (Agentica): https://huggingface.co/agentica-org/DeepCoder-14B-Preview
