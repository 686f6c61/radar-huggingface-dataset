# Maxens404/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse Glimmer 1.5 30B Uncensored Abliterated es una variante experimental del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicado por el usuario Maxens404 con el identificador `Maxens404/Muse-Glimmer-1.5-30B-Uncensored-Abliterated`. Se trata de un modelo de imagen y texto a texto (pipeline `image-text-to-text`) cuyos pesos han sido modificados mediante una edición de la dirección de rechazo (*refusal-direction edit*, técnica conocida como *abliteration*) aplicada directamente sobre los pesos, y posteriormente cuantizados a GGUF para su uso con llama.cpp.

El modelo base declara 27.854.794.240 parámetros (aproximadamente 27,85 mil millones), lo que encaja con la denominación comercial de 30B. El repositorio ocupa 240,4 GB e incluye un amplio catálogo de cuantizaciones, desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), además de proyectores de visión separados de 3,85 GB y una LoRA de 8,62 MB que aplica la edición sobre un GGUF estándar.

Su relevancia radica en la combinación de tres factores: el tamaño de 27,85B parámetros en un formato ejecutable localmente con llama.cpp, el soporte multimodal (texto e imagen) mediante proyectores de visión, y la eliminación de los mecanismos de rechazo del modelo original, lo que interesa a quienes necesitan inferencia sin filtros en entornos controlados. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal imagen-texto a texto; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub, aproximadamente 27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, además de variantes RCO (IQ3_S_RCO, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_RXS) y GSQ-RCO (IQ2_XXS_S) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con LoRA GGUF adicional y proyectores de visión en BF16 y F16 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio solo indica que el modelo base es `meta-models/Muse-Glimmer-1.5-30B` y que el pipeline es `image-text-to-text`, lo que implica un componente de visión acoplado mediante un proyector multimodal.

La principal modificación técnica descrita es la edición de la dirección de rechazo (*abliterated*) incorporada en los pesos. El autor proporciona además una LoRA de 8,62 MB que replica la edición sobre cualquier GGUF estándar del modelo base. Las cuantizaciones se han generado con `imatrix` (importancia de matrices), y las variantes RCO y GSQ-RCO incluyen la LoRA 1.1 integrada. El repositorio indica que las mediciones de acuerdo top-1 y velocidad son las publicadas con la build y que no se han vuelto a ejecutar.

## Capacidades

- Generación de texto conversacional, según el tag `conversational`.
- Comprensión conjunta de imagen y texto: el pipeline es `image-text-to-text` y requiere un proyector de visión (BF16 en CUDA o F16 con `--no-mmproj-offload` en CPU).
- Funcionamiento sin mecanismos de rechazo: la edición de la dirección de rechazo elimina por diseño los rechazos del modelo original, según indica el autor.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`.
- Ejecución local con llama.cpp.
- No se documentan capacidades de *tool calling*, de agentes o de razonamiento multi-paso.
- No se documentan capacidades de audio ni un modo de razonamiento específico (etiquetas think).

## Casos de uso

- Despliegue local con llama.cpp: descargando un único archivo GGUF (por ejemplo Q4_K_M, 16,94 GB) se obtiene un modelo de 27,85B parámetros ejecutable en estaciones de trabajo con GPU de consumo, sin depender de infraestructura en la nube.
- Análisis de imágenes en equipos con GPU: añadiendo el proyector de visión BF16 (3,85 GB) sobre CUDA, el modelo procesa entradas de imagen y texto para tareas de descripción, extracción de información o preguntas sobre imágenes.
- Investigación sobre desalineación de seguridad: las variantes RCO y GSQ-RCO incluyen métricas de acuerdo top-1 y divergencia KL frente al modelo original, lo que permite estudiar el impacto de las cuantizaciones agresivas sobre el comportamiento del modelo.
- Experimentación con cuantizaciones de muy baja precisión: las variantes IQ2 permiten ejecutar el modelo en equipos con 8-10 GB de memoria, con acuerdos top-1 de entre el 75,6 % (IQ2_XXS) y el 84,8 % (RCO IQ2_XXS_RM).
- Desarrollo de aplicaciones conversacionales en entornos restringidos: el modelo funciona como un chat open-weight con licencia Apache 2.0, sin las restricciones de uso que imponen licencias de tipo comunitario.
- Integración en pipelines multilingües: no hay datos sobre idiomas soportados, por lo que su uso multilingüe debe validarse empíricamente antes de llevarlo a producción.
- Evaluación comparativa de formato GGUF: la tabla de `llama-bench` en una H100 de 80 GB permite estimar el compromiso entre tamaño de archivo y velocidad de generación (de 73,6 tokens/s en Q8_0 a 119,8 tokens/s en Q2_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad respecto al modelo BF16 original y de velocidad de generación en una H100 de 80 GB:

| Cualizacion | Tamano | Top-1 acordado | Tok/s (H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7 % | 73,6 |
| Q6_K | 22,87 GB | 95,7 % | 78,2 |
| Q5_K_M | 19,81 GB | 95,2 % | 80,6 |
| Q4_K_M | 16,94 GB | 94,0 % | 91,9 |
| IQ4_XS | 15,22 GB | 93,9 % | 110,1 |
| Q3_K_M | 13,68 GB | 90,3 % | 98,9 |
| IQ3_S | 12,52 GB | 91,6 % | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1 % | 88,8 |
| Q2_K | 10,69 GB | 86,0 % | 119,8 |
| RCO · IQ3_S_RCO | 10,65 GB | 90,0 % | 90,8 |
| IQ2_M | 9,85 GB | 85,6 % | 89,6 |
| RCO · IQ2_XXS_RL | 9,80 GB | 88,5 % | 90,3 |
| IQ2_S | 9,13 GB | 82,6 % | 91,3 |
| IQ2_XS | 8,71 GB | 80,6 % | 94,4 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,8 % | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6 % | 102,4 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,7 % | 96,2 |
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,9 % | 98,6 |

Métricas adicionales de las variantes RCO y GSQ-RCO medidas en A100 (texto y código, con acuerdo top-1 y divergencia KL):

| Archivo | Tamano | Text top-1 | Text KL | Code top-1 | Code KL |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,882 % | 0,463859 | 79,399 % | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,663 % | 0,330077 | 81,953 % | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,806 % | 0,197388 | 85,264 % | 0,220786 |

Las métricas de acuerdo top-1 se calculan sobre 16 fragmentos de 2.048 tokens frente al modelo BF16 original.

## Requisitos de hardware

- VRAM mínima estimada para inferencia: unos 8-10 GB en cuantizaciones IQ2 (IQ2_XXS, 7,96 GB; IQ2_XS, 8,71 GB), más margen para la caché KV.
- VRAM recomendada: 16,94 GB para Q4_K_M, 22,87 GB para Q6_K y 29,61 GB para Q8_0, sin contar el proyector de visión de 3,85 GB si se usa entrada de imagen.
- GPU verificadas por el autor: H100 de 80 GB para las mediciones de velocidad con `llama-bench` y A100 para las mediciones de las variantes RCO/GSQ-RCO.
- GPU de consumo: el modelo cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q4_K_M o cuantizaciones inferiores; en tarjetas de 16 GB requiere IQ3 o IQ2, y en tarjetas de 12 GB, solo IQ2 o IQ3_S.
- Opciones de despliegue: llama.cpp (la librería declarada en el repositorio). No se documentan vLLM, TGI ni Ollama para estos GGUF.
- Velocidad de generación medida en H100 de 80 GB: entre 73,6 tokens/s (Q8_0) y 119,8 tokens/s (Q2_K).
- Proyector de visión: usar BF16 en CUDA; en CPU se recomienda F16 con la opción `--no-mmproj-offload`.
- No se dispone de datos de latencia para GPU de consumo.

## Comparativa con modelos similares

| Aspecto | Muse Glimmer 1.5 30B Uncensored Abliterated | Muse Glimmer 1.5 30B (original, meta-models) | Otros modelos abliterated de 30B en GGUF |
|---|---|---|---|
| Parametros | 27,85B | 27,85B (según el repositorio base) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Modalidad | Imagen-texto a texto (pipeline image-text-to-text) | Imagen-texto a texto | no disponible |
| Licencia | Apache 2.0 | Licencia del modelo base, no verificada en esta ficha | no disponible |
| Edicion de rechazo | Sí (en pesos) | No | Sí, por definición |
| Disponibilidad | GGUF (múltiples cuantizaciones), LoRA, proyectores BF16/F16 | Pesos originales en BF16 (según el autor) | no disponible |

No se dispone de datos de benchmarks de otros modelos de 30B comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- La información sobre idiomas soportados no está disponible; no asumir cobertura multilingüe sin validarla.
- La longitud de contexto no se documenta, lo que impide planificar aplicaciones que dependan de ventanas largas sin medirla antes.
- El modelo está explícitamente orientado a facilitar contenido sin filtros (*uncensored*, *abliterated*); el uso en producción exige controles propios de contenido y cumplimiento normativo.
- Las cuantizaciones agresivas (IQ2, IQ3) reducen notablemente la fidelidad: IQ2_XXS alcanza solo un 75,6 % de acuerdo top-1 frente al BF16 original, con una divergencia KL creciente.
- Las métricas de rendimiento publicadas son las de la build original, según advierte el autor, y no se han vuelto a ejecutar; deben tratarse como orientativas.
- No se documentan capacidades de *tool calling* ni de agentes, por lo que no se recomienda asumirlas en pipelines que dependan de llamadas a herramientas.
- El repositorio ocupa 240,4 GB, por lo que la descarga completa es inviable en la mayoría de entornos; conviene descargar únicamente el archivo GGUF deseado y verificar su SHA-256.
- La licencia Apache 2.0 se declara en el repositorio, pero la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` no ha podido verificarse en la información disponible; conviene comprobarla antes de uso comercial.
- El modelo se publica bajo el usuario Maxens404, pero muchos enlaces del README apuntan a `aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated`; es preciso confirmar la correspondencia entre repositorio y archivos antes de descargar.
- El README incluye un enlace promocional a un servicio de pago denominado "Uncensored API"; no debe interpretarse como parte del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Maxens404/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Resultados GSQ (A100): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- LoRA (edición sobre GGUF estándar): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf
- Proyector de visión BF16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf
- Proyector de visión F16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-F16.gguf
- Servicio citado en el README (no forma parte del repositorio): https://aimlapi.com/uncensored-ai
