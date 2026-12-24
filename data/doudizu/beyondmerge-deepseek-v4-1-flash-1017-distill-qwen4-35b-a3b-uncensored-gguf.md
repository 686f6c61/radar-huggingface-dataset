# doudizu/BeyondMerge-DeepSeek-V4.1-Flash-1017-Distill-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
BeyondMerge es un ajuste fino experimental derivado de OpenUncensored/Qwen4-35B-A3B-Uncensored, orientado a generación de código en chino, frontend (HTML/CSS/JavaScript), SVG, Canvas y razonamiento espacial. El autor, doudizu, publica únicamente pesos cuantizados en formato GGUF compatibles con llama.cpp, no el modelo completo en safetensors ni los adaptadores LoRA originales.

El proyecto destila respuestas de DeepSeek V4.1 Flash 1017 mediante SFT con LoRA sobre el modelo base, entrenando tres ramas independientes (AMD, G4, 4090) que luego se fusionan con peso proporcional a su cobertura de muestras. El modelo base text-only tiene 40 capas; cada capa MoE enruta 256 expertos con 8 activos por token, más una tabla de embeddings Engram separada.

Lo relevante es que BeyondMerge requiere cargar dos ficheros GGUF distintos (pesos principales Q4_K_M de 22 GB y Engram IQ4_NL de 11,52 GB) usando una compilación reciente de llama.cpp con soporte para Qwen4 MoE y `--ple`. Está etiquetado como "Uncensored", no ha sido evaluado frente al base en benchmarks públicos y solo tiene soporte declarado de idioma chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4: 40 capas, 30 capas Gated DeltaNet y 10 capas QSA, 256 expertos por capa con 8 activos |
| Parámetros totales | no disponible (etiqueta del repo indica 35B-A3B; el autor no verifica el recuento) |
| Parámetros activos | no disponible (etiqueta "A3B" sugiere ~3B activos; sin verificación) |
| Longitud de contexto | 131.072 tokens probados en llama.cpp; entrenamiento a ≤4.096 tokens |
| Tipos de cuantización | Q4_K_M (pesos principales), IQ4_NL (tabla Engram), K/V cache Q8_0 en las pruebas |
| Idiomas soportados | zh (chino); la model card reporta 51.418 muestras en chino frente a 38 en inglés |
| Licencia | Apache-2.0 según modelo upstream; no indicada explícitamente en el repo BeyondMerge |
| Formato de pesos | GGUF (dos archivos: `.gguf` y `.gguf_file` para Engram) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base Qwen4-35B-A3B-Uncensored: 40 capas con mezcla de 30 capas Gated DeltaNet (atención lineal) y 10 capas QSA (atención cuadrática estándar presumiblemente), 256 expertos por capa MoE y 8 activos por token, más una tabla de embeddings Engram separada que el runtime debe cargar por `--ple`. En total hay 190 proyecciones con LoRA: 30 capas × 5 proyecciones en Gated DeltaNet y 10 capas × 4 en QSA. Los expertos y la tabla Engram permanecen congelados durante el fine-tuning.

El entrenamiento usa LoRA con rank 32, alpha 64 y dropout 0,05 sobre las proyecciones de atención, optimizador AdamW, lr fijo 5×10⁻⁵, batch 1 y secuencia máxima 4.096 tokens. Los datos provienen de dos fuentes: demostraciones del teacher DeepSeek V4.1 Flash 1017 (revisadas por lotes) y 10.728 fragmentos de código de proyectos open source (Python 4.431, JS/TS 6.297). El conjunto inicial suma 56.864 registros; tras filtrar por 4K quedan 51.470 (51.418 en español no, en chino). Solo se calcula pérdida sobre el cuerpo del asistente (31,8M tokens efectivos). Tres ramas LoRA independientes se fusionan con pesos proporcionales a su cobertura (AMD 46,58 %, G4 20,06 %, 4090 33,37 %), dejando 49 muestras sin asignar (posiciones 23.951–23.999). No hay datos de RLHF o DPO; adicionalmente, la exclusión por longitud afectó especialmente a SVG y HTML/CSS (5.230 de 5.394 muestras descartadas), por lo que hay menor cobertura en tareas largas de web y gráficos complejos.

## Capacidades
- Generación de código en Python, JavaScript, TypeScript, HTML/CSS y SVG a partir de descripciones en chino.
- Generación de Canvas y animaciones sencillas mediante salida de código.
- Razonamiento espacial y lógico en el espacio de código generado (geometría, restricciones, estados de UI).
- Instrucciones complejas multi-paso con rol de asistente conversacional (pipeline text-generation con `--jinja`).
- Etiqueta de conversación para modo chat mediante plantilla Jinja; las pruebas del autor se hicieron con modo "thinking" desactivado ("关闭思考").
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de visión o audio: no disponibles (modelo text-only; tareas gráficas por código).
- Multilingüismo: el autor solo reporta entrenamiento dominante en chino; el inglés está presente de forma residual (38 muestras).

## Casos de uso
- Generación de componentes frontend en chino: describir un widget (reloj SVG, panel de ajustes, formulario) y obtener HTML/CSS/JS autocontenido en un único archivo; el dataset específico de HTML/CSS/Canvas cubre este escenario, aunque con menor profundidad por el filtro de 4K.
- Generación de gráficos vectoriales: producir SVG a partir de descripciones geométricas; sirve en herramientas de diagramas y visualización ligera con validación posterior en navegador.
- Asistencia en backend Python puntual: completar funciones con condiciones de borde descritas en chino; útil como copiloto en entornos con predominio de desarrolladores sinohablantes.
- Traducción conceptual de requisitos a código: convertir una especificación funcional en chino a código TS/JS con tipos; el entrenamiento sobre repos como Zod y RxJS aporta ese registro.
- Base para fine-tuning adicional: al ser MoE con LoRA entrenable sobre atención, sirve como punto de partida para investigadores que quieran adaptar el modelo a un dominio vertical sin reentrenar los expertos.
- Evaluación de pipelines llama.cpp con Qwen4 MoE: útil para probar integraciones con `llama-server`, `--ple` y cache de K/V Q8_0 en entornos con poca VRAM, dado que el autor ha documentado el procedimiento con RTX 4060 Laptop 8 GB.
- Prototipado offline en equipo modesto: los tres ficheros GGUF permiten ejecución híbrida CPU/GPU con offload de expertos (`--n-cpu-moe 39`), factible en portátiles con 24 GB de RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha completado una evaluación comparativa antes/después del fine-tuning con el mismo base, misma cuantización y misma decodificación, y que solo verificó inferencia de texto. Se documentan únicamente pruebas sintéticas de velocidad en RTX 4060 Laptop 8 GB + Core Ultra 5 125H + 24 GB RAM con llama.cpp b13580, CUDA 12.4, contexto 131.072, K/V Q8_0 y 39 capas de expertos en CPU:

| Tarea | Input / Output tokens | TTFT | Velocidad |
|---|---:|---:|---:|
| Generación de código Python | 18.773 / 320 | 25,78 s | 13,89 tok/s |
| Pregunta de seguimiento en chino | 19.127 / 192 | 2,63 s | 14,60 tok/s |
| Petición corta nueva en chino | 43 / 160 | 4,68 s | 17,74 tok/s |

Se midió una sola vez por caso con temperatura 0,7 y semilla 4471. El mismo autor reporta que el modelo recuperó un marcador al inicio de una entrada de 122.880 tokens en una prueba de retención sintética.

## Requisitos de hardware
- VRAM: los pesos principales Q4_K_M ocupan ~22 GB y la tabla Engram IQ4_NL ~11,52 GB, totalizando ~33,52 GB. Con offload de expertos a CPU (por ejemplo `--n-cpu-moe 39`), parte de esos GB se mueven a RAM del sistema.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 4090 24 GB con `-ngl all` y offload parcial; RTX 3090/4090 pueden cargar toda la parte densa y dejar MoE en CPU.
- ¿Cabe en consumer GPU? No completa en ninguna GPU de consumo con ≤24 GB; sí ejecutable en configuración híbrida CPU/GPU, como demuestra el autor en RTX 4060 Laptop 8 GB con 24 GB de RAM (velocidades ~13–18 tok/s con contexto largo).
- Despliegue: llama.cpp b13580 o superior (imprescindible soporte Qwen4 MoE y `--ple`). El repo está marcado como `endpoints_compatible`, así que puede exponerse mediante `llama-server` en formato OpenAI-compatible en `/v1`. TGI y vLLM no constan como compatibles en la información disponible; Ollama no está documentado.
- Latencia: en la configuración citada, TTFT entre 2,6 s y 25,8 s según longitud de entrada; throughput entre 13,9 y 17,7 tok/s.
- Almacenamiento: 33,5 GB de descarga (dos ficheros).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BeyondMerge (este) | MoE ~35B/3B activos (sin verificar) | 131K probado / 4K entreno | Apache-2.0 heredado (no explícito en el repo) | GGUF (2 ficheros) | Distilado de DeepSeek V4.1 Flash 1017; sólo chino |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | MoE ~35B/3B activos (sin verificar) | no disponible | Apache-2.0 | safetensors y otros | Base sin destilación ni fusión LoRA |
| DeepSeek V4.1 Flash 1017 | no disponible | no disponible | no disponible | no disponible | Usado como teacher para generar demostraciones |

No se identifican en la información disponible otros modelos directamente comparables con el mismo perfil (Qwen4 MoE cuantizado GGUF en dos ficheros con Engram y destilación específica en chino).

## Limitaciones y advertencias
- El nombre incluye "Uncensored" y el autor advierte que puede generar contenido inseguro o incorrecto; debe revisarse en producción.
- No hay benchmarks frente al base ni validación cuantitativa de la mejora por destilación; el propio autor lo indica.
- Solo se validó inferencia de texto; no hay soporte declarado de tool calling, agentes, visión ni audio.
- El entrenamiento se filtra a ≤4.096 tokens, por lo que la cobertura de SVG, HTML/CSS largos y tareas multi-paso muy extensas es reducida. El filtro descartó 5.230 muestras de esas dos categorías.
- La tabla de idiomas declarada es exclusivamente `zh`; el uso en español o inglés no está respaldado por la model card (sólo 38 muestras en inglés en el entrenamiento).
- Requiere cargar DOS ficheros (`.gguf` y `.gguf_file`); usar únicamente el `.gguf` con `-m` provoca fallo por falta de la tabla Engram.
- Necesita una build reciente de llama.cpp con soporte específico de Qwen4 MoE y `--ple`; builds antiguas no cargarán el modelo o ignorarán la tabla Engram.
- Licencia: aunque el base declara Apache-2.0, el repo BeyondMerge no explicita licencia; el código fuente de terceros usado en entrenamiento tiene licencias mixtas (MIT, BSD-3, ISC, PSF-2.0, HPND). Se recomienda verificar antes de uso comercial.
- El repositorio no publica datos, adaptadores LoRA ni optimizador, lo que dificulta la reproducibilidad experimental.
- El modelo se ha probado solo en una máquina (RTX 4060 Laptop 8 GB) con una build concreta; el comportamiento en otros entornos está sin verificar.
- Las cifras de velocidad y TTFT corresponden a mediciones únicas en configuración específica con offload intensivo a CPU; otras configuraciones pueden cambiar radicalmente el rendimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/doudizu/BeyondMerge-DeepSeek-V4.1-Flash-1017-Distill-Qwen4-35B-A3B-Uncensored-GGUF
- Archivos del repo: https://huggingface.co/doudizu/BeyondMerge-DeepSeek-V4.1-Flash-1017-Distill-Qwen4-35B-A3B-Uncensored-GGUF/tree/main
- Modelo base (Qwen4-35B-A3B-Uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Model card del base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/blob/0b86787a3396095bc19ab2746ac58040ee53cc01/README.md
- llama.cpp release b13580: https://github.com/ggml-org/llama.cpp/releases/tag/b13580
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
