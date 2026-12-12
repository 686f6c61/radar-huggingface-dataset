# btbtyler09/Qwen4-35B-A3B-GPTQ-8bit

## Resumen

Qwen4-35B-A3B-GPTQ-8bit es una cuantizacion GPTQ de 8 bits del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La publica el usuario btbtyler09 y su proposito es reducir el peso en memoria del modelo base para hacer viable su despliegue en hardware modesto, en particular en cuatro GPU AMD MI100 (gfx908) mediante un fork especifico de vLLM para ROCm.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), orientado a tareas multimodales y de razonamiento. La cuantizacion mantiene en BF16 el encoder de vision, el modulo MTP (multi-token prediction), las capas de atencion lineal y la tabla de embeddings n-gram, mientras que el resto de pesos se comprime a 8 bits con group size 32 y esquema simetrico.

Es relevante ahora porque demuestra el despliegue de un MoE multimodal grande en hardware AMD de generacion anterior (MI100) usando vLLM sobre ROCm, un escenario poco cubierto por las herramientas habituales, y porque la licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion lineal y modulo MTP |
| Parametros totales | 56.823.261.843 (dato de safetensors); el nombre comercial indica 35B, discrepancia no aclarada en la model card |
| Parametros activos | 3B (segun el sufijo A3B del nombre); no confirmado en la model card |
| Longitud de contexto | 65.536 tokens (configurado como `--max-model-len` en el ejemplo de despliegue) |
| Tipos de cuantizacion | GPTQ 8-bit, group size 32, simetrico; vision encoder, MTP, capas de atencion lineal y tabla n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base. Por los tags y la configuracion de despliegue se deduce una arquitectura MoE con atencion lineal en algunas capas, un encoder de vision para entrada image-text-to-text y un modulo MTP (multi-token prediction) con cabezas actualizadas a la release de Qwen del 07-12-2026. La model card menciona tambien una tabla de embeddings n-gram que permanece en memoria de host fijada (pinned), lo que sugiere un mecanismo de decodificacion asistida por n-gramas.

La cuantizacion se realizo con GPTQModel v7.15.0 aplicando GPTQ de 8 bits con group size 32 y esquema simetrico. Se dejan en BF16 los componentes sensibles a la precision: encoder de vision, modulo MTP, capas de atencion lineal y tabla de embeddings n-gram. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con parser de razonamiento (`--reasoning-parser qwen4`) que sugiere un modo de pensamiento con etiquetas think.
- Procesamiento multimodal image-text-to-text mediante encoder de vision.
- Tool calling / function calling, habilitado con `--enable-auto-tool-choice` y parser `qwen4`.
- Decodificacion multi-token mediante modulo MTP.
- Soporte de conversaciones de contexto largo hasta 65.536 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal con imagenes: el modelo acepta entradas image-text-to-text, por lo que puede responder preguntas sobre capturas, diagramas o documentos escaneados en conversaciones multi-turno.
- Agentes con tool calling: el soporte nativo de function calling y el parser qwen4 permiten integrarlo en orquestadores de agentes que invocan APIs externas.
- Razonamiento multi-paso con modo de pensamiento: el parser de razonamiento separa los tokens de pensamiento de la respuesta final, util para pipelines que auditan el razonamiento.
- Procesamiento de documentos largos: con 65.536 tokens de contexto puede analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Despliegue en infraestructura AMD existente: el fork de vLLM para gfx908 permite reutilizar servidores con MI100 en lugar de migrar a NVIDIA.
- Servicio de inferencia con tensor parallelism: el ejemplo con `--tensor-parallel-size 4` sirve como plantilla para desplegar el modelo en un nodo de cuatro GPU con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el repo pesa 88,7 GB; con GPTQ 8-bit y componentes en BF16 se necesita aproximadamente esa cifra repartida entre GPU, mas unos 9,5 GiB por GPU de tabla n-gram en memoria de host fijada.
- RAM de host: alrededor de 100 GB recomendados para un servidor de 4 GPU.
- GPU validadas: 4x AMD MI100 (gfx908) con ROCm mediante la imagen `vllm-rocm-gfx908:v0.35.0rc0.dev-qwen4-r6-serve`.
- GPU consumer: no hay datos de despliegue en GPU consumer; el tamano de pesos hace improbable que quepa en una unica GPU de consumo.
- Despliegue: vLLM (fork ROCm para gfx908, con `--tensor-parallel-size 4`, `--attention-backend TRITON_ATTN` obligatorio en MI100 y `--compilation-config` con cudagraphs de decode). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el backend de atencion automatico es unas 10 veces mas lento que TRITON_ATTN en MI100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-8bit (esta ficha) | 56,8B totales / 3B activos (segun nombre) | 65.536 | Texto + imagen | Apache 2.0 | Hugging Face, vLLM ROCm gfx908 |
| Qwen/Qwen4-35B-A3B (base) | mismos parametros | no disponible | Texto + imagen | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay garantias de comportamiento en produccion.
- El despliegue esta validado unicamente en un fork de vLLM para AMD MI100 (gfx908); el soporte en otras plataformas no esta documentado.
- El uso de `--trust-remote-code` implica ejecutar codigo del repositorio, con el riesgo de seguridad asociado.
- La discrepancia entre el nombre comercial (35B) y los parametros reales de safetensors (56,8B) no se aclara en la model card.
- Los idiomas soportados no estan documentados.
- El backend de atencion automatico en MI100 es unas 10 veces mas lento; es obligatorio forzar TRITON_ATTN.
- La imagen Docker es un trabajo en curso segun el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y las dependencias del fork de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btbtyler09/Qwen4-35B-A3B-GPTQ-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GPTQModel: https://github.com/modelcloud/gptqmodel
- Perfil del autor: https://huggingface.co/btbtyler09
