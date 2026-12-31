# Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V3-Basalt

## Resumen

Muse Glimmer 1.5 30B · CHiPS V3 for Basalt es una edición comunitaria del modelo multimodal Muse Glimmer 1.5 30B de Meta, empaquetada en un único fichero en formato Basalt con pesos NVFP4. La publica el usuario Kujirachan sobre el paquete Base de jesdga (Muse-Glimmer-1.5-Basalt) y aplica las ediciones CHiPS V3, orientadas a reducir rechazos ("abliterated") en las respuestas del modelo. El paquete conserva el tokenizador original, la plantilla de chat, la torre de visión y el borrador decodificador DFlash 2 del empaquetado de referencia.

El fichero pesa 17,98 GiB e incluye 36 proyecciones de texto sustituidas por los pesos NVFP4 de la release V3, repackeados sin volver a redondear los códigos de 4 bits. La relevancia de esta publicación es limitada: se trata de una conversión de comunidad sin validación de inferencia en hardware Blackwell, con 0 descargas y 1 like en el momento de la consulta, por lo que debe tratarse como material experimental y no como un modelo listo para producción.

La información disponible no detalla la arquitectura interna, el número de parámetros activos ni la longitud de contexto; los datos que sí constan proceden de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete incluye torre de visión y borrador DFlash 2; arquitectura del tronco no especificada) |
| Parametros totales | 30B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits con escalas por bloque y escala FP32 por proyección) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso de Meta para Muse Glimmer) |
| Formato de pesos | Basalt (.basalt, fichero único de 17,98 GiB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del tronco (transformer, MoE, híbrida u otra), el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card únicamente indica que el fichero integra la torre de visión y el borrador DFlash 2 del paquete de jesdga, y que las 36 proyecciones de texto se sustituyeron por los pesos NVFP4 de la release CHiPS V3.

El proceso de conversión está documentado y verificado a nivel de integridad de fichero: los códigos de 4 bits y las escalas por bloque se reempaquetaron sin nuevo redondeo, se copió la escala FP32 por proyección (35 cambiaron, una se mantuvo igual) y las escalas de entrada de las capas MLP no se modificaron. Las comprobaciones reportadas incluyen coincidencia byte a byte en 36/36 proyecciones frente al paquete Basalt de origen, coincidencia 36/36 al reconvertir las proyecciones CHiPS V3 a formato GGUF, 7/7 hashes de sección validados con el lector de ficheros de Basalt y coincidencia de SHA-256 al revertir los cambios de peso, escala y metadatos. Estas verificaciones cubren solo la integridad del fichero; la calidad en ejecución, el comportamiento de tool calling, la aceptación de DFlash 2 y el throughput quedan sin medir.

## Capacidades

- Generación de texto y conversación por chat mediante plantilla de chat incluida.
- Capacidades de visión: el paquete conserva la torre de visión del modelo base.
- Presunta capacidad de tool calling: la propia model card propone como prueba de validación un tool call seguido de un segundo turno, aunque no hay resultados publicados.
- Decodificación especulativa mediante el borrador DFlash 2, activable con el flag `--spec 16` en Basalt.
- Modo "abliterated" (CHiPS V3) orientado a reducir rechazos; no es una capacidad adicional verificada y conlleva riesgos descritos más abajo.
- Capacidades multilingües: no disponibles como dato; no se especifican idiomas soportados.
- Razonamiento, matemáticas y generación de código: no documentados en la información disponible.

## Casos de uso

- Pruebas de validación en hardware Blackwell: el autor solicita explícitamente que la comunidad verifique si el modelo carga y completa una respuesta de chat corta, incluyendo un tool call y un segundo turno, para confirmar que ambas respuestas terminan correctamente.
- Evaluación de decodificación especulativa: comparar el rendimiento con `--spec 0` (DFlash 2 desactivado) frente a `--spec 16` (activado) con el mismo prompt y ajustes, registrando bucles, respuestas finales truncadas y cambios de velocidad.
- Validación de la torre de visión: describir imágenes propias y comparar el resultado con el paquete Basalt sin modificar, lo que permite detectar si el repackaging afectó a la rama multimodal.
- Verificación de integridad reproducible: descargar el fichero y `SHA256SUMS.txt`, ejecutar `sha256sum -c` y comparar con el registro de conversión incluido, útil en pipelines internos que necesiten auditar artefactos de terceros.
- Investigación sobre alineación y rechazos: al ser una edición orientada a reducir refusals, puede emplearse en estudios controlados que midan la tasa de rechazo frente al modelo original de Meta, siempre en entornos aislados.
- Integración en pipelines de experimentación con Basalt: servir el modelo con `basalt serve` (versión 0.10.0 o superior) detrás de una API interna para probar herramientas y flujos multi-turno antes de decidir un despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que el rendimiento en ejecución, el comportamiento de tool calling, la aceptación de DFlash 2 y el throughput de esta build no se han medido. Tampoco se reportan latencias ni comparaciones con el paquete Basalt sin modificar.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 17,98 GiB; hay que añadir memoria para el contexto y los búferes de ejecución (no se especifican cifras concretas).
- GPU: requiere una GPU NVIDIA Blackwell compatible según el paquete de origen; el autor no ha ejecutado inferencia en Blackwell todavía.
- GPU de consumo: no disponible; no consta soporte en RTX 4090 ni en otras GPU consumer, y el formato NVFP4 depende de hardware Blackwell.
- Software: Basalt 0.10.0 o superior (repositorio github.com/jesdga95/basalt). Los comandos de la model card usan la CLI de Hugging Face y el binario `basalt` en el PATH.
- Despliegue: `basalt serve <fichero>.basalt --spec 0` como punto de partida, con `--spec 16` para activar DFlash 2. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor pide reportar cambios de velocidad al activar DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Vision | Licencia | Estado |
|---|---|---|---|---|---|---|
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V3-Basalt | 30B (total) | no disponible | NVFP4, .basalt | Sí (torre conservada) | Apache 2.0 + política de uso de Meta | Experimental, sin inferencia validada |
| jesdga/Muse-Glimmer-1.5-Basalt | no disponible | no disponible | Basalt | Sí | no disponible | Paquete base de referencia |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (según nombre) | no disponible | NVFP4 | no disponible | Apache 2.0 + política de uso | Release oficial de Meta |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | NVFP4 | Asistente / borrador DFlash 2 | Apache 2.0 + política de uso | Release oficial de Meta |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B (según nombre) | no disponible | GGUF | no disponible | no disponible | Cuantización GGUF de Unsloth |

## Limitaciones y advertencias

- Edición "abliterated" orientada a reducir rechazos: la model card avisa de que el modelo puede aceptar premisas falsas o producir respuestas inseguras, por lo que las afirmaciones importantes deben verificarse de forma independiente.
- Sin validación de inferencia: el autor no ha ejecutado el modelo en hardware Blackwell; la calidad, el tool calling, la aceptación de DFlash 2 y el throughput en esta build no están medidos.
- Verificación limitada a la integridad: las comprobaciones 36/36, 7/7 y SHA-256 cubren el fichero, no el comportamiento del modelo.
- Riesgo de alucinación: no documentado por el autor, pero inherente a un ajuste comunitario sin evaluación publicada.
- Idiomas y contexto: no especificados; no puede asumirse cobertura multilingüe ni una ventana de contexto concreta.
- Licencia: Apache 2.0, pero el modelo base de Meta incluye una política de uso adicional que debe cumplirse en despliegues comerciales.
- Dependencia de hardware y software exóticos: requiere Basalt ≥ 0.10.0 y GPU NVIDIA Blackwell, lo que restringe el despliegue a entornos concretos.
- Fichero único de 17,98 GiB: la carga implica requisitos de memoria que deben sumarse a contexto y búferes de runtime.
- El repositorio GGUF de origen conservó el nombre V2 tras actualizar los pesos a V3, lo que puede provocar confusiones al comparar artefactos.
- Estado del repositorio: 0 descargas y 1 like; no existe evidencia de uso real en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V3-Basalt
- Paquete Basalt de origen (jesdga): https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt/tree/cc9927ff66a17699b784c3840ca2537e61a841d3
- Release V3 en GGUF (repositorio nombrado V2): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/tree/0532e26fb0501158e169d49399fcfebd42934c3b
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Guía de Muse Glimmer en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/museglimmer.md
- Lector de ficheros de Basalt: https://github.com/jesdga95/basalt/blob/50b6aa42a7fb2796c823231a035fb6d5ef9f2b9b/tools/model_file.py
- Modelo NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash 2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- GGUF original de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/blob/main/USAGE_POLICY.md
- Discusiones del repositorio: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V3-Basalt/discussions
- Registro de conversión y sumas SHA-256: ficheros `conversion.json` y `SHA256SUMS.txt` en el repositorio del modelo.
