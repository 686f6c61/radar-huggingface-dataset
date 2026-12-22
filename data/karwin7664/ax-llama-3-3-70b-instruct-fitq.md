# karwin7664/AX-Llama-3.3-70B-Instruct-FITQ

## Resumen

AX-Llama-3.3-70B-Instruct-FITQ es una coleccion de pesos GGUF cuantizados de forma nativa para el runtime AmpereXceed-Dense (`axd`), derivados directamente de `unsloth/Llama-3.3-70B-Instruct`, que a su vez es una conversion del Llama-3.3-70B-Instruct de Meta. El modelo mantiene la arquitectura densa de 70B parametros del original y se distribuye en dos variantes de cuantizacion propietaria (FITQ_T3 y FITQ_T3P5/T4) junto con un drafter companion de Llama-3.2-1B-Instruct para decodificacion especulativa.

El problema que aborda es el despliegue de un modelo de 70B en GPUs de 24-32 GB (RTX 3090, V100 32GB) o en aceleradores de 48-80 GB con margen para el drafter, mediante cuantizacion agresiva por capas (FFN, atencion y cabeza de salida con precisiones distintas) y verificacion sin perdida de la decodificacion especulativa. Es relevante porque permite ejecutar un 70B Instruct en hardware consumer o de gama profesional antigua sin depender de frameworks genericos, a costa de requerir un runtime especifico (`axd`) y una licencia Llama 3.3 con restricciones.

El repositorio ocupa 62.1 GB e incluye checksums SHA256 de todos los artefactos. No hay informacion publicada sobre idiomas soportados, pipeline ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), con cuantizacion FITQ por modulos (FFN, atencion, head) |
| Parametros totales | 70B (heredados del modelo base; recuento del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `--ctx 16384` |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (atencion) + FITQ_T4 (head); variante FITQ_T3P5 + FITQ_T4; drafter en FITQ_T4 |
| Idiomas soportados | No disponibles oficialmente; la model card menciona generacion coherente en ingles y coreano |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (tres ficheros: 26.63 GiB, 30.61 GiB y 615 MiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Llama-3.3-70B-Instruct denso de Meta, sin reentrenamiento ni fine-tuning adicional por parte del autor del repositorio. La innovacion reside en el esquema FITQ (cuantizacion con precisiones diferenciadas por bloque): la variante `t3` aplica FITQ_T3 a las capas FFN, FITQ_T3P5 a la atencion y FITQ_T4 a la cabeza de salida, reduciendo el peso a 26.63 GiB; la variante `t3p5_t4` sube la precision del FFN a T3P5 y la atencion/head a T4, ocupando 30.61 GiB. El drafter companion es un Llama-3.2-1B-Instruct cuantizado en FITQ_T4 (615 MiB) que actua como modelo borrador para decodificacion especulativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO; esa informacion corresponde a la model card original de Llama 3.3, no incluida en este repositorio. La model card afirma que todos los artefactos han sido verificados en hardware GPU fisico con generacion coherente en ingles y coreano y verificacion sin perdida de la decodificacion especulativa, con checksums en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto en el modelo base Llama-3.3-70B-Instruct (razonamiento, codigo, matematicas, prosa).
- Decodificacion especulativa sin perdida mediante el drafter Llama-3.2-1B-Instruct incluido, con factores E[tau] reportados de 5.50 (codigo) y 3.36 (prosa).
- Soporte de tool calling y function calling heredado del modelo base Instruct (no documentado explicitamente en este repositorio).
- Capacidad multilingue limitada segun la model card a ingles y coreano verificados; el resto de idiomas no esta documentado.
- Ejecucion en GPUs Ampere y Volta (se cita V100 32GB y RTX 3090 24GB) mediante el runtime `axd`.
- Modo de cuantizacion hibrida en 3 vias para GPUs de 24 GB (RTX 3090), segun la tabla de ficheros.

## Casos de uso

- Inferencia de un 70B en GPU de 24 GB: la variante `fitq_t3` (26.63 GiB) permite cargar el modelo en una RTX 3090 mediante el modo hibrido en 3 vias documentado, algo inviable con pesos FP16/BF16.
- Servicio de generacion de codigo en un V100 32GB: la model card reporta 37.16 tok/s con el drafter activado sobre el prompt suite `sparkDash EN Code`, adecuado para autocompletado o generacion asistida en entornos con hardware Volta.
- Generacion de prosa tecnica en coreano o ingles: 21.46 tok/s verificados en `sparkDash-KO Prose` con E[tau]=3.36, util para resumenes o redaccion en esos dos idiomas.
- Despliegue con servidor HTTP compatible con endpoints: el comando `axd serve --model ... --drafter ... --ctx 16384 --port 8080` expone una API local que puede integrarse en pipelines internos.
- Evaluacion de decodificacion especulativa: el par 70B + 1B cuantizado sirve como banco de pruebas para medir aceleracion sin perdida en distintos prompts y temperaturas.
- Inferencia en A6000 48GB o A100 80GB: la variante `fitq_t3p5_t4` (30.61 GiB) permite cargar el modelo completo en VRAM junto con el drafter, evitando el modo hibrido y reduciendo latencia.
- Reproducibilidad de artefactos: los checksums SHA256 permiten verificar integridad en entornos de produccion antes de cargar los pesos.

## Benchmarks y rendimiento

La model card solo publica mediciones de throughput en hardware real (mejor de 3 ejecuciones, temperatura 0.0):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / notas |
|---|---|---|---|---|
| V100 32GB · FITQ_T3 + Llama-3.2-1B Companion | sparkDash EN Code | 0.0 | 37.16 | E[tau]=5.50, sin perdida |
| V100 32GB · FITQ_T3 + Llama-3.2-1B Companion | sparkDash-KO Prose | 0.0 | 21.46 | E[tau]=3.36, sin perdida |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26.63 GiB para `fitq_t3`, 30.61 GiB para `fitq_t3p5_t4` y 615 MiB adicionales para el drafter.
- GPU recomendadas segun la model card: V100 32GB (verificado), RTX 3090 24GB en modo hibrido en 3 vias, A6000 48GB y A100 80GB en VRAM completa.
- Cabe en GPU consumer: si, en RTX 3090 24GB mediante el modo hibrido en 3 vias documentado por el autor; no se documentan otras consumer.
- Opciones de despliegue: exclusivamente el runtime `axd` (AmpereXceed-Dense). No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 37.16 tok/s en codigo y 21.46 tok/s en prosa sobre V100 32GB con drafter activado; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-FITQ | 70B denso | No disponible (ejemplo con 16384) | GGUF FITQ | llama3.3 | Hugging Face, runtime `axd` |
| Llama-3.3-70B-Instruct (Meta) | 70B denso | 128K segun ficha oficial de Meta | safetensors, GGUF | llama3.3 | Hugging Face, amplio soporte |
| unsloth/Llama-3.3-70B-Instruct | 70B denso | 128K segun ficha oficial de Meta | safetensors, GGUF | llama3.3 | Hugging Face, llama.cpp/vLLM |
| Llama-3.1-70B-Instruct | 70B denso | 128K | safetensors, GGUF | llama3.1 | Hugging Face, amplio soporte |

La ventaja diferencial de esta ficha es el menor peso en disco (26.63 GiB frente a ~40 GiB de una cuantizacion Q4_K_M tipica de 70B) y el drafter incluido; la desventaja es la dependencia de un runtime propio y la ausencia de benchmarks estandar que permitan comparar calidad frente a cuantizaciones convencionales.

## Limitaciones y advertencias

- Dependencia de runtime: los pesos FITQ solo son consumibles por `axd`; no hay evidencia de que carguen en llama.cpp, vLLM u Ollama.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval ni perplejidad que cuantifiquen la degradacion introducida por FITQ_T3/T3P5 frente al modelo base en BF16.
- Idiomas no documentados oficialmente: solo se verifican ingles y coreano; el comportamiento en castellano u otros idiomas no esta contrastado.
- Licencia Llama 3.3: impone restricciones de uso comercial (politica de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia adicional) y obligaciones de atribucion.
- Recuento de parametros sin verificar: el repositorio no confirma el numero exacto de parametros de los ficheros cuantizados.
- Repositorio de autor unico sin likes ni validacion externa: 809 descargas y 0 likes en el momento de la consulta; no hay revision por pares ni informes independientes.
- Riesgo de alucinacion: inherente al modelo base Llama-3.3-70B-Instruct; no se han publicado evaluaciones especificas sobre los pesos cuantizados.
- El modo hibrido en 3 vias para RTX 3090 no detalla el impacto en latencia ni la memoria efectiva consumida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-FITQ
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Modelo base (unsloth): https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
