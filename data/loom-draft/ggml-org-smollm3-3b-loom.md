# loom-draft/ggml-org-SmolLM3-3B-loom

## Resumen

`loom-draft/ggml-org-SmolLM3-3B-loom` es un paquete de despliegue para AMD Loom que empaqueta el checkpoint GGUF `SmolLM3-Q4_K_M.gguf` de `ggml-org/SmolLM3-3B-GGUF` en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tuning: es una portabilidad del GGUF original de SmolLM3-3B (3.000 millones de parametros, familia SmolLM3 de HuggingFace) al runtime Loom de ROCm/hrx-system, generada con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El paquete esta etiquetado como borrador ("draft runtime"): las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Su relevancia es acotada pero concreta: permite ejecutar SmolLM3-3B cuantizado en Q4_K_M sobre GPUs AMD via ROCm (objetivo declarado: Strix Halo, gfx1151) con una API compatible con OpenAI, aunque las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir en esa plataforma.

El repo tiene un tamano de 0,0 GB y apenas 8 descargas, lo que refleja su caracter experimental y su publicacion reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM3-3B, segun el modelo base) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado en programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM3-3B, un transformer denso de 3.000 millones de parametros desarrollado por HuggingFace. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base; esos detalles deben consultarse en la model card de `HuggingFaceTB/SmolLM3-3B`.

Lo especifico de este paquete es la capa de ejecucion: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, y `loom-serve` expone un endpoint `/v1/chat/completions` compatible con OpenAI. El paquete fija `max_tokens` a 4.096, admite 1 peticion concurrente y usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`). La opcion `completion_spin_ns=4294967295` activa espera activa en las finalizaciones de GPU, configuracion con la que se midieron las prestaciones de la tarjeta.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Entrada de imagen: no aplica.
- Entrada y salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta orientado a gfx1151 (Ryzen AI Max+ 395) y permite servir SmolLM3-3B cuantizado en Q4_K_M mediante ROCm sin depender de CUDA, usando `loom-serve` con `--device=amdgpu://`.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de agentes) a `http://127.0.0.1:8080` sin cambiar el codigo de integracion.
- Evaluacion de rendimiento de Loom frente a llama.cpp: la tarjeta define puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Asistente conversacional de contexto largo: con 40.960 tokens de ventana y 4.096 de salida, es adecuado para resumir documentos de decenas de miles de tokens en una sola peticion.
- Pruebas de integracion en Lemonade: el flujo `lemonade pull loom-draft/ggml-org-SmolLM3-3B-loom` permite incorporar el paquete a un entorno Lemonade una vez que la version de `hrx-loom` incluya el commit requerido.
- Banco de pruebas de kernels ROCm: las puertas `kernel_tests` y `kl` sirven para validar la fidelidad numerica de los kernels generados frente a una ejecucion f32 del mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", por lo que no hay evidencia registrada de ninguna de ellas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 3.000 millones de parametros en Q4_K_M, el peso del checkpoint ronda los 2 GB, pero el paquete no publica cifras de consumo de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante ROCm/hrx-system.
- GPU recomendadas: no disponibles; el paquete no menciona A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el unico dispositivo documentado es AMD gfx1151.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/ggml-org-SmolLM3-3B-loom`) y `loom-fetch` para descargar el paquete. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir en Strix Halo.
- Nota de compilacion: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `bbb57cca9b` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-SmolLM3-3B-loom` | 3B | 40.960 tokens | `.loom` + GGUF Q4_K_M | MIT | Borrador; requiere `loom-serve` compilado desde commit |
| `ggml-org/SmolLM3-3B-GGUF` | 3B | no disponible en esta ficha | GGUF | MIT | Publicado en Hugging Face |
| `HuggingFaceTB/SmolLM3-3B` | 3B | no disponible en esta ficha | safetensors | MIT | Publicado en Hugging Face |

La diferencia entre los tres no es de capacidad del modelo, sino de formato y runtime: el paquete Loom anade kernels y servidor ROCm, mientras que el GGUF de `ggml-org` y el checkpoint original de HuggingFace son los artefactos de referencia. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el propio autor advierte que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir el paquete; es imprescindible compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, etc.) tiene ejecucion registrada; la tarjeta indica que una puerta sin ejecucion registrada "no muestra evidencia".
- Rendimiento no medido: las cifras frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con paralelismo real.
- Tool calling, razonamiento y muestreo figuran como "no determinado", por lo que no se puede asumir su funcionamiento en pipelines de agentes.
- Licencia MIT: permisiva para uso comercial, pero el aviso de borrador y la ausencia de puertas de correccion hacen desaconsejable su uso en produccion sin validacion propia.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; deben evaluarse sobre el modelo base SmolLM3-3B.
- Idiomas soportados: no disponibles en la informacion del paquete.
- El paquete no modifica los pesos; cualquier limitacion del checkpoint `SmolLM3-Q4_K_M.gguf` (incluida la perdida de calidad por cuantizacion Q4_K_M) se traslada integra.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-SmolLM3-3B-loom
- Modelo base (GGUF): https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
