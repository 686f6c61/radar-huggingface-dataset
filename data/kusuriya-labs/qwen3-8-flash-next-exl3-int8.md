# kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8

## Resumen

Qwen3.8-Flash-Next-EXL3-INT8 es una cuantizacion comunitaria del modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario kusuriya-labs. No se trata de un modelo entrenado desde cero, sino de una redistribucion de pesos cuantizados en formato EXL3-INT8 (4.01 bpw y 3.05 bpw) junto con una tabla PLE (Per-Layer Embedding / N-gram) de 4 bits, pensada para el motor de inferencia `shelf` desarrollado por el mismo autor. El repositorio usa ramas Git (`--revision`) para separar el cuerpo del modelo de la tabla PLE complementaria.

El modelo base es un transformer multimodal de tipo image-text-to-text, con arquitectura MoE segun se deduce de las referencias a `shared_expert`, `moe-host-experts` y componentes MTP (multi-token prediction) en la model card. La cuantizacion busca reducir el peso del checkpoint original hasta 48,41 GiB (variante 3.05bpw) o 62,58 GiB (4bpw), manteniendo capas sensibles en 5 bits (self_attn, shared_expert, mtp) y protegiendo el LM head, la torre de vision y el modulo MTP con precisiones especificas.

La relevancia de esta publicacion es doble: por un lado, ofrece una via para ejecutar un modelo de gran tamano en hardware AMD ROCm (se menciona una R9700 en configuracion single-GPU con `--moe-host-experts`); por otro, documenta un formato propietario (`ngram-q` v1) que no es compatible con Transformers, vLLM ni ExLlamaV3 estandar, lo que restringe su uso al ecosistema `shelf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con componentes MoE y MTP; detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 4.01 bpw y 3.05 bpw; tabla PLE en `ngram-q` v1 (4-bit Lloyd-Max + escala FP16 por fila); `embed_tokens` en Int8W32 |
| Idiomas soportados | en, ja |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | EXL3-INT8 (`mul1 = 0x00DCD12D`) y `ngram-q`; no compatible con safetensors estandar de Transformers |
| Tamano del repo | 264,3 GB (incluye todas las ramas) |
| Tamano por rama | 4bpw: 62,58 GiB; 3.05bpw: 48,41 GiB; ple-ngram4: 24,44 GiB |
| Motor de inferencia | `shelf` (C++), ROCm |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer multimodal de Qwen (Alibaba) orientado a tareas image-text-to-text. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo original y no se incluye aqui. Lo que si se documenta es la presencia de modulos `self_attn`, `shared_expert` (indicativo de arquitectura MoE) y `mtp` (multi-token prediction), asi como una torre de vision cuantizada de forma independiente.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion EXL3-INT8 combinado con una tabla PLE (Per-Layer Embedding / N-gram) de 320.001.446 filas, 16 cabezas y 160 dimensiones, cuantizada con Lloyd-Max de 4 bits y escala FP16 por fila. La tabla PLE se usa como companion del cuerpo del modelo y debe desplegarse en el mismo directorio. La cuantizacion protege capas sensibles a 5 bits (self_attn, shared_expert, mtp) y reduce LM head, vision y MTP a 5 o 6 bits segun la variante. Segun el autor, la variante 3.05bpw mejora el PPL un 0,093 % respecto a la version anterior gracias a esa proteccion a 5 bits.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general; las capacidades exactas de razonamiento no se detallan en la informacion disponible.
- Procesamiento de imagen y texto (image-text-to-text): pipeline declarado en Hugging Face, con torre de vision cuantizada a 5 o 6 bits.
- Prediccion multi-token (MTP): modulo `mtp` presente en los pesos, orientado a decodificacion especulativa o generacion acelerada.
- Soporte multilingue limitado: las etiquetas de idioma solo declaran ingles y japones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware AMD ROCm: la variante 3.05bpw con `--moe-host-experts` permite ejecutar el modelo en una unica GPU R9700, lo que lo hace util para laboratorios con infraestructura AMD y sin acceso a clusters NVIDIA.
- Investigacion sobre cuantizacion extrema: sirve como referencia para estudiar el impacto de EXL3-INT8 a 3-4 bpw sobre un modelo multimodal grande, comparando PPL y calidad frente al checkpoint original.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse para extraer informacion de capturas, formularios o diagramas en flujos internos, siempre que se acepte el formato `shelf`.
- Evaluacion de tablas PLE / N-gram: la tabla `ple-ngram4` permite experimentar con embeddings por capa y decodificacion basada en n-gramas en un entorno controlado.
- Pruebas de decodificacion especulativa: el modulo MTP cuantizado posibilita medir la ganancia de throughput de la prediccion multi-token en `shelf`.
- Reproduccion de pipelines de cuantizacion: el repositorio documenta comandos de descarga, verificacion SHA-256 y arranque del servidor, lo que facilita replicar el proceso en otros modelos Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la mejora de perplejidad del 0,093 % de la variante 3.05bpw frente a una version anterior del mismo autor, y el error relativo L2 de la tabla PLE (media 0,0923, maximo 0,0926).

## Requisitos de hardware

- VRAM estimada: la variante 3.05bpw ocupa 48,41 GiB de pesos; con overhead de KV cache y tabla PLE (24,44 GiB adicionales) se requiere un minimo practico de 80 GB, aunque `--moe-host-experts 384` permite descargar expertos a RAM del host y reducir la VRAM efectiva.
- La variante 4bpw ocupa 62,58 GiB de pesos, por lo que necesita al menos 96 GB de VRAM si se mantiene todo en GPU.
- GPU recomendadas: AMD Radeon R9700 (mencionada explicitamente por el autor para la variante 3.05bpw); no se documentan GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: no en configuracion completa; solo con offload de expertos a RAM del host.
- Opciones de despliegue: exclusivamente `shelf` (servidor C++ del autor); no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (original) | no disponible | no disponible | safetensors | qwen-community-1.0 | Transformers, vLLM, TGI |
| Qwen3.8-Flash-Next-EXL3-INT8 4bpw | mismo base | no disponible | EXL3-INT8 | qwen-community-1.0 | solo `shelf` |
| Qwen3.8-Flash-Next-EXL3-INT8 3.05bpw | mismo base | no disponible | EXL3-INT8 | qwen-community-1.0 | solo `shelf` |

No se dispone de datos de benchmarks para comparar el rendimiento frente al modelo original ni frente a otras cuantizaciones comunitarias.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos usan formatos propietarios (`mul1 = 0x00DCD12D` y `ngram-q` v1) que no cargan en Transformers, vLLM ni ExLlamaV3; el unico motor soportado es `shelf`.
- Ecosistema inmaduro: `shelf` es un proyecto del mismo autor, con pocas descargas (9) y sin validacion externa conocida.
- Idiomas limitados: solo ingles y japones declarados; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia: Qwen Community License 1.0 impone condiciones adicionales para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- Perdida de precision: la cuantizacion a 3,05 bpw y la tabla PLE a 4 bits implican degradacion respecto al modelo original, aunque el autor reporta una mejora de PPL frente a su version previa.
- Requisitos de almacenamiento: el repositorio completo ocupa 264,3 GB; es necesario descargar ramas especificas con `--revision`.
- Verificacion manual: la integridad de la tabla PLE debe comprobarse con `SHA256SUMS.ngram4.txt` antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor `shelf`: https://github.com/kusuriya-labs/shelf
- Licencia Qwen Community 1.0: incluida en el repositorio como `LICENSE`
- Model card del modelo original: incluida como `SOURCE_MODEL_CARD.md`
