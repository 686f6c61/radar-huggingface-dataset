# LordNeel/Muse-Glimmer-1.5-30B-Agentic-QAD-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Agentic-QAD-GGUF es una cuantización GGUF de precisión mixta a 2,5 bits por peso (bpw) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario LordNeel. El objetivo declarado es ejecutar un modelo de aproximadamente 30.000 millones de parámetros con 262.144 tokens de contexto en unos 12,2 GB de VRAM, incluyendo soporte nativo en Apple Silicon mediante Metal y `llama.cpp`. Se distribuye bajo licencia Apache 2.0 y ocupa 9,0 GB en el repositorio del Hub.

A diferencia de una cuantización convencional, el autor aplica un proceso de tres fases: un ajuste fino supervisado (SFT) con LoRA orientado a uso agéntico y contexto largo, una etapa de cuantización consciente de cuantización (QAD) con KL forward entre profesor BF16 y estudiante con cuantización simulada, y finalmente la generación del GGUF con `imatrix` agéntico y precisiones mínimas elevadas en las 13 capas de atención global sin RoPE (NoPE). Todo ello se apoya en la arquitectura del modelo base, cuyos detalles concretos no están disponibles en la información proporcionada.

La relevancia de esta ficha es práctica: documenta una alternativa de despliegue local de contexto muy largo (hasta 262k tokens) en hardware de consumo, con evaluaciones comparativas frente a la cuantización `Ora 2.5bpw`, si bien conviene tratar esas cifras como autoinformadas por el autor, con conjuntos de evaluación pequeños y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base `meta-models/Muse-Glimmer-1.5-30B`; no disponible en detalle. La cuantización menciona 13 capas de atención global completas sin RoPE (NoPE), criterio de capa `layer % 4 == 3`, y torre de visión presente en el modelo base |
| Parametros totales | 27.854.794.240 (27,85 mil millones, según metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (validado por el autor a 220k tokens en entorno de prueba) |
| Tipos de cuantizacion | GGUF de precisión mixta a 2,5 bpw con `imatrix` agéntico; suelos de precisión en capas globales: `attn_q >= IQ3_XXS`, `attn_k >= IQ4_XS`, `attn_v >= Q5_K`, `attn_output >= IQ3_S`, `attn_gate >= IQ2_S` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 8,93 GB según el autor; repo de 9,0 GB) |

## Arquitectura y entrenamiento

La arquitectura de partida es la del modelo `meta-models/Muse-Glimmer-1.5-30B`, no descrita en la documentación disponible. Los metadatos revelan un punto relevante: el modelo combina capas de atención local con capas de atención global completa sin RoPE, concretamente 13 capas globales identificadas por el patrón `layer % 4 == 3`, y dispone de una torre de visión que no se modificó durante el ajuste posterior.

El proceso de creación de esta cuantización tiene tres fases documentadas:

- Fase 1: SFT conservador de 65 pasos con LoRA de rango 64 sobre 416 proyecciones del decodificador, sin tocar la torre de visión. Los datos provienen del dataset `LordNeel/muse-glimmer-agentic-longctx-v1`, con 2.500 ejemplos curados de trayectorias resueltas de `SWE-bench/SWE-smith-trajectories`, `open-thoughts/OpenThoughts-Agent-v1-SFT` y `LumiOpen/synth-long-context-SFT`.
- Fase 2: QAD con igualación de anchura de bits durante 60 pasos, minimizando la divergencia KL forward entre el profesor BF16 y un estudiante con cuantización simulada mediante STE (straight-through estimator), donde cada proyección del decodificador se simula con la precisión de su tensor GGUF destino.
- Fase 3: cuantización GGUF de 2,5 bpw con layout de precisión mixta tomado de `Ora 2.5bpw`, `imatrix` calculado con 180 fragmentos de datos agénticos y suelos de precisión elevados en las capas globales para preservar el recuperado de información a 262k tokens.

El autor afirma que el procedimiento es limpio y sin contaminación de benchmarks, aunque esta afirmación no puede verificarse con la información disponible.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto mediante etiquetas think; el autor recomienda `max_tokens >= 1536` en prompts de contexto largo para evitar que el razonamiento se trunque antes de la respuesta final.
- Generación de código: la evaluación propia reporta 88,33 % de pass@1 en HumanEval (53/60).
- Razonamiento matemático elemental: 94,0 % en GSM8K (47/50) en la evaluación del autor.
- Uso de herramientas y comandos (tool calling / CLI): 83,33 % (10/12) en un conjunto propio denominado ATEM.
- Flujos agénticos y razonamiento multi-paso, reforzados mediante SFT sobre trayectorias de resolución de problemas de software.
- Contexto largo: recuperación verificada por el autor a 32k, 64k, 128k y 220k tokens.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Capacidad de visión: heredada del modelo base y no ajustada, pero la cuantización GGUF no documenta el manejo de proyector multimodal ni la viabilidad de inferencia visual a 2,5 bpw.

## Casos de uso

- Asistente de programación sobre repositorios grandes: con 262k tokens de contexto el modelo puede cargar múltiples archivos y trazas de ejecución en una sola ventana, lo que permite resolver incidencias que requieren correlacionar código disperso sin recuperación externa.
- Agente autónomo de línea de comandos: la evaluación propia sobre tareas CLI y el SFT sobre trayectorias `SWE-smith` lo orientan a ejecutar comandos, interpretar su salida y reparar fallos en varios pasos.
- Análisis de documentos extensos en local: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en un portátil Apple Silicon con 32 GB de memoria unificada, evitando el envío de datos a la nube.
- Atención al cliente con memoria de conversación larga: el contexto de 262k permite mantener historiales de interacción muy extensos sin resumen previo, útil en soporte técnico con múltiples incidencias acumuladas.
- Resumen y extracción de información en pipelines de datos: el modelo puede condensar o etiquetar lotes de documentos largos mediante `llama-server`, aprovechando la compatibilidad con la API de endpoints.
- Prototipado de agentes en investigación: sirve como banco de pruebas de bajo coste para evaluar estrategias de recuperación de contexto o de uso de herramientas antes de migrar a una ejecución en GPU de centro de datos.
- Despliegue en entorno sin GPU dedicada: con soporte Metal en `llama.cpp` y 11,5 tok/s de generación medidos en un M1 Max, es viable para aplicaciones interactivas de baja concurrencia.

## Benchmarks y rendimiento

Datos autoinformados por el autor, comparados con la cuantización `Ora 2.5bpw` del mismo modelo base, ejecutados con `llama-server -c 262144 -fa on --jinja`:

| Metrica | Ora 2.5bpw | Agentic-QAD-2.5bpw | Delta |
|---|---:|---:|---:|
| Tamano del archivo GGUF | 8,88 GB | 8,93 GB | +0,05 GB |
| VRAM a 262k (`-np 2`) | 12,11 GB | 12,16 GB | +0,05 GB |
| HumanEval (60 casos hold-out, pass@1) | 76,67 % (46/60) | 88,33 % (53/60) | +11,66 puntos |
| Tool / CLI (12 casos ATEM) | 83,33 % (10/12) | 83,33 % (10/12) | 0,00 |
| GSM8K (50 casos hold-out) | 94,0 % (47/50) | 94,0 % (47/50) | 0,00 |
| Contexto largo 32k (31,8k tokens) | 100 % (6/6) | 100 % (6/6) | 0,00 |
| Contexto largo 64k (63,0k tokens) | 100 % (6/6) | 100 % (6/6) | 0,00 |
| Contexto largo 128k (126,2k tokens) | 100 % (3/3) | 100 % (3/3) | 0,00 |
| Contexto largo 220k (217,7k tokens, `-np 1`) | No evaluado | 100 % (3/3) | Verificado |

Estos resultados proceden de la model card del autor, con conjuntos de evaluación pequeños (de 3 a 60 ejemplos) y sin replicación independiente. No se han publicado resultados de benchmarks en fuentes externas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 12,16 GB a 262.144 tokens de contexto con `-np 2`, y algo menos con `-np 1`; el archivo GGUF pesa 8,93 GB y los tensores del modelo ocupan en torno a esos 8,93 GB en memoria.
- GPU recomendadas: el autor verificó el funcionamiento en Apple M1 Max de 32 GB mediante Metal y `llama.cpp`. Cualquier GPU comercial con 16 GB o más de VRAM puede alojar el modelo con contexto corto, y las de 24 GB en adelante permiten contextos muy largos.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB para contextos moderados y de 24 GB (por ejemplo, RTX 4090) para contextos muy extendidos; el grosor del KV cache es el factor limitante a 262k.
- Opciones de despliegue: `llama.cpp` y `llama-server` son las rutas documentadas, con `-ngl 99 -c 262144 -fa on --jinja`; el repositorio está etiquetado como compatible con endpoints y con `llama.cpp`. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: en Apple M1 Max con Homebrew `llama.cpp`, 67,8 tok/s de procesamiento de prompt y 11,5 tok/s de generación. No hay cifras para GPU discreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Agentic-QAD-2.5bpw (esta ficha) | 27,85 B (metadatos) | 262.144 | HumanEval 88,33 %, GSM8K 94,0 %, LC 220k 100 % (autoinformado) | Apache 2.0 | GGUF en Hugging Face |
| Ora 2.5bpw (mismo modelo base) | 27,85 B | 262.144 | HumanEval 76,67 %, GSM8K 94,0 %, LC 128k 100 % (autoinformado) | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B (modelo base en BF16) | 27,85 B | No disponible | No disponible en esta información | Apache 2.0 | Pesos en `meta-models/Muse-Glimmer-1.5-30B` |

No se dispone de datos en la información proporcionada para comparar con otros modelos de la misma categoría (misma familia o cuantizaciones equivalentes de terceros), por lo que la única comparativa sustentada es entre cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el repositorio no incluye evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: no cuantificado. El modelo emplea razonamiento por defecto con etiquetas think, lo que aumenta el consumo de tokens y puede truncar respuestas si el límite de generación es inferior a 1536 tokens en prompts largos.
- Cobertura idiomática no declarada: no se garantiza calidad en castellano ni en otros idiomas distintos del inglés de los datos de entrenamiento (los datasets citados son en inglés).
- La cuantización a 2,5 bpw implica pérdida de precisión frente a BF16; los suelos de cuantización elevados se aplican solo en las 13 capas de atención global, por lo que el impacto en capas locales no está cuantificado.
- Evaluaciones muy pequeñas (50-60 ejemplos para HumanEval y GSM8K, 3-6 para contexto largo) y autoinformadas por el autor; la mejora de +11,66 puntos en HumanEval debe considerarse preliminar hasta contar con replicación independiente.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base lleva el prefijo `meta-models/`, por lo que conviene verificar las condiciones del modelo base antes de un despliegue comercial.
- El repositorio tiene 6 descargas y 0 likes en la fecha de consulta: es una publicación reciente y de muy bajo uso, sin validación de la comunidad.
- El soporte multimodal (torre de visión) no está documentado en la cuantización GGUF; no debe asumirse que la inferencia visual funcione en este formato.
- La longitud de contexto efectiva a 262k depende del kernel de atención (`-fa on`) y del número de ranuras concurrentes (`-np`), y puede degradarse fuera de la configuración exacta probada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/LordNeel/Muse-Glimmer-1.5-30B-Agentic-QAD-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/LordNeel/muse-glimmer-agentic-longctx-v1
- Dataset de trayectorias de referencia: `SWE-bench/SWE-smith-trajectories`
- Dataset agéntico de referencia: `open-thoughts/OpenThoughts-Agent-v1-SFT`
- Dataset de contexto largo de referencia: `LumiOpen/synth-long-context-SFT`
- Repositorio de inferencia: `llama.cpp` (no se proporciona URL en la información disponible)
