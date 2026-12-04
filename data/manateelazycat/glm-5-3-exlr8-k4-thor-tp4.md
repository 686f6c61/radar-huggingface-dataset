# manateelazycat/GLM-5.3-EXLR8-K4-Thor-TP4

## Resumen

GLM-5.3-EXLR8-K4-Thor-TP4 es un port de inferencia del modelo GLM-5.3 en su variante EXLR8 `bit387` con perfil de cuantización K4/K3, empaquetado específicamente para un clúster de cuatro unidades LazyCat AI Pod equipadas con NVIDIA Jetson AGX Thor T5000 (`sm_110a`). Lo desarrolla manateelazycat sobre la receta y el motor de inferencia de kindlingai (`gr8` v1.1.1), y no es un modelo entrenado desde cero, sino una distribución de pesos compactados, runtime ARM64 y controladores para desplegar el modelo en paralelo de tensor (TP=4) sobre hardware edge de NVIDIA.

El modelo base es un MoE de 744.000 millones de parámetros con decodificación especulativa DFlash2 + MTP, caché KV en `int4`, una longitud de contexto declarada de 442.354 tokens y soporte para 8 sesiones concurrentes. La variante EXLR8 aplica un esquema de compresión propietario (`bit387`) con perfiles K4/K3 y `MOE_UNION_CAP=0`, orientado a preservar la máxima calidad posible dentro del presupuesto de memoria del clúster Thor.

Su relevancia es fundamentalmente de ingeniería de sistemas: demuestra cómo servir un MoE de gran escala en hardware Jetson mediante malla óptica RDMA zero-copy (TMR), aceleradores `tcgen05` de quinta generación en Blackwell, compresión en el cable MXFP8 con 20 bits sin pérdida y un runtime ARM64 sin PyTorch ni vLLM. Es un artefacto de despliegue reproducible, no una ficha de modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3) con decodificación especulativa DFlash2 + MTP |
| Parametros totales | 744.000 millones (744B, según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 442.354 tokens |
| Tipos de cuantizacion | EXLR8 `bit387` con perfiles K4/K3; caché KV en `int4`; pesos en MXFP8 en el cable |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (780 archivos, 348,11 GiB) |
| Paralelismo | TP=4 sobre 4× Jetson AGX Thor T5000 |
| Tamaño del repositorio | 375,0 GB |
| Runtime | Contenedor ARM64 slim (575,2 MiB), sin PyTorch ni vLLM |
| Sesiones concurrentes | 8 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de GLM-5.3, del que esta ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no aparecen en la información disponible. Lo que sí se detalla es el esquema de compresión EXLR8 `bit387` con perfiles K4/K3, que reduce los pesos a un formato de baja precisión manteniendo `MOE_UNION_CAP=0` para no degradar la calidad, y una caché KV cuantizada a `int4`.

La innovación técnica está en el motor de inferencia `gr8` v1.1.1 y en las optimizaciones para Blackwell `sm_110a`: kernels `tcgen05` para MMA MXFP8 en prefill denso (`thor_tc05_mx8.cuh`), MoE prefill con expertos emparejados a 512 hilos (`thor_tc05_wt.cuh`), atención QO warp-specialized con prepass INT4→MXFP8 (`thor_tc05_qo.cuh`) e indexador FP8 E4M3 con selección top-2048 sin ordenación (`thor_tc05_idx.cuh`). El transporte entre nodos usa TMR zero-copy optical RDMA sobre una malla biyectiva K4 de 3×25GbE (75 Gbps agregados por nodo), con hilos de progreso TX/RX lock-free anclados a núcleos Neoverse V3AE y comprobación de checksum fusionada en una sola pasada. La decodificación especulativa combina DFlash2 con MTP, y se aplica compresión en el cable MXFP8 con 20 bits sin pérdida (`THOR_PF_WIRE_FP8=3`, `THOR_DEC_WIRE_FP8=1`).

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de GLM-5.3 (no verificadas en esta distribución).
- Decodificación especulativa con DFlash2 + MTP para reducir latencia por token.
- Servicio concurrente de hasta 8 sesiones con contexto de 442.354 tokens.
- Despliegue en clúster edge de 4 nodos con paralelismo de tensor TP=4.
- Transporte óptico RDMA zero-copy entre nodos para el estado del modelo y las activaciones.
- Compresión de pesos EXLR8 `bit387` con perfiles K4/K3 y caché KV `int4`.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 744B en infraestructura edge: el paquete `.lpk` firmado (`cloud.lazycat.aipod.glm-53-exlr8-k4-tp4`) permite instalar y arrancar el servicio en cuatro AI Pod sin compilar ni configurar manualmente el runtime.
- Inferencia de contexto largo en local: con 442.354 tokens de ventana, se puede procesar documentación técnica extensa, expedientes o bases de código completas sin truncar, siempre que la memoria del clúster lo permita.
- Servicio multiusuario en entornos con requisitos de soberanía de datos: las 8 sesiones concurrentes y el despliegue on-premise encajan en escenarios donde no se puede enviar información a la nube.
- Investigación en sistemas distribuidos: la malla óptica TMR y los kernels `tcgen05` sirven como banco de pruebas para estudiar latencia, throughput y estabilidad de RDMA zero-copy en Blackwell.
- Reproducibilidad de pipelines de cuantización: el archivo `source/` y el runtime ARM64 permiten reconstruir el entorno y validar los perfiles EXLR8 K4/K3 frente al modelo original.
- Evaluación de decodificación especulativa: DFlash2 + MTP sobre hardware Thor permite medir la ganancia de latencia del drafter en un clúster real de cuatro nodos.
- Prototipado de asistentes con contexto masivo en el borde: útil para análisis de logs, auditoría de código o resumen de corpus locales sin dependencia de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Clúster de 4× NVIDIA Jetson AGX Thor T5000 (`sm_110a`), un nodo por rango TP.
- Almacenamiento: 375,0 GB de repositorio; pesos compactados de 348,11 GiB distribuidos en 780 archivos.
- Memoria: la model card no detalla el reparto exacto de VRAM por nodo; el perfil EXLR8 K4/K3 y la caché KV `int4` están dimensionados para la memoria unificada del Thor, pero la cifra concreta no está disponible.
- Red: malla óptica biyectiva K4 de 3×25GbE por nodo (75 Gbps agregados), con soporte de `/dev/mgbe_zc` y `libtmr.so`.
- Runtime: contenedor ARM64 slim de 575,2 MiB; no requiere PyTorch ni vLLM.
- Controladores: binarios Go estáticos (`CGO_ENABLED=0`) para `amd64` y `arm64`.
- No cabe en GPU de consumo convencional (RTX 4090, etc.); está diseñado exclusivamente para el hardware Jetson AGX Thor T5000.
- Opciones de despliegue: paquete `.lpk` de LazyCat AI Pod o arranque manual del runtime desde `runtime/`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-EXLR8-K4-Thor-TP4 (este) | 744B MoE | 442.354 | MIT | 4× Jetson AGX Thor T5000 | Hugging Face |
| kindlingai/glm-5.3-exlr8-k4-4x-spark | 744B MoE (EXLR8 K4) | no disponible | no disponible | 4× DGX Spark | Hugging Face / GitHub |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | 744B MoE (EXLR8 K2/K3/K4) | no disponible | no disponible | no disponible | Hugging Face |
| incoai/GLM-5.3-DFlash2 | drafter (tamaño no disponible) | no disponible | no disponible | complementario al modelo base | Hugging Face |

La comparación se limita a las variantes del mismo modelo base y sus artefactos asociados; no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo entrenado: hereda los sesgos y limitaciones de GLM-5.3, que no se documentan en la información disponible.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad en esta distribución.
- La licencia MIT se declara en la model card, pero el repositorio remite a `LICENSE` y `NOTICE` para los detalles; conviene revisarlos antes de uso comercial.
- Dependencia estricta de hardware: solo funciona en 4× Jetson AGX Thor T5000 con la malla óptica TMR; no es portable a GPU convencionales ni a otros aceleradores.
- El runtime está empaquetado para ARM64 y no incluye PyTorch ni vLLM, lo que limita la integración con herramientas estándar del ecosistema.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se especifican los idiomas soportados ni el número de parámetros activos del MoE.
- El tamaño de 375 GB y la complejidad del clúster implican un coste de despliegue y mantenimiento elevado.
- No hay benchmarks publicados que permitan verificar la calidad tras la cuantización EXLR8 `bit387`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manateelazycat/GLM-5.3-EXLR8-K4-Thor-TP4
- Receta y suite de benchmarks: https://github.com/kindlingai/glm-5.3-exlr8-k4-4x-spark
- Motor de inferencia gr8: https://github.com/kindlingai/gr8
- Pesos originales: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Drafter DFlash2: https://huggingface.co/incoai/GLM-5.3-DFlash2
