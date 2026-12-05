# 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom

## Resumen

Inkling-2-Mini-NVFP4-MXFP8-loom es un paquete de cuantizacion y despliegue para el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario 1bit-MONSTER. No se trata de un modelo entrenado desde cero, sino de una "Loom card" que permite ejecutar el modelo original en GPUs AMD (concretamente Strix Halo) mediante el motor hrx-loom, leyendo los expertos enrutados en los formatos nativos en que Thinking Machines los publico: NVFP4 para las capas 0-19 y MXFP8 para las capas 20-23, sin conversion a ggml ni copia dequantizada.

El modelo base Inkling-2-Mini es un MoE con 26 mil millones de parametros y arquitectura "looped MoE", publicado por Thinking Machines bajo licencia Apache-2.0. Este paquete concreto combina los expertos nativos con el GGUF principal de unsloth (UD-Q4_K_XL, 17,6 GB) y un drafter de decodificacion especulativa (DSpark, profundidad 3), todo servido sobre kernels nativos NVFP4/MXFP8 de Loom.

Su relevancia es practica: demuestra que es posible servir un MoE de 26 B con cuantizacion mixta de baja precision en hardware AMD de consumo profesional (Strix Halo) manteniendo una divergencia respecto a la referencia bf16 de HF muy baja (KLD medio 0,004583, top-1 97,99 %). El repositorio en si no contiene pesos (0,0 GB), solo la definicion de la card y punteros con hash sha256 a los ficheros de pesos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (modelo base); paquete de despliegue Loom con kernels NVFP4/MXFP8 |
| Parametros totales | 26 B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19, expertos), MXFP8 (capas 20-23, expertos), GGUF UD-Q4_K_XL (cuerpo principal), Q8_0 (drafter DSpark) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeto ademas a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (cuerpo principal y drafter) + tensores NVFP4/MXFP8 nativos para expertos; el repo no contiene pesos, solo la card y el lock con sha256 |

## Arquitectura y entrenamiento

El modelo base es un MoE "looped" de 26 B parametros de Thinking Machines. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de este paquete no esta en el entrenamiento sino en el despliegue: los expertos enrutados se leen en su formato original publicado (NVFP4 en capas 0-19, MXFP8 en capas 20-23) y se ejecutan sobre kernels nativos de Loom, evitando la re-cuantizacion a Q8_0 que hace unsloth en esas capas.

El resto de la card se compone de los programas de release r8 de loom-fun, re-empaquetados por 1bit-MONSTER para el layout GGUF de unsloth. Se anade decodificacion especulativa mediante el drafter DSpark (profundidad de borrador 3), que acelera la decodificacion sin alterar sustancialmente la distribucion de salida. El paquete fija revision, tamano y sha256 de cada fichero de pesos en `model.json.lock`, lo que permite verificar integridad en el momento de servir.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Inkling-2-Mini (MoE de 26 B).
- Ejecucion de los expertos enrutados en NVFP4/MXFP8 nativos sobre kernels Loom, sin dequantizacion a ggml.
- Decodificacion especulativa con drafter DSpark (profundidad 3) para acelerar la generacion.
- Servido mediante `loom-serve` con preset `chat` y backend `amdgpu://`.
- Integracion con el ecosistema 1bit OS: seleccion del modelo como `Inkling-2-Mini-1bit` en Lemonade y `1bit serve --device hrx`.
- Verificacion de integridad de pesos por sha256 en el arranque del servidor.
- Capacidades especificas del modelo base (tool calling, agentes, multilingue, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete esta disenado especificamente para ejecutar Inkling-2-Mini en GPUs AMD mediante Loom, con decodificacion de 41,7-61,3 tok/s segun carga, lo que lo hace viable para asistentes interactivos en estacion de trabajo.
- Servicio de chat de baja latencia: con prefill de 2.085-2.094 tok/s a 16k tokens y decodificacion especulativa, es adecuado para aplicaciones conversacionales con prompts largos donde el tiempo hasta el primer token es critico.
- Evaluacion de cuantizacion mixta en produccion: sirve como referencia para medir el impacto de NVFP4/MXFP8 frente a bf16 (KLD 0,004583, top-1 97,99 %), util para equipos que evaluan precision frente a velocidad en MoE.
- Investigacion en inferencia eficiente sobre ROCm: el paquete expone kernels nativos NVFP4/MXFP8 y un drafter especulativo, lo que permite reproducir y comparar estrategias de cuantizacion en GPUs AMD.
- Integracion en pipelines 1bit OS: al fijar revisiones y hashes, encaja en entornos con requisitos de reproducibilidad y verificacion de artefactos.
- Prototipado de asistentes con contexto largo: el prefill medido a 16k tokens sugiere uso en tareas de resumen y analisis de documentos extensos dentro de una misma sesion de serve.
- Comparacion de variantes del mismo modelo: al existir repos hermanos (sin kernels nativos, GGUF plano, atencion NVFP4), permite medir el compromiso entre velocidad y fidelidad en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 41,7-61,3 tok/s | Strix Halo, hrx-loom 0.3.0, con drafter DSpark, segun carga |
| Prefill | 2.085-2.094 tok/s | A 16k tokens, fila de gate del 27 de noviembre; comparable solo dentro de un mismo serve |
| KLD medio vs referencia bf16 HF | 0,004583 | Card por defecto (NVFP4/MXFP8 nativos) |
| Top-1 vs referencia bf16 HF | 97,99 % | Card por defecto |
| KLD medio (variante atencion NVFP4) | 0,018259 | Variante opt-in de velocidad |
| Top-1 (variante atencion NVFP4) | 95,07 % | Variante opt-in de velocidad |
| KLD medio (card sin kernels nativos) | 0,004571 | Capas 20-23 desde Q8_0 del GGUF |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (backend `amdgpu://` en loom-serve). No se documenta soporte para NVIDIA en esta card.
- Memoria: los pesos suman aproximadamente 17,6 GB (GGUF UD-Q4_K_XL) + 4,2 GB (expertos MXFP8) + el drafter Q8_0, por lo que se requiere un equipo con memoria unificada amplia; no se especifica la VRAM exacta necesaria.
- No cabe en GPUs de consumo con 8-16 GB de VRAM dedicada segun los tamanos de fichero indicados.
- Despliegue: hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch`, `loom-serve`, o `1bit serve --device hrx`. Tambien disponible la ruta GGUF plana para uso estilo llama.cpp, aunque la colocacion para esta arquitectura en HRX no esta completa (engine#3491).
- Latencia y throughput: ver tabla de benchmarks (41,7-61,3 tok/s decodificacion, 2.085-2.094 tok/s prefill a 16k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-MXFP8-loom (este) | 26 B (base) | no disponible | NVFP4 + MXFP8 nativos + GGUF Q4_K_XL | Apache-2.0 | Card por defecto del motor 1bit; KLD 0,004583 |
| Inkling-2-Mini-loom | 26 B (base) | no disponible | GGUF Q4_K_XL + Q8_0 en capas 20-23 | Apache-2.0 | Misma velocidad en gate row; KLD 0,004571 |
| Inkling-2-Mini-NVFP4-attention | 26 B (base) | no disponible | Atencion y cabeza de salida en NVFP4 | Apache-2.0 | Variante opt-in de velocidad; KLD 0,018259 |
| thinkingmachines/Inkling-2-Mini | 26 B (base) | no disponible | bf16 (referencia) | Apache-2.0 | Modelo original de Thinking Machines |

No se dispone de datos para comparar con modelos de otras familias de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB): solo la card y el lock con hashes; los pesos se descargan de unsloth y de 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts.
- Dependencia fuerte del ecosistema 1bit/HRX y de GPUs AMD Strix Halo; no se documenta funcionamiento en NVIDIA ni en otros backends.
- La ruta GGUF plana para uso estilo llama.cpp tiene la colocacion incompleta en HRX para esta arquitectura (engine#3491).
- La variante de atencion NVFP4 degrada la fidelidad (KLD 0,018259, top-1 95,07 %) frente a la card por defecto; no debe usarse sin evaluar el impacto en la tarea.
- El prefill medido (2.085-2.094 tok/s) solo es comparable dentro de un mismo serve, no entre configuraciones.
- Uso sujeto a la Model Acceptable Use Policy de Thinking Machines ademas de la licencia Apache-2.0.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades del modelo base en la documentacion disponible.
- El paquete tiene 148 descargas y 0 likes, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion Inkling 2 (Thinking Machines): https://huggingface.co/collections/thinkingmachines/inkling-2
- Coleccion variantes 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Card sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- GGUF planos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante atencion NVFP4: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Issue engine#3158 (mediciones KLD): https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue engine#3333 (variante atencion): https://github.com/1bit-MONSTER/engine/issues/3333
- Issue engine#3491 (colocacion GGUF): https://github.com/1bit-MONSTER/engine/issues/3491
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
