# ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step50

## Resumen

`ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step50` es un checkpoint derivado de `JetLM/SDAR-1.7B-Chat-b32`, un modelo de generacion de texto basado en difusion por bloques (block diffusion) con arquitectura SDAR de 2.043.409.408 parametros. El autor, `ameyades`, lo publica como control experimental dentro de una comparativa sobre tecnicas de aplicacion de LoRA en modelos de difusion por bloques: en concreto, este checkpoint aplica 42 modulos LoRA de rango 32 sobre las capas 14 a 19 en la pasada ordinaria, sin bucle adicional, tras 50 pasos de ajuste con GRPO sobre GSM8K.

El interes del modelo es metodologico mas que de producto: sirve como linea base para medir si un bucle extra de denoising (la variante "Parcae-SDAR") mejora el rendimiento frente a aplicar el LoRA una sola vez. El backbone permanece congelado y solo aprende el adaptador LoRA. El checkpoint reporta un 73.19% de avg@3 en GSM8K con 261.3 tokens de longitud media y 0.69 s de latencia, frente al 76.12% de la variante con bucle.

Se trata de un artefacto de investigacion con 89 descargas, sin licencia declarada y sin idiomas especificados en los metadatos del Hub. Su uso previsto es la reproduccion de experimentos de investigacion sobre difusion por bloques y refuerzo, no el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDAR (block diffusion) sobre transformer; `sdar_dloop` |
| Parametros totales | 2.043.409.408 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el harness usa un maximo de 2.000 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 4.1 GB |
| Modelo base | JetLM/SDAR-1.7B-Chat-b32 |
| Metodo de ajuste | LoRA rango 32 en capas 14-19, GRPO, 50 pasos, lr 2e-4, KL 0.005 |
| Block length | 32 |
| Denoising steps | 32 |
| Estrategia de remasking | `low_confidence_dynamic`, umbral de confianza 0.90 |
| SHA256 backbone probe64 | `fac1a29ca61415d3dcd9675d` |
| SHA256 backbone completo | `5c0de8985f8251103586c1a1` |

## Arquitectura y entrenamiento

El modelo hereda el backbone SDAR de `JetLM/SDAR-1.7B-Chat-b32`: un transformer de difusion por bloques que genera texto desenmascarando bloques de 32 tokens mediante 32 pasos de denoising, con remasking dinamico guiado por confianza (`low_confidence_dynamic`, umbral 0.90). Sobre ese backbone congelado se entrenaron 42 modulos LoRA de rango 32 restringidos a las capas 14 a 19, aplicados en la unica pasada del modelo (sin bucle extra). El ajuste se realizo con GRPO durante 50 pasos sobre GSM8K, con tasa de aprendizaje 2e-4 y peso KL 0.005; el KL final fue de 0.060.

La innovacion que documenta el autor no esta en el modelo sino en la comparativa: este checkpoint es el control "unlooped" frente a una variante Parcae-SDAR que aplica el mismo LoRA en un bucle adicional. El backbone no se modifica en ningun caso; el LoRA es lo que aprende y el bucle es el mecanismo que lo aplica. El autor advierte explicitamente de no pasar `--adaptive-loop` al cargar este checkpoint, ya que la configuracion ya registra que el LoRA se aplica en la pasada ordinaria.

## Capacidades

- Generacion de texto autoregresiva por difusion de bloques, con decodificacion greedy (temperature 0) o muestreo (temperature 1.0).
- Razonamiento matematico de nivel escolar: el checkpoint fue ajustado especificamente con GRPO sobre GSM8K y evaluado con grading estricto de `\boxed{}`.
- Generacion conversacional, heredada del backbone `SDAR-1.7B-Chat-b32` (tag `conversational`).
- Remasking dinamico por confianza con umbral configurable, que permite controlar el compromiso entre calidad y numero de tokens generados.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de experimentos de investigacion sobre difusion por bloques: el checkpoint existe para comparar el efecto de aplicar LoRA en una pasada frente a aplicar LoRA con un bucle adicional (Parcae-SDAR), usando el mismo backbone congelado y el mismo conjunto de modulos LoRA.
- Analisis de tecnicas de refuerzo con GRPO en modelos de difusion: permite estudiar el efecto de 50 pasos de GRPO con KL 0.005 sobre GSM8K en un backbone de 2.043 millones de parametros, con metricas de longitud media (261.3 tokens) y latencia (0.69 s).
- Validacion de harnesses de evaluacion: el autor documenta un harness completo (block length 32, 32 pasos de denoising, `low_confidence_dynamic`, umbral 0.90, temperature 1.0, top-p 1.0, top-k 0, tres muestras, seed 42) que sirve como referencia reproducible para validar pipelines de evaluacion propios.
- Estudio de remasking dinamico: el modelo permite experimentar con el umbral de confianza y la estrategia de remasking, y comparar el efecto sobre la longitud generada y la precision en problemas aritmeticos.
- Linea base para ablaciones de LoRA: al estar documentados el rango (32), las capas (14-19) y el numero de modulos (42), sirve como punto de partida controlado para probar variaciones de rango, capas o hiperparametros.
- Investigacion sobre latencia en difusion por bloques: las metricas reportadas (0.69 s frente a 0.54 s de la variante con bucle) permiten estudiar el coste computacional de los bucles adicionales en este tipo de arquitecturas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K avg@3 | 73.19% |
| GSM8K any@3 | 86.96% |
| Draw 1 | 72.48% |
| Draw 2 | 74.68% |
| Draw 3 | 72.40% |
| Longitud media | 261.3 tokens |
| Latencia | 0.69 s |
| Percentil 99 de longitud | 2.000 tokens (tope del harness) |
| Parcae-SDAR step 50 (referencia) | 76.12% avg@3, 212.8 tokens, 0.54 s |
| McNemar, resolver al menos una vez | empate (60 desacuerdos este modelo, 77 Parcae-SDAR, p = 0.17 exacto) |
| McNemar, dos de tres draws | Parcae-SDAR lidera (85 vs 118, p = 0.024) |
| McNemar, los tres draws | Parcae-SDAR lidera (137 vs 203, p = 0.00041) |

El harness de evaluacion usa block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0.90, hasta 2.000 tokens nuevos, temperature 1.0, top-p 1.0, top-k 0, tres muestras, grading estricto `\boxed{}` y seed 42, sobre los 1.319 problemas de test de GSM8K. avg@3 es la media de las tres muestras sobre todos los problemas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,1 GB solo de pesos, mas overhead de activaciones y cache; el repo ocupa 4.1 GB en safetensors.
- GPU recomendadas: no se especifican en la informacion disponible. El comando de ejemplo usa `--device cuda` sin indicar modelo de GPU.
- Cabe en GPU de consumo: con 2.043 millones de parametros, si cabe en GPUs de consumo con 8 GB o mas en fp16; no se documenta soporte de cuantizacion (no hay variantes GGUF publicadas).
- Opciones de despliegue: el autor proporciona un modulo propio `sdar_dloop.generate` con parametros `--model-dir`, `--num-extra-loops`, `--block-length`, `--denoising-steps`, `--confidence-threshold`, `--strategy`, `--max-new-tokens`, `--temperature` y `--device`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 0.69 s por muestra en el harness reportado (frente a 0.54 s de la variante con bucle). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step50 | 2.043.409.408 | no disponible | 73.19% avg@3 | no disponible | Hugging Face, 89 descargas |
| Parcae-SDAR step 50 (variante con bucle del mismo autor) | mismo backbone | no disponible | 76.12% avg@3 | no disponible | referenciado en la model card |
| JetLM/SDAR-1.7B-Chat-b32 (backbone base) | 2.043.409.408 | no disponible | no disponible | no disponible | Hugging Face |

La comparativa relevante es interna a la linea de investigacion del autor: el checkpoint unlooped obtiene 73.19% avg@3 frente al 76.12% de la variante Parcae-SDAR con bucle, con mayor longitud media (261.3 frente a 212.8 tokens) y mayor latencia (0.69 s frente a 0.54 s). En la prueba de McNemar sobre resolver al menos un problema hay empate estadistico (p = 0.17), pero la variante con bucle lidera en dos de tres draws (p = 0.024) y en los tres draws (p = 0.00041). No se dispone de datos de benchmarks del backbone base ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el Hub, por lo que no se puede asumir uso comercial permitido sin contactar con el autor.
- Idiomas no disponibles: los metadatos no especifican idiomas soportados; el ajuste se realizo exclusivamente sobre GSM8K en ingles.
- Riesgo de alucinacion: es un modelo de 2.043 millones de parametros ajustado con 50 pasos de GRPO sobre un unico dataset (GSM8K); su dominio de competencia es estrecho y no hay evaluacion fuera de matematicas escolares.
- Longitud: el percentil 99 de longitud alcanza el tope de 2.000 tokens del harness, lo que indica que una fraccion no despreciable de generaciones agota el limite.
- Uso previsto de investigacion: el checkpoint es un control experimental, no un modelo de produccion; el autor advierte de no pasar `--adaptive-loop` al cargarlo.
- Dependencia de harness: los resultados reportados dependen de una configuracion concreta (block length 32, 32 pasos de denoising, umbral 0.90, temperature 1.0, seed 42); cambiar estos parametros invalida la comparacion.
- Sin soporte documentado de cuantizacion ni de motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue fuera del codigo propio del autor.
- Backbone congelado: cualquier mejora proviene exclusivamente de 42 modulos LoRA de rango 32 en las capas 14-19, lo que acota la capacidad de adaptacion del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
