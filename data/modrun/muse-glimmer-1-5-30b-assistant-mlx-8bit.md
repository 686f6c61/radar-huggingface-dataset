# modrun/Muse-Glimmer-1.5-30B-assistant-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-8bit es una cuantización a 8 bits en formato MLX del drafter especulativo DFlash-2 de Muse-Glimmer-1.5-30B-assistant, un modelo publicado por Meta. La conversión la ha realizado el usuario modrun en TweakLabs y está pensada para ejecutarse en Apple Silicon mediante el motor river (v0.2.0), que implementa decodificación especulativa con bloques de 16 tokens.

El artefacto no es un modelo generativo completo, sino un componente auxiliar: se empareja con el modelo principal Muse-Glimmer-1.5-30B (en versión MLX 8-bit o BF16) para acelerar la generación sin pérdida de fidelidad en modo greedy. Según las mediciones del autor en un Apple M5 Max de 128 GB, el par completo alcanza 75,2 tok/s en JSON, 67,7 tok/s en código Python y 36,1 tok/s en razonamiento matemático.

Su relevancia radica en que permite ejecutar un modelo de 30B en hardware de consumo de Apple con aceleración especulativa efectiva, manteniendo licencia Apache 2.0 y pesos en safetensors alineados a 16 bytes para carga sin copias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3) con atención y MLP convolucionales; drafter especulativo DFlash-2 |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere del tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine MLX con group_size=64 y escalas/sesgos en BF16; tensores de normas, candidate_selector, attention_conv y mlp_conv en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, alineación de 16 bytes, 0 tensores desalineados); tamaño 3,15 GB en model.safetensors; repositorio 3,1 GB |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B-assistant, es el drafter especulativo DFlash-2 de Meta, etiquetado en el repositorio con la arquitectura qwen3. La conversión a 8 bits aplica cuantización affine con tamaño de grupo 64 y escalas/sesgos en BF16 a la capa `fc` y a todas las proyecciones lineales `self_attn` y `mlp` de las 5 capas. Los 45 tensores restantes (candidate_selector, attention_conv, mlp_conv y normas) se conservan en BF16, lo que preserva la precisión de los componentes sensibles del mecanismo de selección de candidatos.

El drafter funciona junto al modelo principal bajo decodificación especulativa: propone bloques de 16 tokens que el modelo principal verifica. El autor reporta paridad exacta en modo greedy sin pérdida respecto a la generación sin drafter. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Aceleración de decodificación especulativa para el modelo principal Muse-Glimmer-1.5-30B mediante bloques de 16 tokens.
- Generación de JSON estructurado con paridad exacta en modo greedy.
- Generación de código Python y razonamiento matemático cuando se empareja con el modelo principal.
- Funcionamiento en Apple Silicon con backend Metal a través del motor river.
- Carga sin copia gracias a la alineación de 16 bytes de los tensores safetensors.
- No es un modelo conversacional autónomo: no genera texto por sí solo, requiere el modelo principal emparejado.

## Casos de uso

- Inferencia local en portátiles Apple Silicon: ejecutar un modelo de 30B con aceleración especulativa en un M5 Max de 128 GB, alcanzando 67,7 tok/s en código Python sin Claude API.
- Generación de JSON estructurado en local: el par alcanza 75,2 tok/s con salida JSON de extremo a extremo, adecuado para pipelines de extracción de datos en equipos de desarrollo.
- Asistente de programación en el IDE: usar river con block_size=16 sobre el modelo principal MLX 8-bit para autocompletado Python con baja latencia.
- Razonamiento matemático asistido: 36,1 tok/s de extremo a extremo en tareas de matemáticas, utilizable para análisis paso a paso en notebooks locales.
- Prototipado de decodificación especulativa: servir como referencia de integración de DFlash-2 en el motor river para evaluar ganancias de throughput.
- Despliegue en entornos sin GPU NVIDIA: alternativa a vLLM sobre CUDA para un modelo de 30B en Mac Studio o MacBook Pro de gama alta.
- Evaluación de cuantización MLX: comparar el par 8-bit (75,2 tok/s en JSON) frente a BF16 (53,7 tok/s) en el mismo hardware para decidir política de precisión.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Max (128 GB) con river v0.2.0, block_size=16, paridad exacta en modo greedy:

| Escenario | Par con modelo principal MLX 8-bit | Par con modelo principal BF16 |
|---|---|---|
| JSON e2e | 75,2 tok/s | 53,7 tok/s |
| Python coding | 67,7 tok/s | 38,5 tok/s |
| Razonamiento matemático e2e | 36,1 tok/s | 23,2 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto: 3,15 GB en safetensors; el modelo principal emparejado (Muse-Glimmer-1.5-30B-MLX-8bit) debe descargarse por separado.
- Hardware medido: Apple M5 Max con 128 GB de memoria unificada.
- Backend exclusivo: MLX sobre Apple Silicon y Metal; no hay soporte para CUDA ni CPU x86 en los tags del repositorio.
- Motor de despliegue: river v0.2.0 (github.com/tweak-labs/river); el comando `river run` carga el modelo principal con `--draft` apuntando a este artefacto y `--draft-block-size 16`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: los pesos son MLX y el drafter requiere el motor river para la decodificación especulativa.
- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no se infiere del tamaño de pesos).
- Throughput medido: 75,2 tok/s en JSON, 67,7 tok/s en Python y 36,1 tok/s en matemáticas con el par 8-bit.

## Comparativa con modelos similares

| Aspecto | Este modelo (drafter MLX 8-bit) | Muse-Glimmer-1.5-30B-assistant BF16 | Muse-Glimmer-1.5-30B-assistant-MLX-8bit |
|---|---|---|---|
| Rol | Drafter especulativo DFlash-2 cuantizado | Drafter especulativo original | Modelo principal cuantizado |
| Cuantización | 8-bit affine (group_size=64) | BF16 | 8-bit MLX |
| Tamaño | 3,15 GB | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Throughput con principal 8-bit | 75,2 tok/s JSON | 53,7 tok/s JSON (con principal BF16) | — |
| Motor | river | river | river |

No se han encontrado alternativas de drafter especulativo MLX comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: debe emparejarse con Muse-Glimmer-1.5-30B-MLX-8bit o BF16; no genera texto por sí solo.
- Dependencia de un motor concreto: requiere river v0.2.0 con soporte DFlash-2; no funciona en vLLM, llama.cpp, Ollama ni TGI.
- Plataforma restringida: solo Apple Silicon con MLX y Metal; no hay soporte CUDA ni CPU.
- Contexto e idiomas no disponibles: la model card no documenta ventana de contexto ni idiomas soportados.
- Recuento de parámetros sin verificar: el número de parámetros del repositorio no es fiable y no debe usarse para estimar memoria.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; dependen del modelo principal emparejado.
- Licencia Apache 2.0, pero el autor remite también a USAGE_POLICY.md de Meta en el repositorio, que debe revisarse para uso comercial.
- Descargas y likes: 0 descargas y 1 like en el momento de la consulta; proyecto reciente (creado el 31 de diciembre de 2026), sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo principal MLX 8-bit: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-8bit
- Repositorio del motor river: https://github.com/tweak-labs/river
- Página del motor river: https://tweaklabs.org/river/
- Perfil del autor: https://huggingface.co/modrun
- TweakLabs: https://tweaklabs.org
