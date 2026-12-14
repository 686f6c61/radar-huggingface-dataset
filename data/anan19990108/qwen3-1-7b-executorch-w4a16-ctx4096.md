# anan19990108/qwen3-1.7b-executorch-w4a16-ctx4096

## Resumen

Este repositorio no contiene un modelo descargable, sino las notas de compilación (build notes) de una exportación de Qwen3-1.7B al formato ExecuTorch con cuantización de pesos W4A16, orientada a ejecución en Android sobre el acelerador Qualcomm Hexagon. El autor, anan19990108, documenta el proceso de conversión del modelo original de Qwen a un paquete `.pte` con una ventana de contexto de 4.096 tokens y una reserva de salida de 384 tokens, destinado a dispositivos con SoC SM8550 (Snapdragon 8 Gen 2) y Hexagon v73.

La relevancia de estas notas es práctica: documentan una ruta concreta de despliegue on-device de un transformer de 1.700 millones de parámetros con cuantización de 4 bits en pesos y activaciones de 16 bits, usando ExecuTorch 1.3.0 y QAIRT 2.47.0.260601. El paquete compilado existe y fue validado localmente, pero el autor indica explícitamente que el `.pte` permanece en almacenamiento interno a la espera de revisar los componentes de Qualcomm incrustados o derivados, por lo que no se publica.

Conviene subrayar que este repositorio es material de investigación y documentación de build, no un artefacto listo para producción. Quien busque el modelo en sí debe acudir al Qwen3-1.7B original de Qwen; quien busque replicar el pipeline de exportación a ExecuTorch encontrará aquí referencias útiles de versiones, tamaños y hashes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ExecuTorch |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (con reserva de salida de 384 tokens) |
| Tipos de cuantizacion | W4A16 (pesos de 4 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch); pesos originales en safetensors en el repositorio upstream |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El repositorio no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO); esa información corresponde a la model card oficial de Qwen. Lo que sí documenta este repositorio es el proceso de exportación: conversión a ExecuTorch 1.3.0 con el backend QNN de QAIRT 2.47.0.260601, cuantización W4A16 y compilación dirigida a Android SM8550 con Hexagon v73.

La innovación técnica destacable es la propia cadena de build: un paquete `.pte` de 1.747.915.136 bytes (aproximadamente 1,63 GiB) con SHA-256 `3b147d20665da9efbbdfe1ec0e440045df4ee2f34944eb3beb03b368f94dc9e1`, validado con un runner de chat Android que aplica la plantilla de Qwen3. El contexto de 4.096 tokens con reserva de 384 para la salida implica que el KV-cache se dimensiona para alojar la conversación más la generación en memoria del acelerador. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multirretorno, heredada del modelo base Qwen3-1.7B.
- Razonamiento y matemáticas básicas propias de un modelo de 1.700 millones de parámetros.
- Generación de código, con las limitaciones esperables en este tamaño.
- Soporte multilingüe del modelo base (el repositorio no detalla la lista de idiomas).
- Ejecución on-device en Android mediante el backend QNN de Qualcomm, sin dependencia de servidores.
- Integración con la plantilla de chat de Qwen3 en el runner de validación.
- No se documenta soporte de tool calling, agentes, visión ni audio en esta exportación.

## Casos de uso

- Asistentes conversacionales offline en Android: el paquete está compilado para SM8550 y permite mantener diálogos multi-turno con 4.096 tokens de contexto sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Replicación del pipeline de exportación: las notas sirven como referencia de versiones (ExecuTorch 1.3.0, QAIRT 2.47.0.260601) y de parámetros de compilación para equipos que quieran portar otros modelos Qwen a Hexagon.
- Evaluación de cuantización W4A16 en hardware móvil: el hash y el tamaño del `.pte` permiten verificar builds reproducibles y comparar calidad frente a otras configuraciones.
- Prototipado de funciones de resumen y reescritura de texto en aplicaciones móviles, donde un modelo de 1.700 millones con contexto de 4.096 tokens cubre documentos cortos y correos.
- Autocompletado y asistencia de escritura en teclados Android, aprovechando la inferencia local y la baja latencia esperable en el acelerador Hexagon.
- Investigación académica sobre despliegue de LLM en dispositivos: el repositorio documenta decisiones de contexto, reserva de salida y backend que son útiles para estudios de eficiencia energética y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente aporta el tamaño del paquete compilado (1.747.915.136 bytes), su hash SHA-256 y las versiones de las herramientas empleadas; no incluye métricas de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM: no aplica; el objetivo es memoria unificada de un SoC móvil, no una GPU de escritorio.
- SoC objetivo: Qualcomm SM8550 (Snapdragon 8 Gen 2) con Hexagon v73.
- GPU de escritorio: no disponible para esta exportación; el `.pte` está compilado para el backend QNN de Android.
- Cabe en consumer GPU: no aplica a este artefacto; el modelo Qwen3-1.7B original sí puede ejecutarse en GPUs de consumo mediante otras herramientas.
- Despliegue: ExecuTorch 1.3.0 con QAIRT 2.47.0.260601 y un runner de chat Android con la plantilla de Qwen3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/qwen3-1.7b-executorch-w4a16-ctx4096 | 1.700 M | 4.096 | `.pte` (ExecuTorch) | Apache 2.0 | Solo notas; sin pesos descargables |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | safetensors | Apache 2.0 | Pesos públicos en Hugging Face |
| Exportaciones ExecuTorch de Llama 3.2 1B | 1.200 M | variable según build | `.pte` | Llama Community License | Disponibles en el ecosistema ExecuTorch |

La comparación con otras exportaciones ExecuTorch depende de builds concretos y no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene modelo descargable ni paquete ejecutable; el `.pte` permanece en almacenamiento interno pendiente de revisión de componentes de Qualcomm.
- No se han publicado evaluaciones de calidad tras la cuantización W4A16; la degradación respecto al modelo original es desconocida.
- El contexto está limitado a 4.096 tokens, con 384 reservados para la salida, lo que reduce el espacio efectivo de entrada.
- La compilación está atada a SM8550 y Hexagon v73; no es portable a otros SoC sin recompilar.
- Riesgo de alucinación inherente a un modelo de 1.700 millones de parámetros, agravado por la cuantización de pesos a 4 bits.
- La licencia Apache 2.0 del repositorio no cubre necesariamente los componentes de Qualcomm derivados, cuya revisión es precisamente la que bloquea la publicación.
- No hay información sobre sesgos del modelo base en este repositorio; debe consultarse la model card de Qwen3-1.7B.

## Enlaces

- Repositorio: https://huggingface.co/anan19990108/qwen3-1.7b-executorch-w4a16-ctx4096
- Notas anteriores: https://huggingface.co/anan19990108/qwen3-1.7b-executorch-w4a16-ctx4096/blob/044e97b98d25e914f0e2fdefcaebf2fe78b0933a/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
