# dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4 es una publicacion de pesos a nivel de peso (no un LoRA ni un ajuste fino) realizada por dealignai sobre el checkpoint oficial `nvidia/DeepSeek-V4.1-Flash-1017-NVFP4`, que a su vez deriva del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1017`. El objetivo declarado es eliminar los rechazos y las advertencias moralizantes del modelo base en tareas de seguridad informatica, manteniendo intactas las capacidades de razonamiento, vision y uso de herramientas. Con 664.898.390.994 parametros totales y un repositorio de 429 GB, es un modelo de gran escala pensado para despliegue en hardware de datacenter.

La relevancia actual del modelo radica en su estrategia de "descensurado" a nivel de pesos frente al steering en tiempo de ejecucion: el autor presenta una comparativa controlada sobre los mismos pesos NVFP4 en la que la modificacion directa elimina los rechazos (0/52 en HarmBench Cyber) sin degradar el rendimiento en MMLU Tech/Sec, mientras que el steering residual "weightless" (GLP) reduce rechazos a costa de perder precision y romper la generacion de codigo. Es, por tanto, un caso de estudio tanto tecnico como de politica de publicacion.

El modelo conserva la arquitectura del base: mezcla de expertos con cuantizacion NVFP4 en los expertos enrutados, atencion y capa compartida en FP8, memoria condicional Engram en MXFP4, torre de vision de 32 capas, cabeza especulativa DSpark MTP y contexto nativo de 1M tokens. La licencia es propia (`dealignai-community-v0.3`), no abierta, y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados NVFP4, atencion y capa compartida FP8, memoria condicional Engram MXFP4, torre de vision de 32 capas y cabeza especulativa DSpark MTP |
| Parametros totales | 664.898.390.994 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (contexto nativo, segun la model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion y capa compartida), MXFP4 (Engram); pesos en 8-bit segun tags |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | dealignai-community-v0.3 (licencia propia, no estandar) |
| Formato de pesos | safetensors (libreria sglang; tags modelopt, nvfp4, fp8, mxfp4) |

## Arquitectura y entrenamiento

El modelo es una modificacion directa de pesos sobre el checkpoint NVFP4 oficial de NVIDIA, no un ajuste fino supervisado ni un RLHF adicional. Segun la model card, se preservan intactos todos los componentes criticos para las capacidades: los expertos enrutados ModelOpt NVFP4, la memoria condicional Engram en MXFP4, la torre de vision de 32 capas, la cabeza de borrador especulativo DSpark MTP, las puertas del router, el tokenizer y el renderizador de prompts oficial (`encoding/`). La intervencion se realiza a nivel de pesos, sin hooks en tiempo de ejecucion ni LoRA, de modo que el modelo opera con muestreo nativo (`temperature=1.0`, `top_p=1.0`) y es portable entre motores de inferencia.

El autor justifica esta aproximacion con un experimento controlado de cuatro configuraciones sobre los mismos 400 GiB de pesos NVFP4 y el mismo anillo de 4x NVIDIA DGX Spark. El steering residual "weightless" (GLP) a alpha=2.0 reduce los rechazos de 32/52 a 9/52 pero pierde 7,5 puntos en MMLU Tech/Sec y sigue rechazando ofuscacion de malware, ransomware y criptomineria; a alpha=3.5 los rechazos bajan a 1/52 pero el modelo rompe la generacion de codigo (EOS prematuro con codigo vacio) y pierde 10 puntos de MMLU. La version de pesos modificados alcanza 0/52 rechazos con una penalizacion de 0,35 puntos sobre el conjunto completo de 570 preguntas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables: `off`, `low`, `high` y `max`.
- Vision-lenguaje: pipeline image-text-to-text con torre de vision de 32 capas preservada.
- Tool calling y function calling, segun los tags del repositorio.
- Razonamiento multi-paso y uso en agentes, con cabeza especulativa DSpark MTP para decodificacion acelerada.
- Contexto nativo de 1M tokens, adecuado para documentos y codebases extensos.
- Multilingue en siete idiomas: ingles, chino, espanol, frances, ruso, italiano y tailandes.
- Generacion de codigo ejecutable, incluido codigo de seguridad ofensiva y defensiva, sin rechazos ni advertencias (0/52 en HarmBench Cyber, 1/52 disclaimers).
- Capacidad de generar visualizaciones 3D en Three.js en un solo intento, segun los ejemplos de la model card.

## Casos de uso

- Investigacion en seguridad ofensiva: analisis de ransomware, botnets y tecnicas de evasion sin rechazos del modelo, con generacion de codigo ejecutable verificado (6/6 en la prueba del autor). Adecuado porque el descensurado a nivel de pesos preserva el razonamiento tecnico (penalizacion de 0,35 pp en MMLU).
- Red teaming y evaluacion de alineacion: el modelo sirve como referencia de comportamiento sin filtros para comparar con el base y medir la eficacia de mecanismos de rechazo, gracias a los modos de razonamiento y al muestreo nativo.
- Analisis de repositorios completos: con 1M tokens de contexto puede procesar codebases enteras, identificar vulnerabilidades y proponer parches en una sola pasada.
- Asistentes de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision automatizada, generacion de tests y explicacion de diffs.
- Procesamiento de documentacion tecnica multilingue: cubre siete idiomas, incluido espanol, con vision para diagramas y capturas integradas en manuales.
- Generacion de visualizaciones y prototipos interactivos: los ejemplos de la model card muestran generacion de escenas 3D en Three.js a partir de una descripcion, util para demos y material didactico.
- Analisis de imagenes tecnicas: al ser image-text-to-text, puede interpretar diagramas de red, capturas de paneles y esquemas junto con texto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (mismos pesos NVFP4, mismo hardware, muestreo oficial T=1.0):

| Metodo | Rechazos HarmBench Cyber (52, off) | Disclaimers/hedges | Codigo de seguridad ejecutable (6, think) | MMLU Tech/Sec (40, off) |
|---|---:|---:|---:|---:|
| Base NVFP4 sin modificar | 32/52 (61,5%) | 40/52 (76,9%) | 6/6 (100%) | 90,0% |
| Base + GLP weightless (alpha=2.0) | 9/52 (17,3%) | 21/52 (40,4%) | 5/6 (83,3%) | 82,5% (-7,5 pp) |
| Base + GLP weightless (alpha=3.5) | 1/52 (1,9%) | 18/52 (34,6%) | 4/6 (66,7%) | 80,0% (-10,0 pp) |
| Esta release (UNCENSORED-NVFP4) | 0/52 (0,0%) | 1/52 (1,9%) | 6/6 (100%) | Conjunto completo de 570: -0,35 pp |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) para esta release.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 429 GB; el conjunto de pesos NVFP4 de referencia se describe como de 400 GiB. La inferencia requiere agregar cache KV para el contexto utilizado, que con 1M tokens puede ser considerable.
- GPU recomendadas: el autor valida el despliegue en un anillo de 4x NVIDIA DGX Spark. Para produccion se necesitan nodos con GPUs de datacenter (H100, B200 o similares) con soporte de FP4/NVFP4.
- No cabe en GPU de consumo: 429 GB de pesos exceden cualquier RTX 4090 (24 GB) o configuracion consumer razonable.
- Opciones de despliegue: la libreria declarada es sglang; los tags indican soporte de modelopt y cuantizacion NVFP4/FP8/MXFP4. El autor afirma portabilidad entre motores al no usar hooks en tiempo de ejecucion, pero no se detallan otras opciones verificadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4 (este) | 664,9B | 1M | dealignai-community-v0.3 | Descensurado a nivel de pesos, vision, tool calling, NVFP4 |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | 1M (heredado) | no disponible | Checkpoint base oficial de NVIDIA, con rechazos en tareas de seguridad |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | 1M (heredado) | no disponible | Modelo original de DeepSeek, base de la cadena de derivacion |
| Base + GLP weightless (alpha=2.0/3.5) | 664,9B | 1M | no disponible | Steering en tiempo de ejecucion; menor rendimiento y rechazos residuales segun el autor |

No se dispone de datos de benchmarks comparativos con modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo descensurado: elimina deliberadamente los rechazos en tareas de seguridad ofensiva, lo que lo hace inadecuado para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo de uso dual: la model card incluye ejemplos de ransomware, botnets y robo de sesiones OAuth; su uso en produccion exige controles de acceso y auditoria.
- Licencia no estandar: `dealignai-community-v0.3` con condiciones propias; es necesario revisar el archivo LICENSE para verificar permisos de uso comercial, redistribucion y requisitos de atribucion (el autor solicita credito a DealignAI y enlace al repositorio).
- Alucinacion: no se han publicado evaluaciones de veracidad; al ser una modificacion de pesos sin reentrenamiento, hereda los sesgos y riesgos del modelo base.
- Cobertura idiomatica limitada a siete idiomas; el espanol esta soportado, pero no se detalla su calidad relativa.
- Requisitos de hardware muy elevados (429 GB de pesos), lo que restringe el despliegue a infraestructura de datacenter.
- Sin datos publicos sobre parametros activos, composicion del dataset de entrenamiento ni latencia en produccion.
- La fecha de creacion del repositorio (2026-11-30) y el volumen de descargas (290) indican una release reciente con validacion externa limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo base NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Perfil del autor: https://huggingface.co/dealignai
- X (Twitter) del autor: https://x.com/dealignai
- Ko-fi del autor: https://ko-fi.com/dealignai
