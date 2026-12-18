# loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom

## Resumen

`loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf`, publicado originalmente por OpenBMB. El paquete ha sido generado con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) y esta orientado a la ejecucion del modelo sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` y el servidor `loom-serve`.

El modelo subyacente es MiniCPM-V 4.7 en variante 35B-A3B, una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, cuantizada en Q4_K_M. El interes de este repositorio no reside en el modelo en si, sino en la comparativa de rendimiento frente a llama.cpp ROCm sobre Strix Halo: prefill hasta un 22 % superior en documentos de 2k tokens y decodificacion practicamente empatada en contexto corto, con una caida del 12 % en contexto de 32k.

Se trata de un paquete en estado de borrador (draft runtime): requiere una build concreta de `loom-serve` y no funciona todavia con la version publicada de hrx-loom 0.3.0 ni con Lemonade. Ademas, la capa Loom no soporta entrada de imagen, pese a que el modelo upstream es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer); detalles internos no disponibles |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | openbmb/MiniCPM-V-4.7-35B-A3B-gguf |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

El modelo subyacente, MiniCPM-V 4.7-35B-A3B de OpenBMB, emplea una arquitectura Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, lo que permite un coste de inferencia por token propio de un modelo de 3B manteniendo la capacidad de uno de 35B. El checkpoint se distribuye en GGUF con cuantizacion Q4_K_M. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este repositorio es de infraestructura, no de modelado: `loom-port` compila el grafo del GGUF a programas `.loom` ejecutables sobre el runtime `hrx-loom` para AMD ROCm, con kernels generados para el dispositivo. El preset de servicio usa espera activa de completions en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). La decodificacion especulativa no aplica: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. El paquete se genero con loom-port `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base MiniCPM-V 4.7, aunque no verificadas en este paquete.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream es multimodal.
- Tool calling / function calling: no determinado en la model card.
- Modo razonamiento (etiquetas think) y esfuerzo de razonamiento: no determinado / no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Concurrencia: 1 peticion simultanea; el benchmark de 4 streams figura como no medido.

## Casos de uso

- **Inferencia local en AMD Strix Halo**: el paquete esta optimizado para GPUs integradas Strix Halo con ROCm; su prefill es hasta un 22 % mas rapido que llama.cpp ROCm en documentos de 2k tokens, lo que lo hace adecuado para procesar prompts largos en equipos de consumo sin GPU discreta.
- **Asistentes conversacionales en local**: con 40.960 tokens de contexto por peticion y 4.096 tokens de salida maxima, puede sostener conversaciones multi-turno con historial extenso en un unico equipo.
- **Procesamiento de documentos largos**: el rendimiento de prefill se mantiene por encima de 1.200 tok/s incluso con 32k tokens de entrada (1.217,1 tok/s en el benchmark), util para resumir o extraer informacion de documentos extensos.
- **Prototipado de agentes con API OpenAI-compatible**: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin adaptadores, siempre que no se requieran imagenes ni concurrencia superior a 1.
- **Evaluacion comparativa de runtimes ROCm**: sirve como banco de pruebas para medir el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware.
- **Despliegue en entornos con requisitos de licencia permisiva**: la licencia MIT del paquete y del modelo base facilita su integracion en productos comerciales, sujeto a las condiciones del modelo upstream.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D01, limite de 85 W, Linux), frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 71,7 | +0 % |
| Decode, contexto 2k | 69,2 | -2 % |
| Decode, contexto 32k | 51,2 | -12 % |
| Prefill, documento 1k | 1.487,4 | +5 % |
| Prefill, documento 2k | 1.740,2 | +22 % |
| Prefill, documento 8k | 1.770,5 | +20 % |
| Prefill, documento 16k | 1.512,9 | +12 % |
| Prefill, documento 32k | 1.217,1 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (mediana de muestras por sesion: 4 muestras para decode_2k, 1 muestra para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; con 35B parametros en Q4_K_M el peso ronda los 20 GB, mas overhead de contexto y pool de memoria fijo.
- **GPU objetivo**: AMD Strix Halo (GPU integrada con memoria unificada), unica plataforma validada en el paquete.
- **GPU recomendadas**: no se documentan alternativas (A100, H100, RTX 4090); el runtime `hrx-loom` apunta a `amdgpu://`.
- **Consumer GPU**: no confirmado para GPUs discretas; el benchmark se realizo en Strix Halo a 85 W.
- **Opciones de despliegue**: `loom-serve` (build concreta desde loom-port `c78994a957`) o Lemonade (aun no compatible con este paquete). llama.cpp ROCm puede servir el mismo GGUF como alternativa.
- **Latencia y throughput**: decode 71,7 tok/s en prompt corto; prefill 1.740,2 tok/s en documento de 2k; 51,2 tok/s de decode tras 32k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B (GGUF, llama.cpp ROCm) | 35B totales / ~3B activos | 65.536 en el servidor de referencia (`-c 65536`) | MIT | GGUF en Hugging Face | Referencia de rendimiento; prefill hasta 22 % mas lento en 2k, decode 12 % mas rapido en 32k |
| MiniCPM-V-4.7-35B-A3B via Loom (este paquete) | 35B / ~3B | 40.960 por peticion | MIT | Paquete `.loom` en Hugging Face | Soporta solo texto; runtime en borrador |
| Otros modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- **Estado de borrador**: los programas requieren `loom-serve` compilado desde el commit `c78994a957` de loom-port; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- **Sin soporte de imagen**: Loom no soporta entrada de imagen aunque el modelo upstream es multimodal.
- **Sin evidencia de correccion**: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card; no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- **Concurrencia limitada a 1 peticion**; el rendimiento con 4 streams no se ha medido.
- **Caida de rendimiento en contexto largo**: -12 % de decode a 32k frente a llama.cpp.
- **Tool calling y modo razonamiento sin determinar**, lo que impide asumir su funcionamiento en produccion.
- **Idiomas no declarados**: no hay informacion sobre cobertura multilingue.
- **Riesgo de alucinacion y sesgos**: no documentados en la informacion disponible; aplican los del modelo base.
- **Licencia MIT**: permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint upstream de OpenBMB.
- **Solo AMD ROCm/Strix Halo**: no hay soporte documentado para CUDA ni para otras GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM-V-4.7-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50218585879
