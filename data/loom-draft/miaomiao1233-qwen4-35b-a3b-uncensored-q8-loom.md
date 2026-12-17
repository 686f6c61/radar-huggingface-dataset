# loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom

## Resumen

`loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF`, concretamente del fichero cuantizado `UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf`. No es un modelo nuevo: es un artefacto de despliegue que traduce los pesos GGUF originales a un runtime especifico de AMD (ROCm/hrx-system) para GPU Strix Halo (gfx1151).

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE (denominacion A3B, es decir, aproximadamente 3B de parametros activos por token), en una variante "Uncensored" y cuantizada a Q8 en el checkpoint original, aunque el fichero efectivamente empaquetado en este Loom es `UD-Q4_K_XL`. La relevancia de este paquete es de infraestructura: demuestra la portabilidad de un GGUF a un runtime alternativo a llama.cpp sobre hardware AMD Ryzen AI Max+ 395, con API compatible con OpenAI.

El paquete se publica como borrador (draft runtime): segun la propia model card, la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, y requiere compilar `loom-serve` desde un commit concreto de loom-port. No hay descargas ni likes registrados en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominacion A3B del modelo base; detalles de capas no disponibles) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | ~3B (segun la denominacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF empaquetado); el checkpoint base se anuncia como Q8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) convertido a programas `.loom` y `weights.loom` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B de parametros totales y aproximadamente 3B activos, segun la nomenclatura `Qwen4-35B-A3B`. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. El sufijo "Uncensored" indica un ajuste que elimina o relaja los filtros de rechazo del modelo original, pero no se documenta el procedimiento de ajuste.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels especificos para la GPU Strix Halo a partir del GGUF, sin LLM en el bucle. La model card incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp, pero todas aparecen como "not yet re-measured" para Strix Halo en esta version, por lo que no hay evidencia registrada de correccion numerica.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; no hay evidencia registrada sobre esfuerzo de razonamiento.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo "uncensored": el ajuste del modelo base relaja los rechazos, pero no se documenta el alcance exacto.

## Casos de uso

- Inferencia local en equipos con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete permite servir el modelo en la GPU integrada mediante `loom-serve` o Lemonade, sin depender de llama.cpp ni de CUDA, lo que resulta adecuado para estaciones de trabajo con memoria unificada grande.
- Evaluacion comparativa de runtimes: al incluir puertas de correccion frente a llama.cpp (`golden`, `compare`, `kl`, `sampling`), sirve para medir la fidelidad numerica de Loom frente al runtime de referencia sobre el mismo GGUF.
- Prototipado de asistentes conversacionales con API OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin cambios de codigo, con contexto de 40.960 tokens y 4.096 de salida.
- Experimentacion con modelos sin filtros de rechazo: la variante "Uncensored" del modelo base es util para investigacion sobre comportamiento de rechazo y seguridad, siempre que se asuma la licencia MIT y las implicaciones de contenido.
- Despliegue en entornos con memoria unificada: al ser un MoE de ~3B activos sobre 35B totales, el coste de computo por token es bajo comparado con un denso de 35B, lo que encaja en hardware de gama de escritorio con gran capacidad de memoria.
- Integracion en pipelines de investigacion sobre runtimes emergentes: el paquete documenta versiones exactas (`loom-port c78994a957`, `hrx-system 4804a0259e`, `loom-card/3`) y permite reproducir la generacion de programas `.loom` desde el GGUF fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp para Strix Halo "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es un MoE de 35B en cuantizacion `UD-Q4_K_XL` (aproximadamente 4 bits por peso), lo que situa el peso en torno a 18-20 GB, pero no se confirma en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada.
- GPU recomendadas: exclusivamente AMD Strix Halo segun la model card; no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: `loom-serve` compilado desde el commit `c78994a957` de loom-port (la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia), o Lemonade tras `lemonade pull loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom`.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom` | 35B totales, ~3B activos (MoE) | 40.960 tokens (preset Loom) | Loom (`.loom`) | MIT | Borrador, 0 descargas |
| `miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF` (modelo base) | 35B totales, ~3B activos (MoE) | no disponible | GGUF | MIT (segun este paquete) | Publicado en Hugging Face |
| Qwen4-35B-A3B estandar (no verificado en la informacion) | 35B totales, ~3B activos (MoE) | no disponible | safetensors / GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas. La comparativa relevante es de formato y runtime: este paquete es una conversion de un GGUF a Loom para hardware AMD, no un modelo con mejoras de calidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte que hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia y que es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: todas las puertas de correccion frente a llama.cpp aparecen como "not yet re-measured" en Strix Halo; no hay garantia registrada de fidelidad numerica.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Sin soporte de imagen: Loom no soporta entrada de imagen aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Modelo "Uncensored": el ajuste relaja los filtros de rechazo del modelo base; el alcance exacto no esta documentado y debe evaluarse antes de cualquier uso en produccion.
- Licencia MIT: permite uso comercial, pero no se detallan condiciones adicionales del modelo base ni del ajuste "Uncensored".
- Idiomas no declarados: no se puede confirmar el soporte multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Hardware muy especifico: el paquete esta generado para gfx1151 (Strix Halo); no se documenta portabilidad a otras GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/miaomiao1233-Qwen4-35B-A3B-Uncensored-Q8-loom
- Modelo base (GGUF): https://huggingface.co/miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
