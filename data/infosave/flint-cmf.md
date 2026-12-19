# infosave/flint-cmf

## Resumen

Recursive Flint CMF es un paquete de inferencia cuantizado del modelo Recursive Flint, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por RecursiveSI y empaquetado por el usuario infosave para el runtime en Rust `cortiq`. El modelo base cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, y esta disenado especificamente para agentes de programacion (coding agents).

Este repositorio no contiene pesos en formato tradicional como safetensors o GGUF, sino ficheros CMF propietarios del ecosistema `cortiq`, lo que permite ejecutar el modelo sin Python ni frameworks de machine learning. La relevancia actual radica en que ofrece una via de despliegue ligera y de alto rendimiento (hasta 140 tokens por segundo en una RTX A5000) para un modelo MoE de gran tamano, con dos perfiles de cuantizacion (q2tp y q4tp) y soporte para Vulkan, WGPU y CUDA.

El modelo esta orientado a generacion de texto y codigo, con soporte de razonamiento mediante etiquetas think, y esta disponible bajo licencia Apache 2.0 en ingles y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion mixta deslizante/completa |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | No disponible (la model card recomienda presupuestos de salida de al menos 32.768 tokens, pero no especifica la ventana de contexto maxima) |
| Tipos de cuantizacion | q2tp (expertos enrutados gate_proj/up_proj en 2 bits) y q4tp (perfil de 4 bits) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propietario del runtime `cortiq`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 49 capas en total: 2 capas densas con FFN seguidas de 47 capas MoE, todas ellas con atencion. La atencion es mixta: 35 capas de atencion deslizante con ventana de 513 tokens (token actual mas 512 precedentes) y 14 capas de atencion completa. Las capas deslizantes usan RoPE, mientras que las 14 capas de atencion completa no aplican RoPE. Cada capa incorpora un sumidero de atencion aprendido por cabeza (`softmax_offset`).

La configuracion de cabezas es de 32 cabezas de consulta y 4 cabezas de clave/valor, con dimension de cabeza de 128 y QK RMSNorm por cabeza. El bloque MoE dispone de 256 expertos enrutados (la model card se corta antes de completar el detalle del enrutamiento, que se describe como sigmoide normalizado). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El paquete CMF preserva la configuracion original en lugar de aproximarla, y requiere `cortiq` 0.8.30 o superior (0.8.96 o superior para CUDA) para ejecutar el perfil completo de atencion y enrutamiento de Flint. Existe una utilidad `cortiq flint-hybrid` para crear experimentos hibridos Q2/Q4 alineados por capas, aunque no se publica ningun artefacto mixto en esta version.

## Capacidades

- Generacion de texto y codigo, con orientacion especifica a agentes de programacion.
- Razonamiento mediante etiquetas think (modo de pensamiento activable o desactivable con `--no-think`).
- Soporte de tool calling y flujos de agentes segun la model card del modelo original (no verificado en este runtime).
- Capacidades multilingues limitadas a ingles y ruso.
- Ejecucion sin Python ni frameworks de ML gracias al runtime en Rust `cortiq`.
- Decodificacion multi-paso codiciosa opcional (`CMF_MULTISTEP`) para mayor rendimiento, solo en modo greedy.
- Perfiles de cuantizacion q2tp (prioridad memoria/rendimiento) y q4tp (prioridad fidelidad).

## Casos de uso

- Agentes de programacion autonomos: el modelo esta disenado para tareas de codigo con razonamiento multi-paso y presupuestos de salida de hasta 32.768 tokens, adecuado para generar, revisar y refactorizar codigo en pipelines de desarrollo.
- Asistente de codigo integrado en IDE: con 140 tok/s en una RTX A5000 y lectura de prompts de 4096 tokens en 1,7 s, puede ofrecer autocompletado y explicaciones de codigo con baja latencia.
- Generacion de funciones y scripts en produccion: el perfil q4tp prioriza fidelidad, adecuado para generar codigo Python o Rust que se valide en CI/CD antes de fusionar.
- Despliegue en entornos con recursos limitados: el perfil q2tp (14,7 GB) permite ejecutar un MoE de 39,8B en GPUs de gama profesional con 24 GB de VRAM, sin necesidad de Python.
- Procesamiento de documentacion tecnica en ingles y ruso: el soporte bilingue permite resumir, traducir o explicar repositorios y documentacion en ambos idiomas.
- Experimentacion con cuantizacion hibrida: mediante `cortiq flint-hybrid` se pueden crear variantes Q2/Q4 alineadas por capas para estudiar el compromiso calidad/memoria en cargas concretas.
- Inferencia en Apple Silicon: el runtime soporta Metal via WGPU, permitiendo ejecutar el modelo en equipos Mac con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna puntuacion de perplejidad ni evaluacion amplia de tareas.

Los unicos datos de rendimiento medidos son:

| Metrica | Valor | Hardware |
|---|---|---|
| Velocidad de decodificacion (q2tp) | 140 tok/s | RTX A5000 con CUDA |
| Lectura de prompt de 4096 tokens | 1,7 s | RTX A5000 con CUDA |

## Requisitos de hardware

- VRAM estimada: el perfil q2tp ocupa 14,68 GB en disco y el q4tp 20,99 GB; la VRAM necesaria sera ligeramente superior por el estado de ejecucion y la cache KV.
- GPU recomendadas: RTX A5000 (medida oficialmente con CUDA), GPUs con 24 GB o mas para q4tp, GPUs con 16-24 GB para q2tp.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090 para el perfil q2tp; el q4tp requiere al menos 24 GB y margen adicional.
- Opciones de despliegue: runtime `cortiq` (Rust) con backend CUDA (0.8.96+), Vulkan o WGPU/Metal. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque el formato CMF es propietario.
- Latencia y throughput: 140 tok/s de decodificacion y 1,7 s para un prompt de 4096 tokens en RTX A5000 con CUDA y perfil q2tp.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria con otros MoE de ~40B parametros totales y pocos parametros activos, pero no hay datos objetivos para establecer una comparativa rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recursive Flint CMF | 39,8B | ~2,5B | No disponible | Apache 2.0 | Hugging Face (formato CMF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de texto, no un entorno general de ejecucion de herramientas; el uso de herramientas y razonamiento debe validarse en la aplicacion final.
- El perfil q2tp es deliberadamente de menor precision en los expertos enrutados y no garantiza calidad equivalente al q4tp; no se ha publicado evaluacion de calidad.
- Solo soporta ingles y ruso; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero el formato CMF y el runtime `cortiq` son especificos del ecosistema del autor, lo que limita la portabilidad.
- Requiere `cortiq` 0.8.30 o superior (0.8.96+ para CUDA); versiones anteriores no ejecutan correctamente el perfil de atencion y enrutamiento de Flint.
- `CMF_MULTISTEP` es una optimizacion solo para decodificacion greedy y no un modo de calidad; no debe forzarse con limites de memoria no documentados.
- La model card se encuentra truncada en la descripcion del bloque MoE, por lo que faltan detalles del enrutamiento y del numero de expertos compartidos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/flint-cmf
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Revision del modelo base: https://huggingface.co/RecursiveSI/flint/tree/2a247be0c0aec895ccb0ac7ca92229ec6df37288
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil de autor en Hugging Face: https://huggingface.co/infosave
