# lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB

## Resumen

Qwen4-35B-A3B-COTW-MLX-24GB es una cuantizacion optimizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario lazzyfair bajo el sello "thecodeofthewest". Se trata de un build de 3 bits en formato MLX disenado especificamente para ejecutar el modelo base completo (que en BF16 requiere unos 114 GB de memoria) en Macs con Apple Silicon de 24 GB de RAM unificada. El repositorio ocupa 24,6 GB en disco, pero el autor reporta un uso de GPU de 13,8 GB en inferencia gracias a una tabla de lookup de 10,9 GB que se transmite desde el SSD mediante `F_NOCACHE`.

El modelo base es un MoE multimodal de Qwen con 35.037.607.040 parametros totales segun los safetensors del repo (el autor menciona "56,8B" y "35B-A3B" de forma inconsistente en la model card, lo que conviene tratar con cautela). Soporta entrada image-text-to-text, dispone de decodificacion especulativa integrada (MTP con K=3) y una ventana de contexto efectiva de aproximadamente 61K tokens segun las pruebas del autor.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni oficial, sino un empaquetado de inferencia local para hardware Apple muy concreto. Su interes tecnico esta en la estrategia de cuantizacion (mantener los routers MoE en BF16 y transmitir el resto desde disco) y en las cifras de rendimiento reportadas en un M4 Pro de 24 GB, no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE), con decodificacion especulativa MTP |
| Parametros totales | 35.037.607.040 (segun safetensors); la model card cita tambien "56,8B" |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | ~61K tokens (reportado por el autor) |
| Tipos de cuantizacion | 3 bits (MLX), routers MoE en BF16, tabla de lookup en SSD |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal (image-text-to-text). Esta build no reentrena ni modifica los pesos base: aplica una cuantizacion de 3 bits en MLX con una innovacion concreta, el esquema `B1_Hot64`, que mantiene aproximadamente 0,13 GB de controles de routing (routers MoE) a precision completa BF16 mientras cuantiza el resto. Segun el autor, esto reduce la deriva en razonamiento de cadena larga un 35% frente a una cuantizacion data-free del mismo tamano.

La estrategia de memoria combina pesos "calientes" en GPU con una tabla de lookup de 10,9 GB transmitida desde SSD mediante `F_NOCACHE`, evitando que la cache de ficheros de macOS consuma la RAM unificada. El runtime incluye decodificacion especulativa MTP con K=3 (3,09 tokens por paso, 69,7% de acierto del draft) y un servidor propio compatible con la API de OpenAI. No hay informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el proceso de alineacion (RLHF/DPO), ya que esta ficha solo cubre la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con recuperacion de contexto (el autor reporta 4/4 en pruebas de needle y multi-turno).
- Razonamiento paso a paso y matematicas (7/8 en un test de matemáticas con n=8 reportado por el autor).
- Recuperacion factual en pruebas cortas de trivia (24/24 en el conjunto "Trivia-24" del autor).
- Generacion de codigo en streaming (57,7 tok/s en Python segun el autor).
- Vision: entrada image-text-to-text con sidecar de vision de 1,0 GB.
- Decodificacion especulativa integrada (MTP K=3) para acelerar la generacion.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), con parametro `reasoning_effort` (low, etc.).
- Soporte de etiquetas think para modos de razonamiento (mencionado de forma implicita via `reasoning_effort`).
- Capacidades multilingues: solo ingles declarado (`en`).

## Casos de uso

- Desarrollo local en Mac de 24 GB: ejecutar un MoE multimodal de ~35B en un portatil Apple Silicon sin swap ni congelaciones, usando el servidor incluido en `http://127.0.0.1:8080/v1` y conectando clientes OpenAI-compatibles como Open WebUI, Cline o Cursor.
- Asistente de codigo en el editor: el modelo genera codigo en streaming a 40-57 tok/s y puede integrarse en Cursor o Cline apuntando a la API local, con contexto de hasta ~61K tokens para ficheros y repositorios medianos.
- Analisis de imagenes y documentos: al ser image-text-to-text, permite describir capturas, diagramas o UI y combinarlo con texto en la misma conversacion, util para prototipado offline.
- Procesamiento de prompts largos: el autor reporta prefill de 12.515 tokens en 25,36 s (493,6 tok/s), adecuado para resumir documentos extensos o hacer RAG local sin salir del equipo.
- Experimentacion con cuantizacion e inferencia MoE: util como banco de pruebas para estudiar el impacto de mantener routers en BF16 y del streaming de pesos desde SSD en la fidelidad del modelo.
- Uso offline y privacidad: al ejecutarse enteramente en local, encaja en escenarios donde no se puede enviar datos a la nube (sanidad, legal, datos personales), siempre que se asuma la perdida de fidelidad de la cuantizacion de 3 bits.
- Educacion e investigacion: permite a estudiantes e investigadores probar un MoE multimodal grande en hardware consumer sin acceso a datacenter.

## Benchmarks y rendimiento

Datos reportados por el autor (no verificados de forma independiente):

| Check | Quant data-free (C1) | BF16 original | B1_Hot64 (esta build) |
|---|---:|---:|---:|
| Error primer token (KL) | 1,0232 | 0,0000 | 0,6766 (34% mas cercano) |
| Deriva en razonamiento 500 tokens (KL) | 0,1149 | 0,0000 | 0,0747 (35% mas cercano) |
| Trivia-24 | 23/24 | 23/24 | 24/24 |
| Matematicas paso a paso (n=8) | 7/8 | 7/8 | 7/8 |
| Needle 4.749 tokens / multi-turno | PASS · 4/4 | PASS · 4/4 | PASS · 4/4 |

Rendimiento en M4 Pro de 24 GB (273 GB/s):

| Metrica | Antes | Esta build |
|---|---:|---:|
| RAM Metal activa | 14,7-14,8 GB | 13,8-14,5 GB |
| Pico Metal (prompt 12,5K) | 16,66 GB | 15,78 GB |
| Prefill 12.515 tokens | 43,17 s (289,9 tok/s) | 25,36 s (493,6 tok/s) |
| Generacion de codigo (SSE) | no disponible | 57,7 tok/s |

El autor indica explicitamente que suites como SWE-bench o AIME no se han ejecutado. No hay resultados de MMLU, HumanEval ni GSM8K publicados.

## Requisitos de hardware

- RAM unificada: minimo 24 GB en Apple Silicon (el autor probo en M4 Pro de 24 GB).
- VRAM efectiva: 13,8-14,5 GB de GPU Metal, bajo el limite wired de 17,16 GB de macOS.
- Disco: 24,6 GB de repositorio; se recomienda SSD rapido por el streaming de la tabla de lookup de 10,9 GB.
- GPU: exclusivamente Apple Silicon (M1/M2/M3/M4). No soporta CUDA ni ROCm de forma nativa.
- No cabe en GPU consumer NVIDIA de 24 GB (RTX 4090) con este formato; requeriria otras builds (p. ej. GGUF 2-bit).
- Despliegue: el `./run.sh` incluido (servidor propio compatible con OpenAI). El autor advierte de que LM Studio, Ollama o `mlx_lm.server` estandar no manejan los pesos MoE split ni el streaming `F_NOCACHE`.
- Latencia: prefill ~493,6 tok/s en prompt largo; generacion 40-57,7 tok/s segun el autor.
- Consumo en reposo: el autor reporta que baja a 0,25 GB cuando no se usa.

## Comparativa con modelos similares

| Version | Tamano descarga / memoria | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|
| Full BF16 oficial (Qwen/Qwen4-35B-A3B) | 113,7 GB RAM | Datacenter o Mac de 128 GB+ | apache-2.0 | Referencia sin comprimir |
| MLX 4-bit (p. ej. Unsloth) | 35,5 GB repo | Macs de 36 GB+ | apache-2.0 | Mayor precision, no cabe en 24 GB |
| GGUF 2-bit (p. ej. Unsloth UD-IQ2_XS) | 13,0 GB nucleo + 11,5 GB tabla + 2,9 GB sidecars | Multiplataforma / llama.cpp | apache-2.0 | No nativo MLX, sidecars mas grandes |
| Esta build (COTW MLX) | 13,8 GB GPU RAM / 24,6 GB disco | Macs Apple Silicon de 24 GB | apache-2.0 | MLX nativo, sidecars compactos de 1,0 GB |

El autor no ha ejecutado comparativas de calidad head-to-head contra las builds de Unsloth, por lo que la comparacion se limita a tamano, formato y hardware.

## Limitaciones y advertencias

- Cuantizacion agresiva de 3 bits: aunque el autor reporta fidelidad cercana al BF16, una compresion del 88% en RAM implica perdida de precision no cuantificada en tareas largas o complejas.
- Inconsistencia en parametros: la model card mezcla "35B", "56,8B" y "A3B"; los safetensors indican 35.037.607.040, pero conviene verificar antes de usar en produccion.
- Solo ingles declarado (`en`): no hay soporte multilingue confirmado, incluido el castellano.
- Benchmarks no verificados: todas las cifras provienen del autor y no han sido replicadas de forma independiente; SWE-bench, AIME, MMLU y HumanEval no se han ejecutado.
- Dependencia de hardware Apple: no funciona en NVIDIA, AMD ni CPU convencional; el runtime propio es necesario (no vale Ollama ni LM Studio estandar).
- Dependencia de SSD: el streaming de la tabla de lookup exige un SSD rapido; discos lentos degradaran el rendimiento.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion; el autor reporta 24/24 en trivia pero no hay evaluacion de calibracion.
- Licencia apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen4-35B-A3B; verificar terminos del autor original.
- Proyecto de autor individual con 316 descargas y 1 like: baja madurez, sin garantias de mantenimiento ni soporte.
- No apto para produccion critica sin validacion propia de calidad y estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Overview (Dispatch 01): https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Informe tecnico (Dispatch 02): https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Historia del proyecto (Dispatch 03): https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Logs de evaluacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/tree/main/evals
- Sitio del autor: https://thecodeofthewest.us
- Instagram del autor: https://www.instagram.com/thecodeofthewest
