# LightOriginsHQ/Light-O1-Preview

## Resumen

Light-O1-Preview es un modelo de razonamiento text-to-action desarrollado por LightOriginsHQ. A partir de una instruccion en lenguaje natural, el modelo razona sobre la intencion y las restricciones del movimiento y genera una secuencia de acciones de cuerpo completo para un humanoide. La innovacion principal es que el texto de razonamiento y los codigos de accion se decodifican en un unico flujo autorregresivo: los codigos de accion son filas normales de la tabla de embeddings y no una cabeza de prediccion especifica, de modo que el razonamiento del modelo puede inspeccionarse directamente en lugar de inferirse a partir del movimiento resultante.

El modelo parte de Qwen/Qwen3.5-4B y se publica como un fine-tuning con licencia Apache 2.0. Los pesos ocupan 5.510.550.016 parametros (aproximadamente 5,5 mil millones) y el repositorio pesa 11,3 GB. Las acciones se producen en una representacion humanoide compartida, no especifica de un robot concreto, por lo que una generacion puede reutilizarse en otras morfologias mediante retargeting.

Se trata de una preview: solo se libera la capacidad text-to-action. El autor anuncia que la version completa de Light-O1 anadira vision y manipulacion. Por su enfoque (razonamiento explicito seguido de accion, decodificacion unificada y representacion agnostica al cuerpo), resulta relevante para investigacion en robotica humanoide, generacion de movimiento y modelos de accion basados en lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo derivado de Qwen3.5-4B, con decodificacion unificada de texto y codigos de accion |
| Parametros totales | 5.510.550.016 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Light-O1-Preview es un fine-tuning de Qwen/Qwen3.5-4B, un transformer autorregresivo de aproximadamente 5,5 mil millones de parametros. La particularidad arquitectonica es que los codigos de accion se integran en el espacio de embeddings del modelo como filas ordinarias de la tabla, en lugar de usar una cabeza de prediccion dedicada. Esto permite que el razonamiento en texto y la accion se generen en una sola secuencia autoregresiva y que la traza de razonamiento sea legible directamente.

Las acciones se codifican mediante un tokenizador de accion basado en FSQ (finite scalar quantization) con un codebook de 65.536 entradas, cuatro niveles de 16 y una frecuencia de 20 fps. La salida se decodifica al formato `human_action_138_v1`: desplazamiento del root en el plano del suelo por fotograma, altura de la pelvis, tasa de giro (yaw), 22 rotaciones articulares parent-local en representacion 6D y dos escalares de apertura de mano, en sistema diestro y eje Y hacia arriba a 20 fps. El modelo se presenta como entrenado con "human action pretraining" para escalar la inteligencia de cuerpo completo, aunque no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de cuerpo completo para humanoide a partir de instrucciones en lenguaje natural.
- Razonamiento explicito previo a la accion: produce una traza de razonamiento que precede a los codigos de accion y puede inspeccionarse.
- Decodificacion unificada de texto y accion en un unico flujo autorregresivo.
- Representacion de accion compartida y agnostica al cuerpo, con posibilidad de retargeting a otras morfologias.
- Salida estructurada en `human_action_138_v1` a 20 fps con esqueleto de 22 articulaciones.
- Modo thinking opcional en la inferencia (flag `--thinking`).
- Generacion de movimiento con control de manos (dos escalares de apertura).
- Vision y manipulacion: no incluidas en esta preview (anunciadas para la version completa).
- Soporte de tool calling, agentes multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de movimiento humanoide desde lenguaje natural: dado un prompt como "a person waves with the right hand", el modelo produce una secuencia de acciones en `human_action_138_v1` lista para reproducir en un simulador o robot, gracias a su decodificacion directa a codigos de accion.
- Retargeting entre morfologias: al generar en una representacion humanoide compartida, la accion puede adaptarse a distintos robots humanoides sin reentrenar el modelo, lo que facilita prototipado en laboratorios con hardware heterogeneo.
- Investigacion en razonamiento para robotica: la traza de razonamiento inspeccionable permite analizar como el modelo interpreta instrucciones y restricciones antes de actuar, util para estudiar alineacion entre intencion y movimiento.
- Prototipado rapido de comportamientos en simulacion: combinado con el ejemplo opcional de MuJoCo documentado en el repositorio, sirve para validar secuencias de movimiento antes de desplegarlas en hardware fisico.
- Generacion de datos sinteticos de movimiento: el modelo puede producir secuencias de accion a partir de descripciones textuales para aumentar datasets de entrenamiento de politicas de control.
- Demostraciones interactivas y docencia: el playground de Hugging Face Spaces y el WebUI local con vista 3D permiten probar instrucciones y visualizar el razonamiento y la accion sin configuracion local.
- Integracion en pipelines de investigacion via API HTTP: el repositorio documenta un servidor con API HTTP y una configuracion dividida entre host GPU y host de control, adecuada para entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,5 mil millones de parametros en safetensors (11,3 GB de repositorio), la inferencia en precision nativa requiere del orden de 11-12 GB de VRAM, y menos con cuantizacion, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la informacion; la inferencia GPU requiere Linux x86-64, Python 3.11 y un entorno compatible con CUDA 13.
- GPU de consumo: no confirmado por el autor; por tamano, es plausible en GPUs de consumo con VRAM suficiente, pero no se aportan datos oficiales.
- Opciones de despliegue: `light-deploy` (CLI) y `light-deploy-server` (WebUI local y API HTTP) del repositorio Light-O1, instalados con `uv sync --extra inference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Light-O1-Preview | 5,51 B | no disponible | Text-to-action humanoide con razonamiento | Apache 2.0 | Hugging Face, repo GitHub, playground |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | no disponible | Generacion de texto general | no disponible en la informacion | Hugging Face |
| Alternativas text-to-motion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la informacion proporcionada; la unica referencia solida es el modelo base Qwen3.5-4B, del que Light-O1-Preview hereda la arquitectura y al que anade la capacidad de accion.

## Limitaciones y advertencias

- Es una preview: solo incluye text-to-action; vision y manipulacion no estan disponibles y se anuncian para la version completa.
- No se han publicado benchmarks, por lo que el rendimiento real en generacion de movimiento no puede evaluarse con datos objetivos.
- No se detallan los datos de entrenamiento, lo que impide evaluar sesgos, cobertura de instrucciones o posibles sobreajustes.
- Riesgo de alucinacion: como modelo autorregresivo, puede generar trazas de razonamiento plausibles que no correspondan a acciones fisicamente validas; se recomienda validacion en simulacion antes de ejecutar en hardware.
- La representacion de accion debe coincidir exactamente con `human_action_138_v1` (esqueleto de 22 articulaciones, 20 fps, sistema diestro y Y-up); desviaciones en el formato invalidan la salida.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue en las instrucciones.
- Requisitos de entorno estrictos: Linux x86-64, Python 3.11 y CUDA 13 para inferencia GPU.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de terceros incluidos en `THIRD_PARTY_NOTICES.md` y `LICENSES/`, derivados del modelo base.
- El numero de descargas (87) y likes (21) es bajo, por lo que la comunidad y el soporte son limitados en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LightOriginsHQ/Light-O1-Preview
- Repositorio de inferencia y serving: https://github.com/lightorigins/Light-O1
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/LightOriginsHQ/Light-O1-Preview-playground
- Discord de la comunidad: https://discord.gg/zwZuD9JG
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
