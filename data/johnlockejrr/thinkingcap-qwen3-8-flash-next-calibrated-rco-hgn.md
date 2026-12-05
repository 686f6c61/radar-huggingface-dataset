# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN es un paquete de pesos cuantizados en formato nativo Halogen `.hgn`, publicado por el usuario johnlockejrr, que reempaqueta el fine-tune en BF16 `bottlecapai/ThinkingCap-Qwen3.8-Flash-Next` (a su vez derivado de `Qwen/Qwen3.8-Flash-Next`) bajo la política de cuantización calibrada I4R con GPTQ de Halogen. No es un modelo nuevo ni un reentrenamiento: es una conversión de precisión reducida del checkpoint BF16 original, pensada exclusivamente para el runtime `halogen-flash-server`. El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen 3.8, con una variante "Flash-Next" orientada a eficiencia y un post-entrenamiento ThinkingCap de BottleCap AI que reduce el número de tokens de razonamiento.

La relevancia de este paquete es doble. Por un lado, aplica una calibración de Hessian por experto (block-diagonal, por experto enrutado) sobre una mezcla de datos denominada RCO, que combina corpus general/prosa, dominios MoE (matemáticas, código, STEM, herramientas), chat/instrucción y trazas de agente limitadas, con el objetivo de mitigar la degradación típica de la cuantización en modelos MoE. Por otro, el resultado son pesos de aproximadamente 111 GiB en total que solo cargan en un runtime Halogen, lo que limita su uso a infraestructuras específicas.

El paquete incluye el tronco con MTP embebido, una tabla n-gram obligatoria y una torre de visión opcional. La licencia es la Qwen Community License 1.0, lo que condiciona el uso comercial. No se dispone de información sobre idiomas soportados ni de benchmarks propios del paquete cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), variante Flash-Next de Qwen 3.8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; número de expertos y activación no indicados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | I4R (expertos enrutados) con selección de código GPTQ; política `bf16-hgn-v2-calibrated-gptq-i4r-v1`; HT y Q4C-P según v2 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-license-1.0`) |
| Formato de pesos | Halogen `.hgn` (no compatible con Transformers, vLLM ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de la familia Qwen 3.8 en su variante Flash-Next, sobre el que BottleCap AI aplicó un post-entrenamiento denominado ThinkingCap orientado a reducir la longitud de las cadenas de razonamiento. Según la model card, el upstream reporta aproximadamente un 38,5 % menos de tokens de pensamiento de media (entre un 22 % y un 51 % según el benchmark) con una precisión de aproximadamente 88,8 % frente al 89,8 % del base. El paquete aquí descrito no modifica esos pesos de forma sustancial: es una recuantización del checkpoint BF16 de 131 shards.

La conversión se realizó con la herramienta `bf16-to-hgn` 0.1.0 (build CUDA, `HGN_CUDA_ARCH=86`), perfil v2, calidad `calibrated`, con `gptq-percdamp: 1.0` y `gptq-layer-boost: none`. La calibración se recogió con el sidecar `sidecar_thinkingcap_rco` (formato versión 1, `block_size` 128, cobertura suave activada) sobre aproximadamente 946 000 tokens (462 × 2048) generados con el perfil `--calib-profile rco`. La mezcla RCO combina WikiText (~15 %), `pile-calibration-v5` (~12 %), UltraChat (~5 %), RazorCal (~28 %), PerfectBlend (~25 %), trazas de Cursor de TeichAI (~8 %), razonamiento Sonnet (~5 %) y diálogo semilla (~2 %). La recogida reportó cobertura completa de expertos (24 576 de 24 576 claves con al menos 256 tokens enrutados), sin claves frías. Solo cambian los códigos I4R de los expertos enrutados respecto al paquete sin calibración; HT, Q4C-P, visión y política n-gram coinciden con v2.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento reducido (ThinkingCap), orientado a eficiencia de tokens.
- Capacidades de matemáticas, código y STEM heredadas del modelo base Qwen 3.8-Flash-Next (no verificadas de forma independiente en este paquete).
- Soporte de tool calling y function calling, según la mezcla de calibración que incluye dominios de herramientas.
- Capacidades de agente y razonamiento multi-paso, con trazas de agente presentes en la calibración (limitadas al 8 % más un 5 % de razonamiento).
- Capacidades multimodales a través de la torre de visión opcional (`qwen38-flash-next-vision.hgn`, activable con `HALOGEN_VISION_TOWER=1`).
- Soporte multilingüe: la mezcla de calibración incluye corpus multilingüe, pero no se detallan los idiomas cubiertos.
- Decodificación con tabla n-gram (`qwen38-flash-next-ngram.hgn`), obligatoria junto al checkpoint.
- MTP (multi-token prediction) embebido en `model.hgn`, sin fichero separado.

## Casos de uso

- Despliegue de inferencia de texto en un contenedor `halogen-flash-server`: el paquete está diseñado para montarse directamente en ese runtime, por lo que encaja en infraestructuras que ya operan Halogen y necesitan pesos calibrados de ThinkingCap.
- Razonamiento con presupuesto de tokens ajustado: el post-entrenamiento ThinkingCap reduce los tokens de pensamiento, lo que resulta útil en pipelines donde el coste por consulta depende de la longitud de la cadena de razonamiento.
- Asistentes conversacionales multi-turno: la mezcla de calibración incluye PerfectBlend y UltraChat, lo que preserva el comportamiento de chat e instrucción tras la cuantización.
- Automatización con herramientas: el perfil RCO mantiene dominios de herramientas y function calling, adecuado para agentes que invocan APIs en producción.
- Tareas de código y matemáticas: la inclusión de RazorCal en la calibración busca preservar el rendimiento en dominios STEM y de programación.
- Procesamiento de documentos con imagen: con la torre de visión activada, el paquete puede abordar tareas que combinan texto e imagen dentro del mismo runtime Halogen.
- Evaluación comparativa de cuantización: sirve como referencia para medir el impacto de la calibración RCO frente al paquete sin calibración (`ThinkingCap-Qwen3.8-Flash-Next-HGN`) en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este paquete cuantizado. La model card solo aporta cifras del modelo upstream ThinkingCap: aproximadamente 38,5 % menos tokens de pensamiento (rango 22-51 % por benchmark) y una precisión de aproximadamente 88,8 % frente al 89,8 % del base. No se ofrecen tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas del efecto de la cuantización.

## Requisitos de hardware

- Tamaño total del repositorio: 118,8 GB; suma de payloads `.hgn` aproximadamente 111 GiB (`model.hgn` 62,11 GiB, n-gram 47,68 GiB, visión 0,84 GiB).
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos, el despliegue requiere múltiples GPU o memoria unificada de gran capacidad. No se indica un mínimo oficial.
- GPU recomendadas: no disponible. La conversión se compiló para `HGN_CUDA_ARCH=86` (arquitectura Ampere), lo que sugiere compatibilidad con GPU de esa generación, pero no se detallan modelos concretos.
- Consumer GPU: no cabe en GPU de consumo convencionales por el tamaño del payload; no se indica ningún modelo concreto compatible.
- Opciones de despliegue: exclusivamente `halogen-flash-server` (runtime Halogen). No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: la recogida de calibración se realizó con pesos en NVMe, lo que sugiere que el despliegue se beneficia de almacenamiento rápido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN (este) | no disponible (MoE) | no disponible | Halogen `.hgn` | Qwen Community 1.0 | Calibración RCO con GPTQ I4R |
| ThinkingCap-Qwen3.8-Flash-Next-HGN | no disponible (MoE) | no disponible | Halogen `.hgn` | Qwen Community 1.0 | Mismo modelo sin calibración |
| Qwen3.8-Flash-Next-calibrated-HGN | no disponible (MoE) | no disponible | Halogen `.hgn` | Qwen Community 1.0 | Flash-Next stock calibrado, sin ThinkingCap |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next (BF16) | no disponible (MoE) | no disponible | safetensors | Qwen Community 1.0 | Checkpoint original en BF16, 131 shards |

No se dispone de datos de rendimiento comparativo entre estos paquetes en la información proporcionada.

## Limitaciones y advertencias

- Los pesos solo cargan en el runtime Halogen (`halogen-flash-server`); no funcionan en Transformers, vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram (`qwen38-flash-next-ngram.hgn`, 47,68 GiB) es obligatoria y debe mantenerse junto al checkpoint.
- La licencia Qwen Community License 1.0 impone condiciones al uso comercial; es necesario revisar el texto de la licencia antes de desplegar en producción.
- Al ser una recuantización, puede introducir degradación respecto al BF16 original, especialmente en expertos con pocos tokens de calibración; la model card afirma que no hubo claves frías en esta recogida.
- No se han publicado evaluaciones independientes del paquete cuantizado; las cifras de precisión y ahorro de tokens provienen del modelo upstream y no deben extrapolarse sin verificación.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez para este paquete.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que herede del base.
- El tamaño total (~111 GiB) y la dependencia de un runtime específico complican el despliegue en entornos convencionales.
- La autoría del paquete corresponde a un usuario individual (johnlockejrr), no al desarrollador original; la procedencia y el soporte son limitados.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN
- Modelo base en BF16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete sin calibración: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Paquete Flash-Next stock calibrado: https://huggingface.co/johnlockejrr/Qwen3.8-Flash-Next-calibrated-HGN
- Runtime Halogen: https://github.com/peonist-ai/halogen-flash-server
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Mezcla de calibración de referencia (metodología): https://github.com/lapadatbogdan/GLM-5.3-Flash-Coder-RCO-152E/tree/main/calib53
