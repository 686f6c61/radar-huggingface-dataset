# feeder-litertlm/hy-mt3-1.8b-npu-qualcomm

## Resumen

Hy-MT3-1.8B NPU Qualcomm es una distribución de artefactos compilados del modelo de traducción Hy-MT3-1.8B de Tencent, publicada por el usuario feeder-litertlm. No se trata de un modelo nuevo entrenado desde cero, sino de un conjunto de binarios LiteRT-LM precompilados (AOT, ahead-of-time) para las unidades de procesamiento neuronal (NPU) de cinco sistemas en chip Snapdragon de Qualcomm, mediante el SDK QNN. El objetivo es ejecutar traducción automática completamente en el dispositivo, sin conexión a la nube.

El modelo base Hy-MT3-1.8B es un transformer de 1.800 millones de parámetros especializado en traducción, con licencia Apache-2.0. Esta variante añade el empaquetado necesario para que la aplicación Feeder (lector de RSS) pueda seleccionar el artefacto correspondiente al SoC del dispositivo y ejecutar la inferencia en la NPU en lugar de la CPU o la GPU.

La relevancia de esta publicación es fundamentalmente práctica: demuestra el flujo de compilación AOT de modelos de traducción para aceleradores móviles y proporciona un manifiesto (`npu_manifest.json`) con tamaños y hashes SHA-256 de cada artefacto, lo que facilita su verificación e integración en aplicaciones Android. El repositorio ocupa 10,4 GB, coherente con cinco binarios compilados para distintos SoC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Hy-MT3-1.8B); artefactos compilados con LiteRT-LM para NPU Qualcomm vía QNN |
| Parámetros totales | 1.800 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los artefactos `.litertlm` están compilados AOT; el nivel de cuantización no se detalla en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (artefactos compilados por SoC); manifiesto `npu_manifest.json` |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B es un transformer de 1,8 mil millones de parámetros orientado a traducción automática, desarrollado por Tencent y publicado con licencia Apache-2.0. La model card de esta distribución no aporta detalles sobre el dataset de entrenamiento, el número de tokens, la composición lingüística ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información correspondería a la model card del modelo base.

La innovación técnica de esta publicación no reside en el entrenamiento, sino en el despliegue: cada artefacto `.litertlm` se compila AOT con el SDK QNN de Qualcomm para un SoC Snapdragon concreto (SM8550, SM8635, SM8650, SM8750 y SM8850). La compilación AOT fija el grafo a las capacidades del acelerador, lo que elimina la compilación en tiempo de ejecución y reduce la latencia de arranque, a costa de generar un binario distinto por cada plataforma. El manifiesto `npu_manifest.json` actúa como catálogo que la aplicación consume para seleccionar el artefacto correcto según el SoC detectado.

## Capacidades

- Traducción automática: es la tarea declarada del pipeline (`translation`), orientada a la traducción de texto entre idiomas.
- Ejecución en dispositivo: inferencia local en la NPU del SoC Snapdragon, sin dependencia de red.
- Selección por hardware: el manifiesto permite a la aplicación elegir el artefacto compilado para el SoC concreto del dispositivo.
- Verificación de integridad: cada entrada del manifiesto incluye tamaño en bytes y SHA-256 del binario.
- Integración en aplicaciones Android: pensado para el proveedor de traducción local del lector RSS Feeder.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Traducción de artículos RSS sin conexión: la aplicación Feeder detecta el SoC del dispositivo, descarga el artefacto correspondiente del manifiesto y traduce los artículos localmente, preservando la privacidad del contenido leído.
- Lectura multilingüe en movilidad: usuarios que consumen fuentes en idiomas extranjeros en entornos sin conectividad (transporte, zonas rurales) obtienen traducción al vuelo gracias a la inferencia en NPU.
- Privacidad de contenido sensible: al no enviar texto a servidores externos, resulta adecuado para feeds con información confidencial o sujeta a normativa de protección de datos.
- Reducción de costes operativos: un lector de RSS con muchos usuarios evita el gasto de API de traducción en la nube al delegar el cómputo en el hardware del cliente.
- Integración en pipelines de distribución de apps Android: los desarrolladores pueden usar el flujo `tools/npu-aot/` del repositorio Feeder para generar y publicar artefactos para nuevos SoC.
- Verificación y despliegue controlado: el SHA-256 del manifiesto permite a los equipos de operaciones validar la integridad de los binarios antes de servirlos a los clientes.
- Evaluación de compilación AOT para NPU: sirve como referencia práctica para equipos que quieran portar otros modelos de traducción a aceleradores Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de traducción (BLEU, COMET, chrF), latencia ni throughput para los artefactos compilados.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en la NPU del SoC, no en una GPU dedicada.
- SoC compatibles: Snapdragon SM8550, SM8635, SM8650, SM8750 y SM8850 (un artefacto por cada uno).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; estos artefactos están compilados para NPU móvil y no están pensados para ejecutarse en GPU de escritorio.
- Ejecución en consumer GPU: no; el despliegue objetivo es en dispositivo móvil con NPU Qualcomm.
- Opciones de despliegue: LiteRT-LM con el runtime QNN de Qualcomm; el artefacto genérico CPU/GPU se aloja en `litert-community/Hy-MT3-1.8B`, no en este repositorio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B NPU Qualcomm (esta ficha) | 1,8 B | no disponible | `.litertlm` por SoC | Apache-2.0 | Hugging Face (feeder-litertlm) |
| Hy-MT3-1.8B (artefacto CPU/GPU) | 1,8 B | no disponible | LiteRT-LM genérico | Apache-2.0 | Hugging Face (litert-community) |
| Hy-MT3-1.8B (modelo base) | 1,8 B | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face (Tencent) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de traducción de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Cobertura de hardware restringida: solo hay artefactos para cinco SoC Snapdragon; dispositivos con otros chips no pueden usar esta distribución y deben recurrir al artefacto genérico CPU/GPU.
- Dependencia de la compilación AOT: cualquier actualización del modelo o del runtime QNN exige recompilar los artefactos con el SDK correspondiente.
- Idiomas soportados no documentados: la model card no especifica la lista de pares de idiomas, lo que impide evaluar su idoneidad para casos concretos sin consultar el modelo base.
- Calidad de traducción no verificada: no hay métricas publicadas para los binarios compilados; la compilación AOT puede introducir diferencias numéricas respecto al modelo original.
- Riesgo de alucinación: inherente a los modelos generativos de traducción; no se documentan salvaguardas específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del SDK QNN de Qualcomm, que puede tener sus propios términos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/feeder-litertlm/hy-mt3-1.8b-npu-qualcomm
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Artefacto genérico CPU/GPU: https://huggingface.co/litert-community/Hy-MT3-1.8B
