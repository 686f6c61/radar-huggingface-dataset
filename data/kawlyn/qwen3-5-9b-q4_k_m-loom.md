# Kawlyn/qwen3.5-9b-q4_k_m-loom

## Resumen
`Kawlyn/qwen3.5-9b-q4_k_m-loom` es un empaquetado de cuantizacion GGUF `Q4_K_M` (5,68 GB) del modelo base `Qwen/Qwen3.5-9B`, preparado por el autor Kawlyn como bundle de inferencia para el runtime HRX Loom `v0.3.0`. Resuelve un problema muy concreto: desplegar un modelo de 9B en GPU AMD de gama de consumo (arquitecturas RDNA4 y RDNA3) con un backend que explota kernels nativos para `gfx1200` y perfiles de memoria acotados. A diferencia de una cuantizacion generica, el bundle incluye presets verificados (`chat` con contexto de 16K y `rows=4`, y `chat-8gb` con contexto de 8K y `rows=1`) que permiten ajustar el consumo de VRAM a equipos con 8 GB.

El modelo destaca por su arquitectura hibrida de 9B basada en Gated DeltaNet, que combina capas de estado recurrente con componentes de atencion, y por su licencia Apache-2.0, que facilita su uso comercial. El repositorio ocupa 5,7 GB, cuenta con 8.953.803.264 parametros registrados en los metadatos del Hub y declara compatibilidad con endpoints. A la fecha de creacion (27 de diciembre de 2026) el repositorio registraba 0 descargas y 0 likes, por lo que su adopcion todavia es incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet (transformer con capas de estado recurrente Gated DeltaNet) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 16K en el preset `chat`; 8K en el preset `chat-8gb` |
| Tipos de cuantizacion | GGUF `Q4_K_M` (calibrada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF empaquetado como bundle HRX Loom (`hrx-loom`) |

## Arquitectura y entrenamiento
El modelo base es `Qwen/Qwen3.5-9B`, una arquitectura hibrida de 9B basada en Gated DeltaNet. Este tipo de arquitectura combina mecanismos de estado recurrente (DeltaNet con compuertas) con bloques de atencion clasicos, lo que reduce el coste por token en contextos largos frente a un transformer puro. El bundle no altera la arquitectura original: aplica una cuantizacion `Q4_K_M` calibrada con imatrix y la empaqueta para el runtime HRX Loom `v0.3.0`, con kernels especificos para AMD RDNA4 (`gfx1200`) y RDNA3 y compatibilidad con el cliente Lemonade.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base aplico RLHF, DPO o algun otro ajuste de alineamiento. La model card tampoco documenta detalles del proceso de cuantizacion mas alla del tipo (`Q4_K_M`), el uso de imatrix y el tamano resultante de 5,68 GB.

## Capacidades
- Generacion de texto conversacional multi-turno, con soporte de contexto de 16K en el preset `chat`.
- Razonamiento y codigo: el autor reporta 55,6 tok/s en tareas de codigo sobre RX 9060 XT y 18/18 en una prueba de usabilidad que incluye 8/8 en JSON y tool calling.
- Tool calling y function calling: el bundle reporta 8/8 en las pruebas de JSON/Tools.
- Recuperacion de informacion en contexto largo: 6/6 en la prueba NIAH (Needle In A Haystack) con el preset de 16K.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el cliente Lemonade.
- Capacidades multilingues: no disponible (el repositorio no declara el conjunto de idiomas).
- Capacidades especiales como vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el preset `chat` ofrece 16K tokens de contexto, suficientes para mantener conversaciones multi-turno con historial e informacion de cuenta, y el soporte de tool calling permite consultar APIs internas.
- Asistencia de programacion en local: con 55,6 tok/s en generacion de codigo sobre RX 9060 XT, el modelo es util como asistente de autocompletado y explicacion de codigo en estaciones de trabajo AMD sin GPU NVIDIA.
- Agentes con function calling sobre GPU de consumo: las pruebas 8/8 en JSON/Tools indican fiabilidad en la generacion de llamadas estructuradas, adecuada para pipelines de agentes con varios pasos.
- Despliegue en equipos con 8 GB de VRAM: el preset `chat-8gb` (8K de contexto, `rows=1`) reduce el consumo de memoria para que el modelo quepa en tarjetas como la RX 9060 XT de 8 GB.
- Procesamiento de documentos medios con contexto largo: el rendimiento de 3.146 tok/s en prefill de 1K y el 6/6 en NIAH permiten resumir y responder preguntas sobre contratos, manuales o informes de hasta 16K tokens.
- Inferencia de bajo consumo energetico: 0,40 tok/s/W medido en la RX 9060 XT, relevante para despliegues en edge o en estaciones con presupuesto termico limitado.
- Integracion via Lemonade: el comando `lemonade pull Kawlyn/qwen3.5-9b-q4_k_m-loom` permite incorporar el modelo a flujos locales gestionados por Lemonade con endpoints compatibles.

## Benchmarks y rendimiento

| Metrica | RX 9060 XT (8 GB, `@rdna4`) |
|---|---|
| Generacion de codigo | 55,6 tok/s |
| Eficiencia energetica | 0,40 tok/s/W |
| Prefill (1K) | 3.146 tok/s |
| Usabilidad (total) | 18/18 |
| JSON / Tools | 8/8 |
| NIAH (preset 16K) | 6/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a las mediciones del autor en la RX 9060 XT con el preset `chat`.

## Requisitos de hardware
- VRAM estimada: el fichero `Q4_K_M` ocupa 5,68 GB, por lo que se necesita aproximadamente 6-7 GB de VRAM libres con el preset `chat-8gb` (8K de contexto, `rows=1`) y algo mas con el preset `chat` (16K, `rows=4`).
- GPU recomendadas: AMD Radeon RX 9060 XT (8 GB, `gfx1200`, RDNA4), verificada por el autor; el bundle declara soporte para RDNA4 y RDNA3.
- GPU de consumo: si, cabe en tarjetas AMD con 8 GB o mas de VRAM mediante el preset `chat-8gb`. No se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: runtime HRX Loom `v0.3.0` (`loom-serve`) y el cliente Lemonade (`lemonade pull`). No se documenta soporte para vLLM, llama.cpp, llama-server, Ollama ni TGI.
- Latencia y throughput: 55,6 tok/s de generacion y 3.146 tok/s de prefill a 1K en la RX 9060 XT, con un consumo de 0,40 tok/s/W.
- Backend y kernels: el bundle esta compilado especificamente para AMD (`@rdna4`, `@rdna3`), por lo que no se garantiza su funcionamiento en otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kawlyn/qwen3.5-9b-q4_k_m-loom` | 9B | 16K (`chat`) / 8K (`chat-8gb`) | GGUF Q4_K_M en bundle HRX Loom | Apache-2.0 | Hub de Hugging Face, runtime HRX Loom y Lemonade |
| `Qwen/Qwen3.5-9B` (modelo base) | 9B | no disponible en esta busqueda | pesos originales del modelo base | Apache-2.0 | Hub de Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-9B | 9B | depende del empaquetado | GGUF | Apache-2.0 | no disponible en esta busqueda |

La comparativa detallada frente a otras cuantizaciones o modelos de 9B equivalentes no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato empaquetado y los kernels optimizados para AMD RDNA, con una perdida de precision derivada de la cuantizacion `Q4_K_M`.

## Limitaciones y advertencias
- La cuantizacion `Q4_K_M` introduce perdida de precision frente a los pesos originales; el impacto no esta cuantificado con benchmarks estandar.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni resultados en benchmarks de verdad factual.
- Idiomas: el repositorio no declara los idiomas soportados, por lo que la cobertura multilingue no puede verificarse.
- Compatibilidad de hardware: el bundle esta compilado exclusivamente para AMD RDNA4 y RDNA3; no se documenta soporte para GPU NVIDIA, CPU ni backends como llama.cpp, vLLM o Ollama.
- Dependencia de runtime: requiere HRX Loom `v0.3.0` o el cliente Lemonade; fuera de ese ecosistema el bundle no es directamente utilizable.
- Contexto limitado a 16K en el preset `chat` y a 8K en el preset `chat-8gb`, inferior a ventanas de 32K o 128K disponibles en modelos equivalentes.
- Licencia Apache-2.0 permite uso comercial, pero el color, los kernels y los binarios de HRX Loom pueden tener terminos propios no detallados en la informacion proporcionada.
- Metricas de rendimiento: los datos publicados (55,6 tok/s, 18/18 en usabilidad) provienen de un unico entorno medido por el autor y no han sido reproducidos de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-q4_k_m-loom
- Dashboard de benchmarks del autor: https://kawlyn.github.io/rx9070xt-loom-models/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
