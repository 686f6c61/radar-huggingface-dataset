# infosave/Bonsai-27Bcmf

## Resumen

Bonsai-27Bcmf es una cuantización en formato CMF (Cortiq Model Format) del modelo Bonsai-27B de prism-ml, un transformer híbrido de 27.000 millones de parámetros entrenado nativamente a 1 bit. El modelo combina 16 capas de atención completa con 48 capas GatedDeltaNet y emplea un vocabulario de 248.000 tokens. La conversión, realizada por el usuario infosave, aplica la codificación q1 de CMF (1,5 bits por peso, 6 bytes por cada 32 pesos), lo que reduce el modelo completo a un único archivo de 4,75 GB.

La relevancia de esta ficha radica en que, al haber sido entrenado el modelo base a 1 bit, la cuantización q1 es su representación nativa y no una pérdida posterior: según el autor, la generación es idéntica token a token a la del mismo modelo almacenado en q8. Esto permite ejecutar un modelo de 27B en un MacBook de 24 GB a 9-11 tok/s o en una RTX A5000 a 61 tok/s mediante un runtime en Rust (cortiq) que no requiere Python, PyTorch ni CUDA instalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas de atención completa + 48 capas GatedDeltaNet |
| Parametros totales | 27B (modelo base Bonsai-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona una prueba con prompt de 4096 tokens) |
| Tipos de cuantizacion | q1 (1,5 bits por peso, 6 bytes por 32 pesos); CMF también soporta q8, q4 y vbit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (Cortiq Model Format), archivo único de 4,75 GB con pesos, tokenizador y plantilla de chat |
| Vocabulario | 248.000 tokens |
| Modelo base | prism-ml/Bonsai-27B (relación: quantized) |
| Librería / runtime | cortiq (Rust) |

## Arquitectura y entrenamiento

El modelo base Bonsai-27B es un transformer híbrido con 16 capas de atención completa y 48 capas GatedDeltaNet, una arquitectura de atención lineal que reduce el coste computacional en secuencias largas. El vocabulario de 248.000 tokens indica un entrenamiento multilingüe amplio, aunque no se detallan los idiomas concretos. Lo más destacable es que el modelo fue entrenado nativamente a 1 bit (clase BitNet), lo que convierte la cuantización q1 en su representación nativa sin pérdida de calidad frente a q8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a CMF se realizó con `cortiq convert --model prism-ml/Bonsai-27B-unpacked --quant q1`, y el runtime CMF ofrece además una opción de atención O(1) (`--o1`) que convierte la atención en un operador de memoria constante sin reentrenamiento.

## Capacidades

- Generación de texto en modo chat (la plantilla de chat va incluida en el archivo CMF) y en modo completado crudo (`--raw`).
- Razonamiento y generación de código, heredados del modelo base Bonsai-27B.
- Ejecución local con memory-mapping: las páginas se cargan de forma perezosa y la RAM residente se aproxima al tamaño del archivo (4,75 GB).
- Servidor compatible con la API de OpenAI (`cortiq serve`): endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/models` y `/healthz`, con streaming.
- Aceleración por GPU: grafo Metal de token completo en Apple Silicon y backend CUDA en NVIDIA (también Vulkan).
- Sistema de "skills" de CMF: un archivo puede contener varios especialistas que comparten modelo base con autoenrutamiento.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en portátiles Apple Silicon: el archivo de 4,75 GB se mapea desde disco y se ejecuta a 9-11 tok/s en un M4 con 24 GB, lo que permite usar un modelo de 27B sin GPU dedicada ni servicios en la nube.
- Despliegue en estaciones de trabajo con GPU NVIDIA: en una RTX A5000 de 24 GB alcanza 61 tok/s en decodificación, adecuado para asistentes de código o generación de texto interactiva en local.
- Servidor local compatible con OpenAI: `cortiq serve` expone una API que los SDK existentes pueden consumir sin cambios, útil para prototipos y entornos de desarrollo aislados.
- Procesamiento de prompts largos: con 1027 tok/s de prefill para un prompt de 4096 tokens en CUDA, es viable resumir o analizar documentos extensos en local.
- Experimentación con modelos de 1 bit: investigadores que estudian cuantización extrema y arquitecturas BitNet pueden reproducir la conversión y comparar la salida q1 frente a q8, que según el autor es idéntica token a token.
- Aplicaciones de borde con requisitos de memoria estrictos: el formato mmap-first mantiene la RAM cerca del tamaño del archivo, lo que simplifica el despliegue en máquinas con 16-24 GB.
- Integración en pipelines Rust: al no requerir Python ni PyTorch, el runtime cortiq se puede incrustar en herramientas nativas con dependencias mínimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia:

| Escenario | Modo | Velocidad |
|---|---|---|
| Apple M4, 24 GB | Decode, Metal (`CMF_GPU=1`) | 9-11,4 tok/s |
| Apple M4, 24 GB | Decode, solo CPU | ~3,2 tok/s |
| RTX A5000, 24 GB | Decode, CUDA | 61,2-61,3 tok/s |
| RTX A5000, 24 GB | Prefill de 4096 tokens, CUDA | 1027 tok/s (primer token 4,0 s) |
| RTX A5000, 24 GB | Decode tras prompt de 4096 tokens | 57,9 tok/s |
| RTX A5000, 24 GB | Decode, Vulkan | 26,3-26,9 tok/s |
| RTX A5000, 24 GB | Prefill de 4096 tokens, Vulkan | 32 tok/s (primer token 128 s) |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ocupa 4,75 GB y, gracias al mmap, la memoria residente se aproxima al tamaño del archivo. El autor recomienda una máquina de 16-24 GB.
- GPU recomendadas: RTX A5000 de 24 GB (61 tok/s con CUDA); Apple Silicon M4 con 24 GB mediante Metal (9-11 tok/s).
- GPU de consumo: no se documenta el rendimiento en tarjetas como la RTX 4090, pero por el tamaño del archivo (4,75 GB) cabe holgadamente en cualquier GPU con 8 GB o más de VRAM.
- Despliegue: runtime cortiq (Rust) con binarios precompilados para macOS arm64/x86_64, Linux y Windows, o instalación con `cargo install cortiq-cli`. Backends disponibles: CPU, Metal, CUDA y Vulkan. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks anterior. La decodificación GPU es equivalente en distribución a la ruta CPU (difiere el orden de reducción).
- Móviles: este modelo no es adecuado para teléfonos; el autor remite a Bonsai-1.7Bcmf (334 MB) para ese caso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bonsai-27Bcmf (q1) | 27B | no disponible | CMF, 4,75 GB | Apache-2.0 | 1-bit nativo, runtime Rust, 61 tok/s en RTX A5000 |
| prism-ml/Bonsai-27B-unpacked | 27B | no disponible | safetensors (unpacked) | Apache-2.0 | Modelo base sin cuantizar; requiere más memoria y stack Python/PyTorch |
| infosave/Bonsai-1.7Bcmf | 1,7B | no disponible | CMF, 334 MB | no disponible en la información | Misma familia en formato CMF, orientado a móviles |
| BitNet b1.58 (clase de modelos) | variable | no disponible | no disponible | no disponible | Referencia conceptual de modelos entrenados a 1 bit; sin datos de comparación directa en la información disponible |

No se dispone de datos de benchmarks que permitan comparar la calidad de Bonsai-27Bcmf con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización q1 solo es válida para checkpoints entrenados a 1 bit: aplicada a un modelo convencional como cuantización posterior destruye la calidad. El conversor la expone únicamente como opción explícita.
- El servidor `cortiq serve` serializa las peticiones (una a la vez por modelo) y no tiene autenticación: es un servidor local-first, no una pasarela multi-tenant.
- No se han publicado benchmarks de calidad ni datos sobre sesgos, alucinaciones o idiomas soportados; la evaluación en producción requiere pruebas propias.
- La longitud máxima de contexto no está documentada; solo se conoce una prueba con 4096 tokens.
- El rendimiento en Vulkan es muy inferior al de CUDA (26 tok/s frente a 61 tok/s en decodificación, y prefill de 128 s frente a 4 s para 4096 tokens).
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia del modelo base y las condiciones de redistribución del formato CMF.
- El ecosistema es reducido: el runtime cortiq es un proyecto joven (versión mínima 0.3.6 para la CLI) y no hay integración con frameworks estándar como vLLM o transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Bonsai-27Bcmf
- Modelo base (unpacked): https://huggingface.co/prism-ml/Bonsai-27B-unpacked
- Repositorio CMF: https://github.com/infosave2007/cmf
- Guía de skills de CMF: https://github.com/infosave2007/cmf/blob/master/docs/SKILLS.md
- App móvil CMF (Flutter): https://github.com/infosave2007/cmfmobile
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases/latest
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Modelo Bonsai-1.7Bcmf: https://huggingface.co/infosave/Bonsai-1.7Bcmf
