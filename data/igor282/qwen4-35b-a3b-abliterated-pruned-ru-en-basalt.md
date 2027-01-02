# Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-Pruned-RU-EN-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B (arquitectura MoE, 35 000 millones de parámetros totales y 3 000 millones activos) tras aplicar una abliteración (eliminación de direcciones de rechazo) y una poda del vocabulario a ruso, inglés y código. Lo publica el usuario Igor282 sobre los pesos de Qwen/Qwen4-35B-A3B y huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, con licencia Apache-2.0.

El paquete está pensado para el motor Basalt (jesdga95/basalt) e incluye un archivo único de 34,59 GB con cuantización Q4_K_M, la tabla PLE en IQ4_NL, una máscara de 75 498 identificadores de vocabulario anulados (sobre los 248 320 originales) y el drafter DFlash 2 para decodificación especulativa. No incluye visión ni drafter MTP. Es relevante por ser un ejemplo de redistribución agresiva del vocabulario y del sistema de seguridad del modelo, orientado a despliegues en ruso e inglés sobre GPU Blackwell (RTX 50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, 8 activos), 40 capas, con capa PLE (per-layer embedding) |
| Parametros totales | 35B (aproximado segun nombre del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1 048 576 tokens segun la model card; en el ejemplo de despliegue se recomienda `--max-context 32768` |
| Tipos de cuantizacion | Q4_K_M (pack); expertos Q4_K/Q6_K; PLE en IQ4_NL (11,52 GB); KV cache int8 opcional |
| Idiomas soportados | Ruso e ingles (mascara de vocabulario ru+en+codigo; resto de idiomas fuera de soporte) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete unico, 13 secciones), derivado de GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos de 40 capas con 256 expertos y 8 activos por token (MoE 256/8). Sobre esos pesos se aplico primero una abliteracion por parte de huihui-ai (Huihui-Qwen4-35B-A3B-abliterated) y despues una "mask-mode" de vocabulario: se conservan los 248 320 identificadores originales, pero 75 498 filas de `token_embd` y de la cabeza de salida se ponen a cero, de modo que sus logits son nulos. El paquete Basalt se genero con `tools/convert/convert.py --compat-bf16 --no-vision` e incluye la tabla PLE en IQ4_NL tomada de la distribucion unsloth UD-Q4_K_M.

La decodificacion especulativa se apoya en el drafter DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2), integrado en la seccion `dflash2` del paquete. El drafter MTP (`blk.40.nextn.*`) se descarta durante la conversion, de modo que solo hay especulacion mediante DFlash 2. La model card no detalla volumen de tokens, composicion del corpus ni si hubo RLHF o DPO en el entrenamiento del base.

## Capacidades

- Generacion de texto en ruso e ingles, con vocabulario heredado del modelo base.
- Razonamiento y generacion de codigo (el vocabulario resultante cubre ru+en+codigo).
- Modo de decodificacion especulativa con DFlash 2 (verificacion por el modelo objetivo, salida exacta respecto al greedy del modelo objetivo).
- Carga con KV int8 y soporte de `logit_bias` en el servidor Basalt para bloquear los 75 498 tokens eliminados.
- No incluye vision: el paquete se construyo con `--no-vision` y no acepta imagenes ni video.
- No incluye drafter MTP; la aceleracion especulativa depende solo de DFlash 2.
- Etiquetas de razonamiento y capacidades de tool calling/agentes: no disponibles en la model card.

## Casos de uso

- Atencion al cliente en ruso e ingles: el paquete admite hasta 32 768 tokens de contexto en el ejemplo de despliegue (1 048 576 segun la card), suficiente para historiales multi-turno largos; el bloqueo por `logit_bias` permite filtra los tokens del vocabulario eliminado durante la inferencia.
- Generacion y autocompletado de codigo en entornos bilingues ru/en: el vocabulario conserva identificadores de codigo y el drafter DFlash 2 reduce el coste por token en generacion larga.
- Sustitucion de un modelo censurado en pipelines de investigacion de alineacion: la abliteracion permite estudiar respuestas sin rechazo en dominios tecnicos, siempre que se asuma el uso bajo Apache-2.0.
- Aplicaciones on-premise en GPU Blackwell de 32 GB (RTX 50): el paquete cabe completo con todos los expertos; en tarjeta de 16 GB los expertos no residentes se delegan a RAM, por lo que encaja en flujos con latencia alta pero tolerables.
- Evaluacion de tecnicas de poda de vocabulario: la implementacion permite comparar la calidad de un modelo con 75 498 identificadores anulados frente a la version no podada usando los mismos pesos.
- Servidores de chat con rechazo restringido a vocabulario: el `logit_bias` de ~0,7 MB se aplica por peticion, por lo que se puede desactivar la mascara puntualmente para diagnosisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una prueba de aceptacion en el repo GGUF con llama.cpp en modo greedy y CPU (Q4 3/3, IQ3 1/1), pero no aporta metricas comparativas (MMLU, HumanEval, GSM8K, etc.) y la propia card indica que la comprobacion de generacion con el paquete Basalt queda pendiente en el lado del propietario de la GPU Blackwell. El gate PPL tampoco se ha realizado.

## Requisitos de hardware

- VRAM aproximada en Q4_K_M: ~34,6 GB para el paquete; los expertos Q4_K/Q6_K deben residir en GPU si se requiere latencia baja y la tabla PLE ocupa 11,52 GB.
- GPU recomendadas: Blackwell (serie RTX 50) segun la card; 32 GB de VRAM para mantener todos los expertos. En 16 GB los expertos no residentes van a RAM (perfil `qwen4exp-40x256.prof` entrenado en RTX 5060 Ti).
- No compatible con Ampere: la card indica que en una RTX 3060 no se carga.
- Despliegue: motor Basalt con `bin/basalt serve ... --kv int8 --max-context 32768 --ple-io direct --drafter dflash2 --spec 8`. No se mencionan vLLM, llama.cpp u Ollama para este formato concreto (el GGUF equivalente si existe en otro repo).
- Rendimiento estimado: la conversion desde GGUF advierte de que el paquete va mas lento que el paquete NVFP4 oficial por carecer de `head_i8`, `dense_i8` y calibracion NVFP4; no se dan cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | safetensors/GGUF | Apache-2.0 | Referencia original sin abliteracion ni poda |
| Huihui-Qwen4-35B-A3B-abliterated | 35B (3B activos) | no disponible | safetensors/GGUF | Apache-2.0 | Abliterado pero con vocabulario completo |
| Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN | 35B (3B activos) | 1 048 576 segun card | GGUF Q4_K_M | Apache-2.0 | Misma poda ru+en en mask-mode, sin empaquetado Basalt |
| Este modelo (.basalt) | 35B (3B activos) | 1 048 576 segun card | `.basalt` | Apache-2.0 | Añade drafter DFlash 2 y bloqueo por `logit_bias` |

## Limitaciones y advertencias

- Sesgos y seguridad: el modelo ha sido abliterado, por lo que se eliminan mecanismos de rechazo; no hay evaluacion de seguridad publicada sobre el resultado combinado con la poda de vocabulario.
- Alucinacion: riesgo habitual en modelos MoE de 3B activos; no se han aportado pruebas de calidad tras la poda.
- Idioma: el vocabulario fuera de ruso, ingles y codigo (CJK, etc.) no debe usarse como prompt; el byte-fallback no funciona y los tokens eliminados tienen logits nulos.
- Los 75 498 tokens siguen fisicamente en el vocabulario: para un bloqueo estricto es obligatorio aplicar `logit_bias` en el servidor o en cada peticion.
- Sin vision ni drafter MTP; la unica aceleracion disponible es DFlash 2 y el paquete es mas lento que la version NVFP4 oficial.
- Compatibilidad de hardware limitada a Blackwell; no se carga en Ampere y en 16 GB deriva a RAM.
- La generacion no ha sido verificada por el autor (solo la integridad del paquete con `verify_pack.py --gguf`), y no se ha superado un gate de perplejidad.
- Licencia Apache-2.0 permite uso comercial, pero las restricciones heredadas del modelo base y del abliterado deben revisarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN-Basalt
- Repo GGUF origen de la poda: https://huggingface.co/Igor282/Qwen4-35B-A3B-Abliterated-Pruned-RU-EN
- Motor Basalt y convertidor: https://github.com/jesdga95/basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
