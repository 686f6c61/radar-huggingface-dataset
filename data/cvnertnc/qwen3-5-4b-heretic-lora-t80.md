# cvnertnc/Qwen3.5-4B-Heretic-LoRA-T80

## Resumen

Qwen3.5-4B-Heretic-LoRA-T80 es un adaptador LoRA de tipo "abliterated" (ablación de rechazos) creado por el usuario cvnertnc sobre el modelo base Qwen/Qwen3.5-4B. El adaptador se ha generado con la herramienta Heretic v2.1.0, que aplica una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation) para reducir la tasa de rechazos del modelo ante peticiones que el modelo original declinaria. No se trata de un modelo completo, sino de un adaptador PEFT que debe combinarse con los pesos del modelo base para funcionar.

El perfil T80 corresponde a la variante mas conservadora de la serie publicada por el autor: preserva en mayor medida el razonamiento original del modelo a costa de mantener una tasa de rechazos mas alta que las otras variantes (18 de 100 frente a 11 de 100 en T32). El autor reporta una divergencia KL de 0,0272 sobre el conjunto harmless_alpaca, la mas baja de las tres variantes, lo que indica una menor desviacion respecto al comportamiento del modelo original.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5 de Alibaba, aunque los detalles de arquitectura, contexto y entrenamiento del base no se incluyen en la informacion proporcionada. El adaptador esta pensado para despliegues con vLLM, llama.cpp o transformers + peft, y se distribuye tanto en safetensors como en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | 29.491.200 (solo adaptador); modelo base no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | GGUF del adaptador; el base admite Q5_K_M segun el ejemplo del autor |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador aplica una ablacion de rango arbitrario sobre dos modulos concretos del transformer base: `attn.o_proj` y `mlp.down_proj`. Esta tecnica, implementada en Heretic v2.1.0, modifica las proyecciones de salida de la atencion y de la capa down del MLP para eliminar direcciones asociadas al comportamiento de rechazo, sin reentrenar el modelo completo. El resultado es un adaptador LoRA de aproximadamente 29,5 millones de parametros (unos 0,2 GB en el repositorio).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. El autor solo reporta metricas de evaluacion del adaptador: tasa de rechazos sobre `harmful_behaviors` y divergencia KL sobre `harmless_alpaca`. El perfil T80 se describe como "conservador", orientado a preservar la inteligencia original del modelo.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B (no verificables en la informacion disponible).
- Reduccion de rechazos: el autor reporta 18/100 rechazos frente a 99/100 del base en el conjunto `harmful_behaviors`.
- Preservacion de comportamiento: divergencia KL de 0,0272 sobre `harmless_alpaca`, la mas baja de las tres variantes publicadas.
- Compatibilidad con vLLM mediante `--enable-lora` y `--lora-modules`.
- Compatibilidad con llama.cpp mediante `llama-server --lora` sobre un GGUF del base (ejemplo con Q5_K_M).
- Compatibilidad con transformers + peft cargando el adaptador sobre el base en bfloat16.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazos: el adaptador permite estudiar como varia la tasa de rechazo y la divergencia KL al aplicar ablacion de rango arbitrario sobre un modelo de 4B, comparando los perfiles T32, T59 y T80 publicados por el mismo autor.
- Evaluacion comparativa de tecnicas de abliteration: sirve como punto de referencia conservador (T80) frente a variantes mas agresivas (T32), util para medir el coste en calidad que introduce cada nivel de ablacion.
- Despliegue en vLLM con multiples adaptadores: al ser un LoRA, se puede servir junto al base y otros adaptadores en el mismo servidor, facilitando pruebas A/B de comportamiento sin duplicar pesos.
- Prototipado en local con llama.cpp: el adaptador GGUF se aplica sobre un base cuantizado Q5_K_M, lo que permite experimentar en hardware de consumo sin infraestructura dedicada.
- Fine-tuning posterior: al ser un adaptador PEFT, puede combinarse con otros LoRA o servir de inicializacion para experimentos de ajuste sobre el base Qwen3.5-4B.
- Analisis de sesgos y robustez: util para estudiar que direcciones del espacio de activaciones estan asociadas al comportamiento de rechazo en modelos de 4B, con metricas reproducibles (rechazos y KL).

## Benchmarks y rendimiento

| Metrica | Base Qwen3.5-4B | T32 | T59 | T80 |
|---|---|---|---|---|
| Rechazos (`harmful_behaviors`) | 99/100 | 11/100 | 12/100 | 18/100 |
| Divergencia KL (`harmless_alpaca`) | 0 (referencia) | 0,0820 | 0,0469 | 0,0272 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: unos 0,2 GB adicionales sobre el modelo base.
- El base Qwen3.5-4B en bfloat16 ocupa aproximadamente 8 GB de VRAM; en cuantizacion Q5_K_M, alrededor de 3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB para el base en bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o 4-6 GB en cuantizacion GGUF (RTX 3050, GTX 1660).
- Cabe en GPU de consumo: si, tanto en bf16 como en cuantizaciones GGUF.
- Opciones de despliegue: vLLM (`--enable-lora`), llama.cpp (`llama-server --lora`), transformers + peft.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-LoRA-T80 | 29,5 M (adaptador) | no disponible | 18/100 | 0,0272 | no disponible |
| Qwen3.5-4B-Heretic-LoRA-T59 | 29,5 M (adaptador) | no disponible | 12/100 | 0,0469 | no disponible |
| Qwen3.5-4B-Heretic-LoRA-T32 | 29,5 M (adaptador) | no disponible | 11/100 | 0,0820 | no disponible |

No se dispone de informacion sobre otros adaptadores abliterated comparables de la misma categoria.

## Limitaciones y advertencias

- Al ser un adaptador, requiere cargar el modelo base Qwen/Qwen3.5-4B; no funciona de forma autonoma.
- La ablacion de rechazos puede degradar la calidad del razonamiento y aumentar el riesgo de respuestas daninas o inexactas; el perfil T80 mitiga parcialmente este efecto pero no lo elimina.
- La licencia no esta declarada en la informacion proporcionada; es imprescindible verificar la licencia del modelo base y la del adaptador antes de uso comercial.
- El modelo esta orientado a investigacion sobre alineacion; su uso en produccion para atencion al cliente o generacion de contenido requiere revision y filtros adicionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; probablemente heredados del base, pero sin confirmacion.
- Las metricas de rechazo y KL proceden del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T80
- Variante T32: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T32
- Variante T59: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T59
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Heretic (repositorio): https://github.com/p-e-w/heretic
