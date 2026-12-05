# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht4-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-ht4-HGN es una conversión a formato nativo Halogen `.hgn` del fine-tune BF16 ThinkingCap-Qwen3.8-Flash-Next, publicado por el usuario johnlockejrr. El modelo original lo desarrolla BottleCap AI como un post-entrenamiento de Qwen3.8-Flash-Next orientado a reducir el número de tokens de razonamiento: según la model card, recorta el pensamiento en torno a un 38,5 % de media (rango del 22 al 51 % según benchmark) manteniendo una precisión del 88,8 % frente al 89,8 % del modelo base. Este pack concreto no es un reentrenamiento, sino una recuantización de los pesos BF16 originales bajo la política HT4 de Halogen, que aplica cuantización HT4 a todos los expertos enrutados de la mezcla de expertos.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de razonamiento eficiente en tokens, una línea de trabajo cada vez más importante para abaratar el coste de inferencia en producción. Por otro, advierte de una restricción crítica: los pesos `.hgn` no cargan en Transformers, vLLM ni llama.cpp, sino únicamente en un runtime Halogen (halogen-flash-server) con soporte del loader nativo `qwen3.8-flash-next-ht4`. El repo ocupa 117,3 GB y los pesos están cuantizados, no en BF16.

La información pública disponible es escasa: no hay detalle sobre el número de parámetros totales ni activos, ni sobre la longitud de contexto del modelo base, ni sobre idiomas soportados. Los datos de rendimiento se limitan a una evaluación de tool calling en Halogen (96,3 ± 0,6 sobre 100) y a las cifras de eficiencia de tokens que reporta el autor upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); pesos en formato Halogen `.hgn` (perfil HT4) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (modelo MoE, pero el número de expertos activos no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | HT4 (cuantización Halogen de 4 bits con escalas RMS firmadas por experto y trellis); mezcladores de hiperconexión en Q8G64; n-gram, MTP y visión bajo política v2 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | Halogen `.hgn` (model.hgn, n-gram, visión y tokenizer); no compatible con safetensors, GGUF ni vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next, sobre el que BottleCap AI aplicó un post-entrenamiento orientado a "pensamiento corto" (shorter-thinking). Según la model card, ese post-entrenamiento reduce el número de tokens de razonamiento en un 38,5 % de media (entre el 22 y el 51 % según el benchmark) a cambio de una pérdida de precisión de aproximadamente un punto (88,8 % frente a 89,8 %). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Este pack concreto se generó con la herramienta `bf16-to-hgn 0.1.0` a partir de los 131 shards safetensors en BF16 del modelo original, usando el perfil `ht4`, semilla 0, `ht-beam 128` y backends CUDA. La política de cuantización es `bf16-hgn-ht4-rtn-nf4-signed-rms-trellis-v1`, sin calibración de calidad. La conversión se verificó con procedencia atestiguada (`provenance_attested: true`), cubriendo 1.658 tensores de origen y 2.349 de salida, con 117.265.782.428 bytes de payload. La diferencia frente a otros packs del mismo autor es que HT4 aplica cuantización HT4 a los expertos enrutados de todas las capas (HT43 alterna HT4 en capas pares y HT3 en impares, y v2 usa I4R). El pack incluye MTP embebido en `model.hgn`, una tabla n-gram obligatoria de 47,68 GiB y una torre de visión opcional de 0,84 GiB.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento acortado (el modelo base está entrenado para emitir menos tokens de razonamiento).
- Mezcla de expertos con enrutamiento por token, cuantizada a HT4 en todos los expertos.
- Soporte de tool calling / function calling, evaluado en halogen-flash-server con una puntuación de 96,3 ± 0,6 sobre 100.
- Capacidad multimodal de visión mediante la torre opcional (`HALOGEN_VISION_TOWER=1`), aunque no se detallan las tareas concretas soportadas.
- Soporte de decodificación especulativa mediante MTP embebido y un cabezal drafter opcional de peonist-ai (no incluido en el pack).
- Tabla n-gram obligatoria para el runtime, orientada a eficiencia de decodificación.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes con tool calling en producción: el modelo obtiene 96,3 sobre 100 en el benchmark de tool-eval de Halogen, lo que lo hace adecuado para orquestación de herramientas en pipelines de agentes, siempre que se despliegue en halogen-flash-server.
- Razonamiento con coste controlado: al reducir los tokens de pensamiento en torno a un 38,5 %, encaja en escenarios donde el coste por consulta importa, como clasificación con justificación o extracción estructurada con verificación.
- Asistentes multi-turno con contexto largo: requiere confirmar la ventana de contexto del modelo base, no disponible en la información; si es amplia, sirve para atención al cliente o soporte técnico con historial extenso.
- Procesamiento de documentos con componente visual: la torre de visión opcional permite tareas de comprensión de imágenes o capturas, activándola con `HALOGEN_VISION_TOWER=1`.
- Evaluación comparativa de cuantizaciones: al existir packs v2, HT43, HT4, calibrado y abliterado del mismo modelo, este pack sirve para medir el impacto de la política HT4 frente a las alternativas en un mismo runtime.
- Investigación sobre eficiencia de razonamiento: útil para estudiar la relación entre longitud de cadena de pensamiento y precisión en modelos MoE cuantizados.
- Despliegue en infraestructura Halogen dedicada: encaja en entornos que ya operan halogen-flash-server y necesitan pesos nativos sin conversión en caliente.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Tool-eval (Halogen, tool-eval-bench v3.0.1.dev10+g1cd7309e5) | 96,3 ± 0,6 / 100 (mediana 96,0; IC 95 % [96,0; 97,0]) | temp 1.0, 3 trials, model id `halogen-qwen3.8-flash-next` |
| Reducción de tokens de pensamiento (upstream) | ~38,5 % de media (22–51 % por benchmark) | Reportado por BottleCap AI |
| Precisión upstream | ~88,8 % frente a ~89,8 % del base | Reportado por BottleCap AI |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ronda los 109 GiB (60,69 GiB de `model.hgn` + 47,68 GiB de tabla n-gram + 0,84 GiB de visión), por lo que la inferencia requiere al menos ~110 GiB de memoria disponible, presumiblemente en GPU.
- GPU recomendadas: no disponible en la información; por volumen, se necesitan aceleradores con memoria suficiente (varias A100/H100 o configuraciones multi-GPU), aunque el autor no lo especifica.
- No cabe en GPU de consumo (RTX 4090, 24 GB) por el tamaño del payload.
- Opciones de despliegue: exclusivamente halogen-flash-server u otro runtime Halogen con loader nativo `qwen3.8-flash-next-ht4`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles. El pack incluye MTP embebido y una tabla n-gram obligatoria, y admite un cabezal drafter opcional de peonist-ai para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-ht4-HGN (este) | Halogen `.hgn` | HT4 en todos los expertos | 96,3 / 100 (Halogen) | qwen-community-license-1.0 | HF, runtime Halogen |
| ThinkingCap-Qwen3.8-Flash-Next-HGN (v2) | Halogen `.hgn` | I4R en expertos | no disponible | qwen-community-license-1.0 | HF, runtime Halogen |
| ThinkingCap-Qwen3.8-Flash-Next-ht43-HGN | Halogen `.hgn` | HT4 en capas pares, HT3 en impares | no disponible | qwen-community-license-1.0 | HF, runtime Halogen |
| ThinkingCap-Qwen3.8-Flash-Next (BF16) | safetensors | BF16 | no disponible | qwen-community-license-1.0 | HF, Transformers/vLLM |

No se dispone de datos de benchmarks comparativos entre los distintos packs ni frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad total con herramientas estándar: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni similares; solo funcionan en halogen-flash-server o runtime Halogen equivalente con loader `qwen3.8-flash-next-ht4`.
- El pack no es un reentrenamiento ni una versión abliterada; conserva el comportamiento del modelo base, incluidos sus sesgos, que no se documentan.
- Riesgo de alucinación: el modelo base reduce tokens de razonamiento, lo que puede degradar la precisión en tareas que requieren cadenas largas; la pérdida reportada es de ~1 punto en precisión media.
- La tabla n-gram es obligatoria y debe mantenerse junto al checkpoint; su ausencia impide el funcionamiento correcto.
- La cuantización HT4 no está calibrada (`--quality` por defecto), lo que puede introducir degradación adicional frente al BF16 original.
- La licencia qwen-community-license-1.0 impone restricciones que deben revisarse antes de uso comercial; el repo la etiqueta como `other`.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar cobertura multilingüe ni contextos largos sin verificación empírica.
- El número de descargas (204) y likes (1) es bajo, lo que sugiere poca validación por parte de la comunidad.
- El modelo base se publicó en 2026 y la información sobre benchmarks estándar es inexistente en la documentación disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht4-HGN
- Modelo base BF16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Modelo Qwen3.8-Flash-Next original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Runtime halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Pack v2 (I4R): https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Pack HT43: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht43-HGN
- Pack calibrado RCO: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN
- Pack abliterado: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-abliterated-HGN
- Cabezal drafter opcional: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
