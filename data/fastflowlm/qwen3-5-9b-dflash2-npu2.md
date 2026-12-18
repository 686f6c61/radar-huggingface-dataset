# FastFlowLM/Qwen3.5-9B-DFlash2-NPU2

## Resumen

FastFlowLM/Qwen3.5-9B-DFlash2-NPU2 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2 para Qwen3.5 9B, convertido por FastFlowLM al formato `q4nx` para ejecutarse en la NPU AMD XDNA 2 mediante el runtime `flm` (FastFlowLM). No es un modelo autonomo: funciona como segunda mitad del tag `qwen3.5-dflash2:9b`, cuyos pesos principales son el paquete `qwen3.5:9b` (Qwen3.5-9B-NPU2), que aporta el modelo principal, el tokenizer, la plantilla de chat, la torre de vision y los kernels.

Su relevancia radica en que acelera la decodificacion del modelo principal sin alterar su salida: en cada paso el borrador propone 7 tokens y el modelo principal verifica esos 7 mas un token propio en una pasada de 8 filas en la NPU, aceptando el prefijo mas largo coincidente (entre 1 y 8 tokens por paso). El borrador deriva de SpaceB-Lab/Qwen3.5-9B-DFlash2, a su vez derivado del draft DFlash de z-lab, y se distribuye bajo licencia Apache-2.0 con un tamano de repositorio de 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash 2: 6 capas Qwen3-style con sliding window de 2048, hidden 4096, FFN 12288, 32 cabezas de 128 (8 cabezas kv), convoluciones dinamicas de dos tomas (grupo 16), selector de candidatos (top 16, rango 256) |
| Parametros totales | No disponible (pesos del borrador: 1,10 GB en Q4_K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda el contexto de `qwen3.5:9b` (no especificado en la informacion) |
| Tipos de cuantizacion | Q4_K para las matrices; BF16 para normas, tensores de convolucion dinamica y selector |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `q4nx` (formato propio de FLM, no cargable por otros runtimes); el upstream esta en safetensors BF16 |

## Arquitectura y entrenamiento

El componente es un borrador de decodificacion especulativa, no un modelo generativo independiente. Consta de 6 capas con atencion de ventana deslizante de 2048 tokens, dimension oculta de 4096, FFN de 12288, 32 cabezas de atencion de 128 dimensiones con 8 cabezas kv, convoluciones dinamicas de dos tomas con grupo 16 y un selector de candidatos con top 16 y rango 256. Lee las caracteristicas del modelo principal despues de las capas 2, 6, 10, 14, 18, 22, 26 y 30.

El vocabulario del borrador (`draft_vocab.txt`) comprende los 64k token ids mas frecuentes y su proyeccion de salida usa esas filas del `lm_head` del modelo principal. El modelo principal verifica cada token sobre el vocabulario completo, de modo que esta restriccion solo afecta a la tasa de aceptacion del borrador y nunca a la salida final. En cada paso el borrador propone 7 tokens en una pasada y el principal verifica el ultimo token y las 7 propuestas en una pasada de 8 filas en la NPU. El borrador, la atencion, la proyeccion de salida, las 32 capas de verificacion y el `lm_head` de 8 filas se ejecutan en la NPU; la actualizacion del estado delta-net de los tokens aceptados se ejecuta en la CPU durante el siguiente paso del borrador. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO).

## Capacidades

- Decodificacion especulativa de Qwen3.5 9B: acelera la generacion manteniendo la misma plantilla de chat, el modo de razonamiento (etiquetas think activadas o desactivadas), las herramientas y la entrada de imagen que `qwen3.5:9b`.
- Propuesta de hasta 7 tokens por paso con verificacion de 8 filas en la NPU, aceptando entre 1 y 8 tokens por paso.
- Misma salida que `qwen3.5:9b` en modo greedy salvo en empates muy cercanos (dentro de unos pocos pasos de redondeo bf16); con `FLM_DISABLE_SPECULATION=1` la salida es bit a bit identica.
- Modo de respaldo: si tras 8 pasos la respuesta resulta impredecible (pocos tokens aceptados por paso), el motor decodifica token a token.
- No aporta capacidades propias de generacion, vision, audio o tool calling: todas provienen del modelo principal `qwen3.5:9b`.

## Casos de uso

- Inferencia local acelerada en equipos con NPU AMD XDNA 2 (Strix Halo / Ryzen AI MAX): el borrador reduce el numero de pasos de decodificacion del modelo principal, por lo que resulta adecuado para ejecutar Qwen3.5 9B con menor latencia en dicho hardware mediante `flm run qwen3.5-dflash2:9b`.
- Servicio de chat en local con `flm serve qwen3.5-dflash2:9b`: al mantener la misma plantilla de chat, el razonamiento y las herramientas del modelo principal, se puede exponer un endpoint compatible con el flujo existente de `qwen3.5:9b` con decodificacion mas rapida.
- Asistentes con razonamiento y tool calling en produccion local: el tag conserva el soporte de herramientas y el modo think del modelo principal, y la decodificacion especulativa reduce el coste por token en respuestas largas.
- Procesamiento de imagenes con el modelo principal: el borrador no altera la torre de vision ni la entrada de imagen de `qwen3.5:9b`, por lo que se puede usar en tareas multimodal con la misma calidad de salida.
- Despliegue en contenedores o entornos Linux con XRT: al requerir el runtime XRT para la decodificacion especulativa, encaja en despliegues controlados donde se puede configurar el modo de energia de la NPU (`xrt-smi configure --pmode performance`).
- Evaluacion comparativa de latencia: con `FLM_DISABLE_SPECULATION=1` se puede medir el impacto de la especulacion frente a la decodificacion token a token con salida identica, util para validar ganancias en un entorno concreto.
- Escenarios de contexto corto o medio: la ganancia es mayor cuando el contexto no es muy largo, ya que el coste por paso crece con la longitud del contexto y la mejora se reduce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye numeros de throughput ni de latencia; solo indica que la decodificacion es mas rapida que `qwen3.5:9b`, que el rendimiento es mejor en modo Performance de la NPU y que la ganancia disminuye a medida que crece el contexto.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria para la decodificacion especulativa; el runtime XRT es necesario. Bajo HRX el tag decodifica token a token como `qwen3.5:9b`.
- Memoria adicional respecto a `qwen3.5:9b`: 1,10 GB de pesos del borrador mas sus caches y los kernels de 8 filas.
- Hardware de referencia: ajustado y medido en Strix Halo (Ryzen AI MAX) bajo Linux.
- Requiere FLM >= v1.0.17 y el paquete principal `qwen3.5:9b` (Qwen3.5-9B-NPU2); `flm pull qwen3.5-dflash2:9b` descarga ambos.
- Modo de energia: se recomienda `xrt-smi configure --pmode performance` (requiere root en Linux); en el modo por defecto cada paso es algo mas lento.
- Carga de CPU: parte del paso (actualizacion delta-net y partes elementales del borrador) se ejecuta en CPU; una carga intensa de CPU durante la decodificacion ralentiza cada paso.
- No es cargable por otros runtimes distintos de FLM: el formato `q4nx` es propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFlowLM/Qwen3.5-9B-DFlash2-NPU2 | Borrador especulativo DFlash 2 para NPU | No disponible (1,10 GB en Q4_K) | Hereda el de `qwen3.5:9b` | Apache-2.0 | Hugging Face, solo runtime FLM |
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | Borrador especulativo DFlash 2 upstream | No disponible | No disponible | Apache-2.0 | Hugging Face, safetensors BF16 |
| z-lab/Qwen3.5-9B-DFlash | Borrador especulativo DFlash | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | Modelo principal | 9B (segun nombre) | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No funciona de forma autonoma: requiere `qwen3.5:9b` como modelo principal y FLM >= v1.0.17.
- Los pesos en formato `q4nx` no son cargables por otros runtimes (vLLM, llama.cpp, Ollama, TGI, etc.).
- La decodificacion especulativa requiere el runtime XRT; bajo HRX se pierde la aceleracion.
- En empates muy cercanos (dos tokens mas probables dentro de unos pocos pasos de redondeo bf16), la salida greedy puede divergir de `qwen3.5:9b` hacia caminos igualmente probables; con `FLM_DISABLE_SPECULATION=1` la salida es bit a bit identica.
- La ganancia de velocidad se reduce a medida que crece el contexto, porque el coste por paso aumenta.
- Consume mas memoria que `qwen3.5:9b` (1,10 GB del borrador, caches y kernels de 8 filas).
- El rendimiento depende del modo de energia de la NPU y de la carga de CPU del sistema.
- Ajustado y medido solo en Strix Halo bajo Linux; no hay datos de rendimiento en otras plataformas.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada; dependen del modelo principal `qwen3.5:9b`.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de copyright y licencia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen3.5-9B-DFlash2-NPU2
- Borrador upstream: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Draft DFlash original de z-lab: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Modelo principal: https://huggingface.co/Qwen/Qwen3.5-9B
- Paquete principal para NPU: https://huggingface.co/FastFlowLM/Qwen3.5-9B-NPU2
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
