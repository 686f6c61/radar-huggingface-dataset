# JohnMikron/Olala-v1.0-mini-7A1B-Opinel-N8-GGUF

## Resumen

Olala-v1.0-mini-7A1B-Opinel-N8-GGUF es una distribucion en formato GGUF del modelo Olala-v1.0-mini-7A1B, un modelo hibrido de tipo MoE desarrollado originalmente por OVHcloud (OVHai LLM) bajo licencia Apache 2.0. Esta version concreta ha sido cuantizada por JohnMikron a partir de la edicion de pesos realizada por maurienne-ai (Opinel-N8), que corrige bucles de repeticion, reduce rechazos excesivos y mejora la recuperacion en contextos largos sin alterar la arquitectura ni la plantilla de chat.

El modelo combina capas de tipo Mamba con mezcla de expertos (MoE) y esta disenado para tareas de razonamiento, generacion de texto y tool calling. Cuenta con aproximadamente 6.775 millones de parametros totales (7A1B indica 7 mil millones totales con 1 mil millones activos por token, aunque este dato no se confirma explicitamente en la informacion disponible). Su relevancia actual radica en que ofrece un rendimiento solido en GPU de consumo (RTX 3060 12 GB) con velocidades de decodificacion de hasta 149 tokens por segundo en cuantizacion Q6_K.

La particularidad principal es que requiere un fork especifico de llama.cpp (OVHai-LLM/llama.cpp o JohnMikron/llama.cpp con la rama feat/olala-fast-cuda), ya que las builds estandar de llama.cpp y LM Studio no reconocen la arquitectura "olala". Esto limita su adopcion inmediata pero habilita un rendimiento optimizado en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + MoE (transformer con capas de estado espacial y mezcla de expertos) |
| Parametros totales | 6.775.272.608 (segun safetensors); 6.773.124.360 segun la model card (945 tensores) |
| Parametros activos | 1B aproximados (indicado por el sufijo 7A1B; no confirmado explicitamente) |
| Longitud de contexto | 32.768 tokens (valor usado en llama-server con -c 32768); soporta needle-in-a-haystack a 64k segun la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 y W8A16 INT8 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Mamba (modelos de espacio de estados) con bloques de mezcla de expertos (MoE), segun indican las etiquetas y la model card. Esta combinacion busca eficiencia computacional en inferencia (menos parametros activos por token) manteniendo capacidad representacional. La model card menciona tensores especificos como ffn_latent_up, ffn_up_exps, ffn_down_exps, ffn_down_shexp y attn_output, lo que confirma la presencia de capas de atencion junto a las de estado espacial y expertos.

El entrenamiento original corresponde a OVHcloud (OVHai LLM), aunque no se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La edicion de pesos Opinel-N8 realizada por maurienne-ai es una intervencion quirurgica sobre los pesos que elimina bucles de repeticion (de 23-67% a 0.0%), reduce rechazos excesivos y mejora la recuperacion en contextos largos (de 20/30 a 27/30 en needle-in-a-haystack a 64k). Esta edicion no modifica la arquitectura ni la plantilla de chat. La cuantizacion a GGUF se realizo reconstruyendo exactamente los 374 tensores INT8 a BF16 y aplicando reglas de cuantizacion NaN-safe de OVHcloud.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modos de esfuerzo configurables (disabled, medium, high) mediante reasoning_effort.
- Tool calling / function calling (segun etiquetas del modelo).
- Razonamiento multi-paso y soporte para agentes.
- Recuperacion en contextos largos (needle-in-a-haystack a 64k con 27/30 aciertos tras la edicion Opinel-N8).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo de razonamiento con etiquetas think (mencionadas en la model card como reasoning).
- Compatibilidad con endpoints OpenAI a traves de llama-server.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens (y recuperacion a 64k), lo que permite mantener historiales largos de interaccion sin perder informacion relevante. Su modo de razonamiento configurable ayuda a equilibrar latencia y calidad segun la consulta.

- Generacion de codigo en produccion: soporta tool calling, lo que permite integrarlo en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches. La cuantizacion Q5_K_M ofrece un equilibrio adecuado entre precision y velocidad (146 t/s en RTX 3060).

- Asistentes de razonamiento multi-paso: con el modo reasoning_effort en "high", el modelo puede descomponer problemas complejos en pasos intermedios, util para analisis de datos, planificacion o resolucion de incidencias tecnicas.

- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 12 GB de VRAM (Q5_K_M ocupa 5.57 GiB), es viable en equipos con RTX 3060, 4060 Ti o superiores, permitiendo inferencia local sin depender de la nube.

- Servidor de API compatible con OpenAI: mediante llama-server se puede exponer un endpoint /v1/chat/completions para integrar el modelo en aplicaciones existentes que ya consumen APIs de OpenAI, facilitando la migracion o el fallback local.

- Procesamiento de documentos largos: la ventana de 32k tokens y la mejora en recuperacion a 64k permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.

- Prototipado rapido de agentes: la combinacion de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan calculos o navegan por bases de conocimiento con un modelo ligero y desplegable en local.

## Benchmarks y rendimiento

Rendimiento medido en Windows 11 con NVIDIA GeForce RTX 3060 12GB (sm_86) usando llama-bench -p 32,128,512 -n 128 -ngl 99 -r 5:

| Fichero | Cuantizacion | Tamano | pp32 (t/s) | pp128 (t/s) | pp512 (t/s) | tg128 (t/s) |
|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 (safe2) | 6.40 GiB | 641.02 | 877.84 | 1069.57 | 125.88 |
| Q6_K | Q6_K | 5.87 GiB | 552.47 | 855.89 | 1066.53 | 149.21 |
| Q5_K_M | Q5_K_M | 5.57 GiB | 523.42 | 846.87 | 996.38 | 146.50 |
| Q4_K_M | Q4_K_M | 5.30 GiB | 500.02 | 849.88 | 998.38 | 148.69 |
| Q3_K_M | Q3_K_M | 4.94 GiB | 603.57 | 355.17 | 508.23 | 109.15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de velocidad y las mejoras cualitativas de la edicion Opinel-N8 (reduccion de bucles de repeticion y mejora en needle-in-a-haystack).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4.94 GiB (Q3_K_M) y 6.40 GiB (Q8_0) solo para los pesos; se recomienda al menos 8 GB de VRAM para contexto moderado y 12 GB para contexto completo de 32k.
- GPU recomendadas: RTX 3060 12GB (medido), RTX 4060 Ti 16GB, RTX 4070, RTX 4080, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12GB y superiores. En GPUs con 8 GB habria que usar cuantizaciones Q3_K_M o Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp (fork OVHai-LLM/llama.cpp o JohnMikron/llama.cpp rama feat/olala-fast-cuda), llama-cli, llama-server (API compatible OpenAI). No es compatible con builds estandar de llama.cpp ni LM Studio.
- Latencia y throughput estimados: en RTX 3060 12GB, Q6_K alcanza 149.21 t/s en generacion (tg128) y 1066.53 t/s en prefill (pp512). Q5_K_M ofrece 146.50 t/s en generacion. La build fast CUDA incluye una mejora de ~11x en velocidad de decodificacion segun el PR #8.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar para comparar directamente con otros modelos de la misma categoria. Se ofrece una comparacion estructural con alternativas plausibles de tamano similar (los datos de rendimiento de los competidores no estan disponibles en la informacion proporcionada):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-Opinel-N8-GGUF | 6.775M totales (1B activos aprox.) | 32k (64k en NIAH) | Apache 2.0 | GGUF | Requiere fork de llama.cpp |
| Mistral 7B | 7.3B | 8k-32k | Apache 2.0 | safetensors, GGUF | Ecosistema estandar, sin fork |
| Qwen2.5-7B | 7.6B | 32k-128k | Apache 2.0 | safetensors, GGUF | Soporte amplio en llama.cpp |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community | safetensors, GGUF | Requiere aceptacion de licencia |

La principal diferencia de Olala frente a estos es su arquitectura hibrida Mamba+MoE, que busca mayor eficiencia por token activo, y su dependencia de un fork especifico de llama.cpp, lo que reduce la portabilidad frente a los modelos citados.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (OVHai-LLM/llama.cpp o JohnMikron/llama.cpp feat/olala-fast-cuda). Las builds estandar de llama.cpp y LM Studio no reconocen la arquitectura "olala" y fallan con "unknown model architecture: 'olala'".
- Los binarios precompilados de Windows CUDA 12.8 solo cubren RTX 30xx/40xx; otras GPUs requieren compilacion desde fuente.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingue adecuado.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas de conocimiento y codigo no esta cuantificada.
- La edicion Opinel-N8 modifica pesos quirurgicamente; aunque la model card reporta 0 bucles de repeticion y 0 NaNs en las pruebas realizadas, no se dispone de una evaluacion independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork de llama.cpp puede complicar el cumplimiento en entornos productivos que exijan builds estandar.
- El contexto maximo practico en llama-server se configura a 32.768 tokens; la recuperacion a 64k se reporta en pruebas de needle-in-a-haystack pero no se garantiza como ventana operativa completa.
- El tamano del repo (30.2 GB) incluye todas las cuantizaciones; descargar solo el fichero deseado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/JohnMikron/Olala-v1.0-mini-7A1B-Opinel-N8-GGUF
- Modelo base original: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Edicion de pesos Opinel-N8: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N8
- Fork llama.cpp OVHai-LLM: https://github.com/OVHai-LLM/llama.cpp
- PR #8 (fast CUDA): https://github.com/OVHai-LLM/llama.cpp/pull/8
- Fork JohnMikron llama.cpp (feat/olala-fast-cuda): https://github.com/JohnMikron/llama.cpp/tree/feat/olala-fast-cuda
- Binarios precompilados Windows CUDA 12.8: https://github.com/JohnMikron/llama.cpp/releases/tag/olala-fast-cuda-v1
- Perfil GitHub de JohnMikron: https://github.com/JohnMikron
