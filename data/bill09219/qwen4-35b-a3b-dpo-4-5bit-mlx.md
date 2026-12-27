# Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX

## Resumen

Qwen4-35B-A3B-DPO-4.5bit-MLX es una cuantizacion de 4,5 bits en formato MLX del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Bill09219. El modelo base es un MoE (mixture of experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, entrenado y ajustado para tareas de codigo agentico, razonamiento de multiples pasos y entrada imagen-texto. Esta variante concreta incorpora post-entrenamiento mediante DPO y RFT anti-sobrepensamiento, orientado a entornos de programacion agentica con multiples turnos y llamadas a herramientas.

La relevancia de esta ficha radica en su optimizacion especifica para Apple Silicon: el autor empaqueta tres niveles de memoria (32/48 GB, 24 GB y 16/8 GB de RAM unificada) con tecnicas de cuantizacion GPTQ Cholesky g64 y escalas nativas en BF16. Segun la model card, la variante 4.5bit ocupa 23,50 GB de backbone y 35,02 GB en disco con la tabla de embeddings por capa (ple4) transmitida desde SSD, permitiendo ejecutar un modelo multimodal de 35B en portatiles Mac.

El pipeline declarado es image-text-to-text, la libreria es mlx y la licencia es Apache 2.0. La model card informa de resultados relevantes en LiveCodeBench v6 (108/175, 61,71%) y DeepSWE 4-Repo (92,04% parcial), superando a cuantizaciones Q4 de Unsloth y LMStudio segun los datos del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal vision-lenguaje, con cuantizacion GPTQ g64 (Cholesky) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas NIAH a 77K y 154K y "1M contexto" en Mac de 48 GB |
| Tipos de cuantizacion | 4,5 bits (g64, escalas BF16 nativas, sin FP16); el autor publica variantes QAT a 2,6, 3,5 y 5,2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors + configuracion mlx), cuantizado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B: un transformer MoE de 35B de parametros totales con 3B activos, con rama de vision (pipeline image-text-to-text) y capa de embedding por capa (PLE, per-layer embedding) aislada en una tabla de 11,52 GB en disco. Segun la model card, esta variante concreta aplica cuantizacion Cholesky-GPTQ con grupos de 64 (g64) a 4,5 bits efectivos: 18 capas con 5 bits en MoE, 22 capas con 4 bits, y 6 bits en lm_head/QSA/embeddings, con la vision a BF16. El autor afirma que las 876 escalas y 876 sesgos se almacenan en BF16 nativo, sin ningun tensor FP16.

Sobre el modelo base se aplica DPO (Direct Preference Optimisation) y RFT (Rejection Fine-Tuning) con criterio anti-sobrepensamiento, segun la documentacion, orientado a mejorar la fidelidad en tareas de codigo agentico multi-turno. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de pretraining del base ni los hiperparametros de DPO (beta, pares de preferencia, etc.).

## Capacidades

- Generacion de texto en modo conversacional (pipeline conversational).
- Razonamiento de multiples pasos y codificacion agentica con multiples turnos.
- Entrada multimodal imagen-texto (vision a BF16).
- Llamadas a herramientas (tool calling); la model card reporta 10/10 en pruebas de herramientas sin proxy y con decodificacion "limpia" en temperaturas 0,7 y 1,0.
- Contexto largo: NIAH completo a 77K y 154K segun el autor, y "1M contexto" en Mac de 48 GB en la descripcion en chino.
- Soporte multilingue: no disponible como lista oficial; la model card incluye texto en ingles y chino, pero no documenta idiomas soportados.
- Capacidades especiales: modo DPO anti-sobrepensamiento, decodificacion especulativa con modelo borrador oficial incoai/Qwen4-35B-A3B-DFlash2 (recomendado por el autor), y separacion del embedding PLE a disco para reducir residencia en memoria.

## Casos de uso

- Desarrollo de agentes de codigo sobre Mac: el modelo ejecuta llamadas a herramientas y razonamiento multi-turno con DPO para evitar bucles; encaja en harnesses como Cline, Claude Code o DeepSeek Harness, segun la propia model card lo orienta.
- Atencion al cliente o asistentes conversacionales tecnicos: la ventana de contexto (verificada por el autor a 77K y 154K, y declarada 1M en 48 GB) permite mantener historicos largos de conversacion con documentos e imagenes adjuntas.
- Revision de codigo y generacion de parches en pipelines de CI/CD: con tool calling y 92,04% en DeepSWE parcial, puede integrarse como componente de sugerencia de correcciones multi-repositorio en tres lenguajes.
- Asistentes de analisis de imagen con texto (soporte de vision): capturas de interfaz, diagramas y planos pueden alimentarse en el mismo prompt que el texto de codigo, util para depuracion visual de front-ends.
- Automatizacion de tareas de terminal en entornos locales: el modelo cabe en un MacBook Pro con 32 GB de RAM unificada, permitiendo ejecucion offline sin depender de servicios en la nube.
- Generacion asistida de tests y scripts de migracion: el modelo escribe codigo y razona sobre errores devueltos por el entorno, con peticiones multi-turno y contexto largo sobre el repositorio.
- Extraccion y resumen de documentacion tecnica multimodal: planos, tablas y texto en un mismo contexto, apoyandose en la rama vision a BF16.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no hay verificacion independiente disponible en la informacion proporcionada):

| Benchmark | Métrica | Resultado (esta variante 4.5bit-MLX) |
|---|---|---|
| LiveCodeBench v6 (effort=high) | resueltos / total | 108/175 (61,71%) — Easy 41/43, Med 40/52, Hard 27/80 |
| Hard30 (temp=0,0) | determinista | 30/30 (100%) @ 193,4 tok/s |
| BigCodeBench-Hard v0.1.4 | full-dep Py3.11 | 37/148 (25,00%) / 36/131 (27,48%) canonicos ejecutables |
| DeepSWE v1.1 (4 repos, 3 lenguajes) | macro partial | 92,04% (Micro F2P 383/392 = 97,70%; Macro P2P 99,95%) |
| NIAH 77K / 154K | acierto | 3/3 y 3/3; TTFT tibio 0,110 s / 0,116 s; 118,6 / 130,8 tok/s |
| Bare-model stress (T=0,7 y T=1,0) | sin proxy/min_p | 0/50 garble, 0 skip, 0 loop, 10/10 tools (100/100 limpio) |

Comparativa frente a otras cuantizaciones del mismo base, segun el autor:

| Modelo | LCB v6 | Hard30 (temp=0) | Notas |
|---|---|---|---|
| `lmstudio-community/MLX-4bit` | 71/155 (45,81%) | 29/30 @ 190,0 tok/s | baseline MLX 4 bit |
| `unsloth/UD-Q4_K_XL` (GGUF) | 87/175 (49,71%) | — | baseline GGUF Q4 dinámico |
| Esta variante (DPO 4.5bit-MLX v2.5.0) | 108/175 (61,71%) | 30/30 @ 193,4 tok/s | diferencias de +12,00 pp vs Unsloth y +14,19 pp vs LMStudio en conjuntos emparejados |

## Requisitos de hardware

- Apple Silicon con 32 GB o 48 GB+ de RAM unificada: perfil recomendado por el autor para esta variante (backbone 23,50 GB, total en disco 35,02 GB con PLE en SSD).
- 24 GB de RAM unificada: viable con la variante hermana QAT-3.5bit-MLX del mismo autor (17,24 GB de backbone).
- 16 GB y 8 GB: solo con variantes QAT-2.6bit del mismo autor; esta 4.5bit no se recomienda en esos perfiles segun el propio autor.
- GPU NVIDIA (A100, H100, RTX 4090): la model card no cubre despliegue fuera de Apple Silicon ni MLX; no hay datos de latencia o VRAM para esos entornos en la informacion disponible.
- Rendimiento observado en Mac con M5 Pro y ancho de banda de 307 GB/s: 144,1 tok/s de media de decodificacion limpia, 172,7 tok/s en modo herramientas tibio y 167,4 tok/s en 4-vias; 193,4 tok/s en Hard30 determinista (según el autor).
- Modelo borrador recomendado por el autor para decodificacion especulativa: incoai/Qwen4-35B-A3B-DFlash2.
- Opciones de despliegue: la libreria MLX, mas el repositorio GitHub del autor qwen4-mlx-qat; el soporte en vLLM, llama.cpp, Ollama o TGI para este checkpoint MLX no esta documentado en la informacion disponible.
- Nota de contexto: la model card indica que la tabla PLE (11,52 GB) se transmite desde SSD con cache de 32-199 MB en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LCB v6 (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (Bill09219 DPO 4.5bit-MLX) | 35B totales / 3B activos, cuant. 4,5 bits MLX | 77K/154K verificados; 1M declarado en 48 GB | 108/175 (61,71%) | Apache 2.0 | HF (MLX) |
| Bill09219 QAT-3.5bit-MLX | 35B / 3B, cuant. 3,5 bits | no disponible | 27/35 (77,14%) en LCB-35 | Apache 2.0 | HF (MLX) |
| Bill09219 QAT-2.6bit-MLX | 35B / 3B, cuant. 2,6 bits | no disponible | 20/35 (57,14%) en LCB-35 | Apache 2.0 | HF (MLX) |
| Qwen4-35B-3B-DPO (para Unsloth UD-Q4_K_XL) | 35B / 3B, GGUF Q4 | no disponible | 87/175 (49,71%) | Apache 2.0 | HF (GGUF) |
| Qwen4-35B-3B (LMStudio MLX-4bit) | 35B / 3B, MLX 4 bits | no disponible | 71/155 (45,81%) | Apache 2.0 | HF (MLX) |

No se dispone de comparativas frente a modelos de otros proveedores (por ejemplo, Llama, Mistral o DeepSeek de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son auto-reportados por el autor del repositorio y no se ha encontrado verificacion independiente; algunas cifras son parciales (por ejemplo, 155 frente a 175 casos en LCB v6), lo que afecta la comparabilidad directa.
- La cuantizacion a 4,5 bits, pese a las escalas BF16, introduce perdida de precision frente al base en BF16; el autor no publica curvas de degradacion especificas por tarea.
- La model card menciona "RFT anti-sobrepensamiento", lo que sugiere una modificacion del comportamiento del modelo respecto al base; el efecto sobre latencia en tareas no agenticas no esta cuantificado.
- El soporte idiomatico no esta documentado; la model card mezcla ingles y chino, y no hay lista de idiomas verificados.
- El despliegue fuera de Apple Silicon o de la libreria MLX no esta documentado y no hay conversiones GGUF propias del autor en el repositorio.
- El requisito de streaming del PLE desde SSD (11,52 GB) puede degradar latencia en almacenamientos lentos o con poco cache en RAM; el autor indica cache de 32-199 MB.
- La ventana de 1M se declara solo para Mac de 48 GB; en 32 GB el autor cita NIAH a 77K y 154K.
- No se documentan sesgos conocidos ni restricciones adicionales a Apache 2.0; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales explicitas.
- La informacion sobre GPU NVIDIA (VRAM tipica, cuantizacion GGUF equivalent) no esta disponible en la ficha del repositorio.
- El modelo borrador DFlash2 y otros checkpoints de la "suite" son recomendaciones del autor, no dependencias obligatorias, y sus tasas de exito no estan validadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion "Qwen4-35B-A3B Apple Silicon Precision Suite": https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Repositorio GitHub del toolkit qwen4-mlx-qat: https://github.com/heerte869-droid/qwen4-mlx-qat
- Variante QAT-3.5bit-MLX: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Variante QAT-2.6bit-MLX: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
- Variante QAT-5.2bit-MLX (archivo heredado): https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX
- Modelo borrador recomendado DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
