# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM-BumbleCore-300M (nombre completo GajahMada GNNM BumbleCore 300M, release 2.8.3) es un modelo de lenguaje decoder-only de aproximadamente 303 millones de parametros entrenables, desarrollado por el autor independiente Hoedhud dentro del proyecto GajahMada. Se presenta como un "hito fundacional soberano" orientado al indonesio y a un conjunto multilingue limitado (ingles, malayo, javanes y sondanes), con una ventana de contexto de 2048 tokens y un vocabulario de 32 000 entradas basado en BPE byte-level sin perdida.

La arquitectura es un transformer decoder-only propio (RMSNorm pre-norm, RoPE, GQA con 16 cabezas de consulta y 4 de clave/valor, SwiGLU y gradient checkpointing) que **no** sigue el formato estandar de Hugging Face `transformers`; requiere la libreria propietaria `gajahmada-gnnm` y su motor de inferencia `GNNMInferenceEngine`. El modelo se distribuye en safetensors y en formato nativo `model.pt`, con paridad numerica verificada entre ambos artefactos.

Su relevancia actual es limitada pero ilustrativa: es un ejemplo de pipeline de gobernanza de datos (clasificacion de licencias en seis niveles, redaccion de PII, deduplicacion por SHA-256 y SimHash) aplicado a un modelo pequeno de dominio linguistico regional. No obstante, el entrenamiento esta incompleto: solo se han procesado 26,87 millones de tokens de un presupuesto objetivo de 3276,8 millones (menos del 1 %), con una perdida de validacion de 5,90179, y no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only nativo GNNM (pre-norm RMSNorm + RoPE + GQA + SwiGLU + gradient checkpointing) |
| Parametros totales | 336.118.784 (safetensors); 303.350.784 entrenables segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors y `model.pt` en precision nativa) |
| Idiomas soportados | Indonesio (id), ingles (en), malayo (ms), javanes (jv), sondanes (su) |
| Licencia | Apache 2.0 (modelo y codigo); documentacion bajo CC BY 4.0 |
| Formato de pesos | `model.safetensors` + `model.pt` nativo |
| Capas / hidden / cabezas (Q:KV) / FFN | 24 / 1024 / 16:4 / 2816 |
| Vocabulario | 32 000 (BPE byte-level `gnnm-bpe-v1`) |
| Tamano del repo | 67,0 GB |
| Libreria | `gajahmada-gnnm` (no compatible con `transformers` AutoModel) |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only de 24 capas con dimension oculta de 1024, 16 cabezas de atencion con 4 cabezas KV (GQA, ratio 4:1) y FFN de 2816 dimensiones. Usa RMSNorm en configuracion pre-norm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y gradient checkpointing para reducir el coste de memoria durante el entrenamiento. No es un modelo MoE ni hibrido SSM: es un transformer denso convencional con implementacion propia, lo que implica que no se puede cargar con `AutoModelForCausalLM` y requiere el motor `GNNMInferenceEngine` del repositorio `github.com/hoed/gajahmada-ai`.

El corpus de preentrenamiento objetivo es de 3 276 800 000 tokens con una mezcla declarada: indonesio 40 %, multilingue EN/MS/JV/SU 20 %, razonamiento logico y matematico 15 %, enciclopedico y factual 15 % y programacion (Python/JS/TS/C++/SQL) 10 %, con un tope del 55 % para cualquier fuente unica. El pipeline de gobernanza incluye clasificacion de licencias en seis niveles, evidencia de aprobacion sellada, registro SQLite WAL de nueve estados, normalizacion Unicode NFC, redaccion de PII y deduplicacion cruzada por SHA-256 y SimHash de 64 bits. El SFT soporta cuatro formatos (instruction/response, question/answer, messages multi-turno y conversations ShareGPT) con enmascaramiento de prompt a -100.

El estado real del entrenamiento es el dato mas relevante: paso global 760, 26 869 760 tokens procesados frente a los 3 276 800 000 objetivo (0,82 % del presupuesto), perdida de validacion 5,90179 y estado `TRAINED_WITH_PROVENANCE` en fase de preentrenamiento. Es decir, el modelo esta muy lejos de la convergencia y su utilidad practica es hoy marginal.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles, malayo, javanes y sondanes, con calidad limitada por el entrenamiento incompleto.
- Razonamiento logico y matematico basico, segun la mezcla de datos declarada (15 % del corpus objetivo), aunque sin evaluacion publicada.
- Generacion de codigo en Python, JavaScript, TypeScript, C++ y SQL (10 % del corpus objetivo), sin benchmarks que lo respalden.
- Soporte de formato SFT para instruccion-respuesta, pregunta-respuesta y conversaciones multi-turno (ShareGPT), lo que permite afinado supervisado posterior.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo "thinking" (no se mencionan etiquetas think en la model card).
- Multilingue limitado a los cinco idiomas listados; no hay cobertura declarada de castellano.

## Casos de uso

- Investigacion sobre gobernanza de datos: el pipeline de adquisicion y curacion (clasificacion de licencias, redaccion de PII, deduplicacion) es reutilizable como referencia metodologica para construir corpus de dominio regional, independientemente de la calidad del modelo resultante.
- Prototipado de asistentes en indonesio: permite experimentar con generacion de texto y formato instruccion en un idioma con poca representacion en modelos abiertos, aunque la calidad sera baja por el subentrenamiento.
- Pruebas de integracion de la libreria `gajahmada-gnnm`: sirve para validar el motor de inferencia propio, la paridad safetensors/`model.pt` y el flujo de exportacion antes de escalar a modelos mayores del mismo proyecto.
- Fine-tuning supervisado de demostracion: al soportar cuatro formatos SFT con enmascaramiento de prompt, es util como banco de pruebas de pipelines de ajuste en un modelo de 300M que cabe en una sola GPU.
- Educacion y divulgacion: ejemplo didactico de arquitectura decoder-only moderna (RoPE, GQA, SwiGLU, RMSNorm) implementada desde cero, util para explicar cada componente con codigo propio.
- Experimentos de linguistica computacional en javanes y sondanes: permite medir la degradacion de un modelo pequeno en lenguas de bajos recursos y comparar con modelos multilingues mayores.
- Base para modelos "soberanos" de dominio: punto de partida para continuar el preentrenamiento con el presupuesto completo de 3276,8 millones de tokens mediante reanudacion exacta (`--resume auto`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "No production benchmark results attached yet" y solo reporta perdida de validacion de 5,90179 en el paso global 760, un valor que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp32): aproximadamente 1,3 GB para 336M parametros, mas overhead de activaciones y KV cache (2048 tokens, 4 cabezas KV, 24 capas, dimension 1024: KV cache muy reducido, del orden de decenas de MB).
- En fp16/bf16: alrededor de 0,7 GB de pesos; en int8: unos 0,35 GB; en int4: unos 0,2 GB. No se distribuyen pesos cuantizados oficiales.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con suficiente RAM.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 4090 (24 GB) o A100/H100 si se reanuda el preentrenamiento completo; para inferencia basta una GPU de 4-8 GB.
- Opciones de despliegue: exclusivamente el motor nativo `GNNMInferenceEngine` de la libreria `gajahmada-gnnm`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un formato `transformers` estandar.
- Latencia y throughput: no disponibles. Para un modelo de 300M en una GPU moderna se esperaria un throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303M entrenables / 336M totales | 2048 | id, en, ms, jv, su | Apache 2.0 | HF, requiere libreria propia |
| Qwen2.5-0.5B | 494M | 32 768 | multilingue amplio | Apache 2.0 | HF, `transformers`, vLLM, llama.cpp |
| SmolLM2-360M | 362M | 8192 | principalmente ingles | Apache 2.0 | HF, `transformers`, llama.cpp |
| Gemma 2 2B | 2,6B | 8192 | multilingue | Gemma license | HF, ecosistema amplio |

La comparacion es desfavorable en todos los ejes tecnicos salvo en la cobertura especifica de javanes y sondanes: los modelos citados tienen contextos entre 4 y 16 veces mayores, ecosistema de despliegue estandar y, en el caso de Qwen2.5 y SmolLM2, entrenamiento completo con benchmarks publicados. GNNM-BumbleCore-300M solo se justifica por su valor como artefacto de investigacion y por el pipeline de gobernanza asociado. No se dispone de datos de rendimiento comparativo porque el autor no ha publicado evaluaciones.

## Limitaciones y advertencias

- Entrenamiento severamente incompleto: 26,87 millones de tokens procesados sobre un objetivo de 3276,8 millones (0,82 %), con perdida de validacion de 5,90179. La calidad de generacion sera muy baja y no apta para produccion.
- Riesgo elevado de alucinacion: el propio autor recomienda verificar las afirmaciones factuales contra su arquitectura de conocimiento hibrida (FAISS CPU + SQLite WAL + grafo de conocimiento), lo que implica que el modelo por si solo no es fiable.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en ninguna tarea.
- Contexto muy corto (2048 tokens) para casos de uso modernos que requieren conversaciones largas o documentos extensos.
- Cobertura linguistica limitada: no incluye castellano; el multilingue se restringe a cinco idiomas del sudeste asiatico y el ingles.
- Incompatibilidad con el ecosistema estandar: no carga con `transformers`, vLLM, llama.cpp ni Ollama; requiere la libreria `gajahmada-gnnm`, lo que complica el despliegue y la portabilidad.
- Repositorio de 67 GB para un modelo de 336M parametros, lo que sugiere artefactos auxiliares o estados de entrenamiento voluminosos; conviene revisar el contenido antes de descargarlo.
- Licencia Apache 2.0 permisiva para uso comercial, pero la documentacion y el whitepaper estan bajo CC BY 4.0, que exige atribucion.
- Descargo legal explicito del autor: las salidas son solo para referencia tecnica e informativa y no constituyen asesoramiento juridico.
- Sesgos no evaluados: no hay analisis de sesgos publicado; el corpus esta dominado por indonesio (40 %) y fuentes enciclopedicas, lo que puede introducir sesgos culturales y factuales no medidos.
- Fecha de creacion en Hugging Face (2026-11-27) posterior a la fecha actual de referencia habitual; conviene verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Panel de control en vivo: https://gajahmada.vercel.app/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
