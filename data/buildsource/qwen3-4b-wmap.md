# buildsource/Qwen3-4B-WMap

## Resumen

Qwen3-4B-WMap es un reempaquetado sin pérdida de los pesos originales de Qwen/Qwen3-4B en el formato `.wmap` (códec WXE1), desarrollado por el usuario buildsource. No se trata de un modelo nuevo ni de un fine-tuning: los valores de los pesos son idénticos bit a bit a los del modelo base de Alibaba Cloud / Qwen Team, y el repositorio solo cambia la codificación en disco y en VRAM mediante empaquetado de exponentes. La propuesta es reducir el tamaño en disco y el consumo de memoria sin cuantización con pérdida, manteniendo la fidelidad numérica exacta.

El interés práctico está en la eficiencia: según las mediciones del autor en una RTX 4070 de 12 GiB, el formato reduce el tamaño en disco un 29,53 % (de 7,51 GiB a 5,29 GiB) y la VRAM residente un 28,8 %, además de acelerar la decodificación frente a BF16 nativo con PyTorch/cuBLAS gracias a kernels fusionados en Rust y CUDA. El modelo base Qwen3-4B es un transformer denso de 4B parámetros con soporte multilingüe (inglés, portugués y chino) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 4096 tokens en el ejemplo de servicio (`--max-seq 4096`); la del modelo base Qwen3-4B no se detalla en la informacion disponible |
| Tipos de cuantizacion | BF16 sin pérdida (codec WXE1, empaquetado de exponentes); no es cuantizacion con pérdida |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.wmap` (WXE1); restaurable a `.safetensors` con `wmap restore` |

## Arquitectura y entrenamiento

El repositorio no introduce cambios en la arquitectura ni en el entrenamiento: hereda íntegramente el transformer denso de Qwen/Qwen3-4B, con 4B parámetros y pesos en BF16. La innovación es exclusivamente de formato y runtime: el códec WXE1 empaqueta los exponentes de los valores BF16 para reducir el espacio ocupado, y el runtime `wmap` (escrito en Rust con kernels CUDA fusionados) ejecuta la inferencia directamente sobre ese formato sin pasar por Python ni por PyTorch.

La fidelidad numérica es el punto central: el autor reporta 0 diferencias de bit en 774.192 llamadas fusionadas y una restauración 100 % idéntica en SHA-256 frente al `.safetensors` original. Además, el runtime incorpora decodificación especulativa configurable (`--spec-k`), con la que reporta hasta 97,47 tok/s en decodificación de código con `spec-k=7` frente a 40,73 tok/s en BF16 PyTorch, con 160/160 IDs exactos.

## Capacidades

- Generación de texto en inglés, portugués y chino, heredada del modelo base Qwen3-4B.
- Razonamiento y matemáticas propias de la familia Qwen3 (el modelo base incluye modo de pensamiento con etiquetas think, aunque la model card del reempaquetado no lo detalla).
- Generación de código: el autor mide explícitamente decodificación de código Rust con resultados exactos.
- Servicio compatible con API de Ollama y API estilo OpenAI mediante `wmap serve`, con chat web incluido.
- Decodificación especulativa configurable (`spec-k`) para acelerar la generación.
- Verificación de integridad bit a bit (`wmap verify`) y restauración exacta a safetensors (`wmap restore`).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo con VRAM ajustada: en una RTX 4070 de 12 GiB el modelo ocupa 5,33 GiB residentes con `L=512`, dejando margen para contextos de 2048 tokens donde BF16 nativo agota la memoria (OOM).
- Servicio local de chat y generación de texto: `wmap serve` expone APIs compatibles con Ollama y OpenAI en el puerto 11434, lo que permite integrarlo en clientes y herramientas existentes sin runtime Python.
- Generación de código asistida en estación de trabajo: con decodificación especulativa (`spec-k=7`) alcanza 97,47 tok/s con salidas idénticas a la referencia, adecuado para autocompletado y generación de código interactiva.
- Distribución de pesos con menor huella de disco: el formato reduce el repositorio de 7,51 GiB a 5,29 GiB sin pérdida, útil para cachés locales, imágenes de contenedor o transferencias entre máquinas.
- Pipelines de verificación de integridad de modelos: `wmap verify` y `wmap restore` permiten comprobar SHA-256 y recuperar el safetensors original bit a bit, útil en auditorías de cadena de suministro de modelos.
- Prototipado multilingüe en inglés, portugués y chino: el modelo base cubre los tres idiomas y el runtime elimina la dependencia de PyTorch, simplificando entornos reproducibles.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4070 de 12 GiB:

| Metrica | BF16 original (safetensors) | WMap `.wmap` |
|---|---:|---:|
| Tamano en disco | 7,51 GiB | 5,29 GiB (-29,53 %) |
| VRAM residente (`L=512`) | ~7,67 GiB | 5,33 GiB (-28,8 %) |
| Decodificacion (`L=512`, greedy) | 40,73 tok/s (PyTorch) | 63,11 tok/s (+55,0 %) |
| Decodificacion (`L=2048`, `spec-k=0`) | OOM en BF16 | 60,34 tok/s (3,23 GiB VRAM libres) |
| Decodificacion (codigo Rust, `spec-k=7`) | 40,73 tok/s | 97,47 tok/s (2,39x, 160/160 IDs exactos) |
| Fidelidad numerica | Referencia | 0 diferencias de bit en 774.192 llamadas fusionadas |
| Restauracion bit-exacta | — | 100 % SHA-256 identico al `.safetensors` |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden eficiencia y fidelidad del formato, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: 5,33 GiB residentes con `L=512` según el autor; con `L=2048` y `spec-k=0` reporta 3,23 GiB libres sobre una GPU de 12 GiB.
- GPU recomendadas: RTX 4070 de 12 GiB es la plataforma medida; cualquier GPU NVIDIA con CUDA y al menos 8 GiB de VRAM debería poder ejecutar el modelo, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GiB como la RTX 4070; en BF16 nativo el mismo modelo agota la memoria a `L=2048`.
- Opciones de despliegue: runtime `wmap` (Rust + CUDA) con `wmap serve`, que expone APIs compatibles con Ollama y OpenAI; no se documenta soporte para vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 63,11 tok/s en decodificación greedy a `L=512`, 60,34 tok/s a `L=2048` y hasta 97,47 tok/s con `spec-k=7` en código Rust, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-WMap | 4B | Hasta 4096 en el ejemplo de servicio | `.wmap` (WXE1) | Apache-2.0 | Reempaquetado sin pérdida con runtime Rust/CUDA |
| Qwen/Qwen3-4B | 4B | No detallado en la informacion disponible | safetensors BF16 | Apache-2.0 | Modelo base original; 7,51 GiB en disco |
| Otras variantes de Qwen3-4B | 4B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La única comparación con datos medidos es frente al propio Qwen3-4B en BF16: mismos pesos, menor huella y mayor velocidad de decodificación en el runtime `wmap`.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validación externa publicada.
- Las mediciones de rendimiento proceden únicamente del autor y de una sola GPU (RTX 4070); no hay replicaciones independientes.
- El runtime `wmap` es específico del proyecto: no se documenta compatibilidad con vLLM, llama.cpp, Ollama nativo ni TGI, lo que limita la integración en infraestructuras existentes.
- Al ser una recodificación exacta del modelo base, hereda todos los sesgos y riesgos de alucinación de Qwen3-4B; no hay evaluación de calidad publicada en este repositorio.
- La longitud de contexto efectiva del modelo base no se detalla en la información disponible; el ejemplo de servicio limita `--max-seq` a 4096.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribución a Alibaba Cloud / Qwen Team incluida en el fichero LICENSE.
- El formato `.wmap` es propietario del proyecto; sin el binario `wmap` no se pueden cargar los pesos, aunque `wmap restore` permite recuperar el safetensors original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/buildsource/Qwen3-4B-WMap
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
