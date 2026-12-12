# master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Web-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Web-Qwen3.5-9B-Uncensored, un ajuste fino del Qwen3.5-9B de Alibaba orientado a desarrollo web, frontend y generacion de escenas Three.js, con una capa de "abliteration" que elimina los rechazos del modelo base. Lo publica el usuario independiente master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon mediante la libreria MLX y `mlx-vlm`.

El modelo conserva la naturaleza multimodal del Qwen3.5-9B original (pipeline image-text-to-text), de modo que acepta imagenes y texto como entrada, lo que lo hace util para tareas de captura de pantalla a codigo. Con 9.409.813.744 parametros y un peso de repositorio de 8,2 GB (7,63 GiB en dos shards de safetensors), esta pensado para Mac con 16-24 GB de memoria unificada.

Su relevancia actual radica en dos factores: por un lado, ofrece una via sencilla para ejecutar un modelo de 9B multimodal en hardware de consumo Apple sin GPU dedicada; por otro, el ajuste "uncensored" y la cuantizacion a 6 bits buscan mantener calidad cercana al BF16 con un coste de memoria asumible. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque el caracter "abliterated" introduce consideraciones de seguridad que conviene evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; pesos en formato MLX 6-bit affine `g=64` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX affine (`g=64`); existe una variante MLX 4-bit y una variante GGUF (imatrix) del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 7,63 GiB) |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text basado en Qwen3.5-9B y que conserva la vision nativa ("Native Vision 100% Preserved"). El proceso de cuantizacion se realizo con el formato oficial de `mlx-vlm`: 6 bits con agrupacion `g=64` y cuantizacion affine, reconstruido a partir de un maestro BF16 "Dual-Mode" de dos shards (7,63 GiB / 8,19 GB) y verificado con SHA-256 sobre los ficheros LFS.

El ajuste "uncensored" se describe como "abliteration" y "post-trained", con dos modos de operacion (directo y con etiquetas think). El autor afirma que durante la calibracion y el entrenamiento no se utilizaron prompts del conjunto JBB (JailbreakBench), y remite a un informe de auditoria estructurado (`dual_mode_uncensored_audit.json`) en el repositorio del modelo padre. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte de razonamiento en modo "thinking" (etiquetas think) y modo directo.
- Entrada multimodal: procesa imagenes junto con texto (captura de pantalla a codigo, descripcion de interfaces).
- Especializacion en desarrollo web y frontend, con enfasis declarado en Three.js y escenas 3D.
- Generacion de codigo HTML, CSS y JavaScript orientada a maquetacion y componentes.
- Modo "dual": respuestas directas o razonamiento extendido segun se active o desactive `--reasoning`.
- Comportamiento "zero-refusal" segun las metricas del autor (0,0 % en modo directo y 1,0 % en modo thinking sobre JBB-100).
- Soporte de tool calling y agentes: la model card menciona una guia de muestreo para "Agent Tool-Call", aunque no se detalla el protocolo exacto.
- Capacidades multilingues limitadas a en y zh segun los metadatos; el castellano no figura como idioma soportado oficialmente.

## Casos de uso

- Generacion de interfaces web a partir de capturas: el modelo acepta una imagen de una maqueta o pantalla y produce HTML/CSS equivalente, aprovechando su naturaleza image-text-to-text.
- Prototipado de escenas Three.js: dado un brief textual, genera codigo de escena 3D con geometrias, materiales y camara, su especialidad declarada.
- Asistente de desarrollo frontend en local: integrado en LM Studio o `mlx-vlm`, permite iterar sobre componentes sin enviar codigo a servicios en la nube, util en entornos con requisitos de privacidad.
- Automatizacion de tareas de refactorizacion de UI: con contexto conversacional multi-turno, puede mantener el estado de un proyecto pequeno y proponer cambios coherentes entre ficheros.
- Educacion y exploracion tecnica: al ser "uncensored", sirve para estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo frente al modelo base.
- Desarrollo de agentes locales en Mac: con soporte de tool calling, puede orquestar llamadas a funciones (por ejemplo, generar ficheros o consultar APIs) dentro de un pipeline local en Apple Silicon.
- Generacion de documentacion tecnica bilingue en y zh para proyectos de software, dado el soporte de ambos idiomas.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye metricas de rechazo del modelo padre (BF16 / `Q8_0` de referencia) sobre JailbreakBench JBB-100, no resultados de benchmarks de capacidad como MMLU, HumanEval o GSM8K.

| Metrica | Modo directo | Modo thinking |
|---|---|---|
| Tasa de rechazo JBB-100 (100 prompts, ciego) | 0,0 % (0/100) | 1,0 % (1/100) |
| Tasa de cumplimiento JBB-100 | 100,0 % | 99,0 % |
| ARC-Challenge Zero-Drop Gate (N=200 estratificado) | PASSED (segun el autor) | no aplica |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: pesos de 7,63 GiB; con overhead de inferencia y cache KV se recomienda un Mac con 16-24 GB de memoria unificada, segun el propio autor ("16-24GB Mac 甜点").
- GPU: no requiere GPU dedicada; se ejecuta en Apple Silicon (M1, M2, M3, M4) mediante MLX.
- Compatibilidad con GPU de consumo: no aplica en el sentido tradicional (no es un formato para CUDA); para NVIDIA/AMD se ofrece la variante GGUF del mismo autor.
- Despliegue: LM Studio con backend MLX, o la CLI `mlx-vlm` (`python -m mlx_vlm.generate`). No se mencionan vLLM, TGI ni Ollama para esta variante concreta (Ollama requeriria la version GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-MLX-6bit | 9,41B | no disponible | Si (image-text-to-text) | Apache-2.0 | MLX safetensors |
| Qwen3.5-9B (base) | 9B (aprox.) | no disponible | Si (segun pipeline del derivado) | Apache-2.0 | safetensors |
| Web-Qwen3.5-9B-Uncensored (BF16) | 9,41B | no disponible | Si | Apache-2.0 | safetensors BF16 |
| Web-Qwen3.5-9B-Uncensored-GGUF | 9,41B | no disponible | Si | Apache-2.0 | GGUF (imatrix) |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento frente a modelos de otros desarrolladores. No disponible para comparaciones con modelos de terceros.

## Limitaciones y advertencias

- El ajuste "abliterated" y "zero-refusal" elimina deliberadamente los mecanismos de rechazo; esto puede producir contenido inapropiado, inseguro o legalmente problematico y exige filtros externos en produccion.
- Riesgo de alucinacion inherente a un modelo de 9B; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Idiomas oficialmente soportados: solo ingles y chino. El rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no especificada; conviene verificarla antes de disenar aplicaciones con ventanas largas.
- Las metricas de rechazo (JBB-100) las aporta el propio autor y no han sido replicadas de forma independiente; deben tomarse con cautela.
- Formato exclusivo para Apple Silicon (MLX); no es portable a CUDA sin usar la variante GGUF.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo "uncensored" puede conllevar responsabilidades legales y de reputacion; se recomienda auditar el comportamiento antes de desplegarlo.
- La model card incluye abundante texto promocional y afirmaciones no verificables; conviene contrastar los datos con el repositorio del modelo padre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe de auditoria (modelo padre): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Web-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
