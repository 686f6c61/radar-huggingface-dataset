# HanzoHuang/MiniCPM5-1B-RKLLM

## Resumen

MiniCPM5-1B-RKLLM es una conversión del modelo de texto OpenBMB MiniCPM5-1B a formato RKLLM, pensada para ejecutarse sobre las NPU integradas en los SoC Rockchip RK3576 y RK3588. El trabajo lo publica HanzoHuang en Hugging Face y se apoya en RKLLM Toolkit 1.3.1, el conjunto de herramientas de Rockchip para compilar y ejecutar modelos LLM en sus aceleradores.

El modelo original es un transformer de 1.000 millones de parámetros aproximados con soporte de inglés y chino, orientado a generación de texto en entornos con recursos muy limitados. La versión RKLLM aplica cuantización W8A8 y ofrece artefactos separados por placa (`.rkllm` y ficheros `SHA256SUMS`), de modo que el desarrollador elige el directorio correspondiente a su chip y verifica la integridad antes de cargar el modelo con RKLLM Runtime 1.3.1.

Su relevancia es práctica: demuestra el flujo de conversión de un modelo open source de ~1B a la NPU de placas SBC de Rockchip para inferencia local sin GPU, un escenario habitual en domótica, dispositivos embebidos y prototipos de borde. El repositorio ocupa 2,6 GB y la licencia Apache 2.0 se mantiene tanto en el modelo original como en la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base OpenBMB MiniCPM5-1B; detalles de capas no disponibles en la información proporcionada) |
| Parametros totales | ~1.000 millones (según el identificador "1B" del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 en las versiones publicadas; se menciona un ensayo W4A16 G128 para RK3576 que fue descartado por imprecisión |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rkllm` (formato de RKLLM Runtime 1.3.1), con ficheros de verificación SHA256SUMS por directorio |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna del modelo base OpenBMB MiniCPM5-1B más allá de que se trata de un modelo de generación de texto de tipo transformer con en torno a 1.000 millones de parámetros. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de ajuste como RLHF o DPO; todos esos datos deben considerarse no disponibles en esta ficha.

La conversión a RKLLM se realizó con RKLLM Toolkit 1.3.1 y produce artefactos cuantizados en W8A8 para ejecutarse con RKLLM Runtime 1.3.1 sobre la NPU de los SoC RK3576 y RK3588. El autor menciona un intento adicional con cuantización W4A16 G128 en RK3576 que fue excluido por generar respuestas inexactas, lo que indica que la única configuración validada y publicada es W8A8. Los pesos se distribuyen por placa en directorios separados con su correspondiente fichero de sumas SHA256 para verificación previa a la carga.

## Capacidades

- Generación de texto en inglés y chino, según las pruebas básicas de pregunta-respuesta realizadas por el autor en ambas placas.
- Razonamiento y conversación de propósito general heredados del modelo base MiniCPM5-1B, aunque sin cuantificación de calidad publicada.
- Inferencia en dispositivo sobre NPU integrada (RK3576 y RK3588), sin necesidad de GPU dedicada.
- Ejecución mediante RKLLM Runtime 1.3.1 con un servidor contenedorizado de referencia (rkllm-docker).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta soporte multilingüe más allá de inglés y chino.

## Casos de uso

- Asistente de texto local en placas Rockchip: integración del `.rkllm` en una SBC RK3588 o RK3576 para responder consultas en inglés o chino sin conexión a Internet, aprovechando la NPU y evitando el coste de una GPU.
- Prototipado de interfaces conversacionales en dispositivos embebidos: uso del servidor RKLLM Docker para exponer un endpoint HTTP compatible con clientes de chat durante el desarrollo de producto.
- Experimentación académica con cuantización W8A8 en NPU: comparar la calidad de la versión RKLLM frente al modelo original OpenBMB MiniCPM5-1B en tareas de generación de texto en inglés y chino.
- Evaluación de pipelines de conversión RKLLM: emplear el repositorio como referencia reproducible del flujo OpenBMB MiniCPM5-1B -> RKLLM Toolkit 1.3.1 -> Runtime 1.3.1 en nuevas placas Rockchip.
- Generación de texto auxiliar en aplicaciones de borde: resúmenes breves, reescritura o clasificación textual en local para reducir el envío de datos a la nube, siempre que la tarea no requiera fiabilidad crítica.
- Pruebas de integración con Home Assistant u otros orquestadores domésticos como banco de pruebas: el autor señala que las pruebas del servicio de Home Assistant fallaron, por lo que este caso debe plantearse solo como experimento controlado y nunca como control real de dispositivos.
- Benchmarking interno de latencia y throughput en NPU: usar los artefactos y el servidor de referencia para medir el rendimiento de un modelo de ~1B en RK3576 y RK3588 antes de decidir una arquitectura de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente indica que ambas placas superaron pruebas básicas de pregunta-respuesta bilingüe (inglés y chino), que las pruebas genéricas del servicio de Home Assistant fallaron y que la variante W4A16 G128 de RK3576 se descartó por inexactitud. No hay cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- NPU objetivo: SoC Rockchip RK3576 o RK3588, con RKLLM Runtime 1.3.1 en la placa.
- VRAM dedicada: no aplica; la inferencia se ejecuta en la NPU integrada del SoC, no en una GPU.
- GPU recomendadas: no aplica para esta conversión; para el modelo original en GPU se requeriría hardware no especificado en la información disponible.
- Tamaño del repositorio: 2,6 GB, que incluye los artefactos `.rkllm` y los ficheros `SHA256SUMS` de ambas placas.
- Opciones de despliegue: RKLLM Runtime 1.3.1 en la placa y el servidor RKLLM Docker publicado por el autor en https://github.com/Hanzo-Huang/rkllm-docker.
- Latencia y throughput: no disponibles en la información proporcionada.
- Verificación previa obligatoria: ejecutar `sha256sum -c SHA256SUMS` en el directorio del chip correspondiente antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-RKLLM (este) | ~1.000 M | No disponible | `.rkllm` (W8A8) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| OpenBMB MiniCPM5-1B | ~1.000 M | No disponible | Pesos originales (formato no detallado) | Apache 2.0 | Hugging Face |
| Versión W4A16 G128 RK3576 | ~1.000 M | No disponible | `.rkllm` (W4A16) | Apache 2.0 | Excluida del repositorio por inexactitud |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento frente a alternativas de la misma categoría. La información disponible solo permite comparar el formato de despliegue (RKLLM frente a pesos del modelo original) y la licencia, idéntica en ambos casos.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es "solo para experimentos de texto" y que no debe usarse para control desatendido de dispositivos.
- Las pruebas del servicio de Home Assistant fallaron en ambas placas, por lo que no debe asumirse fiabilidad en integraciones de domótica.
- Las pruebas se realizaron con peticiones HTTP sintéticas y no operaron dispositivos reales; el comportamiento en un entorno con hardware conectado no está validado.
- La variante W4A16 G128 para RK3576 se descartó por respuestas inexactas; solo la configuración W8A8 está respaldada por pruebas.
- Solo se cubren inglés y chino; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación propio de un modelo de ~1B cuantizado a W8A8, sin evaluación publicada de fidelidad.
- La inferencia requiere RKLLM Runtime 1.3.1 y una NPU RK3576 o RK3588 concretas; no es portable a otras plataformas sin reconversión.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus condiciones, pero la falta de validación en producción y las advertencias del autor desaconsejan su uso en sistemas críticos.
- Repositorio recién publicado (creado y actualizado el 1 de enero de 2027) con 0 descargas y 0 likes: no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/MiniCPM5-1B-RKLLM
- Modelo base OpenBMB MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B (revisión referenciada: `ac83f813ba7da263c51a9f3ec37c2072597e54af`)
- Servidor RKLLM Docker del autor: https://github.com/Hanzo-Huang/rkllm-docker
