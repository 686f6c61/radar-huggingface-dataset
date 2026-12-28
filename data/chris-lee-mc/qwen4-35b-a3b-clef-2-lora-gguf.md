# chris-lee-mc/Qwen4-35B-A3B-Clef-2-LoRA-GGUF

## Resumen

Este repositorio contiene un adaptador LoRA en formato GGUF extraido del modelo de decision Clef 2 y aplicado sobre el modelo base Qwen4-35B-A3B, un MoE de Qwen Team (Alibaba Cloud). El adaptador anade la capacidad de emitir decisiones binarias (si/no) y de opcion multiple con una probabilidad calibrada por opcion, manteniendo intacto el comportamiento conversacional original de Qwen 4 en el mismo servidor.

Se trata de una extraccion no oficial hecha por la comunidad (chris-lee-mc), sin ninguna relacion con Cloudflare, que entreno Clef 2, ni con Alibaba Cloud, autora de Qwen4-35B-A3B. No es un modelo completo: es un complemento que exige un GGUF de Qwen4-35B-A3B, un `llama-server` compilado con el parche incluido en el repositorio y la cabeza de decision presente en `head/`.

Su relevancia practica radica en que permite combinar en una sola instancia de llama.cpp dos modos de uso: chat generativo ordinario con el adaptador desactivado (escala `:0`) y clasificacion de decisiones con probabilidades cuando el cliente activa la LoRA, con un coste adicional en disco de solo 0,40 GB para la variante small en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del modelo base esta sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana de inferencia configurable; el ejemplo oficial usa 32.768 tokens (el prompt de decision debe caber en `-ub`, fijado en 2.048 tokens) |
| Tipos de cuantizacion | Q8_0, Q4_0 (experimental) y F16 para el adaptador; el base GGUF admite Q3_K_XL, Q4_K_M, Q4_K_XL, Q8_0, etc. |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA), con parche de `embeddings-lora` para llama.cpp |

## Arquitectura y entrenamiento

El artefacto principal es un adaptador LoRA extraido de Clef 2 y empaquetado en GGUF para llama.cpp. Se aplica sobre Qwen4-35B-A3B, un modelo Mixture-of-Experts de Qwen Team. El autor declara explicitamente que no ha entrenado nada: el adaptador se ha extraido de los pesos de Clef 2, modelo de Cloudflare orientado a decisiones. Existen variantes "small" (que omiten los cambios en los expertos enrutados) y "full"; sobre 900 preguntas publicas y ejecutadas en MLX, la variante small obtiene un 91,0% de acierto y la full un 91,6%.

El repositorio acompana el adaptador con un parche de llama.cpp (`embeddings-lora.patch`) que permite activar la LoRA dentro de una peticion `/embedding` y devolver los resultados en formato compacto, junto con una cabeza de decision (`head/`) y un cliente Python (`clef_client.py`). No hay datos publicos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si Clef 2 uso RLHF o DPO.

## Capacidades

- Decisiones binarias y de opcion multiple con una probabilidad asociada a cada opcion.
- Clasificacion de texto (`pipeline_tag: text-classification`).
- Coexistencia con chat generativo: el mismo servidor responde como Qwen 4 normal cuando el adaptador no se activa.
- Compatibilidad con multiples cuantizaciones del base GGUF que compartan el layout de tensores (Unsloth, ggml-org, LM Studio, bartowski).
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo pensamiento, vision o audio: no disponible.

## Casos de uso

- Clasificacion de facturas y documentos financieros: el ejemplo oficial de Cloudflare evalua una factura y decide `overdue` (0,98) y si el total es superior a 1.000 USD (0,96), con probabilidades calibradas que permiten fijar umbrales de automatizacion en un sistema de gestion de cobros.
- Enrutado de tickets de soporte: clasificar cada ticket en categorias de opcion multiple y usar la probabilidad para derivar automaticamente o escalar a revision humana cuando la confianza es baja.
- Triaje en pipelines de datos: filtrar registros que cumplen una regla binaria antes de alimentar un proceso posterior, aprovechando que el mismo servidor puede seguir atendiendo peticiones conversacionales.
- Modulos de guardarrails y politica de uso: evaluar si una respuesta o propuesta cumple una politica (aprobada/rechazada) con probabilidad asociada, usando el chat normal de Qwen 4 para el resto de la conversacion.
- Sistemas de moderacion y cumplimiento: decidir si un contenido es aceptable o debe revisarse, presentando al revisor humano la probabilidad de cada principal alternativa.
- Automatizacion de decisiones multi-criterio: firmar o rechazar solicitudes aplicando varias preguntas si/no del adaptador sobre PII, importe y estado, combinando las probabilidades mediante un umbral compuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre el adaptador en la informacion disponible. El unico dato es el mencionado en la model card: un 91,0% de acierto para la variante small y un 91,6% para la full sobre 900 preguntas publicas en MLX.

| Modelo | Metrica | Valor |
|---|---|---|
| Qwen4-35B-A3B-Clef-2-LoRA small | Acierto sobre 900 preguntas (MLX) | 91,0% |
| Qwen4-35B-A3B-Clef-2-LoRA full | Acierto sobre 900 preguntas (MLX) | 91,6% |

## Requisitos de hardware

- Disco: aproximadamente 35 GB para la instalacion de referencia (base Q4_K_M + adaptador small-Q8_0 + llama.cpp), unos 36 GB con Unsloth UD-Q4_K_XL.
- Memoria de GPU: alrededor de 23 GiB de memoria en Mac para la configuracion de referencia con Q4_K_M; alrededor de 26 GiB con Unsloth UD-Q4_K_XL.
- GPU recomendadas: no disponibles en la informacion; con 23-26 GiB de memoria, una GPU de 24 GB queda justa y con 32 GB o superiores hay margen para ampliar lotes y llamadas concurrentes.
- Cabida en consumer GPU: no hay datos verificados; las estimaciones de memoria sugeridas del autor apuntan a que necesitarias al menos 24 GiB.
- Opciones de despliegue: `llama-server` de llama.cpp compilado con `embeddings-lora.patch` (requisito obligatorio para las decisiones); el chat normal puede hacerse contra el mismo servidor sin el adaptador. No se ha verificado el funcionamiento en LM Studio, Ollama ni llama.cpp sin parchear.
- Latencia y throughput: no disponibles. El autor indica que el adaptador full es "mas confiado y mas lento" que el small.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Clef-2-LoRA (este repo) | No verificado (adaptador LoRA) | Config. ejemplo 32.768 tokens | 91,0% small / 91,6% full en 900 preguntas MLX | Apache 2.0 | GGUF + parche llama.cpp |
| ggml-org/Clef-2-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF completo (no probado por el autor) |
| Qwen4-35B-A3B (base) | No verificado en la ficha | No disponible | No disponible | Apache 2.0 | GGUF y PEFT |

## Limitaciones y advertencias

- Es un add-on, no un modelo completo: sin un GGUF de Qwen4-35B-A3B, sin `llama-server` parcheado y sin la cabeza en `head/` no funcionan las decisiones; cargarlo en LM Studio, Ollama o llama.cpp sin parchear no dara decisiones.
- Extraccion no oficial de la comunidad: no esta hecho ni revisado por Cloudflare ni por Alibaba Cloud; la procedencia del adaptador y sus virtudes y defectos se detallan en la pagina principal del autor.
- Todo el prompt de una decision debe caber en `-ub` (2.048 tokens en la configuracion de ejemplo); prompts mas largos fallaran.
- Las cuantizaciones Q4_0 del adaptador son experimentales y solo se han probado en un unico base.
- Las variantes "uncensored" o fine-tuned de Qwen 4 no se han probado.
- Los benchmarks disponibles son solo sobre 900 preguntas y en MLX, no sobre otras configuraciones.
- No constan datos sobre idiomas soportados, sesgos o alucinacion especifica del adaptador; el riesgo de alucinacion del base y su comportamiento en idiomas distintos del entrenado no estan evaluados aqui.
- Licencia Apache 2.0 en el artefacto; verificar el cumplimiento de las licencias de los modelos base y de las cuantizaciones descargadas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-Clef-2-LoRA-GGUF
- Pagina principal del autor (extraccion original, MLX y PEFT): https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Clef 2 de Cloudflare: https://huggingface.co/Cloudflare/clef-2
- GGUF completo de Clef 2: https://huggingface.co/ggml-org/Clef-2-GGUF
- GGUFs de Qwen4-35B-A3B (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- GGUFs de Qwen4-35B-A3B (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUFs de Qwen4-35B-A3B (LM Studio): https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-GGUF
- GGUFs de Qwen4-35B-A3B (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
