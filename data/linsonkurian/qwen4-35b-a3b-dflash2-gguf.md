# linsonkurian/Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

DFlash2 para Qwen4-35B-A3B es un checkpoint auxiliar de decodificacion especulativa (draft sidecar) publicado por el usuario linsonkurian en Hugging Face, derivado del checkpoint original de RadixArk. No es un modelo autonomo: es un "borrador" que se empareja con un modelo objetivo Qwen4-35B-A3B para acelerar la generacion mediante decodificacion especulativa en llama.cpp. El repositorio contiene una conversion a GGUF en BF16 realizada con el conversor de llama.cpp a partir de la revision `cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7`.

El artefacto pesa 0,8 GB y contiene 81 tensores, un tamano de bloque de 8 y un vocabulario de 248.320 tokens. El modelo base declarado es Qwen/Qwen4-35B-A3B, un modelo tipo MoE con 35B de parametros totales y 3B activos segun su nomenclatura, aunque el dato de parametros reportado en el repo (395.158.784) corresponde al sidecar, no al modelo objetivo.

Su relevancia es practica: permite activar decodificacion especulativa con llama-server usando `--spec-type draft-dflash2`, lo que puede reducir la latencia de generacion del modelo objetivo sin cambiar su calidad de salida. Es un componente de infraestructura, no un modelo para uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft sidecar de decodificacion especulativa (DFlash2) para modelo objetivo Qwen4-35B-A3B; 81 tensores, block size 8 |
| Parametros totales | 395.158.784 (sidecar) |
| Parametros activos | no disponible (el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos por nomenclatura, dato no verificado en esta ficha) |
| Longitud de contexto | no disponible para el sidecar; el ejemplo de uso configura `-c 65536` en el servidor |
| Tipos de cuantizacion | BF16 GGUF (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (BF16) |
| Vocabulario | 248.320 tokens |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El checkpoint es un sidecar de decodificacion especulativa del tipo DFlash2, pensado para proponer tokens que el modelo objetivo Qwen4-35B-A3B verifica en paralelo. La model card indica que contiene 81 tensores, un block size de 8 y un vocabulario de 248.320 tokens, y que fue convertido a GGUF en BF16 con el conversor de llama.cpp desde el checkpoint original de RadixArk. No se detalla la arquitectura interna del draft (capas, dimensiones ocultas, mecanismo de propuesta) ni el procedimiento de entrenamiento, los datos utilizados o si hubo destilacion desde el modelo objetivo.

El parametro clave de diseno es el block size de 8, que determina el limite de propuestas por paso: el ejemplo oficial usa `--spec-draft-n-max 7`, coherente con ese bloque. No se dispone de informacion sobre la tasa de aceptacion del draft ni sobre el speedup esperado.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone tokens candidatos que el modelo objetivo valida, reduciendo el numero de pasos de decodificacion secuencial.
- Integracion nativa con llama.cpp a traves de `llama-server` y la opcion `--spec-type draft-dflash2`.
- Compatibilidad declarada con modelos objetivo Qwen4-35B-A3B en formato GGUF (por ejemplo, `ggml-org/Qwen4-35B-A3B-GGUF:Q4_K_M`).
- No genera texto de forma autonoma: no es un modelo conversacional ni un asistente por si mismo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking para este sidecar.
- No se documentan capacidades multilingues propias; el vocabulario de 248.320 tokens pertenece al modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar `llama-server` con el modelo objetivo Qwen4-35B-A3B en Q4_K_M y este draft para reducir el tiempo por token en cargas interactivas, como chat o autocompletado.
- Backend de asistentes conversacionales: al emparejarse con el modelo objetivo, acelera respuestas multi-turno con contexto configurable (el ejemplo oficial usa 65.536 tokens) sin alterar el contenido generado por el modelo verificado.
- Generacion de codigo interactiva: en editores o IDE plugins que invocan un endpoint compatible con llama.cpp, la decodificacion especulativa reduce la latencia percibida en sugerencias de codigo.
- Procesamiento por lotes sensible a latencia: pipelines que generan resumenes o extracciones sobre documentos largos se benefician de un mayor throughput por GPU al disminuir los pasos de decodificacion.
- Evaluacion y experimentacion con decodificacion especulativa: sirve como caso de referencia para medir tasas de aceptacion y speedup de DFlash2 frente a decodificacion estandar en llama.cpp.
- Despliegue en entornos con presupuesto de VRAM ajustado: el sidecar ocupa 0,8 GB en BF16, un coste adicional pequeno frente al modelo objetivo, lo que permite activarlo en configuraciones ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedup ni comparativas de latencia o throughput.

## Requisitos de hardware

- VRAM adicional para el sidecar: aproximadamente 0,8 GB en BF16, sumados a la VRAM del modelo objetivo Qwen4-35B-A3B.
- VRAM del modelo objetivo: no disponible en la informacion proporcionada; depende de la cuantizacion elegida (el ejemplo oficial usa Q4_K_M).
- GPU recomendadas: no disponible. Para el modelo objetivo de 35B totales se requeriria una GPU con suficiente VRAM para la cuantizacion elegida; no se confirma en la informacion disponible si cabe en GPU de consumo.
- Cabe en GPU de consumo: no confirmado para el conjunto objetivo + draft; el sidecar por si solo si es ligero.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--spec-type draft-dflash2` y `--spec-draft-n-max 7`. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| linsonkurian/Qwen4-35B-A3B-Dflash2-GGUF | Draft sidecar DFlash2 (GGUF BF16) | 395.158.784 (sidecar) | no disponible | no disponible | Hugging Face, 0 descargas, 1 like |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Checkpoint original del draft | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |
| Qwen/Qwen4-35B-A3B | Modelo objetivo (MoE) | 35B totales / 3B activos (por nomenclatura) | no disponible | no disponible | Hugging Face (modelo base declarado) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con otros sidecars de decodificacion especulativa.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Qwen4-35B-A3B compatible, el archivo no produce salidas utiles.
- La compatibilidad entre draft y objetivo es estricta; mezclar revisiones o cuantizaciones incompatibles puede provocar fallos o ausencia de aceleracion.
- El limite de propuestas debe respetar el block size de 8 (`--spec-draft-n-max 7` en el ejemplo oficial); valores superiores pueden degradar el rendimiento.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar el repositorio original de RadixArk y la licencia de Qwen4-35B-A3B.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria ni evidencia publica de calidad o estabilidad.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del sidecar; estos dependen del modelo objetivo.
- El dato de parametros del repo (395 millones) corresponde al sidecar, no al modelo de 35B; no debe interpretarse como el tamano del modelo completo.
- No hay garantias de speedup: el beneficio depende de la tasa de aceptacion del draft, que no se ha publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linsonkurian/Qwen4-35B-A3B-Dflash2-GGUF
- Checkpoint original del draft (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo GGUF de ejemplo: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
