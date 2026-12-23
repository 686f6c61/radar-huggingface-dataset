# HanzoHuang/Zipformer-RKNN2

## Resumen

Zipformer-RKNN2 es un conjunto de paquetes de ejecución (runtime bundles) del modelo de reconocimiento automático del habla Zipformer, exportado y optimizado para el RKNN Runtime 2.3.2 de los SoC Rockchip RK3576 y RK3588. Lo publica el usuario HanzoHuang y está pensado para usarse junto a RK Speech, un servicio Docker offline para ARM64 con interfaz web y API REST.

El modelo base es el checkpoint bilingüe inglés-chino de Zipformer de k2-fsa (Apache 2.0), cuyos grafos han sido modificados y exportados siguiendo el flujo de Rockchip Model Zoo. El repositorio ocupa 0,3 GB e incluye variantes separadas por SoC (RK3576 y RK3588) para el mismo modelo bilingüe en-zh.

Su relevancia radica en que permite ejecutar ASR offline en placas Rockchip con NPU integrada, sin depender de servicios en la nube, mediante contenedores Docker que verifican los hashes SHA-256 de los ficheros descargados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder basado en atención con downsampling tipo U-Net), exportado a RKNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato RKNN para NPU Rockchip) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (checkpoint base de k2-fsa); textos de licencia incluidos en cada directorio de runtime |
| Formato de pesos | RKNN (runtime Rockchip RKNN Runtime 2.3.2) |

## Arquitectura y entrenamiento

Zipformer es una arquitectura de reconocimiento de voz de la familia k2-fsa/icefall que emplea un encoder con múltiples escalas temporales, atención lineal y mecanismos de downsampling inspirados en U-Net, lo que reduce el coste computacional frente a transformers convencionales en tareas de ASR. El checkpoint base es el modelo bilingüe inglés-chino de k2-fsa, entrenado originalmente con los recetarios de icefall.

En este repositorio, los grafos del modelo han sido modificados y exportados con las herramientas de Rockchip Model Zoo para ejecutarse sobre la NPU (RKNPU) de los SoC RK3576 y RK3588 mediante RKNN Runtime 2.3.2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste adicionales en esta exportación.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en inglés y chino.
- Ejecución en NPU Rockchip (RK3576 y RK3588) mediante RKNN Runtime 2.3.2.
- Integración con RK Speech: servicio Docker offline para ARM64 con interfaz web y API REST.
- Verificación de integridad de los ficheros mediante hashes SHA-256 durante la descarga del build.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Transcripción offline en dispositivos embebidos: desplegar RK Speech en una placa RK3576 o RK3588 para transcribir audio en inglés o chino sin conexión a internet, usando la NPU para reducir el consumo energético.
- Asistentes de voz locales: integrar la API REST de RK Speech en aplicaciones de domótica o kioscos para capturar comandos de voz en entornos sin conectividad.
- Procesamiento de reuniones o notas de voz en el borde: ejecutar el modelo en un mini-PC ARM64 con SoC Rockchip para transcribir grabaciones localmente y mantener los datos en el dispositivo.
- Pipelines de accesibilidad: generar subtítulos en tiempo real para vídeo o audio en aplicaciones locales en inglés y chino.
- Automatización industrial: transcribir avisos o instrucciones verbales en plantas donde no se permite enviar audio a la nube.
- Evaluación de ASR en hardware Rockchip: usar los bundles como referencia para medir latencia y throughput del modelo Zipformer sobre RKNPU en distintos SoC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC compatible: Rockchip RK3576 o RK3588 con RKNPU y drivers de Rockchip instalados.
- El repositorio ocupa 0,3 GB; se requiere espacio adicional para la imagen Docker de RK Speech.
- No se especifican requisitos de VRAM ni de memoria RAM; la inferencia se ejecuta en la NPU del SoC.
- Despliegue mediante el build Docker de RK Speech para ARM64 (ver guía de build y hardware en el repositorio de GitHub).
- No se documentan latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zipformer-RKNN2 (este) | no disponible | no disponible | en, zh | Apache 2.0 (base) | Hugging Face, bundles RKNN para RK3576/RK3588 |
| k2fsa-zipformer-bilingual-zh-en-t | no disponible | no disponible | en, zh | Apache 2.0 | Hugging Face (checkpoint base) |
| Zipformer estándar de k2-fsa/icefall | no disponible | no disponible | según receta | Apache 2.0 | Hugging Face / GitHub icefall |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se documentan dos variantes, ambas bilingües en-zh y específicas para RK3576 y RK3588; no hay variantes para otros SoC ni para otros idiomas.
- El modelo está acoplado al RKNN Runtime 2.3.2 y a la NPU de Rockchip; no es portable directamente a GPU o CPU genéricas sin reexportar.
- No se han publicado métricas de precisión (WER/CER) ni benchmarks en este repositorio.
- La licencia del repositorio no está declarada explícitamente en los metadatos de Hugging Face; la licencia Apache 2.0 corresponde al checkpoint base de k2-fsa y los textos de licencia se incluyen en cada directorio de runtime.
- El uso comercial está sujeto a los términos de Apache 2.0 del checkpoint base y a las condiciones de uso de Rockchip Model Zoo y RKNN Runtime.
- No hay información sobre sesgos, riesgo de alucinación (propio de ASR, como errores de transcripción) ni limitaciones de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/Zipformer-RKNN2
- Checkpoint base k2-fsa: https://huggingface.co/csukuangfj/k2fsa-zipformer-bilingual-zh-en-t
- RK Speech (build y guía de hardware): https://github.com/Hanzo-Huang/rk-speech#build-and-publish
- Rockchip Model Zoo: https://github.com/airockchip/rknn_model_zoo
