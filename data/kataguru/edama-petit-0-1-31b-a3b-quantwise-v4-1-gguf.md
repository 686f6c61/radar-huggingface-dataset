# kataguru/edama-petit-0.1-31B-A3B-QuantWise-v4.1-GGUF

## Resumen

Kataguru `edama-petit-0.1-31B-A3B` QuantWise v4.1 es una familia de tres cuantizaciones GGUF (etiquetadas Good, Medium y Small) del modelo base `third-intelligence/edama-petit-0.1-31b-a3b`, un transformer MoE de arquitectura NemotronH con 31.224 millones de parametros totales y un subconjunto activo de aproximadamente 3B (A3B). Lo publica el usuario kataguru aplicando el pipeline QuantWise v4.1 (rotacion Hadamard de Paley H_2688, GPTQ con Hessians por experto y destilacion KL con escalado de bloque en fp16) directamente sobre los pesos BF16 oficiales, sin poda (0 % pruning).

El problema que aborda es la degradacion severa de calidad en cuantizaciones sub-4-bit de modelos MoE: segun la model card, sus variantes reducen la perplejidad en corpus no vistos entre 10,8x y 29,0x frente a una cuantizacion RTN estandar con imatrix, manteniendo compatibilidad total con `llama.cpp`, LM Studio y Ollama. Su relevancia ahora es que permite desplegar un MoE de 31B en GPU de consumo (una RTX 3060 de 12 GB para Small) con velocidades declaradas de 442-537 tok/s en una RTX 5090 y licencia Apache-2.0.

El modelo base esta orientado a conversacion y generacion, con el finlandes como idioma principal segun los tags y la model card. Los datos de benchmarks publicados son unicamente de perplejidad en tres dominios (finnish, ingles y codigo), no de benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NemotronH), 52 capas, 23 capas MoE con 128 expertos y activacion ReLU al cuadrado |
| Parametros totales | 31.224.242.496 |
| Parametros activos | no disponible (la etiqueta A3B del nombre sugiere ~3B activos, sin dato oficial en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en tres niveles: Good (16,7 GiB, IQ4_NL/IQ4_NL), Medium (12,9 GiB, Q2_0/IQ4_NL) y Small (8,8 GiB, Q2_0/Q2_0) |
| Idiomas soportados | no disponibles en metadatos; la model card menciona finlandes, ingles y codigo como dominios de evaluacion |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los pesos base son BF16 en el repositorio de third-intelligence) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura NemotronH en configuracion MoE: 52 capas totales, 23 de ellas con mezcla de expertos, 128 expertos por capa y activacion ReLU al cuadrado. La cuantizacion QuantWise v4.1 aplicada por kataguru introduce tres componentes: una rotacion Kronecker-Hadamard de Paley H_2688 (H_42 con matriz de Paley tensor H_64 de Sylvester) fusionada en las 23 capas MoE sin coste adicional en bytes; Hessians por experto de hasta 24.000 filas calculadas sobre 327.680 tokens de calibracion (CoT, codigo, finlandes e ingles protegidos contra fuga de evaluacion), con Ridge y GPTQ de bloques de 256 mediante Cholesky y un pulido de escala `d*`; y una destilacion KL extremo a extremo con escalado de bloque en fp16, 2 epochs, frente a los logits top-64 del profesor BF16.

No se ha publicado informacion detallada sobre los datos de preentrenamiento, el proceso de RLHF o DPO del modelo base, ni sobre innovaciones del entrenamiento original distintas de la arquitectura NemotronH. La model card no documenta ni decodificacion especulativa ni mecanismos de atencion lineal en esta variante.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Codigo: la model card reporta evaluacion en Python iterativo (`fib(n)`) y en corpus de codigo.
- Capacidades multilingues: finlandes e ingles documentados como dominios de evaluacion; el resto de idiomas no se especifica.
- Compatible con herramientas de inferencia locales (`llama.cpp`, LM Studio, Ollama) y con endpoints compatibles (tag `endpoints_compatible`).
- La model card menciona una prueba de resumen historico en ingles sin censura aparente en los tres niveles.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de codigo en local para desarrolladores con GPU de consumo: la variante Small (8,8 GiB) cabe en una GPU de 12 GB y mantiene una perplejidad en codigo de 4,30 frente a 89,61 de un RTN 2-bit estandar, lo que la hace viable para autocompletado y asistencia de codigo sin conectividad.
- Atencion conversacional en fines o contextos en finlandes: la reduccion de perplejidad en finlandes de 142,88 a 4,92 en Small permite usar el modelo como asistente en ese idioma donde las cuantizaciones habituales resultan inservibles.
- Despliegue en portatiles Apple Silicon de 16-24 GB: la model card indica que Small corre en un Mac de 16 GB y Medium en uno de 24 GB, abierto a prototipado de asistentes personales sin servidor externo.
- Pipelines de inferencia de alto rendimiento en servidor con una sola GPU: con 493-537 tok/s en una RTX 5090 en las variantes Medium y Small, el modelo puede atender workloads de generacion masiva en modo batched o script continuo.
- Evaluacion comparativa de tecnicas de cuantizacion sub-4-bit: los tres niveles publicados con perplejidades medidas en dominios no vistos sirven como referencia reproducible (los logs citan `llama-b13709`, `-ngl 99 -c 512 --chunks 16 -fa on`) para experimentar con el pipeline QuantWise en otros modelos.
- Indagacion sobre ruido de cuantizacion en MoE con expertos dispersos: el repositorio incluye SHA256SUMS, dos cifras de aceptacion por experto (99,80 %-100,00 %) y estadisticas de MSE por capa, utiles para investigacion sobre GPTQ y destilacion KL.
- Uso en sistemas hifen de GPU + RAM: Medium (12,9 GiB) puede repartirse entre una GPU de 8 GB y 16 GB de RAM, lo que permite entornos de desarrollo con hardware moderado.

## Benchmarks y rendimiento

Los unicos resultados publicados son perplejidades en tres dominios no vistos (finnish, ingles y codigo), medidos con `llama.cpp` sobre una RTX 5090 frente a una cuantizacion RTN estandar con imatrix:

| Nivel | imatrix RTN FI/EN/Code | QuantWise 4.1 FI/EN/Code | Reduccion de MSE de capa | Reduccion de KL de validacion |
|---|---|---|---|---|
| Good (16,7 GiB) | 6,1728 / 6,0986 / 4,9622 | 5,1722 / 5,2962 / 4,2735 | -42,59 % | -10,10 % |
| Medium (12,9 GiB) | 54,3102 / 39,6939 / 38,0246 | 5,0261 / 5,7337 / 4,1806 | -94,60 % | -14,10 % |
| Small (8,8 GiB) | 142,8849 / 83,6894 / 89,6103 | 4,9215 / 5,8682 / 4,2959 | -94,15 % | -19,53 % |

No hay resultados publicados en la informacion disponible de MMLU, HumanEval, GSM8K, MT-Bench ni de benchmarks similares. Velocidad de decodificacion declarada sobre una RTX 5090: 442-467 tok/s (Good), 493 tok/s (Medium) y 525-537 tok/s (Small).

## Requisitos de hardware

- Small (8,8 GiB): cabe completo en GPU de 12 GB (RTX 3060, RTX 4070, RTX 5070) o en un Mac de 16 GB; en modo hibrido, 6-8 GB de VRAM + 16 GB de RAM.
- Medium (12,9 GiB): requiere 16 GB de VRAM (RTX 5060 Ti, RTX 5070 Ti, RTX 4080) o un Mac de 24 GB; en modo hibrido, 8-12 GB de VRAM + 16 GB de RAM.
- Good (16,7 GiB): requiere 24 GB de VRAM (RTX 3090, RTX 4090, RTX 5090) o un Mac de 24-32 GB; en modo hibrido, 12-16 GB de VRAM + 16 GB de RAM.
- Despliegue mediante `llama.cpp` (referencia al build llama-b13709), LM Studio u Ollama; el repo indica compatibilidad con endpoints.
- En una GPU de datacenter (A100, H100) no hay datos publicados de rendimiento; las cifras citadas son con `-ngl 99` sobre una unica RTX 5090.
- Las cifras de tok/s y perplejidad corresponden a `-c 512 --chunks 16 -fa on`; no se documentan latencias ni throughput para contextos mayores.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre otros modelos MoE de tamano comparable (por ejemplo, variantes NemotronH de otras fuentes, Mixtral o Qwen MoE) que permitan una comparativa numerica con su perplejidad o benchmarks. La comparativa disponible es interna, contra una cuantizacion RTN estandar con imatrix del mismo modelo base:

| Modelo | Parametros | Contexto | Licencia | Distribucion | Perplejidad FI/EN/Code (referencia) |
|---|---|---|---|---|---|
| QuantWise 4.1 Good | 31,2B totales / A3B | no disponible | Apache-2.0 | GGUF | 5,17 / 5,30 / 4,27 |
| QuantWise 4.1 Medium | 31,2B totales / A3B | no disponible | Apache-2.0 | GGUF | 5,03 / 5,73 / 4,18 |
| QuantWise 4.1 Small | 31,2B totales / A3B | no disponible | Apache-2.0 | GGUF | 4,92 / 5,87 / 4,30 |
| RTN imatrix 2-bit | 31,2B totales / A3B | no disponible | Apache-2.0 | GGUF | 54,31-142,88 / 39,69-83,69 / 38,02-89,61 |

Nota: la anomalia de que Small obtenga la mejor perplejidad en finlandes frente a Good no se explica en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) publicados por el autor ni por terceros en la informacion disponible; la evaluacion se limita a perplejidad en tres dominios.
- La model card no documenta la composicion de los datos de entrenamiento del modelo base, sus sesgos ni su cobertura idiomatica fuera de finlandes, ingles y codigo.
- Los datos de calibracion incluyen tokens finlandeses e ingleses; el comportamiento en otros idiomas puede degradarse de forma no medida.
- Riesgo de alucinacion no evaluado; los resultados de perplejidad no miden fidelidad factual ni seguimiento de instrucciones.
- La cuantizacion Small y Medium usan Q2_0 en la ruta de bajada (DOWN), con perdidas potenciales en tareas sensibles a precision pese a la reduccion de perplejidad declarada.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro, sin usuarios de produccion ni validacion independiente documentada.
- La documentacion incluye afirmaciones sobre ausencia de censura en una prueba de resumen historico, sin metodologia reproducible publicada.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base `third-intelligence/edama-petit-0.1-31b-a3b` antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/edama-petit-0.1-31B-A3B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Paper Zenodo DOI: https://zenodo.org/record/25700661 (DOI 10.5281/zenodo.25700661)
- Repositorio de `llama.cpp` (citado en la model card): no disponible en los datos proporcionados
