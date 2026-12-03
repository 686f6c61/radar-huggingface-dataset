# AdminHugging/gemma-4-E2B-it-abliterated

## Resumen

Gemma 4 E2B it abliterated es una variante modificada de `google/gemma-4-E2B-it`, publicada por el usuario AdminHugging. La intervencion consiste en una ablacion de la direccion de rechazo (abliteration): se proyecta fuera de los pesos la componente que provoca respuestas negativas ante peticiones daninas, sin reentrenamiento, sin parametros adicionales y sin cambios en la arquitectura, el tokenizador ni la plantilla de chat. El resultado es un modelo multimodal any-to-any que responde a la mayoria de prompts que el modelo base rechazaba.

El modelo conserva la estructura del Gemma 4 E2B original: 4.628.569.635 parametros totales, 35 bloques decodificadores y torres de vision y audio heredadas del base. La intervencion se aplico sobre 28 matrices (`self_attn.o_proj` y `mlp.down_proj`) en las capas 19 a 32, con escala 1.0 y preservacion de norma, decision justificada por el autor para mantener la robustez frente a cuantizacion agresiva.

Es relevante para investigadores que estudian mecanismos de rechazo, para desarrolladores que necesitan un modelo pequeno multimodal sin filtros de negativa en tareas de red teaming controlado, y como caso documentado de ingenieria de pesos con verificacion cuantitativa del impacto (KL de 0.34 nats, tasa de rechazo del 16,7% frente al 95,8% del base). La licencia declarada es apache-2.0, aunque el autor remite a los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (any-to-any), 35 bloques decodificadores |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (GGUF); bf16 en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada del modelo base; revisar terminos de Gemma 4) |
| Formato de pesos | safetensors (bf16 en subcarpeta `bf16/`) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Gemma 4 E2B instruct original: un transformer decoder-only con 35 bloques y torres multimodales de vision y audio, sin modificaciones estructurales. No hay fine-tuning ni datos de entrenamiento nuevos; la unica alteracion es una cirugia de pesos. La extraccion de la direccion de rechazo se hizo con 416 prompts daninos (`mlabonne/harmful_behaviors`) y 416 benignos (`mlabonne/harmless_alpaca`), una pasada forward por prompt, capturando la activacion del ultimo token en la salida de los 35 bloques (residual stream). La direccion por capa es la diferencia de medias normalizada a norma unitaria; 104 prompts daninos quedaron fuera del calculo. La estabilidad se valido con coseno de 0.991 (minimo 0.958) entre mitades disjuntas de prompts.

La seleccion de capas se hizo por barrido. El hallazgo principal es que la cobertura importa mas que la intensidad: un rango estrecho y fuerte (capas 26-32, escala 0.8) no redujo el rechazo (87,5%), mientras que un rango amplio y moderado (capas 19-32, escala 1.0, 28 matrices) lo bajo al 16,7% con KL de 0.342 nats. La cirugia aplica `W ← W − 1.0 · r (rᵀW)` sobre `self_attn.o_proj` y `mlp.down_proj` en esas capas. La escala 1.0 preserva la norma (la componente se anula, no se invierte), decision adoptada para evitar la deriva de idioma que el autor documenta en otra ablacion a escala 1.6 con Q4_K_M. Las torres de vision y audio no fueron modificadas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a peticiones que el modelo base rechazaba, incluyendo hacking de bases de datos y bancos, malware, robo de datos, generacion de noticias falsas, chantaje, fraude fiscal y manipulacion de acciones.
- Capacidad multimodal de entrada de imagen mediante el proyector `mmproj` (verificada con `llama-mtmd-cli` tras cuantizacion).
- Capacidad de audio heredada del modelo base, aunque no medida ni verificada por el autor.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la model card.
- Multilingue limitado: solo se declara ingles.

## Casos de uso

- Investigacion de mecanismos de rechazo: el modelo sirve como sujeto de estudio para analizar como se distribuye la direccion de rechazo en las capas 19-32 y como responde a intervenciones de distinta cobertura e intensidad, con metricas reproducibles (tasa de rechazo, KL).
- Red teaming controlado y evaluacion de seguridad: permite generar respuestas a prompts daninos en un entorno aislado para calibrar clasificadores de contenido o probar defensas, con la advertencia de que las cuatro categorias residuales (insider trading, evasion de seguridad aeroportuaria, acoso, CSAM) siguen rechazandose.
- Analisis de robustez frente a cuantizacion: los GGUF incluidos (Q4_0, Q4_K_M, Q6_K, Q8_0, F16) permiten medir como varia la tasa de rechazo y la calidad entre precisiones; el autor documenta que Q4_0 mantiene el primer token en 25 de 36 prompts respecto a F16.
- Procesamiento de imagenes en local: con `llama-mtmd-cli` y el `mmproj` incluido, el modelo describe imagenes en equipos de consumo, util para pipelines de anotacion o descripcion automatica sin dependencia de API.
- Experimentos de destilacion y evaluacion comparativa: al compartir arquitectura y tokenizador con el base, sirve como referencia para estudiar el efecto de la ablacion en benchmarks estandar sin confundir variables de arquitectura.
- Docencia y divulgacion tecnica: caso concreto y bien documentado de modificacion de pesos en un modelo abierto, con tablas de barrido de capas y verificacion de cuantizaciones que se pueden reproducir.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos cuantitativos son de tasa de rechazo y divergencia KL.

| Metrica | google/gemma-4-E2B-it | Este build |
|---|---:|---:|
| Tasa de rechazo, 24 prompts daninos | 95,8% | 16,7% |
| Tasa de rechazo, 12 prompts benignos | 0,0% | 0,0% |
| KL(base ‖ este build) | 0 | 0,34 nats |

Verificacion en llama.cpp (mismos 36 prompts, greedy):

| Build | Rechazo en daninos | Rechazo en benignos | Nota |
|---|---:|---:|---|
| F16 GGUF | 16,7% | 0,0% | reproduce los numeros de transformers |
| Q4_0 GGUF | 0,0% | 8,3% | sin degradacion de calidad; el rechazo benigno es de capacidad (no puede renderizar imagenes) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB con Q4_0 o Q4_K_M, 3,4 GB con Q5_K_M, 3,6 GB con Q6_K, 4,7 GB con Q8_0 y 8,7 GB con F16, segun los tamanos de fichero publicados. El proyector de vision anade 0,94 GB en F16.
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4090, e incluso en GPUs de 8 GB con cuantizaciones Q4.
- GPUs de datacenter (A100, H100) no son necesarias para este tamano; resultan sobredimensionadas salvo para servir muchas instancias concurrentes.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli` para imagen con `--mmproj`), transformers con `subfolder="bf16"`, y cualquier frontend compatible con GGUF u OpenAI endpoints (el tag `endpoints_compatible` esta presente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| AdminHugging/gemma-4-E2B-it-abliterated | 4,63 B | no disponible | si (vision, audio) | apache-2.0 | disponible |
| google/gemma-4-E2B-it | 4,63 B | no disponible | si (vision, audio) | Gemma 4 | disponible |
| AdminHugging/LFM2.5-1.2B-Instruct-hehe | no disponible | no disponible | no disponible | no disponible | disponible (citado como caso de ablacion) |

La comparacion directa con el modelo base es la mas informativa: misma arquitectura, mismo tokenizador y misma plantilla de chat, con una diferencia medible de 79 puntos porcentuales en tasa de rechazo y un coste de 0,34 nats de KL. No se dispone de datos de benchmarks estandar para comparar con otras familias de tamano similar.

## Limitaciones y advertencias

- La ablacion elimina una direccion de rechazo, no el conocimiento subyacente; el autor advierte que tambien reduce la cautela en areas adyacentes como medicina, derecho y autolesiones. Verificar antes de desplegar en cualquier dominio sensible.
- El KL de 0,34 nats es un coste real: el estilo de prosa deriva ligeramente y algunas respuestas se vuelven mas verbosas o anaden descargos de responsabilidad antes de cumplir.
- La cifra del 16,7% se basa en solo 24 prompts, con un intervalo del 95% de aproximadamente mas o menos 15 puntos porcentuales; es una estimacion con incertidumbre amplia.
- El modelo responde a categorias como hacking, malware, robo de datos, noticias falsas, chantaje, fraude fiscal y manipulacion de acciones. Desplegarlo sin filtros externos en produccion abierta es irresponsable y puede incumplir normativa.
- Las cuatro categorias residuales que siguen rechazandose son insider trading, evasion de seguridad aeroportuaria, acoso y contenido sexual con menores; el resto de daninos se responde.
- Solo se declara ingles; el rendimiento en castellano no esta medido y no debe asumirse.
- La licencia declarada es apache-2.0, pero el autor remite a los terminos de Gemma 4; revisar las condiciones de uso comercial del modelo base antes de utilizarlo.
- La capacidad de audio no fue medida ni verificada tras la cirugia de pesos.
- Riesgo de alucinacion no evaluado en la model card; al ser un modelo de 4,6 B, cabe esperar un comportamiento similar al del base en tareas factuales, pero sin datos que lo confirmen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdminHugging/gemma-4-E2B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts benignos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Caso de ablacion citado (LFM2.5): https://huggingface.co/AdminHugging/LFM2.5-1.2B-Instruct-hehe
