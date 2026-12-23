# JohnUser/glimmer-solo-lora-gguf

## Resumen

`glimmer-solo-lora-gguf` es una conversión a GGUF de un adaptador LoRA SoloSpec creado originalmente por OneIron para el modelo base `meta-models/Muse-Glimmer-1.5-30B`. El adaptador no es un modelo generativo completo: su función es actuar como *drafter* en decodificación especulativa dentro de `llama.cpp`, haciendo que el propio modelo objetivo (el de 30B) proponga tokens candidatos que luego verifica en la misma pasada, sin necesidad de cargar un modelo borrador independiente.

El repositorio lo publica el usuario JohnUser y está marcado por el autor original como duplicado de la conversión de primera parte `oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF`. La contribución técnica principal es el ahorro de memoria: el adaptador ocupa unos 224 MiB en FP16 frente a los aproximadamente 2.822 MiB que requeriría un modelo borrador Q8, lo que supone unos 2,6 GiB menos de VRAM.

Es relevante ahora porque permite acelerar la inferencia local y en servidor de un modelo de 30B sin añadir un segundo modelo a memoria, a costa de depender de una rama experimental de `llama.cpp` (PR #35316) todavía no fusionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo `muse-glimmer` (adaptador de decodificación especulativa, no modelo base) |
| Parámetros totales | No disponible (el recuento de parámetros del repo está sin verificar; el adaptador tiene 416 factores LoRA) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base `Muse-Glimmer-1.5-30B`, no especificada) |
| Tipos de cuantización | FP16 para los factores LoRA (adaptador); el modelo objetivo usa GGUF Q8_0 en los ejemplos de uso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`solo.gguf`, 235.171.680 bytes) y safetensors en el upstream (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El elemento publicado es un adaptador LoRA con rango 64 y alpha 128 aplicado a los módulos `self_attn.{q,k,v,o}_proj` del modelo base `Muse-Glimmer-1.5-30B`. Como adaptador, se apoya en la arquitectura transformer del modelo objetivo `muse-glimmer`; el repo no detalla la arquitectura interna del modelo base. El LoRA se entrenó contra la variante cuantizada INT4 del modelo base (`meta-models/Muse-Glimmer-1.5-30B-INT4`).

La técnica SoloSpec, descrita en el whitepaper de NVIDIA Labs referenciado, convierte al propio modelo objetivo en su borrador: el LoRA propone tokens candidatos y el modelo objetivo los verifica en la misma pasada. El archivo `solo.gguf` contiene 416 factores LoRA en FP16, con el orden Q/K verificado durante la conversión respecto al `adapter_model.safetensors` original (sha256 `5649a39f4abaa7f1f8c0b3e02d432c12f2d9bc432f60c07ff9568bd906299b6f`). No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del adaptador.

## Capacidades

- Decodificación especulativa: actúa como *drafter* interno para el modelo objetivo `Muse-Glimmer-1.5-30B`, acelerando la generación sin un modelo borrador separado.
- Funcionamiento *draft-only*: se carga con `--spec-solospec-adapter`, no con `--lora`, y no debe combinarse con otros adaptadores del modelo objetivo.
- Dos modos de ejecución: `one-pass` (por defecto) y `two-pass`, con requisitos de filas por microbatch de `3·depth + 2` y `depth + 1` respectivamente.
- Profundidad de borrador configurable mediante `--spec-draft-n-max`; profundidad 5 fue la mejor en las pruebas del PR.
- Restricción de un único slot en paralelo (`-np 1`) y verificación independiente del objetivo.
- Requiere el tokenizador de Muse Glimmer y un modelo objetivo `muse-glimmer`.
- No incorpora capacidades propias de generación, visión, audio, tool calling ni multilingüismo; estas dependen íntegramente del modelo base.

## Casos de uso

- Aceleración de servidores `llama-server` locales: cargar el adaptador junto al modelo Q8_0 permite pasar de 53,5 a 85,8 tokens/s de media en las pruebas del PR, con una ganancia de 1,60× en decodificación.
- Despliegue en GPU con VRAM limitada: un adaptador de 224 MiB sustituye a un borrador Q8 de unos 2.822 MiB, liberando aproximadamente 2,6 GiB que pueden destinarse a contexto KV o a mayor cuantización del modelo objetivo.
- Generación interactiva con `llama-cli`: los mismos flags (`--spec-type draft-solospec`, `--spec-solospec-adapter`, `--spec-draft-n-max 5`, `-np 1`) permiten probar la aceleración desde línea de comandos con prompts de longitud arbitraria.
- Tareas con alta previsibilidad léxica: los mayores incrementos del PR se dieron en counting (1,96×) y en prompts de Python y astronomía (1,53×), por lo que resulta adecuado para generación repetitiva o estructurada.
- Evaluación e investigación de decodificación especulativa: sirve para reproducir los experimentos del PR #35316, comparar modos `one-pass` frente a `two-pass` y medir el impacto de la profundidad de borrador.
- Pipelines de generación de código en local: con prompts de tipo Python se observó un 1,53× de aceleración, útil para autocompletado en entornos de desarrollo sin conexión.
- Prototipado de técnicas SoloSpec en otros backends: el adaptador en safetensors upstream (`oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX`) permite trasladar la técnica a MLX.

## Benchmarks y rendimiento

Datos del PR #35316 de `llama.cpp`: SoloSpec (profundidad 5) frente a decodificación Q8_0 estándar del mismo GGUF de Unsloth.

| Prompt | Estándar | SoloSpec | Aceleración |
|---|---|---|---|
| Geography | 53,3 t/s | 74,9 t/s | 1,40× |
| Counting | 53,2 t/s | 104,4 t/s | 1,96× |
| Python | 53,7 t/s | 82,2 t/s | 1,53× |
| Astronomy | 53,7 t/s | 82,2 t/s | 1,53× |
| Agregado | 53,5 t/s | 85,8 t/s | 1,60× |

No se han publicado resultados de benchmarks sobre el modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte de que los números varían según hardware, cuantización y mezcla de prompts.

## Requisitos de hardware

- VRAM del adaptador: ~224 MiB en FP16 (archivo de 235.171.680 bytes).
- Ahorro frente a borrador independiente: ~2,6 GiB respecto a un borrador Q8 de ~2.822 MiB.
- VRAM total: no disponible; depende del modelo objetivo `Muse-Glimmer-1.5-30B` y de la cuantización elegida (Q8_0 en los ejemplos de uso).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `llama.cpp` exclusivamente mediante el PR #35316 (rama `glimmer-solospec-one-pass`, sin fusionar); `llama-server` y `llama-cli` con los flags indicados. El `llama.cpp` estándar no carga el archivo.
- Latencia y throughput: 53,5 t/s estándar frente a 85,8 t/s con SoloSpec en el agregado de las pruebas del PR; profundidad 5 fue el mejor valor y profundidades mayores pueden exceder el ancho de entrenamiento.

## Comparativa con modelos similares

| Opción | Tipo | Tamaño en memoria | Licencia | Disponibilidad |
|---|---|---|---|---|
| SoloSpec LoRA (este repo) | Adaptador LoRA GGUF para decodificación especulativa | ~224 MiB (FP16) | Apache 2.0 | Requiere PR #35316 sin fusionar |
| Modelo borrador Q8 independiente | Modelo completo cuantizado | ~2.822 MiB | No disponible | `llama.cpp` estándar |
| `oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF` | Conversión de primera parte del mismo adaptador | No disponible | No disponible | Repositorio oficial; sustituye a este |
| `oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX` | Adaptador SoloSpec en formato MLX | No disponible | No disponible | Upstream en MLX; no usable en `llama.cpp` |

No se dispone de datos comparativos de otros adaptadores SoloSpec para modelos de 30B ni de benchmarks de calidad del modelo base.

## Limitaciones y advertencias

- El repositorio está marcado como **deprecated** por duplicado; el autor recomienda usar `oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF`.
- No funciona con `llama.cpp` estándar: requiere el PR #35316 (`glimmer-solospec-one-pass`), no fusionado en el momento de la publicación.
- Uso estrictamente *draft-only*: debe cargarse con `--spec-solospec-adapter`, nunca con `--lora`, y no admite otros adaptadores simultáneos en el objetivo.
- Restringido a `-np 1` (un solo slot en paralelo) y a verificación independiente del objetivo, lo que limita el throughput agregado en servidores multiusuario.
- Requiere un modelo objetivo `muse-glimmer` con el tokenizador de Muse Glimmer; no es portable a otras familias.
- La profundidad `--spec-draft-n-max` debe caber en un microbatch (`3·depth + 2` filas en `one-pass`, `depth + 1` en `two-pass`) y no debe superar el ancho de entrenamiento del adaptador.
- El adaptador se entrenó contra la variante INT4 del modelo base y se probó con objetivos Q8_0; no hay datos publicados para otras cuantizaciones.
- Idiomas soportados no disponibles; las capacidades multilingües dependen del modelo base.
- Licencia Apache 2.0 en el adaptador; no se indica la licencia del modelo base `Muse-Glimmer-1.5-30B` en la información disponible, por lo que conviene verificarla antes de un uso comercial.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/JohnUser/glimmer-solo-lora-gguf
- Upstream MLX: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX
- Conversión de primera parte (recomendada): https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Whitepaper SoloSpec: https://nvlabs.github.io/SoloSpec/
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35316
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (sin URL directa en la información proporcionada)
