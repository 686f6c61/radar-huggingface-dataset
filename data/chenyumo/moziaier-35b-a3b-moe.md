# chenyumo/MoziAier-35B-A3B-MOE

## Resumen

MoziAier-35B-A3B-MOE (V3.9) es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo MoziAier y publicado por el usuario chenyumo en Hugging Face. Está construido sobre el modelo base Occamy-1.0-35B-A3B, que sigue la arquitectura Qwen3.6-35B-A3B, y está orientado al dominio financiero, con soporte de visión, tool calling y tareas de largo horizonte. Su propuesta principal es ofrecer un modelo de 35B parámetros totales desplegable localmente en GPUs de consumo gracias a una cuantización híbrida propia denominada MoziSmartBit.

La versión V3.9, publicada el 23 de noviembre de 2026, se centra en la estabilidad en tareas multi-paso dentro de un contexto de clase 250K, en la reducción del tamaño en disco (13,95 GB frente a los 21-22 GB de un Q4_K_M típico) y en la inclusión de una plantilla de chat explícita en formato `.jinja`. El modelo se distribuye en formato GGUF para llama.cpp y declara licencia de uso comercial libre, aunque la etiqueta de Hugging Face es "other".

El modelo cuenta con 34.660.610.688 parámetros totales según los safetensors del repositorio, un contexto declarado de 256K tokens (262.144) y soporte de inglés y chino como idiomas principales, heredando según el autor la cobertura multilingüe del base Qwen3.6 (201 idiomas y dialectos). El repositorio ocupa 76,3 GB e incluye múltiples artefactos de cuantización, además del archivo de proyección visual mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.6-35B-A3B, base Occamy-1.0-35B-A3B) |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (262.144 tokens); presets recomendados de 16K a 256K |
| Tipos de cuantizacion | MoziSmartBit híbrida (IQ3_XXS en capas de expertos + imatrix occamy); mmproj en Q8_0; KV cache q4_0 |
| Idiomas soportados | en, zh (declarados); según el autor, hereda 201 idiomas del base Qwen3.6 |
| Licencia | other (el autor declara uso comercial libre) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio |
| Tamano del archivo principal | 13,95 GB (12,99 GiB) |
| Archivo de vision | 0,61 GB (mmproj Q8_0) |
| Plantilla de chat | Incluida en el GGUF y como archivo `.jinja` separado |
| Decodificacion especulativa | No soportada (sin cabeza MTP) |
| VRAM minima | 8 GB (con offload a RAM) |
| VRAM recomendada | 12 GB / 16 GB / 24 GB+ según contexto |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 35B parámetros totales, construido sobre el base Occamy-1.0-35B-A3B, que a su vez sigue la arquitectura Qwen3.6-35B-A3B. El autor no detalla el número de parámetros activos por token ni el número de expertos, por lo que ese dato no está disponible. Sobre ese base, el equipo MoziAier aplica su propia metodología de entrenamiento, que incluye un marco de razonamiento de siete dimensiones y un mecanismo de agente denominado LOOP, orientado a la autoverificación en tareas complejas y a la ejecución estable de tareas multi-paso.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica más destacada es la cuantización híbrida MoziSmartBit, que combina capas de expertos en IQ3_XXS con una imatrix propia (occamy) y reduce el peso en disco a 13,95 GB manteniendo, según el autor, una perplejidad de 8,3044 (+0,47 % frente a BF16). El modelo incorpora un proyector multimodal (mmproj) para visión y no dispone de cabeza MTP, por lo que la decodificación especulativa debe permanecer desactivada.

## Capacidades

- Generación de texto y razonamiento estructurado mediante un marco de siete dimensiones que adapta la profundidad del razonamiento a la complejidad de la tarea.
- Ejecución de tareas de largo horizonte (long-horizon): cadenas de decenas de llamadas a herramientas y análisis de documentos extensos dentro de un contexto de clase 250K.
- Tool calling y function calling, con formato de llamadas gestionado a través de la plantilla de chat `.jinja`.
- Comportamiento agéntico con mecanismo LOOP de autoverificación en tareas multi-paso.
- Visión: lectura de capturas de pantalla locales y gráficos mediante el proyector mmproj (Q8_0).
- Dominio financiero: preguntas y respuestas financieras, codificación de estrategias cuantitativas y tool calling específico del sector.
- Capacidades multilingües: inglés y chino con comprensión excelente según el autor; herencia declarada de 201 idiomas y dialectos del base.
- Modo "uncensored" declarado en las etiquetas del modelo.
- Despliegue local en GPUs de consumo mediante llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Análisis de documentos financieros extensos: el modelo puede procesar informes anuales, prospectos o transcripciones de resultados dentro de un contexto de hasta 256K tokens, manteniendo la coherencia entre secciones y citando cifras concretas sin fragmentar el documento.
- Agentes de investigación multi-paso: con el mecanismo LOOP y tool calling, puede encadenar decenas de llamadas a APIs (cotizaciones, bases de datos, cálculo) y autoverificar resultados intermedios, adecuado para pipelines de análisis automatizado.
- Generación y revisión de código de estrategias cuantitativas: soporta escritura de código financiero y su integración en flujos de trabajo con herramientas, lo que permite validar backtests o generar scripts de análisis de forma iterativa.
- Asistente de atención al cliente especializado en finanzas: con contexto largo y soporte bilingüe en inglés y chino, puede gestionar conversaciones multi-turno con historial extenso y derivar consultas complejas a herramientas internas.
- Análisis de gráficos y capturas de pantalla: gracias al proyector de visión, puede interpretar charts de mercado o dashboards capturados localmente y extraer conclusiones en texto, útil en entornos con datos sensibles que no deben salir de la máquina.
- Despliegue en estaciones de trabajo con GPU de consumo: con 13,95 GB de peso y un mínimo de 8 GB de VRAM (con offload), es viable en equipos de 12-16 GB para preguntas sobre documentos diarios o contextos de 64K-192K, sin depender de infraestructura cloud.
- Procesamiento por lotes de documentación regulatoria: la ventana de 256K y el soporte de plantilla de chat permiten clasificar, resumir y extraer entidades de grandes volúmenes de texto regulatorio en inglés y chino.

## Benchmarks y rendimiento

La model card menciona una evaluación siguiendo la línea base de Occamy-1.0 (MMLU, GSM8K, HumanEval y otros), pero los resultados numéricos no se incluyen en la información proporcionada. El único dato cuantitativo disponible es la perplejidad de la cuantización: 8,3044 (+0,47 % frente a BF16).

| Metrica | Resultado |
|---|---|
| Perplejidad (IQ3_XXS híbrida) | 8,3044 (+0,47 % vs BF16) |
| MMLU | no disponible |
| GSM8K | no disponible |
| HumanEval | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB, con offload de capas a RAM del sistema; contexto de 16K-32K con KV cache q4_0, más lento pero funcional.
- VRAM para uso diario: 12 GB, contexto de 64K-128K con KV cache q4_0, adecuado para preguntas sobre documentos.
- VRAM recomendada: 16 GB, contexto de 192K con aproximadamente 0,4 GB de margen; a 250K el consumo medido es de unos 15,5 GB, en el límite.
- VRAM para contexto completo con visión: 24 GB o más (256K + visión), la configuración más segura.
- El KV cache debe ser q4_0; con q8_0 el consumo sube y no cabe en una GPU de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y Jan. En llama.cpp se recomienda `-ngl 999`, `-fa on`, `-np 1` y especificar explícitamente la plantilla con `--chat-template-file`.
- Parámetros recomendados: temperatura 0,6-0,7, top_p 0,9-0,95, top_k 20, repeat_penalty 1,0-1,05.
- Decodificación especulativa: debe permanecer desactivada (sin cabeza MTP).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Notas |
|---|---|---|---|---|---|
| MoziAier-35B-A3B-MOE (V3.9) | 35B MoE | 256K | MoziSmartBit IQ3_XXS híbrida, 13,95 GB | other (uso comercial libre según autor) | Visión, tool calling, dominio financiero, uncensored |
| Qwen3.6-35B-A3B (base) | 35B MoE | no disponible | estándar (Q4_K_M ~21-22 GB) | no disponible | Modelo base del que deriva; sin el ajuste financiero ni la cuantización propia |
| Occamy-1.0-35B-A3B | 35B MoE | no disponible | no disponible | no disponible | Base directa de esta versión; referencia de evaluación del autor |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia figura como "other" en Hugging Face; aunque el autor declara uso comercial libre, conviene verificar los términos exactos antes de un despliegue en producción.
- La plantilla de chat no se lee de forma fiable en LM Studio, Ollama y Jan; es necesario configurar el archivo `.jinja` explícitamente o el formato de roles y tool calls puede ser incorrecto.
- La decodificación especulativa no está soportada; activarla puede degradar el rendimiento o provocar errores.
- El KV cache debe ser q4_0; usar q8_0 excede la VRAM de una GPU de 16 GB.
- La cuantización IQ3_XXS híbrida introduce una degradación medible (+0,47 % de perplejidad frente a BF16); en tareas sensibles a precisión numérica conviene validar los resultados.
- El modelo está marcado como "uncensored", lo que implica menor filtrado de contenido y mayor riesgo en despliegues orientados al público general.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en datos financieros donde las cifras incorrectas tienen consecuencias directas; se recomienda verificación con fuentes y herramientas.
- Idiomas principales declarados: inglés y chino; el rendimiento en castellano no está documentado y la herencia multilingüe es una afirmación del autor no verificada en la información disponible.
- El contexto de 250K en GPU de 16 GB está en el límite medido (unos 15,5 GB), por lo que puede fallar según el hardware y el cliente.
- No se publican resultados numéricos de benchmarks en la información disponible, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/MoziAier-35B-A3B-MOE
- Model card en chino simplificado: README.zh.md (referenciado en el repositorio)
- Model card en chino tradicional: V3.9/README.zh-hant.md (referenciado en el repositorio)
- Model card en japonés: V3.9/README.ja.md (referenciado en el repositorio)
- Model card en coreano: V3.9/README.ko.md (referenciado en el repositorio)
- Model card en hindi: V3.9/README.hi.md (referenciado en el repositorio)
- Model card en alemán: V3.9/README.de.md (referenciado en el repositorio)
- Model card en francés: V3.9/README.fr.md (referenciado en el repositorio)
- Model card en neerlandés: V3.9/README.nl.md (referenciado en el repositorio)
- Model card en italiano: V3.9/README.it.md (referenciado en el repositorio)
- Model card en ruso: V3.9/README.ru.md (referenciado en el repositorio)
- Plantilla de chat: MoziAier-35B-V3.9-chat-template.jinja (incluida en el repositorio)
- Página del proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Página de Ollama: https://ollama.com
- Página de LM Studio: https://lmstudio.ai
