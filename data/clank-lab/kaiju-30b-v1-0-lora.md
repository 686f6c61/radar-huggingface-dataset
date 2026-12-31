# Clank-Lab/Kaiju-30B-v1.0-LoRA

## Resumen

Kaiju-30B v1.0 LoRA es un adaptador LoRA de ejecucion en formato GGUF desarrollado por Clank-Lab sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B-GGUF`. Ocupa 90,14 MB, con rango `r = 8`, y se aplica sobre las proyecciones `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, dejando intacta la torre de vision del modelo base. Su proposito es mejorar el rendimiento en tool calling y generacion de codigo sin degradar razonamiento ni comprension de imagenes.

El adaptador se entrena con `ToolACE` mediante `DFlash-2` on-policy y `Dr.GRPO`, junto con una regularizacion KL inversa de vocabulario completo (`kl_beta = 0.05`, `mean_kl = 0.00276`). Se encuadra en el ecosistema `llama.cpp` y se puede superponer directamente sobre las cuantizaciones QAD INT4 de Meta (14,6 GB) o sobre las `GSQ-RCO IQ3_XXS` de ISTA-DASLab (9,94-12,6 GB), lo que permite ejecutar un modelo de 30B en equipos de 16 o 24 GB de memoria.

La relevancia actual reside en su enfoque de LoRA de tiempo de ejecucion en GGUF, un formato poco habitual que preserva calibraciones QAD/GSQ y la decodificacion especulativa `DFlash-2`. Los incrementos en solitario son pequenos y no estadisticamente significativos (`p > 0.05`), pero su combinacion con un gate `Sage-Decision-1.5-0.8B` de internlm produce una mejora de +6,0 a +6,3 puntos en BFCL v4 con reduccion de latencia superior al 40 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango bajo) sobre transformer multimodal con torre de vision |
| Parametros totales | no disponible (tamano declarado del adaptador: 90,14 MB; el modelo base figura en el ID como 30B, alcance no verificado) |
| Parametros activos | no aplica (no es MoE; no disponible para el base) |
| Longitud de contexto | hasta 32.768 tokens en configuracion INT4 y 16.384 en `IQ3_XXS` segun los comandos de ejemplo |
| Tipos de cuantizacion | LoRA en GGUF; base en QAD INT4 Q4_K y GSQ-RCO IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`kaiju-30b-v1-lora.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico de rango 8 aplicado a cinco matrices lineales (`v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) del modelo base multimodal. No modifica la torre de vision, por lo que la rama `image-text-to-text` del modelo base se conserva sin cambios. Al ser un adaptador en GGUF, se carga en `llama.cpp` mediante la opcion `--lora` y se superpone a los pesos cuantizados del base.

El entrenamiento parte del dataset `Team-ACE/ToolACE` y usa `DFlash-2` on-policy como esquema de generacion, `Dr.GRPO` como optimizador de preferencia y una regularizacion KL inversa sobre el vocabulario completo (`kl_beta = 0.05`), que mantiene la fidelidad al modelo base con una divergencia media muy baja (`mean_kl = 0.00276`) tras 14 actualizaciones de K ultrabaja. El autor declara que los deltas resultantes no alcanzan significancia estadistica por si solos, pero no se observa caida en las pruebas de codigo y razonamiento. Un punto tecnico destacado es la compatibilidad con la decodificacion especulativa `DFlash-2` del modelo base, configurada con `--spec-type draft-dflash` y `--spec-draft-n-max 15`.

## Capacidades

- Generacion de texto y razonamiento en tareas de tipo MATH y MMLU-Pro (evaluadas en ventana de 4096).
- Generacion de codigo, validada en HumanEval+.
- Tool calling y function calling, medido con BFCL v4 oficial (300 tareas).
- Ajuste de preferencias orientado a la seleccion correcta de herramientas y a la relevancia de llamadas.
- Capacidad vision-texto heredada del base (`image-text-to-text`), ya que la torre de vision no se modifica.
- Ejecucion local sobre `llama.cpp` con decodificacion especulativa `DFlash-2`.
- Compatibilidad con gate externo `internlm/Sage-Decision-1.5-0.8B` en modo zero-shot para filtrado de decisiones.
- No se menciona soporte explicito de modo pensamiento (etiquetas think), agentes multi-paso ni audio en la informacion disponible.

## Casos de uso

- Integracion de function calling en servidores locales: el adaptador se superpone a un GGUF del base analizado en `llama-server` y mejora la tasa de llamadas correctas en BFCL v4 de 82,0 % a 82,7 % sin cambiar el pipeline de despliegue.
- Asistentes de programacion autoalojados: mantiene 87,50 % en HumanEval+ (frente a 86,25 % del base) con 59,0 tok/s en NVIDIA L4, adecuado para entornos sin acceso a API.
- Filtrado de llamadas de herramienta con bajo coste: combinado con `Sage-Decision-1.5-0.8B` como gate, eleva BFCL a 88,7 % con `p = 0.0009` y reduce la latencia total un 42,1 %.
- Despliegue en estaciones de trabajo de 16 GB: la variante `GSQ-RCO IQ3_XXS` con el adaptador cabe en 12-16 GB de VRAM o en un Mac de 16 GB, con contexto de 16.384 tokens y cache KV Q8.
- Investigacion de adaptadores de rango bajo en tiempo de ejecucion: el modelo sirve como referencia para estudiar el efecto de `Dr.GRPO` y la regularizacion KL inversa sobre cuantizaciones calibradas.
- Automatizacion de tareas con entrada visual: hereda la rama vision del base sin modificacion, por lo que se puede usar en pipelines `image-text-to-text` con codigo o herramientas asociadas.
- Evaluacion de decodificacion especulativa: el binario de ejemplo integra `DFlash-2` con borrador `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` y 15 tokens maximos de borrador, util para medir aceleraciones en L4, Mac y GPU de 24 GB.

## Benchmarks y rendimiento

| Benchmark | Base Meta INT4 | Kaiju-30B v1.0 (Meta INT4 + LoRA) | Kaiju-30B + Sage 0.8B Gate |
|---|---:|---:|---:|
| BFCL v4 oficial (300 tareas) | 82,0 % (246/300) | 82,7 % (248/300); irrelevantes 58 % a 64 % | 88,7 % (266/300), p = 0,0009, -42,1 % latencia |
| BFCL v4 con `IQ3_XXS` (300) | 82,0 % (246/300) | 82,0 % (246/300); irrelevantes 58 % a 66 % | 88,3 % (265/300), p = 0,00055, -40,5 % latencia |
| HumanEval+ (80 tareas) | 86,25 % (69/80) | 87,50 % (70/80), 59,0 tok/s | no disponible |
| Razonamiento textual no visto (80 a 4096) | 91,25 % (73/80) | 91,25 % (29/30 MATH, 44/50 MMLU-Pro) | no disponible |
| Conjunto agregado en solitario (460 tareas) | 84,35 % (388/460) | 85,00 % (391/460), 8 mejoras / 5 regresiones | no disponible |

Mediciones realizadas en NVIDIA L4 con `llama-server` y decodificacion `DFlash-2` en modo `reasoning_effort=low`. El autor indica que las diferencias en solitario no son estadisticamente significativas (`p > 0.05`).

## Requisitos de hardware

- Base en QAD INT4 de Meta: 14,6 GB de pesos; apunta a gama Mac o GPU de 24 GB.
- Base en `GSQ-RCO IQ3_XXS`: 9,94-12,6 GB; apunta a Mac de 16 GB o Windows/Linux con 12-16 GB de GPU.
- Adaptador LoRA: 90,14 MB adicionales.
- Configuracion de ejemplo con cache KV Q8 (`-ctk q8_0 -ctv q8_0`) y contexto de 32.768 tokens (INT4) o 16.384 tokens (`IQ3_XXS`).
- Aceleracion completa con `-ngl 999` y atencion flash (`-fa on`).
- Despliegue unicamente con `llama.cpp` (`llama-server --lora`); no se indica soporte para vLLM, TGI, Ollama ni otros motores en la informacion disponible.
- Decodificacion especulativa `DFlash-2` con borrador INT4 Q4_K (24 GB) o Q4_K (`IQ3_XXS`), 15 tokens de borrador y `-ngld 999`.
- Throughput observado: 59,0 tok/s en HumanEval+ con LoRA y `DFlash-2` en NVIDIA L4; el propio autor atribuye un coste de aproximadamente 15 % de decodificacion al `--lora` (de 69,6 a 59,0 tok/s).
- Latencia BFCL reducida un 42,1 % (INT4) o un 40,5 % (`IQ3_XXS`) cuando se anade el gate de 0,8B.

## Comparativa con modelos similares

No disponible: la informacion proporcionada solo referencia el propio modelo base y el gate `Sage-Decision-1.5-0.8B`. A continuacion se compara con el unico punto de referencia documentado.

| Modelo | Parametros | Contexto | Rendimiento BFCL v4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (INT4 QAD) | 30B (segun ID no verificado) | no disponible | 82,0 % (246/300) | no disponible en la ficha | GGUF en repositorio meta-models |
| Muse-Glimmer-1.5-30B `IQ3_XXS` (ISTA-DASLab) | 30B (segun ID no verificado) | no disponible | 82,0 % (246/300) | Apache-2.0 (declarada por el autor del LoRA) | GGUF, 9,94-12,6 GB |
| Kaiju-30B v1.0 LoRA + gate Sage 0.8B | 30B base + 0,8B gate | hasta 32.768 (INT4) | 88,7 % (266/300) | Apache-2.0 | GGUF LoRA de 90,14 MB |

## Limitaciones y advertencias

- Las ganancias del LoRA en solitario son pequenas y no estadisticamente significativas (`p > 0.05`) tras 14 actualizaciones de K ultrabaja (`mean_kl = 0.00276`).
- En la variante `IQ3_XXS`, BFCL v4 no mejora con el adaptador (se mantiene en 82,0 %), aunque la tasa de irrelevantes sube de 58 % a 66 %.
- El uso de `--lora` en tiempo de ejecucion incrementa el coste de decodificacion alrededor de un 15 % (de 69,6 a 59,0 tok/s en HumanEval+ con `DFlash-2`).
- El salto significativo en BFCL solo se obtiene al anadir el gate externo `internlm/Sage-Decision-1.5-0.8B`, con umbral 0,5 y sin ajuste adicional.
- El tamano de 30B del modelo base procede del ID del repositorio; el recuento de parametros no esta verificado, por lo que las cifras de VRAM y capacidades del base deben tomarse como orientativas.
- Idiomas soportados no declarados; no se puede confirmar cobertura multilingue.
- El recuento de descargas es muy bajo (57) y no hay likes, por lo que la validacion comunitaria del adaptador es practicamente inexistente.
- Dependencia estricta de `llama.cpp` y de las cuantizaciones QAD o GSQ del base; no se documenta compatibilidad con otros motores de inferencia.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Requiere conservar el modelo base completo (minimo 9,94 GB) ademas del adaptador, por lo que el coste real no es de 90 MB aislados.

## Enlaces

- Hugging Face: https://huggingface.co/Clank-Lab/Kaiju-30B-v1.0-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Gate citado: https://huggingface.co/internlm/Sage-Decision-1.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
- Benchmarks y metodologia del autor: https://clank.online/benchmarks
