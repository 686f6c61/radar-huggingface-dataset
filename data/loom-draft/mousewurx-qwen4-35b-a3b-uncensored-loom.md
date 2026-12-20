# loom-draft/MouseWurX-Qwen4-35B-A3B-Uncensored-loom

## Resumen

MouseWurX-Qwen4-35B-A3B-Uncensored-loom es un paquete de inferencia en formato Loom (`.loom` y un `model.json`) generado por el autor loom-draft a partir del checkpoint GGUF sin modificar `MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF`, en su variante `Q4_K_M`. No es un modelo nuevo: es un artefacto de despliegue que empaqueta el modelo base para ejecutarse en el runtime Loom de ROCm (hrx-system), orientado a GPUs AMD Strix Halo. El modelo subyacente, segun su nomenclatura, es un MoE de 35B de parametros totales con 3B activos, derivado de la familia Qwen4 y con ajuste "uncensored".

Su relevancia es de infraestructura mas que de investigacion: demuestra la portabilidad de un GGUF a un runtime alternativo a llama.cpp sobre hardware AMD, con un benchmark publicado frente a llama.cpp ROCm en Strix Halo a 85 W. La generacion se hizo con `loom-port` (solo el generador, sin LLM en el bucle) y el paquete se publica con licencia MIT. El modelo tiene 96 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura del modelo base; detalles no disponibles) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde, por nomenclatura, a un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos por token, de la familia Qwen4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base; el ajuste "Uncensored" indica una modificacion del comportamiento de rechazo, pero no se documenta el metodo.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila el GGUF a programas `.loom` mediante `loom-port` (commit `85a695125d`, construido contra ROCm/hrx-system `cffb8e5e85`). El preset habilita espera activa de completions en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de loom-port. No hay head MTP en el GGUF ni drafter publicado, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card; no se documenta el esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin head MTP ni drafter).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Chat local en GPU AMD Strix Halo: el paquete esta optimizado para este hardware concreto y permite servir un MoE de 35B en Q4_K_M con 58,4 tok/s de decodificacion en prompt corto, suficiente para asistencia interactiva en local.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion se pueden resumir o consultar informes extensos en una sola pasada, aunque el prefill es lento (167 tok/s en documentos de 1k a 32k).
- Evaluacion de runtimes alternativos a llama.cpp: util para equipos que quieren medir el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas condiciones de hardware.
- Experimentacion con modelos "uncensored": el ajuste elimina parte de los rechazos del modelo base, lo que lo hace adecuado para investigacion sobre comportamiento de modelos sin filtros, con las advertencias legales y de seguridad correspondientes.
- Prototipos de API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede integrar como backend en aplicaciones existentes que ya hablan el protocolo de OpenAI sin cambiar el cliente.
- Benchmarking de decodificacion multi-stream: el paquete documenta el caso de 4 flujos concurrentes, util para estimar el rendimiento agregado en despliegues con varias peticiones.

## Benchmarks y rendimiento

Rendimiento publicado en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1412` en AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 58,4 | +7 % |
| Decode tok/s, contexto 2k | 56,9 | +7 % |
| Decode tok/s, contexto 32k | 57,6 | +16 % |
| Prefill tok/s, documento 1k | 167,1 | -84 % |
| Prefill tok/s, documento 2k | 166,4 | -85 % |
| Prefill tok/s, documento 8k | 168,9 | -85 % |
| Prefill tok/s, documento 16k | 167,7 | -85 % |
| Prefill tok/s, documento 32k | 166,8 | -85 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. La roofline no se calculo. La medicion es del 2026-12-20 en un runner X2-LA03-S03-D01 con Linux y hrx-loom `loom-serve` desde loom-port `85a695125d`. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20 GB de pesos, pero la model card no publica la cifra.
- GPU objetivo: AMD Strix Halo (iGPU con memoria unificada), segun los benchmarks a 85 W en runners DevLab Dispatch.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el runtime Loom esta construido contra ROCm.
- Opciones de despliegue: `loom-serve` desde hrx-loom 0.3.0 (requiere compilar desde el commit de loom-port indicado) o Lemonade mediante `lemonade pull loom-draft/MouseWurX-Qwen4-35B-A3B-Uncensored-loom` (aunque la model card advierte de que las versiones publicadas de Lemonade todavia no pueden servirlo).
- Latencia y throughput: decodificacion de 56,9 a 58,4 tok/s y prefill de 166,4 a 168,9 tok/s segun el benchmark en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

No se dispone de datos de calidad del modelo base ni de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La unica comparativa disponible es de rendimiento de runtime frente a llama.cpp ROCm con el mismo GGUF:

| Criterio | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Decode tok/s (prompt corto) | 58,4 | ~54,6 (inferido del margen +7 %) |
| Decode tok/s (contexto 32k) | 57,6 | ~49,7 (inferido del margen +16 %) |
| Prefill tok/s (1k) | 167,1 | ~1.044 (inferido del margen -84 %) |
| Hardware | AMD Strix Halo, 85 W | AMD Strix Halo, 85 W |
| Licencia | MIT | MIT |

Los valores de llama.cpp son estimaciones derivadas de los margenes publicados, no cifras medidas directamente en la model card.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card, por lo que no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- El prefill es entre un 84 % y un 85 % mas lento que llama.cpp, lo que penaliza el procesamiento de documentos largos.
- Solo admite 1 peticion concurrente y un maximo de 4.096 tokens de salida.
- Tool calling, razonamiento y muestreo figuran como "no determinados".
- La entrada de imagen del modelo original no esta soportada por Loom.
- El ajuste "Uncensored" reduce los rechazos del modelo base, lo que implica riesgo de generar contenido danino o inapropiado; requiere controles adicionales en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- La licencia MIT cubre el paquete, pero no se documentan las condiciones del modelo base mas alla de su propia licencia.
- La comparativa de rendimiento se midio en un unico tipo de hardware (Strix Halo) y los runners difieren entre sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MouseWurX-Qwen4-35B-A3B-Uncensored-loom
- Modelo base: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50591535707

Nota: los resultados de busqueda web devueltos corresponden a Loom (la aplicacion de grabacion de pantalla) y a Loom (la marca de ropa), no relacionados con este paquete de inferencia; se han descartado por no ser relevantes.
