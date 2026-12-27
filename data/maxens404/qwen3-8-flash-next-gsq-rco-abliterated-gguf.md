# Maxens404/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF es una cuantización GGUF publicada por Maxens404 sobre el modelo base ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF, que a su vez deriva de Qwen3.8-Flash-Next. Se trata de una variante "abliterated" (sin dirección de rechazo) de un modelo MoE de imagen-texto a texto con 262K tokens de contexto, pensada para inferencia local con llama.cpp.

El autor no recuantiza el modelo desde cero: parte de las cuantizaciones GSQ-RCO ya aprendidas por ISTA-DASLab y sustituye 144 tensores de proyección "write-to-residual-stream" repartidos en las 48 capas por los equivalentes de una versión abliterated ya existente. Los valores y escalas aprendidos por GSQ se conservan y se restaura exactamente la asignación de tipos por tensor del upstream. El repositorio ocupa 217,9 GB e incluye varios niveles de cuantización (Q2_0 de 38,0 GB a IQ3_S de 55,1 GB), con verificación blake2b tensor a tensor en el build IQ3_S.

Es relevante porque permite ejecutar un MoE de ~177.000 millones de parámetros totales en hardware de consumo mediante cuantización agresiva a 2-3 bits, con contexto largo y capacidades de visión, aunque orientado a red-teaming y usos sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 48 capas; pipeline image-text-to-text |
| Parametros totales | 176.943.899.520 (~177 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 (imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE de 48 capas con ~177.000 millones de parámetros totales. El pipeline declarado es image-text-to-text, por lo que acepta imagenes como entrada ademas de texto. La cuantizacion procede de GSQ (quantizacion aprendida) combinada con RCO (asignacion de tipos por tensor con presupuesto restringido), lo que determina que tipos de cuantizacion usa cada tensor segun su importancia.

Sobre esa base cuantizada, el autor aplica un tensor-transplant: sustituye 144 tensores de proyeccion hacia el residual stream en las 48 capas por los tensores correspondientes de un release abliterated ya existente. No se recalculan los parametros cuantizados de GSQ ni se reentrena el modelo; se preservan valores y escalas y se restaura la asignacion de tipos del upstream. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262K tokens.
- Capacidad de imagen-texto a texto (entrada multimodal de imagenes).
- Modo de razonamiento (reasoning) disponible, con etiquetas think mencionadas en los metadatos del modelo original.
- Conversacion (conversational) y soporte de long-context.
- Inferencia local via llama.cpp (formato GGUF).
- Orientado a red-teaming y generacion sin mecanismos de rechazo (abliterated/uncensored).
- Multilingue limitado a ingles y chino.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sin rechazo permite generar respuestas que un modelo alineado bloquearia, utiles para auditar filtros y construir clasificadores de contenido.
- Analisis de imagenes y documentos largos: con 262K tokens de contexto y entrada image-text, se puede procesar documentacion extensa con capturas o diagramas.
- Investigacion en interpretabilidad: la combinacion de abliteration y cuantizacion GSQ-RCO permite estudiar como afecta la eliminacion de direcciones de rechazo a un modelo cuantizado a 2-3 bits.
- Desarrollo y pruebas locales: ejecucion de un MoE de ~177B en hardware de consumo mediante Q2_0 (38 GB) o IQ3_S (55 GB).
- Generacion de codigo en contextos largos: el contexto de 262K permite incluir repositorios completos en el prompt.
- Investigacion academica en chino e ingles: soporte bilingue en/zh para tareas de analisis y generacion.
- Benchmark de cuantizacion: comparar calidad de IQ2/IQ3/Q2_0 frente a versiones de mayor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q2_0 ~38,0 GB; IQ3_S ~55,1 GB; IQ2_XS e IQ3_XXS no indicados explicitamente, entre esos rangos.
- GPU recomendadas: A100 80GB o H100 80GB para IQ3_S con comodidad; A6000/RTX 6000 Ada (48GB) para Q2_0.
- No cabe en GPU consumer de 24 GB (RTX 4090) sin offload a RAM del CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con imatrix), endpoints compatibles; vLLM/TGI no confirmados para GGUF abliterated.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Este modelo (abliterated) | ~177B (MoE) | 262K | Apache-2.0 | GGUF |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | ~177B (MoE) | 262K | Apache-2.0 | GGUF |
| Qwen3.8-Flash-Next (original) | No disponible | No disponible | No disponible | No disponible |

El diff frente al base son 144 tensores abliterated y un coste de 0,25-0,44 GB extra por nivel de cuantizacion. No hay datos de rendimiento comparativo.

## Limitaciones y advertencias

- La abliteracion elimina las direcciones de rechazo, por lo que el modelo puede generar contenido dañino o no seguro; no apto para produccion sin capas de moderacion.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- Cuantizacion IQ2/IQ3 degrada la precision respecto al modelo original en tareas sensibles.
- Solo ingles y chino; sin castellano soportado.
- No se garantiza alineamiento RLHF/DPO tras el tensor transplant.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias de contenido del author deben considerarse.
- Hardware: 38-55 GB de VRAM implican offload en CPU para GPUs consumer.

## Enlaces

- Hugging Face: https://huggingface.co/Maxens404/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino (referenciado en la model card): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Papers referenciados en tags: arXiv:2604.18556 y arXiv:2605.00649
