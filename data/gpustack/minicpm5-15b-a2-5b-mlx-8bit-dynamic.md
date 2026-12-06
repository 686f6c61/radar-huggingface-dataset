# gpustack/MiniCPM5-15B-A2.5B-MLX-8bit-dynamic

## Resumen

MiniCPM5-15B-A2.5B-MLX-8bit-dynamic es una cuantizacion en 8 bits de precision mixta del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por gpustack. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token (segun la nomenclatura A2.5B del nombre). La cuantizacion esta disenada especificamente para Apple Silicon y el framework MLX.

El objetivo del artefacto es permitir la ejecucion del modelo base en hardware Apple (chips de la serie M) reduciendo el peso de los pesos de aproximadamente 30 GB en BF16 a unos 15,32 GiB, manteniendo en BF16 las capas mas sensibles (lm_head, embed_tokens, normas y routers del MoE) y cuantizando el resto de proyecciones a 8 bits con empaquetado affine de group_size 64.

Es relevante para desarrolladores que quieran evaluar o desplegar un MoE de 15B en Macs con memoria unificada, usando herramientas como mlx-lm, genie, omlx o splash, sin necesidad de GPU dedicada. La licencia del modelo base es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (denominacion A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dynamic (MLX affine, group_size 64, metodo rtn); BF16 en lm_head, embed_tokens, normas y routers MoE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, alineado a cabecera de 64 bytes, 6 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (identificador `minicpm5_moe`), con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. Esta publicacion concreta no entrena el modelo: es una cuantizacion del checkpoint openbmb/MiniCPM5-15B-A2.5B. La model card no aporta detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento; esa informacion deberia consultarse en la model card del modelo base.

La innovacion tecnica de esta ficha es la estrategia de cuantizacion dinamica de precision mixta. Todas las proyecciones cuantizadas usan empaquetado affine estandar de MLX con `group_size = 64` y metodo `rtn` (round-to-nearest). Se preservan en BF16 el `lm_head` y `embed_tokens` (2 overrides), asi como las normas y los routers del MoE (`mlp.gate`, `e_score_correction_bias`), lo que evita degradar la seleccion de expertos y la capa de salida. Los pesos se empaquetan en safetensors alineados a cabecera de 64 bytes, sin claves de relleno virtual, y las precisiones por modulo se declaran en `config.json`. El resultado son aproximadamente 15,32 GiB de pesos repartidos en 6 shards.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: el ejemplo de la model card incluye generacion de una funcion Fibonacci en Python.
- Arquitectura MoE con ~2.500 millones de parametros activos, lo que reduce el coste de inferencia por token frente a un denso de 15B.
- Ejecucion nativa en Apple Silicon mediante MLX (mlx-lm, genie, omlx, splash).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada para esta ficha.

## Casos de uso

- Prototipado local en Mac: desarrolladores con un Mac de memoria unificada alta pueden servir el modelo con `genie serve` o `mlx_lm generate` para probar prompts y flujos conversacionales sin GPU dedicada.
- Asistente de codigo en el portatil: el modelo puede generar funciones y fragmentos de codigo (el ejemplo oficial es una funcion Fibonacci en Python) integrado en editores o scripts locales sobre MLX.
- Evaluacion de modelos MoE antes de invertir en infraestructura: al caber en estaciones Apple, permite comparar calidad y latencia del MoE frente a alternativas densas antes de desplegar en servidor.
- Generacion de texto por lotes en local: para tareas de resumen, reescritura o clasificacion de documentos en pequeno volumen, aprovechando la cuantizacion 8-bit para reducir huella de memoria.
- Base para experimentos de cuantizacion: la configuracion de precision mixta (BF16 en routers y capas de entrada/salida, 8-bit en el resto) sirve como referencia para estudiar el impacto de la cuantizacion en MoE.
- Despliegue en pipelines MLX existentes: integracion en flujos que ya usan mlx-lm, omlx o splash para tareas de generacion de texto en macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~15,32 GiB solo de pesos en 8-bit dynamic; hay que sumar overhead de KV cache y del runtime MLX, por lo que se recomienda al menos 24-32 GB de memoria unificada para contextos moderados.
- Hardware objetivo: Apple Silicon (serie M). El formato MLX no esta pensado para GPU NVIDIA ni para CPU x86 convencional.
- Cabe en consumer hardware Apple con memoria unificada suficiente (por ejemplo, Mac Studio o MacBook Pro de gama alta); no aplica a GPUs consumer tipo RTX.
- Opciones de despliegue: `genie serve`, `mlx-lm` (`python -m mlx_lm generate`), `omlx`, `splash`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpustack/MiniCPM5-15B-A2.5B-MLX-8bit-dynamic | 15,0B | ~2,5B | no disponible | safetensors MLX 8-bit | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B | ~2,5B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits puede introducir degradacion de calidad frente al checkpoint BF16 original, especialmente en tareas sensibles a precision numerica.
- El formato MLX limita el despliegue a ecosistema Apple Silicon; no es portable a vLLM, TGI ni llama.cpp sin conversion adicional.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la model card de esta cuantizacion; deben consultarse en el modelo base.
- Longitud de contexto no documentada en esta ficha, lo que impide planificar tareas de contexto largo con garantias.
- Repositorio con 0 descargas y 0 likes: poca validacion comunitaria, conviene verificar la integridad de los shards antes de usarlo en produccion.
- Licencia Apache 2.0 en el modelo base y en esta cuantizacion, lo que permite uso comercial, pero es recomendable revisar los terminos del modelo original por si hubiera condiciones adicionales.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/gpustack/MiniCPM5-15B-A2.5B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio MLX: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
