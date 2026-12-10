# junmo-k/valen-0.8b-ane

## Resumen

Valen-0.8B-ANE es un paquete de código fuente portable que ejecuta el modelo Valen-Decision-1.5-0.8B, un modelo de decisión multimodal (texto e imagen), de forma local sobre el Apple Neural Engine (ANE). Lo publica el usuario junmo-k como complemento del proyecto ANERun, una herramienta de despliegue para la NPU de Apple, y deriva del checkpoint original de Valen-Team alojado en Hugging Face (commit e079395). El modelo base se construye sobre Qwen3.5-0.8B y está liberado bajo licencia Apache-2.0.

La relevancia de este paquete no está en el modelo en sí, sino en el mecanismo de ejecución: permite correr inferencia de un modelo de 0,8B parámetros completamente en la Neural Engine de Apple, sin GPU dedicada, con latencias de decenas de milisegundos en entradas cortas. Está pensado para decisiones ligeras sobre texto e imágenes en local, no para generación abierta de propósito general.

El alcance de hardware es muy restringido: solo se han cualificado dos chips, el M4 base (arquitectura `h16g`, en Mac mini) y el M5 Ultra (arquitectura `h17d`, en Mac Studio). El resto de la familia Apple Silicon (M1 a M3, M4 Pro, M4 Max, M5, M5 Pro, M5 Max) no está soportada todavía. El paquete ocupa 1,9 GB y requiere ANERun 0.3.7 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-0.8B; paquete convertido a grafos para Apple Neural Engine) |
| Parametros totales | 0,8B (según denominación del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona entradas de hasta 3.105 tokens en pruebas, sin especificar el máximo) |
| Tipos de cuantizacion | No disponible (el paquete se compila para ANE; no se documentan formatos de cuantización) |
| Idiomas soportados | Inglés y coreano en el conjunto de pruebas; lista oficial de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete de código fuente portable para ANERun (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Valen-Decision-1.5-0.8B más allá de su origen en Qwen3.5-0.8B y de su naturaleza multimodal (texto e imagen) orientada a decisión. La model card del paquete remite explícitamente a la model card del modelo original para los detalles de entrenamiento y calidad de tarea, y no reproduce esa información.

Lo que sí documenta el paquete es el proceso de conversión: los pesos y grafos del checkpoint original se transforman en código fuente portable que ANERun compila para el dispositivo destino, verifica la colocación en la Neural Engine y prepara el modelo. La instalación tarda 13 minutos en el Mac Studio y 17 minutos en el M4, e incluye la descarga de aproximadamente 1,91 GB más los activos derivados y la caché nativa.

## Capacidades

- Toma de decisiones sobre texto: preguntas de opción múltiple y de sí/no, según el conjunto de evaluación del autor.
- Procesamiento de imágenes: la model card incluye una prueba con una imagen de 256 × 256 píxeles, lo que confirma entrada visual.
- Multimodalidad texto-imagen en un único modelo de 0,8B.
- Ejecución local sobre Apple Neural Engine, sin GPU dedicada ni servicios en la nube.
- Soporte de entradas largas: probado con 8 entradas de entre 622 y 3.105 tokens.
- Multilingüe parcial: validado en inglés y coreano (22 entradas de cada idioma en el conjunto corto).
- No se documentan tool calling, function calling, modo agente, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Clasificación y enrutamiento de consultas en local: el modelo puede decidir entre opciones predefinidas (por ejemplo, categoría de una solicitud) sobre texto corto con latencia de 42 a 62 ms en caliente, adecuado para preprocesar peticiones antes de enviarlas a un modelo mayor.
- Moderación o filtrado previo en el dispositivo: preguntas de sí/no sobre contenido de texto o imagen que se resuelven sin salir del Mac, útil cuando hay requisitos de privacidad.
- Asistentes de escritorio en macOS: integración en aplicaciones nativas que necesitan decisiones rápidas sobre texto o capturas de pantalla sin depender de red, gracias a la ejecución en ANE.
- Procesamiento por lotes de documentos largos: con entradas de hasta 3.105 tokens y latencias de 0,46 a 0,66 s en caliente, sirve para etiquetar o decidir sobre fragmentos de documentación en pipelines locales.
- Prototipado de modelos de decisión multimodales: el paquete permite validar el comportamiento de Valen-Decision-1.5-0.8B en hardware Apple antes de invertir en despliegue en servidor.
- Evaluación comparativa de backends: útil para equipos que comparan el rendimiento de la Neural Engine frente a CPU o GPU con el mismo checkpoint, ya que la model card ofrece métricas de referencia frente a la ejecución FP32 en CPU.
- Automatización de flujos en Mac mini: al estar cualificado en el M4 base, encaja en despliegues de bajo coste y bajo consumo para tareas de decisión continuas.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una comparación de fidelidad y latencia frente al checkpoint original ejecutado en FP32 sobre CPU:

| Entradas | Respuestas coincidentes | Mediana (diferencia abs. de probabilidad) | Percentil 90 | Máximo | Latencia en caliente (Mac Studio / M4) |
|---|---:|---:|---:|---:|---:|
| 44 cortas | 44/44 | 0,00070 | 0,0040 | 0,0059 | 42 / 62 ms |
| 8 largas | 8/8 | 0,00053 | 0,0057 | 0,0057 | 0,46 / 0,66 s |
| 1 imagen (256 × 256) | 1/1 | no disponible | no disponible | 0,00001 | 85 / 114 ms |

Las diferencias de probabilidad son idénticas en ambos Macs según el autor. El conjunto de prueba es reducido (44 entradas cortas, 8 largas y una imagen), por lo que estas cifras no constituyen una evaluación exhaustiva del modelo.

## Requisitos de hardware

- Hardware soportado: exclusivamente Apple M4 base (arquitectura `h16g`, Mac mini) y M5 Ultra (arquitectura `h17d`, Mac Studio). No hay soporte para M1, M2, M3, M4 Pro, M4 Max, M5, M5 Pro ni M5 Max.
- Sistema: macOS 27.0.1 con Xcode 27 y Metal Toolchain, según la configuración probada.
- Software: ANERun 0.3.7 o superior.
- Espacio en disco: descarga de aproximadamente 1,91 GB más espacio adicional para activos derivados y caché nativa.
- VRAM: no aplica; la inferencia se ejecuta en la Neural Engine, no en GPU.
- Tiempo de instalación: 13 minutos en Mac Studio (M5 Ultra) y 17 minutos en M4.
- Latencia en caliente: 42 a 62 ms para entradas cortas, 0,46 a 0,66 s para entradas largas, 85 a 114 ms para una imagen de 256 × 256.
- Opciones de despliegue: solo ANERun mediante `anerun models install` y `anerun serve`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Valen-0.8B-ANE (este paquete) | 0,8B | No disponible | Apache-2.0 | Solo Apple Neural Engine (M4 base, M5 Ultra) | Paquete de conversión para ANERun; multimodal texto-imagen |
| Valen-Decision-1.5-0.8B (original) | 0,8B | No disponible | Apache-2.0 | CPU/GPU mediante el código del editor | Checkpoint de referencia; ejecutable en FP32 en CPU |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache-2.0 | Múltiples backends | Modelo base del que deriva Valen; no es un modelo de decisión específico |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, más allá de la comparación de fidelidad frente al checkpoint original.

## Limitaciones y advertencias

- Compatibilidad de hardware extremadamente limitada: solo funciona en M4 base y M5 Ultra; el resto de chips Apple Silicon no está soportado.
- Dependencia de macOS 27.0.1, Xcode 27 y Metal Toolchain, lo que restringe su uso a entornos muy actualizados.
- El paquete es una conversión, no un modelo nuevo: la calidad de tarea depende enteramente del modelo base Valen-Decision-1.5-0.8B, cuya model card no se reproduce aquí.
- El conjunto de evaluación es muy pequeño (44 entradas cortas, 8 largas, una imagen), por lo que las métricas de coincidencia no son concluyentes sobre el comportamiento general.
- Idiomas validados solo inglés y coreano; no hay lista oficial de idiomas soportados.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en producción.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Aunque la licencia es Apache-2.0, conviene revisar el aviso de conversión (NOTICE) por si impone condiciones adicionales sobre los activos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/junmo-k/valen-0.8b-ane
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Commit del checkpoint original: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B/tree/e079395fe9b8e0763b384af403e636e91c1a1559
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia: https://huggingface.co/junmo-k/valen-0.8b-ane/blob/main/LICENSE
- Aviso de conversión: https://huggingface.co/junmo-k/valen-0.8b-ane/blob/main/NOTICE
