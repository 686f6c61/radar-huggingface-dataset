# Atlas3D/Inkling-2-Mini-atlas-12g-ingine

## Resumen

Inkling-2-Mini `atlas-12g` es una cuantización elástica del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por Atlas3D para su propio motor de inferencia `Atlas3DSS/atlas-ingine`. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con capacidades de visión (pipeline `image-text-to-text`) y decodificación especulativa mediante un módulo MTP (Multi-Token Prediction) empaquetado en `mtp.safetensors`. El checkpoint pesa 19.254.142.464 parámetros según los safetensors y ocupa 14,7 GB en el repositorio.

La particularidad del artefacto es su esquema de cuantización por capas ("loop-tiered MoE"): las capas `L00–L05` y `L18–L19` usan el formato propietario `atlas2` (2,5 bits por peso), las capas `L06–L17` usan `atlas3` (3,5 bits) y las capas `L20–L23` usan NVFP4 (4,5 bits). Esta mezcla busca reducir la huella de VRAM hasta unos 16,3 GB en contexto de 64K, lo que permite ejecutar el modelo en GPUs de consumo de 24 GB.

Es relevante ahora porque demuestra una vía práctica para servir un MoE multimodal de ~19B parámetros en hardware consumer, a costa de atarse a un runtime no estándar: ni `transformers`, ni `vLLM`, ni `SGLang` ni los loaders de ModelOpt pueden cargar estos pesos. La model card es explícita sobre la ausencia de evaluaciones de calidad del propio `atlas-12g`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión y módulo MTP de decodificación especulativa |
| Parametros totales | 19.254.142.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en las mediciones reportadas; 128K con `--no-vision` en RTX 4090 (17,78 GB); hasta 262K citado para packs hermanos |
| Tipos de cuantizacion | `atlas2` (2,5 b/peso, capas L00–L05 y L18–L19), `atlas3` (3,5 b/peso, capas L06–L17), NVFP4 (4,5 b/peso, capas L20–L23); `--dense-fp8` y `--kv-fp8` en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards `model-00000`–`model-00025`, más `mtp.safetensors`), tensores empaquetados `U8` + `F8_E4M3` de escala |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Thinking Machines con torre de visión (422 tensores de visión, 636.512.256 B en el shard 1) y un cabezal MTP de 635.801.416 B para decodificación especulativa. El `config.json` declara un núcleo "looped" de tres repeticiones en las capas `L06–L17`, lo que explica el nombre `inkling2_loop` en los tags. La cuantización se aplica por tramos de capas con tres formatos distintos, y las escalas se almacenan en `F8_E4M3` junto a los pesos empaquetados en `U8` con anchos de columna de 576/288, 864/432 y 1152/576 para `w13`/`w2` según el tramo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada. El autor tampoco documenta el proceso de calibración de la cuantización: no hay perplexity, KL-divergence ni evaluaciones de aceptación del MTP para `atlas-12g`. El `NOTICE` se hereda de `satellitedown/Inkling-2-Mini-abliterated-ingine` y sigue referenciando un fichero de abliteración excluido y pesos no alterados, lo que constituye una inconsistencia de trazabilidad.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (64K medidos).
- Procesamiento de imagen y texto (`image-text-to-text`): incluye torre de visión con 422 tensores.
- Decodificación especulativa mediante el módulo MTP empaquetado, activada con el flag `--spec`.
- Razonamiento de múltiples pasos y uso de herramientas: heredado del modelo base, aunque no evaluado en este checkpoint.
- Generación de código: se reportan cifras de throughput en modo "code", pero sin métricas de corrección (HumanEval, MBPP) para `atlas-12g`.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Modo de razonamiento con etiquetas think: el modelo base lo soporta, pero el autor cita ejecuciones con "thinking off" en packs hermanos, sin evaluación propia.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 16,3 GB de VRAM a 64K de contexto en una RTX 4090, permite desplegar un chatbot multimodal multi-turno en una estación de trabajo sin GPU de datacenter.
- Análisis de documentos con imagen y texto: la torre de visión integrada permite extraer información de capturas, diagramas o formularios junto con el texto circundante en una sola pasada.
- Generación de código asistida en local: el motor reporta 278,3 tok/s en modo code sobre RTX 4090, adecuado para autocompletado interactivo en IDE con latencia baja.
- Prototipado de agentes con tool calling: el contexto de 64K y el soporte del modelo base para function calling permiten encadenar varios pasos de razonamiento, siempre que se valide la calidad empíricamente.
- Investigación en cuantización elástica: el checkpoint sirve como caso de estudio reproducible de mezcla de formatos (2,5/3,5/4,5 bits) por tramos de capas en un MoE, con `SHA256SUMS` para verificar integridad.
- Servicio de inferencia de alto throughput en una sola GPU: los 519,9 tok/s en RTX PRO 6000 Blackwell con prefill de 11.728 tok/s a 64K permiten atender varias sesiones concurrentes ligeras.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 facilita la integración en productos comerciales, sujeto a las obligaciones de atribución del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, vision-QA) para `atlas-12g` en la información disponible. El `model-index` está vacío y el autor declara explícitamente que no se incluyen evaluaciones de perplexity, KL-divergence, código, razonamiento, tool-use ni aceptación del MTP.

Las únicas métricas publicadas son de throughput y VRAM, sin logs crudos ni SHA del motor:

| GPU | VRAM (64K) | Chat (tok/s) | Code (tok/s) | Prefill 64K (tok/s) |
|---|---|---|---|---|
| RTX 3090 (Ampere) | 16,37 GB | 132,4 | 161,2 | 2.970 |
| RTX 4090 (Ada) | 16,36 GB | 236,7 | 278,3 | 7.031 |
| RTX PRO 6000 Blackwell | 16,26 GB | 411,0 | 519,9 | 11.728 |

Estas cifras se obtuvieron con `Atlas3DSS/atlas-ingine` (`main`, `--max-ctx 65536 --dense-fp8 --kv-fp8 --spec`) y el autor las marca como no reproducidas de forma independiente. En RTX 4090 con `--no-vision` y 128K de contexto el consumo sube a 17,78 GB.

## Requisitos de hardware

- VRAM estimada: 16,26–16,37 GB a 64K de contexto con visión y decodificación especulativa; 17,78 GB a 128K sin visión. No cabe en GPUs de 16 GB sin reducir contexto o eliminar componentes.
- GPUs validadas por el autor: RTX 3090 (Ampere), RTX 4090 (Ada) y RTX PRO 6000 Blackwell.
- GPUs no probadas: P100 (Pascal), V100 (Volta), T4 y Quadro RTX 6000 (Turing), A100 (sm_80) y H100 (sm_90a).
- GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; no en tarjetas de 16 GB o menos.
- Despliegue: exclusivamente mediante `Atlas3DSS/atlas-ingine` (`ingine-serve`, `ingine-bench`). `transformers`, `vLLM`, `SGLang`, llama.cpp, Ollama y TGI no pueden cargar los tensores `atlas2`/`atlas3`.
- Throughput: 132–411 tok/s en chat y 2.970–11.728 tok/s de prefill a 64K según GPU, sin datos de latencia de cola ni varianza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Loader estándar |
|---|---|---|---|---|---|
| Atlas3D/Inkling-2-Mini-atlas-12g | 19,25B (MoE) | 64K medidos | atlas2/atlas3/NVFP4 mixta | Apache 2.0 | No (solo atlas-ingine) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | NVFP4 | no disponible | Parcial (ModelOpt) |
| Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine | no disponible | no disponible | no disponible | Apache 2.0 | No (solo atlas-ingine) |
| Atlas3D/Inkling-2-Mini-atlas-10g-ingine | no disponible | no disponible | no disponible | Apache 2.0 | No (solo atlas-ingine) |

La comparación con alternativas de otros fabricantes (por ejemplo, MoE multimodales de tamaño similar) no está disponible en la información proporcionada. Los packs hermanos de Atlas3D comparten motor pero difieren en tamaño y en cifras medidas sobre GPUs y contextos distintos, por lo que no son directamente comparables.

## Limitaciones y advertencias

- Sin evaluación de calidad: no hay perplexity, KL-divergence ni métricas de tarea para `atlas-12g`; se desconoce la degradación frente al modelo base.
- Cautividad de runtime: requiere `Atlas3DSS/atlas-ingine`; los loaders estándar fallan al encontrar los tensores `atlas2`/`atlas3` declarados en `hf_quant_config.json`.
- Metadatos inconsistentes: `config.json` declara `quant_method: modelopt` y `quant_algo: NVFP4`, lo que no refleja la cuantización real por tramos.
- Trazabilidad de licencia: el `NOTICE` se hereda de un modelo abliterado y referencia un fichero excluido y pesos no alterados; conviene revisarlo antes de uso comercial.
- Integridad de checksums: `SHA256SUMS` incluye un digest de `README.md` que puede quedar obsoleto si la model card se edita sin refrescar.
- Cobertura de hardware limitada: sin pruebas en Pascal, Volta, Turing, A100 ni H100; el comportamiento en esas arquitecturas es desconocido.
- Riesgo de alucinación y sesgos: no documentados por el autor; deben evaluarse empíricamente antes de producción.
- Idiomas: no se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- Cifras de rendimiento sin reproducir: los datos de tok/s y VRAM son resúmenes puntuales sin logs, versiones de CUDA/driver ni varianza de latencia.
- Contexto: 64K medidos; 128K solo sin visión y con mayor consumo de VRAM; 262K corresponde a packs hermanos, no a este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine (referenciado en la model card; no verificado)
- Pack hermano `atlas-exl3-9g`: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Origen del `NOTICE`: https://huggingface.co/satellitedown/Inkling-2-Mini-abliterated-ingine
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
