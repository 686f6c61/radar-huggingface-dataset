# kataguru/Inkling-2-Mini-QuantWise-v4.1-GGUF

## Resumen

Inkling-2-Mini QuantWise v4.1 GGUF es una cuantización de precisión mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario kataguru. El modelo original es un MoE disperso con arquitectura de bucle (looped MoE): 24 capas físicas que se ejecutan en 48 pasadas lógicas por token, con 128 expertos por capa y un total de 26.070.385.152 parámetros. La versión cuantizada conserva íntegramente la capacidad multimodal (proyector de visión `mmproj`) y no aplica poda de expertos ni de bucles.

El problema que resuelve esta ficha es la compresión eficiente de un MoE con bucles, donde los errores de cuantización se acumulan entre iteraciones. El método QuantWise v4.1 combina captura de activaciones sobre las 48 pasadas, regularización bayesiana del Hessiano por capa y GPTQ con corrección de signo, lo que permite obtener archivos GGUF entre 9,53 y 13,13 GiB compatibles con `llama.cpp` sin modificaciones.

Es relevante porque demuestra que un modelo de 26B parámetros con visión y razonamiento puede ejecutarse en GPUs de consumo de 12–16 GB a velocidades de 125–148 tok/s, y en modo híbrido GPU+RAM en equipos de 6–8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (24 capas físicas, 48 pasadas lógicas, 128 expertos) |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa 32768) |
| Tipos de cuantizacion | GGUF QuantWise v4.1 en tres niveles: Good (13,13 GiB), Medium (10,82 GiB), Small (9,53 GiB); proyector de visión en BF16 (613 MiB) y Q8_0 (330 MiB) |
| Idiomas soportados | en, fi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de bucle: las capas L06 a L17 se ejecutan tres veces por token, de modo que 24 capas físicas producen 48 pasadas lógicas. Cada capa contiene 128 expertos. La cuantización QuantWise v4.1 se construye ejecutando el modelo original a través de las 48 pasadas lógicas y agrupando las tres visitas de bucle en bancos de activaciones unificados por capa.

Sobre esas activaciones se aplica un Hessiano con encogimiento bayesiano por capa (`H_eff = α H_exp + (1−α) H_layer`), que corrige la deficiencia de rango de cada experto (128 expertos × 2.304 columnas) acercándolo al Hessiano de capa completa (32k–49k tokens). Esto eleva la tasa de aceptación de expertos del 37 % al 99,5–99,87 %. El paso final es GPTQ con ridge unificado sobre la activación `Inkling2SoftcappedSwiGLU` (β_g=4,0, β_u=25,0), Cholesky con orden DOWN > UP y una corrección de signo de `llama.cpp#35179`, validada frente a una línea base RTN de 100 chunks de `llama-imatrix` sobre tokens de validación reservados.

No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas think en el modelo base).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de visión incluido.
- Reconocimiento óptico de caracteres (OCR) verificado en 297 ms con el proyector Q8_0.
- Soporte multilingüe con foco en inglés y finés.
- Ejecución de inferencia en `llama.cpp`, LM Studio y Ollama sin modificaciones del runtime.
- Compatibilidad con endpoints estándar de chat.
- Modo de razonamiento y decodificación con temperatura 0 verificada en pruebas de chat.

## Casos de uso

- Atención al cliente automatizada en inglés y finés: el modelo puede mantener conversaciones multi-turno con contexto amplio (el ejemplo de servidor usa 32.768 tokens), y el modo híbrido GPU+RAM permite desplegarlo en servidores con GPUs modestas.
- Procesamiento de documentos con OCR: el proyector de visión Q8_0 realiza OCR en 297 ms, adecuado para digitalizar formularios o facturas en pipelines locales sin servicio en la nube.
- Asistente de razonamiento local en estaciones de trabajo: con 12 GB de VRAM y el archivo Medium (10,82 GiB) se obtienen 143,6 tok/s, suficiente para agentes interactivos de un solo usuario.
- Generación de código asistida: el modelo reporta perplejidad de 2,5567 en el corpus de código con el nivel Good, lo que indica degradación mínima tras la cuantización y permite usarlo en autocompletado o revisión de código.
- Despliegue en Apple Silicon: los tres niveles caben en Macs de 16–24 GB de memoria unificada, útil para desarrollo y pruebas en portátiles.
- Evaluación de cuantizaciones en investigación: los datos de perplejidad FI/EN/Code y el MSE de reconstrucción de expertos permiten comparar métodos de cuantización sobre arquitecturas MoE con bucle.
- Chat multimodal en el borde: con el nivel Small (9,53 GiB) y modo híbrido 6–8 GB de VRAM + 16 GB de RAM se puede ejecutar un asistente con visión en equipos de gama media.

## Benchmarks y rendimiento

| Nivel | Tamano | Expertos aceptados | MSE X_va Δ | PPL FI (RTN → QW4.1) | PPL EN (RTN → QW4.1) | PPL Code (RTN → QW4.1) | Velocidad (1× RTX 5070 Ti) |
|---|---|---|---|---|---|---|---|
| Good | 13,13 GiB | 3.056/3.072 (99,5 %) | −28,7 % | 2,3339 → 2,2786 (−2,4 %) | 2,5014 → 2,4977 | 2,5871 → 2,5567 (−1,2 %) | 125,8 tok/s |
| Medium | 10,82 GiB | 3.068/3.072 (99,9 %) | −31,3 % | 2,3370 → 2,3306 | 2,4993 → 2,5194 | 2,5904 → 2,5734 | 143,6 tok/s |
| Small | 9,53 GiB | 3.067/3.072 (99,8 %) | −27,9 % | 2,4803 → 2,4643 | 2,6321 → 2,5916 (−1,5 %) | 2,6596 → 2,7002 | 148,3 tok/s |

Medición realizada con `llama-perplexity b13709`, 1× RTX 5070 Ti 16 GB, `-ngl 99 -c 512 -b 512 --chunks 4` sobre corpus no vistos de finés, inglés y código. La línea base RTN corresponde a GGUF de 100 chunks de `llama-imatrix` con idéntico tamaño y tipos de tensor.

## Requisitos de hardware

- VRAM para inferencia al 100 % en GPU: 16 GB para Good, 12 GB para Medium y 12 GB para Small (con contexto amplio).
- Modo híbrido GPU + RAM: 8–12 GB de VRAM + 16–24 GB de RAM para Good; 6–8 GB de VRAM + 16 GB de RAM para Medium y Small.
- GPUs recomendadas: RTX 5070 Ti 16 GB (verificada), cualquier GPU de 12–16 GB; funciona en GPUs de 6–8 GB en modo híbrido.
- Apple Silicon: Mac de 24 GB para Good, 16–24 GB para Medium, 16 GB para Small.
- Opciones de despliegue: `llama.cpp` (>= b13709), LM Studio (slider de offload de GPU), Ollama; separación de expertos a CPU con `-ot ".ffn_.*_exps.=CPU"`.
- Rendimiento verificado: 125,8 tok/s (Good), 143,6 tok/s (Medium), 148,3 tok/s (Small) en 1× RTX 5070 Ti con `-ngl 99`.
- Proyector de visión: 613 MiB en BF16 o 330 MiB en Q8_0, adicional a la VRAM del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini QuantWise v4.1 (esta ficha) | 26,4B (MoE con bucle) | no disponible | Apache-2.0 | GGUF | Tres niveles, visión incluida, 125–148 tok/s en 16 GB |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | no disponible | Apache-2.0 | original (no GGUF) | Modelo de referencia sin cuantizar |
| Alternativas de 26B con visión | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- La model card declara "zero political censorship" como característica; no se detallan sesgos específicos ni evaluaciones de seguridad.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K); solo perplejidad y MSE de reconstrucción.
- El idioma principal es inglés y finés; el soporte multilingüe no está cuantificado.
- La longitud de contexto máxima del modelo base no se indica en la información disponible; el ejemplo de servidor usa 32.768 tokens.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el modelo base puede tener condiciones adicionales no verificadas aquí.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La cuantización Medium muestra un empeoramiento leve en PPL EN (2,4993 → 2,5194) y Small en PPL Code (2,6596 → 2,7002), por lo que conviene elegir el nivel según la tarea.
- El método QuantWise v4.1 se describe en un preprint del propio autor; no hay revisión independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Inkling-2-Mini-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Preprint Zenodo (DOI): https://doi.org/10.5281/zenodo.25700661
- Registro Zenodo: https://zenodo.org/record/25700661
