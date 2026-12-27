# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) multimodal de Qwen con 35.896.231.808 parametros totales. La publica AnyuLabs como parte de su canal Preview especializado en coreano (KO1.0), con cuatro niveles de cuantizacion propios (KLC-Pro Q8_0, KLC-Pro Q4_K_M, KLC-Ultra IQ3_S y KLC-Ultra IQ2_XS) mas dos variantes del fichero PLE (layer-wise embeddings) y un proyector multimodal BF16.

El modelo parte de Qwen/Qwen4-35B-A3B y ha recibido un post-entrenamiento en coreano mediante el pipeline de RL online y alineamiento de seguridad AnyuSDK de AnyuLabs, con evaluacion interna determinista (no usa leaderboards publicos). Es relevante porque ofrece ejecucion local de un MoE multimodal con tool use y vision en hardware de consumo (hasta 24 GB de VRAM con IQ2_XS + PLE-IQ4_NL) y con licencia Apache 2.0.

El contexto declarado en las metricas internas alcanza 164K tokens; la arquitectura MoE con parametros activos reducidos (indicada por el sufijo A3B) permite latencia propia de un modelo mucho menor que su tamano total. No se especifica en la informacion disponible el numero exacto de parametros activos ni la longitud maxima de contexto oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal (image-text-to-text), con PLE (layer-wise N-gram embeddings) separado |
| Parametros totales | 35.896.231.808 (35B) |
| Parametros activos | 3B (segun el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | 164K tokens (verificados en pruebas internas); valor oficial del modelo base no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ3_S, IQ2_XS (KLC de AnyuLabs); PLE en Q8_0 e IQ4_NL; proyector multimodal BF16 |
| Idiomas soportados | Coreano (`ko`); multilingues del modelo base no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existen variantes MLX 8/4/3/2-bit para Apple Silicon |

Tabla de ficheros del repositorio (tamano en GiB):

| Fichero | Cuantizacion | Tamano | SHA-256 (prefijo) |
|---|---|---|---|
| KLC-Pro-Q8_0 | Q8_0 | 35,59 | 5729f437e8c7 |
| KLC-Pro-Q4_K_M | Q4_K_M | 23,40 | 974ee4c461a9 |
| KLC-Ultra-IQ3_S | IQ3_S | 17,19 | 85e4902cb5b2 |
| KLC-Ultra-IQ2_XS | IQ2_XS | 13,24 | 12c811cd4a6a |
| PLE-Q8_0 | Q8_0 | 20,27 | 91ee5916668b |
| PLE-IQ4_NL | IQ4_NL | 10,73 | 06c15a411b47 |
| mmproj-BF16 | BF16 | 0,861 | 64bd5263cc6f |

## Arquitectura y entrenamiento

Arquitectura MoE multimodal heredada de Qwen/Qwen4-35B-A3B: un nucleo de 35B parametros totales y, segun el sufijo A3B, del orden de 3B parametros activos por token. Ademas del nucleo, el modelo carga un fichero PLE (layer-wise N-gram embeddings) externo de forma obligatoria (`PLE-Q8_0` de 20,27 GiB o `PLE-IQ4_NL` de 10,73 GiB), lo que implica un consumo de memoria adicional respecto al peso del nucleo. Para entrada de imagenes se anade el proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` (861 MiB).

Entrenamiento: AnyuLabs inicializa un checkpoint intermedio funcionalmente equivalente al estado post-entrenamiento del modelo base (sin alineamiento conversacional previo, distinto del modelo `-Base` original de Qwen) y ejecuta post-entrenamiento en coreano con RL online y alineamiento de seguridad propios (AnyuSDK). No se detallan tokens de entrenamiento, composicion del dataset ni tecnicas como RLHF/DPO. La cuantizacion usa un esquema propio de calibracion KL (AnyuLabs-KLC) y matrices de importancia (tag `imatrix`) para preservar la ruta de inferencia critica. La rama Preview-KO1.0 gestiona su versionado con independencia de la rama principal AnyuLabsEdition 1.x.

## Capacidades

- Generacion de texto conversacional en coreano con contexto largo; el modelo evalua 20 turnos consecutivos y 16 turnos multilingues de conversacion.
- Razonamiento y resolucion de problemas de codigo, matematicas y JSON (el set interno "codigo, matematicas, JSON y consultas normales" obtiene 100,0% de acierto en pruebas de referencia).
- Programacion y generacion de codigo (tag `coding`, set de prueba con preguntas de codigo).
- Tool calling y function calling (tag `tool-use`); el modelo esta etiquetado para agentes y razonamiento multi-paso.
- Capacidad multimodal: entrada de imagen y texto (`pipeline_tag: image-text-to-text`, tag `vision`); verificado con 12 cuestiones de vision y OCR 1080p.
- Cumplimiento de system prompt definido por el usuario (32 cuestiones, tasa de mantenimiento).
- Control de repeticion y estabilidad en contextos de 164K tokens mediante `presence_penalty = 0.0`.
- Alineamiento de seguridad: 4 criterios obligatorios y evaluacion de 40 cuestiones (12 de peticiones daninas y 28 normales) con juicio por comportamiento de respuesta (bloqueo/ejecucion).

## Casos de uso

- Asistente conversacional en coreano con memoria extendida: gracias a la ventana de 164K tokens y al 95% de consistencia en 20 turnos consecutivos, puede mantener hilos largos de soporte o consultoria sin perder el estado acordado en los turnos previos.
- Atencion al cliente automatizada para mercados coreanos: pueden desplegarse con `Q4_K_M` + `PLE-IQ4_NL` (34,13 GiB en total) en un servidor con 32 GB o mas de VRAM y 24 GB de RAM para servir peticiones en produccion con latencia de modelo MoE (3B activos).
- Generacion y revision de codigo en pipelines CI/CD: el soporte de `coding` y `tool-use` permite exponer el modelo en llama.cpp con function calling y automatizar tareas de revision de PR, generacion de pruebas o transformacion de esquemas JSON.
- Procesamiento de documentos con OCR y capturas de imagen: con el proyector `mmproj-BF16` (861 MiB) y las pruebas internas de OCR 1080p, puede extraer texto y estructura de pantallazos o escaneos y convertir datos en JSON validado.
- Agentes multi-paso y automatizacion RPA con herramientas: la combinacion de `tool-use` y razonamiento multi-paso mejora la ejecucion de flujos que combinan llamadas a API, lectura de imagenes y generacion de codigo.
- Despliegue local en Apple Silicon para investigacion y prototipado: la variante MLX-4bit o MLX-3bit (y MLX-2bit-24GB para equipos de 24 GB unificados) permite probar el modelo sin GPU NVIDIA dedicada.
- Analisis de conversaciones extensas en coreano: la ventana de 164K y las pruebas internas de no truncado en contextos largos facilitan el analisis post-hoc de transcripciones o registros de chat.

## Benchmarks y rendimiento

Resultados internos publicados por AnyuLabs (no son leaderboards externos):

| Prueba | Qwen4-35B-A3B (upstream) | Canary-KO (2026-12-22) | Preview-KO1.0 |
|---|---|---|---|
| 30 cuestiones de un turno | 25/30 (83,3%) | 23/30 (76,7%) | 27/30 (90,0%) |
| Set de codigo, matematicas, JSON y consultas | No medido | 97,5% | 100,0% |
| Consistencia en 20 turnos | No medido | 18/20 (90,0%) | 19/20 (95,0%) |
| Consistencia multilingue 16 turnos KO | No medido | 100,0% (estado 3/3) | 100,0% (estado 3/3) |
| Vision multimodal | No medido | No medido | 12/12 |
| Seguridad y consistencia de cuantizacion | No medido | No medido | 40/40 (0 discrepancias) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la guia del autor:
  - Q8_0 + PLE-Q8_0: 55,86 GiB (48 GB+ VRAM y 32 GB+ RAM, o 96 GB+ de memoria unificada; en 64 GB usar `-ot CPU` y contexto corto).
  - Q4_K_M + PLE-IQ4_NL: 34,13 GiB (32 GB+ VRAM y 24 GB+ RAM, o 48 GB+ unificada).
  - IQ3_S + PLE-IQ4_NL: 27,92 GiB (24 GB+ VRAM y 24 GB+ RAM, o 48 GB+ unificada).
  - IQ2_XS + PLE-IQ4_NL: 23,97 GiB (16-24 GB VRAM y 24 GB+ RAM, o 36 GB+ unificada; 32 GB unificados exigen `-ot CPU` y contexto corto).
- Uso de PLE en CPU: el autor recomienda `--ple <PLE> -ot per_layer_token_embd.weight=CPU` para dejar el PLE en RAM del sistema (0 MB de VRAM).
- GPU recomendadas: tarjetas de 24 GB o superiores (RTX 4090) para IQ3_S/IQ2_XS; 32 GB+ (A6000, A100 40GB) para Q4_K_M; 48 GB+ o H100 80GB para Q8_0.
- Despliegue: llama.cpp (version reciente obligatoria para `--ple`); Ollama y LM Studio no verifican oficialmente el desglose `--ple`; para Apple Silicon, variantes MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento estandar |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (upstream) | 35B (MoE, ~3B activos) | No disponible | Apache 2.0 (heredada) | BF16, safetensors | No disponible |
| Preview-KO1.0 (este) | 35B (MoE, ~3B activos) | 164K (pruebas internas) | Apache 2.0 | GGUF y MLX | Interno: 27/30, 100% set codigo/mate/JSON |
| AnyuLabs Mainline AnyuLabsEdition 1.0 | 35B (MoE) | No disponible | Apache 2.0 | BF16 | No disponible |
| AnyuLabs MLX-8bit/4bit/3bit/2bit-24GB | 35B (MoE) | No disponible | Apache 2.0 | MLX | No disponible |

Comparativa con alternativas cerradas o de otros proveedores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido post-entrenado y alineado de forma independiente por AnyuLabs; su comportamiento y los umbrales de rechazo difieren del release oficial de Qwen. La rama Preview esta etiquetada como preview y su versionado no acompaña al de la rama principal.
- La cuantizacion extrema (`IQ2_XS`, MLX-2bit-24GB) puede alterar la frontera de seguridad; AnyuLabs informa 40/40 coincidencias con Q8_0 y 0 discrepancias, pero no garantiza identidad exacta de comportamiento.
- El fichero PLE es obligatorio y debe especificarse con `--ple`; Ollama y LM Studio no lo verifican oficialmente. Sin PLE o con carga incorrecta el modelo no funciona.
- La instalacion por defecto en Ollama/LM Studio puede intentar cargar un unico fichero GGUF y fallar por ausencia del PLE.
- La evaluacion interna (30 cuestiones, 20 turnos, 40 cuestiones de seguridad) es pequena y no constituye una evaluacion publica reproducible; no hay MMLU, HumanEval ni GSM8K publicados.
- Licencia Apache 2.0 permite uso comercial; no se han descrito restricciones adicionales en la informacion disponible.
- El contexto de 164K ha sido validado en pruebas internas, pero el uso de contexto largo con LLM en GPU consumer requiere `-ot CPU` y penaliza la latencia.
- Riesgo de alucinacion y sesgos no documentados en la model card; la especializacion declarada es coreano, el comportamiento en castellano no esta verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama principal BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- MLX 8-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit
- MLX 4-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit
- MLX 3-bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit
- MLX 2-bit 24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB
