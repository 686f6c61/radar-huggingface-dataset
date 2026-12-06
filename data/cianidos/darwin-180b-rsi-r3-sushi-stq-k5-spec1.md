# Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K5-spec1

## Resumen

Darwin-180B-RSI-R3-Sushi-STQ-K5-spec1 es un pack de cuantizacion en formato Sushi del modelo Darwin-180B-RSI-R3, publicado por el usuario Cianidos. El modelo original pertenece a FINAL-Bench y se presenta como un modelo MoE de razonamiento con capacidades de vision-lenguaje y contexto largo. Este pack concreto no es un checkpoint nativo de Transformers, ni GGUF, ni ExLlamaV3: es un formato propietario de Sushi pensado para inferencia local en Apple Silicon, construido y medido sobre un Apple M5 Max con 128 GiB de memoria unificada.

La relevancia de esta ficha es acotada: se trata de una conversion de cuantizacion (no de un modelo nuevo) con cero descargas y cero likes en el momento de la consulta, orientada exclusivamente a un runtime especifico (Sushi 1.9.2) y a hardware Apple. El pack conserva los 512 expertos por capa, el trunk denso en 8 bits y una tabla n-gram BF16 de aproximadamente 102,4 GB que se lee desde SSD, lo que explica un tamano de repositorio de 186,3 GB.

El modelo base declara 95.463.456.659 parametros reales en safetensors, aunque el nombre comercial haga referencia a "180B". La longitud de contexto nativa es de 262.144 tokens y el pipeline es image-text-to-text, con soporte declarado de ingles, coreano, chino, japones y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con trunk denso y cabeza MTP; modelo base Darwin-180B-RSI-R3 |
| Parametros totales | 95.463.456.659 (segun safetensors del repo) |
| Parametros activos | no disponible (top-10 routing declarado, sin numero de parametros activos) |
| Longitud de contexto | 262.144 tokens (nativo, sin extension a 1M) |
| Tipos de cuantizacion | Expertos enrutados STQ K5 spec1 window 16; trunk denso 8-bit grupo 64 (GPTQ); tabla n-gram BF16; KV quant 8 en los comandos de ejemplo |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (etiquetada como "other" con license_name) |
| Formato de pesos | safetensors en formato Sushi (no GGUF, no EXL3, no Transformers nativo) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 48 capas de expertos enrutados, 512 expertos por capa y top-10 routing, segun los parametros de conversion descritos. Incluye un trunk denso, una cabeza MTP (multi-token prediction) nativa y pesos de vision. El pack no aplica poda de expertos ni fine-tuning adicional: es una cuantizacion directa de los pesos BF16 originales de la revision `31e434388ffcb0dcb7897fed33b3bc70302384e1`.

La conversion se realizo con Sushi 1.9.2 (git `de14c07`), cuantizador `ldlq-rotated`, `out_scales: svh` y encoder `sushi-encoder-1`. La calibracion uso una mezcla de prosa y codigo de 65.536 tokens, 16 expertos por lote, factorizacion Hessiana en float64 y `pin_pass 64`, con hash SHA-256 de calibracion `7f2a5b14...` identico al de los packs hermanos EXL3 y STQ de menor tasa. El proceso de conversion duro aproximadamente 3 horas y 19 minutos. La innovacion tecnica destacable es el codec STQ spec1 con ventana 16 sobre los expertos enrutados, combinado con una tabla n-gram BF16 residente en SSD que se recolecta mediante pread fragmentado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento (tag "reasoning" en el modelo base) y modo de prediccion multi-token mediante cabeza MTP.
- Vision-lenguaje: pipeline image-text-to-text con pesos de vision incluidos en el pack.
- Soporte multilingue declarado para ingles, coreano, chino, japones y otros idiomas.
- API compatible con OpenAI (`/v1`) y con Anthropic en el servidor Sushi.
- Interfaz web de chat y dashboard integrada en el runtime.
- Routing exacto de expertos con `--expert-pick-tolerance 0`, sin sustitucion lossy por expertos en cache.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de alta gama: el pack esta disenado y medido para un Mac con 128 GiB de memoria unificada, con aproximadamente 80 GiB residentes y la tabla n-gram en SSD. Es adecuado para desarrolladores que quieran ejecutar un MoE grande sin GPU dedicada.
- Analisis de documentos largos con vision: la ventana de 262.144 tokens y el pipeline image-text-to-text permiten procesar informes extensos con graficos o capturas en una sola pasada.
- Asistencia conversacional multilingue: el soporte de en, ko, zh y ja cubre escenarios de atencion al cliente en mercados asiaticos y angloparlantes.
- Prototipado de agentes con API compatible: el servidor Sushi expone endpoints estilo OpenAI y Anthropic, lo que facilita integrar el modelo en frameworks existentes sin adaptadores propios.
- Evaluacion de tecnicas de cuantizacion: al ser un pack STQ K5 con tabla n-gram y KLD medido, sirve para comparar codecs de expertos frente a los packs hermanos EXL3 y STQ de menor tasa.
- Experimentacion con decodificacion especulativa y MTP: la cabeza MTP nativa y la opcion `--no-drafter` permiten medir el impacto del multi-token prediction en latencia.
- Investigacion sobre routing de expertos: la conservacion de los 512 expertos por capa y el routing top-10 exacto permiten estudiar el comportamiento del MoE sin artefactos de poda.

## Benchmarks y rendimiento

La model card menciona una pantalla KLD con `sushi kld compare` y mediciones de throughput con el arnes de 8 ejecuciones de `sushi serve`, pero el texto proporcionado se interrumpe antes de incluir las cifras. Los unicos datos numericos disponibles son el NLL estricto medio del profesor (0,1660567) sobre cuatro prompts agrupados (dos de codigo y dos de prosa) de 64 tokens con top-k 10, y el tamano en disco por componente.

| Metrica | Valor |
|---|---|
| NLL estricto medio del profesor (BF16) | 0,1660567 |
| KLD medio del pack | no disponible (texto truncado) |
| Throughput medido | no disponible (texto truncado) |
| MMLU, HumanEval, GSM8K | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 80 GiB residentes para los pesos en un Mac de 128 GiB, mas espacio para KV y workspace. La tabla n-gram de 95,4 GiB permanece en SSD.
- GPU recomendadas: Apple M5 Max con 128 GiB de memoria unificada (hardware de referencia). Para Macs mas pequenos, el autor remite al pack hermano EXL3 `Darwin-180B-RSI-R3-Sushi-2.5bpw`, medido para 48 GiB.
- GPU consumer NVIDIA: no disponible; el pack es formato Sushi para Apple Silicon y no se declara compatible con CUDA.
- Opciones de despliegue: exclusivamente el runtime Sushi 1.9.2 mediante `sushi serve`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: descarga completa de aproximadamente 186,29 GB decimales (173,50 GiB), incluyendo los 33 fragmentos de la tabla n-gram.
- Latencia y throughput: no disponible (las cifras del arnes estan truncadas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-STQ-K5-spec1 | 95,46 B (MoE, 512 expertos/capa) | 262.144 | Sushi safetensors, 8-bit + STQ K5 | qwen-community-1.0 | 0 descargas, 0 likes |
| Darwin-180B-RSI-R3-Sushi-2.5bpw (pack hermano EXL3) | mismo modelo base | 262.144 | Sushi EXL3 2,5 bpw | qwen-community-1.0 | referenciado por el autor |
| FINAL-Bench/Darwin-180B-RSI-R3 (original BF16) | 95,46 B | 262.144 | safetensors BF16 | qwen-community-1.0 | modelo base |

No se dispone de datos de rendimiento comparativo entre estos packs en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo funciona con Sushi 1.9.2 (git `de14c07`); otras versiones no han sido probadas y el formato no es compatible con ecosistemas estandar.
- Requiere hardware Apple Silicon de gama alta; el autor solo lo ha medido en un M5 Max de 128 GiB.
- La tabla n-gram de 102,4 GB es parte obligatoria del modelo y se lee desde SSD, lo que introduce dependencia de almacenamiento rapido y latencia de acceso.
- Es una cuantizacion: la calidad puede diferir del BF16 original. Las cifras de KLD y throughput no estan completas en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada.
- La licencia qwen-community-1.0 impone condiciones de uso comercial que deben revisarse antes de produccion; la model card la etiqueta como "other".
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria independiente.
- El nombre "180B" no coincide con los 95,46 mil millones de parametros reales; conviene no usar la cifra comercial para planificacion de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-STQ-K5-spec1
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Revision del modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3/tree/31e434388ffcb0dcb7897fed33b3bc70302384e1
- Pack hermano EXL3: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Paper referenciado: arxiv:2605.14386
- Paper referenciado: arxiv:2609.20269
