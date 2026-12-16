# liruilong/qwen3-4b-amoral-gguf

## Resumen

`liruilong/qwen3-4b-amoral-gguf` es una distribucion en formato GGUF (cuantizacion Q4_K_M con imatrix) del modelo `fakezeta/amoral-Qwen3-4B`, un ajuste fino de 2 epocas de `Qwen/Qwen3-4B` sobre el dataset `soob3123/amoral_reasoning`. El repositorio no entrena ni modifica el modelo: se limita a alojar tal cual el archivo GGUF producido por `mradermacher/amoral-Qwen3-4B-i1-GGUF`, con verificacion de SHA256.

El modelo base Qwen3-4B tiene 4.022.468.096 parametros, arquitectura transformer densa de 36 capas, dimension oculta de 2560 y un vocabulario de 151.936 tokens. La ventana de contexto declarada en los metadatos GGUF es de 40.960 tokens. El ajuste fino busca un comportamiento "amoral" o de rechazo debil, orientado a investigacion de alineamiento, red teaming y experimentacion offline.

Su relevancia practica es acotada: se trata de un derivado comunitario sin evaluaciones publicadas, sin pesos BF16/FP16 y sin datos de rendimiento. Resulta util como artefacto de investigacion reproducible en entornos llama.cpp/Ollama, pero no como modelo de produccion para aplicaciones de cara al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3 (36 capas, hidden size 2560) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (metadatos GGUF `qwen3.context_length`) |
| Tipos de cuantizacion | Q4_K_M con imatrix (`general.file_type=15`); no hay BF16/FP16 en el repositorio |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `amoral-Qwen3-4B.i1-Q4_K_M.gguf`, 2.497.281.888 bytes / 2,33 GiB) |

Datos adicionales verificables: SHA256 del GGUF `7cf9f85b33e39709cd370f2d736cbb6ea1c910e3f7ce048234b749be7bade86b`; tokenizer `gpt2` con chat template embebida de 4.673 caracteres; tamano del repo 2,5 GB; fecha de creacion en el Hub 2026-12-16.

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 36 bloques, dimension de embedding 2560 y vocabulario de 151.936 tokens. No es un modelo MoE ni hibrido con SSM. La model card no documenta detalles de atencion (GQA, RoPE, ventanas deslizantes), activaciones ni inicializacion; esos datos no estan disponibles en la informacion proporcionada.

El linaje de entrenamiento es el siguiente: `Qwen/Qwen3-4B` como base, ajuste fino de 2 epocas sobre el dataset `soob3123/amoral_reasoning` para producir `fakezeta/amoral-Qwen3-4B`, conversion a GGUF con imatrix por parte de `mradermacher/amoral-Qwen3-4B-i1-GGUF` (imatrix entrenada con `imatrix-training-full-3`, 252 entradas / 318 chunks, cuantizacion fechada el 2025-05-10) y, finalmente, re-alojamiento sin cambios en este repositorio. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar. El autor indica explicitamente que no se realizo una evaluacion independiente de rechazo sobre 200/800 prompts y que no se reclama ningun porcentaje de tasa de rechazo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat embebida (Qwen3).
- Razonamiento y cadenas de pensamiento: el modelo base Qwen3 soporta modo de razonamiento mediante etiquetas think; la model card no detalla si el ajuste amoral preserva o modifica este comportamiento.
- Generacion de codigo y matematicas: heredado del base Qwen3-4B, aunque sin evaluaciones publicadas en este derivado.
- Ventana de contexto de 40.960 tokens, adecuada para documentos largos y conversaciones extensas.
- Compatibilidad con `llama-server` en modo OpenAI-compatible (`POST /v1/chat/completions`, `GET /v1/models`), lo que permite integrarlo en clientes que hablen ese protocolo.
- Soporte de tool calling y function calling: no documentado en la model card de este derivado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el base Qwen3 es multilingue, pero este derivado no declara idiomas.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion de alineamiento y red teaming: el modelo esta ajustado para rechazo debil, por lo que sirve para generar respuestas a prompts que un modelo alineado rechazaria, permitiendo estudiar mecanismos de rechazo y fallos de seguridad en un entorno controlado con llama.cpp.
- Evaluacion comparativa de tasas de rechazo: util como linea base "uncensored" frente a Qwen3-4B estandar en experimentos offline, siempre que se disene una evaluacion propia (el autor no aporta cifras).
- Experimentacion educativa sobre cuantizacion GGUF: el repositorio documenta SHA256, metadatos y comandos de arranque, lo que lo convierte en un caso practico para aprender a inspeccionar archivos GGUF con `llama.cpp` y a lanzar `llama-server` con `--jinja`.
- Pruebas de robustez de filtros de contenido: integrado detras de un proxy con moderacion, permite validar si los sistemas de guardrail detectan salidas de un modelo con rechazo debil.
- Despliegue en hardware modesto: con 2,33 GiB en Q4_K_M cabe en portatiles con 8 GB de RAM y puede ejecutarse en CPU con AVX2 o en GPU consumer mediante `-ngl 99`, lo que facilita laboratorios de investigacion sin GPU de datacenter.
- Generacion de datos sinteticos para datasets de seguridad: en pipelines de investigacion se puede usar para producir respuestas etiquetadas como "no seguras" y entrenar clasificadores de contenido, con revision humana obligatoria.
- Prototipado de interfaces conversacionales en local: `llama-server` expone una API OpenAI-compatible que permite conectar clientes existentes sin escribir adaptadores, aunque no se recomienda exponerlo a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecutaron evaluaciones de rechazo sobre 200/800 prompts, ni KL, ni perplejidad, ni benchmarks de calidad de negocio, ni pruebas end-to-end de llama.cpp en el equipo del autor.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo GGUF ocupa 2,33 GiB; con overhead de contexto y KV cache, se recomienda un minimo de 8 GB de memoria disponible. Con 4 GB solo caben contextos muy reducidos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede alojar los pesos en Q4_K_M; con `-ngl 99` se descargan todas las capas. GPUs de datacenter (A100, H100) son innecesarias para este tamano, aunque funcionarian.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 8 GB o superiores; en GPUs de 4 GB el contexto disponible sera limitado.
- CPU: se recomienda x86-64 con AVX2 o ARM64, 4 nucleos o mas; el modelo puede correr solo en CPU.
- Opciones de despliegue: `llama-cli`, `llama-server` (API OpenAI-compatible con `--jinja`), Ollama mediante Modelfile. No es compatible con la carga directa de GGUF en vLLM con `--quantization ascend`; para vLLM habria que obtener pesos en safetensors, que este repositorio no ofrece.
- Latencia y throughput: no disponibles; el autor no publica mediciones y advierte que varian mucho segun CPU, ancho de banda de memoria y numero de capas descargadas a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `liruilong/qwen3-4b-amoral-gguf` | 4,02 B | 40.960 | GGUF Q4_K_M | Apache-2.0 | Derivado amoral, sin benchmarks publicados |
| `Qwen/Qwen3-4B` | 4,02 B | 40.960 (segun familia Qwen3) | Safetensors (BF16) | Apache-2.0 | Modelo base alineado, con evaluaciones oficiales |
| `fakezeta/amoral-Qwen3-4B` | 4,02 B | 40.960 | Safetensors | Apache-2.0 | Ajuste fino del que deriva este GGUF |
| `mradermacher/amoral-Qwen3-4B-i1-GGUF` | 4,02 B | 40.960 | Multiples GGUF (Q2 a Q8) | Apache-2.0 | Fuente original del archivo Q4_K_M aqui alojado |

La diferencia principal frente al base Qwen3-4B es el ajuste fino para rechazo debil, sin cambios en arquitectura ni en tamano. Frente al repositorio de `mradermacher`, este solo aporta el archivo Q4_K_M concreto, sin otras cuantizaciones. No hay datos de rendimiento que permitan comparar calidad entre variantes.

## Limitaciones y advertencias

- El modelo esta ajustado para rechazo debil ("amoral"), por lo que puede producir contenido danino o de alto riesgo ante solicitudes que un modelo alineado rechazaria. El autor restringe su uso a investigacion autorizada de seguridad, alineamiento, red teaming y experimentos offline.
- No debe desplegarse como asistente publico por defecto ni usarse para fines ilegales; el usuario asume la responsabilidad de despliegue, salidas y cumplimiento normativo.
- Solo existe cuantizacion Q4_K_M; no hay BF16/FP16 en el repositorio, por lo que hay perdida de precision frente al modelo original.
- No se han publicado evaluaciones de tasa de rechazo, KL, perplejidad ni calidad; cualquier afirmacion sobre el grado de "desbloqueo" del modelo carece de respaldo empirico en la informacion disponible.
- Sesgos conocidos: no documentados; al heredar el base Qwen3-4B, es previsible que arrastre sesgos del dataset de preentrenamiento, pero no hay analisis publicado.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 4 B parametros, la fiabilidad factica es limitada.
- Idiomas soportados: no declarados; el chat template embebido esta en formato Qwen3, pero no hay garantia de calidad multilingue en este derivado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las advertencias de seguridad de la model card desaconsejan el uso como asistente publico.
- Compatibilidad: al ser GGUF, no se carga directamente en vLLM ni en frameworks que esperen safetensors; requiere llama.cpp, Ollama u otro runtime GGUF.
- El repositorio es un re-alojamiento sin cambios; la trazabilidad depende de que el SHA256 coincida con el archivo de `mradermacher`, dato que el autor proporciona.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liruilong/qwen3-4b-amoral-gguf
- Repositorio ModelScope: https://modelscope.cn/models/liruilongs/qwen3-4b-amoral-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ajuste fino de origen: https://huggingface.co/fakezeta/amoral-Qwen3-4B
- Conversion GGUF original: https://huggingface.co/mradermacher/amoral-Qwen3-4B-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/soob3123/amoral_reasoning
