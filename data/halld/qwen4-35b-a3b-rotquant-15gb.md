# HallD/Qwen4-35B-A3B-RotQuant-15GB

## Resumen

Qwen4-35B-A3B-RotQuant-15GB es una cuantizacion derivada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario HallD. Se trata de una mezcla de expertos (MoE) de 35.037.607.040 parametros totales que el autor comprime hasta un checkpoint de texto de 14.998.010.288 bytes (aproximadamente 15 GB) mediante una tecnica propietaria llamada RotQuant, que combina tensores del modelo original en BF16 con el backbone UD-IQ1_S de Unsloth y una tabla externa de n-gramas comprimida.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un experimento de compresion agresiva orientado a ejecutar un MoE de 35B en Apple Silicon con Metal y llama.cpp. El propio autor advierte de que el GGUF no funciona en llama.cpp estandar ni en clientes GGUF genericos, y de que la evaluacion de calidad se limita a ventanas cortas de C4 en ingles con una diferencia de perplejidad que no es estadisticamente significativa.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 15,0 GB. No hay informacion sobre idiomas soportados ni sobre contextos nativos mas alla del ejemplo de despliegue con 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer de 40 capas decoder |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo; el ejemplo de despliegue usa 8192 tokens |
| Tipos de cuantizacion | RotQuant hibrido: 1 shard ternario, 112 shards de 2 bits, 15 shards de 3 bits, mas tabla de n-gramas externa |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (backbone) + tabla de n-gramas comprimida externa en `model/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE. Esta derivada conserva 40 capas decoder, una proyeccion de salida calibrada, metadatos del tokenizador y 128 shards de n-gramas, y excluye vision y MTP (multi-token prediction). No se ha entrenado ningun modelo nuevo: el autor parte de los tensores en BF16 del Qwen4-35B-A3B original y del backbone UD-IQ1_S de Unsloth, y aplica RotQuant, un esquema de cuantizacion por rotacion con tabla de n-gramas externa que ocupa 5.732.717.614 bytes incluyendo su manifiesto.

La correccion de escala de salida aplicada es 0.960709. El unico dato de ajuste publicado es una evaluacion en 256 ventanas de C4 en ingles (32.512 objetivos de siguiente token): el BF16 de referencia obtuvo perplejidad 16,31671 y el hibrido Metal 16,25701, una variacion de -0,366% con intervalo de confianza al 95% de -1,496% a +0,798%, que incluye cero. El autor indica explicitamente que esta diferencia no demuestra una mejora de calidad general. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles segun la evaluacion publicada; el resto de idiomas no esta documentado.
- Razonamiento con presupuesto configurable: el ejemplo de despliegue usa `--reasoning-budget 512` y menciona etiquetas think en el flujo de chat.
- Soporte de API compatible con OpenAI a traves de `llama-server` en `http://127.0.0.1:8125/v1`.
- Capacidad MoE de 35B parametros totales, aunque se desconoce cuantos se activan por token.
- Vision y MTP excluidos explicitamente de esta derivada.
- No hay informacion sobre tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Experimentacion en Apple Silicon: el caso principal documentado es ejecutar un MoE de 35B en Metal con un checkpoint de 15 GB, usando el build parcheado de RotQuant y `llama-server`. Es adecuado porque el autor proporciona un procedimiento reproducible con revisiones fijadas y verificacion de digest.
- Investigacion en cuantizacion extrema: sirve para estudiar el compromiso entre tamano (15 GB frente a BF16) y perplejidad en ventanas cortas de C4, con intervalos de confianza publicados.
- Chat local con API OpenAI-compatible: el servidor expuesto permite integrar el modelo en clientes que hablen el protocolo OpenAI, con contexto de 8192 tokens y presupuesto de razonamiento de 512.
- Evaluacion comparativa de tecnicas de compresion: la tabla de n-gramas externa y los shards ternarios/2-bit/3-bit permiten analizar el impacto de cada nivel de cuantizacion, aunque el autor solo publica la evaluacion agregada.
- Reproduccion de pipelines de verificacion: los archivos `model.lock.json` y `SHA256SUMS` y el comando `verify` con digest fijo permiten auditar la integridad del payload en entornos de investigacion.
- Pruebas de despliegue con interfaz web: el autor documenta como reconstruir la UI de chat desde la fuente fijada y anadir `--chat-ui` al comando de servicio, util para demos locales.

## Benchmarks y rendimiento

| Evaluacion | BF16 referencia | RotQuant 15 GB (Metal) | Diferencia | IC 95% |
|---|---|---|---|---|
| Perplejidad en 256 ventanas C4 ingles (32.512 objetivos) | 16,31671 | 16,25701 | -0,366% | -1,496% a +0,798% |

El autor senala que las evaluaciones de 12 GB y 15 GB usaron conjuntos de test distintos y que estas ventanas cortas en ingles no miden calidad en contexto largo, codigo ni multilingue. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint completo ocupa 14.998.010.288 bytes (aproximadamente 15 GB), incluyendo la tabla de n-gramas de 5.732.717.614 bytes. Se necesita ademas espacio para el runtime y el checkout de llama.cpp.
- GPU recomendadas: el unico entorno documentado es Apple Silicon con Metal. No hay datos para A100, H100 ni RTX 4090.
- Consumer GPU: no hay informacion sobre compatibilidad con GPUs de consumo NVIDIA; el procedimiento publicado es exclusivo de Apple Silicon.
- Opciones de despliegue: `llama-server` del build parcheado de RotQuant con `--metal-chat-low`, dos hilos de decodificacion (`--decode-threads 2`), `--ctx-size 8192` y `--reasoning-budget 512`. No funciona en llama.cpp estandar ni en clientes GGUF genericos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35.037.607.040 | no disponible | BF16 | apache-2.0 | Referencia de calidad; perplejidad C4 16,31671 |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | 35.037.607.040 | no disponible | GGUF | apache-2.0 | Backbone usado por esta derivada; funciona en llama.cpp estandar |
| HallD/Qwen4-35B-A3B-RotQuant-15GB | 35.037.607.040 | no disponible (ejemplo: 8192) | GGUF + tabla n-gramas | apache-2.0 | Requiere build parcheado; perplejidad C4 16,25701 |

No hay datos publicados para comparar con otros MoE de tamano similar (por ejemplo, alternativas de la familia Qwen o Mixtral) en la informacion disponible.

## Limitaciones y advertencias

- El GGUF no carga en llama.cpp estandar ni en clientes GGUF genericos: depende de una tabla de n-gramas externa y de un build parcheado de RotQuant con revision fijada.
- La evaluacion de calidad se limita a 256 ventanas cortas de C4 en ingles; no hay medidas de contexto largo, codigo ni multilingue.
- La diferencia de perplejidad (-0,366%) tiene un intervalo de confianza que incluye cero, por lo que no demuestra mejora ni degradacion respecto al BF16.
- Vision y MTP estan excluidos de esta derivada.
- No se documentan sesgos, riesgos de alucinacion ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue practico exige el runtime parcheado y la tabla externa, lo que anade complejidad operativa y de mantenimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Los archivos auxiliares (`model.lock.json`, `SHA256SUMS`) deben mantenerse fuera de `model/`; mezclarlos puede romper la verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/HallD/Qwen4-35B-A3B-RotQuant-15GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio RotQuant: https://github.com/CodeHalwell/rotquant
- Integracion con llama.cpp: https://github.com/CodeHalwell/rotquant/blob/e82fef517c78d35292f04cd040e77d551bf3214d/integrations/llama.cpp/README.md
- Informe de evaluacion: https://github.com/CodeHalwell/rotquant/blob/e82fef517c78d35292f04cd040e77d551bf3214d/docs/qwen4_14998_report.md
- Instrucciones de UI de chat: https://github.com/CodeHalwell/rotquant/blob/e82fef517c78d35292f04cd040e77d551bf3214d/docs/qwen4_chat_low.md
