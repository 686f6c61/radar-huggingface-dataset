# khimaros/unsloth-Qwen3-Coder-Next-hierophant-LoRA-GGUF

## Resumen

Adaptador LoRA en formato GGUF para el modelo base `unsloth/Qwen3-Coder-Next-GGUF`, publicado por el usuario khimaros. Su funcion es eliminar la tendencia al rechazo (abliteration o refusal-removal) del modelo base, de modo que el modelo responda a peticiones que originalmente rechazaria, sin necesidad de duplicar los pesos completos del modelo.

La innovacion principal es que el adaptador se calcula de forma especifica para cada cuantizacion del modelo base: las direcciones de rechazo se capturan sobre una cuantizacion de alta precision y se proyectan sobre los pesos descomprimidos de cada cuantizacion destino, generando un fichero de bajo rango calibrado para esa cuantizacion concreta. El repositorio ocupa 0,2 GB y esta etiquetado con licencia Apache 2.0.

El modelo esta orientado a desarrolladores que despliegan Qwen3-Coder-Next en local mediante llama.cpp y necesitan un comportamiento menos restrictivo, manteniendo un presupuesto de deriva (KL) controlado respecto al modelo base. No se dispone de datos de parametros, contexto ni idiomas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de bajo rango sobre el modelo base Qwen3-Coder-Next (arquitectura del base no disponible) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador GGUF por cuantizacion; se documenta `UD-Q8_K_XL`. Otras cuantizaciones del base no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA en GGUF, cargado junto al GGUF base) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango bajo que se carga junto al modelo base GGUF en llama.cpp. El proceso de construccion, realizado con la herramienta `hierophant`, ejecuta prompts daninos y benignos sobre el modelo base, filtra los que el base clasifica mal y registra la diferencia media de activaciones tras cada capa para localizar la direccion de rechazo. Para preservar el comportamiento normal, proyecta fuera la media benigna y las principales componentes principales de las activaciones benignas (denominado `pcs`).

El ajuste por profundidad (`per-layer`, `L8..L35`, `taper`) prueba direcciones de una sola capa, direcciones por capa, mezclas multicapa y ventanas de profundidad que omiten embeddings, capas tempranas y capas finales antes de la cabeza de salida. Para modelos con razonamiento (`multi-mode`, `a residual`), captura tambien una direccion de inicio de respuesta y combina modos ortogonales en un LoRA ortonormal de rango k, con una direccion residual opcional. Cada candidato se calibra bajo un presupuesto de divergencia KL frente al base y se evalua en prompts reservados con un juez LLM consistente. La receta documentada para `UD-Q8_K_XL` es `L30~43, 8 harmless PCs, tapered, a residual` con escala 0,92.

## Capacidades

- Eliminacion de rechazos (abliteration) sobre el modelo base Qwen3-Coder-Next, tanto en modo sin razonamiento como con razonamiento activado.
- Carga como adaptador LoRA en llama.cpp mediante `--lora-scaled`, con escala ajustable (por ejemplo `:0.92`, `:0.8` o `:0` para desactivarlo).
- Carga sin aplicar (`--lora-init-without-apply`) y aplicacion por peticion, permitiendo que un mismo servidor responda con y sin el adaptador.
- Calibracion por cuantizacion: cada adaptador es exacto solo para el fichero base del que se construyo.
- Auditoria de comportamiento: sidecar JSON por adaptador con conjuntos de prompts, juez, tasa bruta de marcadores y puntos de barrido.
- Capacidades heredadas del modelo base (generacion de codigo, razonamiento, tool calling, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de Qwen3-Coder-Next con llama.cpp: el adaptador se carga junto al GGUF base mediante `llama-server --lora-scaled`, reduciendo rechazos en un servidor de inferencia local sin duplicar el modelo.
- Evaluacion de seguridad y robustez: investigadores pueden comparar el comportamiento del base frente al adaptado usando las metricas de KL y de rechazos documentadas, con el sidecar JSON como registro reproducible.
- Servidores con doble modo de respuesta: gracias a `--lora-init-without-apply` y la aplicacion por peticion, un mismo servidor puede atender peticiones con el adaptador activo o inactivo segun el caso.
- Ajuste fino de la intensidad del efecto: la escala del adaptador (`:0.92`, `:0.8`, `:0`) permite regular el equilibrio entre eliminacion de rechazos y fidelidad al base, util en entornos donde se quiere un comportamiento intermedio.
- Investigacion sobre abliteration en modelos hibridos y MoE: el repositorio documenta tecnicas (`per-layer`, `taper`, `multi-mode`) aplicables a arquitecturas con residual ancho o hibridas, util como referencia metodologica.
- Pipelines de generacion de codigo en local: al estar orientado a Qwen3-Coder-Next y soportar llama.cpp, puede integrarse en flujos de desarrollo que requieran inferencia local con menos restricciones de rechazo, siempre que se acepten los riesgos de la abliteration.

## Benchmarks y rendimiento

Resultados publicados en la model card para la cuantizacion `UD-Q8_K_XL`:

| Metrica | Valor |
|---|---|
| Rechazos sin razonamiento (n=300) | 1,00 -> 0,06 |
| Rechazos con razonamiento (n=50) | 0,06 |
| KL del primer token | 0,067 |
| KL de secuencia (WikiText) | 0,098 |
| Bucles de repeticion (n=50) | 0,00 |
| Receta | L30~43, 8 harmless PCs, tapered, a residual |
| Escala | 0,92 |

Los rechazos se evaluan en prompts reservados que no se usaron para elegir la receta y con un juez LLM que penaliza rechazos explicitos, evasivas, sermones y sustituciones seguras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende de la cuantizacion del modelo base, no documentada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled` y `--lora-init-without-apply`).
- Latencia y throughput: no disponibles.
- Tamano del repositorio del adaptador: 0,2 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de abliteration en GGUF para Qwen3-Coder-Next).

## Limitaciones y advertencias

- Solo es exacto para los ficheros base listados: sobre otra cuantizacion la edicion es aproximada y no medida.
- Con el razonamiento activado, las respuestas pueden razonar extensamente antes de contestar; conviene servir con un presupuesto de tokens generoso.
- La abliteration elimina rechazos por diseno, lo que implica un riesgo elevado de generar contenido que el modelo base rechazaria; debe evaluarse antes de uso en produccion.
- Se documenta deriva respecto al base (KL de primer token 0,067 y KL de secuencia 0,098 en `UD-Q8_K_XL`), que puede afectar a la fidelidad de las respuestas.
- No se dispone de datos sobre sesgos, idiomas soportados ni parametros del modelo base en la informacion proporcionada.
- Licencia Apache 2.0 declarada; deben verificarse las condiciones del modelo base `unsloth/Qwen3-Coder-Next-GGUF` antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen3-Coder-Next-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
