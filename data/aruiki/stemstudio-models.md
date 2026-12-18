# aruiki/stemstudio-models

## Resumen

Apollo (ONNX, browser export) es una exportación a ONNX del modelo Apollo, un sistema de restauración de audio de alta calidad propuesto por Kai Li y Yi Luo en el artículo "Apollo: Band-sequence Modeling for High-Quality Audio Restoration" (ICASSP 2025). El repositorio `aruiki/stemstudio-models` redistribuye esos pesos originales en formato ONNX para su ejecución en el navegador mediante `onnxruntime-web`, tanto con WebGPU como con WASM.

El modelo opera en el dominio de la frecuencia: recibe la parte real e imaginaria de una STFT (44,1 kHz, ventana de 882 muestras, hop de 441) y devuelve el espectro restaurado con la misma forma. La exportación modifica la separación en bandas del modelo original, sustituyéndola por un `reshape` seguido de una convolución 1-D agrupada, con el objetivo de evitar un fallo de `concat` en WebGPU manteniendo la equivalencia matemática (diferencia de salida de aproximadamente 5e-7 respecto al original).

Su relevancia radica en que permite restaurar audio directamente en el cliente sin servidor, algo útil para aplicaciones web de edición y limpieza de audio. El repositorio ocupa 0,1 GB y no incluye información sobre arquitectura interna, número de parámetros ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de restauración de audio basada en modelado por secuencias de bandas (band-sequence modeling), operando sobre espectrogramas STFT; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada `[batch, 442, frames]`) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de audio; no disponible en la metadata) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`restore/apollo.onnx`) |

## Arquitectura y entrenamiento

Apollo se presenta en el artículo original como un modelo de restauración de audio de alta calidad basado en "band-sequence modeling", una técnica que procesa la señal en bandas de frecuencia. La exportación ONNX mantiene la misma matemática del modelo original, pero reescribe la separación en bandas como un `reshape` más una convolución 1-D agrupada para evitar un bug de `concat` en WebGPU. La STFT y la iSTFT se realizan fuera del modelo, de modo que la red trabaja exclusivamente sobre la parte real e imaginaria del espectro.

No se dispone en la información proporcionada de datos sobre el número de tokens o horas de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de restauración de audio). Tampoco se detallan innovaciones adicionales más allá del esquema de bandas y la equivalencia numérica verificada frente al modelo original (diferencia de ~5e-7).

## Capacidades

- Restauración de audio: elimina ruido y artefactos en señales de audio a 44,1 kHz mediante procesado en el dominio espectral.
- Entrada y salida espectral: acepta tensores `re` e `im` de forma `[batch, 442, frames]` y devuelve el espectro restaurado con la misma forma.
- Ejecución en navegador: compatible con `onnxruntime-web` usando WebGPU o WASM.
- Procesado por lotes y por tramas: la dimensión `batch` y la dimensión de `frames` permiten procesar múltiples fragmentos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a un modelo de audio).
- No se documentan modos especiales como thinking mode, visión o audio de entrada directa (la entrada es espectro, no waveform).

## Casos de uso

- Restauración de audio en el navegador: integrar el ONNX en una aplicación web con `onnxruntime-web` (WebGPU/WASM) para limpiar grabaciones de usuario sin enviar el audio a un servidor, reduciendo latencia y coste de infraestructura.
- Herramienta de edición de audio online: el modelo encaja en un editor tipo DAW ligero que aplica restauración sobre selecciones o pistas completas, ya que la STFT/iSTFT se gestiona fuera del modelo y se puede trocear por tramas.
- Limpieza de grabaciones de voz para podcasts: procesar entrevistas grabadas en entornos ruidosos antes de la publicación, aprovechando la ventana de 882 muestras y hop de 441 a 44,1 kHz.
- Restauración de archivos históricos o digitalizaciones: aplicar el modelo a grabaciones analógicas digitalizadas para reducir ruido de fondo, con la ventaja de poder ejecutarse localmente en el cliente.
- Preprocesado para pipelines de ASR: limpiar audio antes de pasarlo a un sistema de reconocimiento de voz, mejorando la relación señal-ruido sin depender de servicios en la nube.
- Aplicaciones de privacidad: al ejecutarse íntegramente en el navegador, es adecuado para audio médico, legal o confidencial que no debe salir del dispositivo del usuario.
- Prototipado y demos: el tamaño del repositorio (0,1 GB) y el formato ONNX facilitan incluir el modelo en demos web sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer, aunque no se detalla el consumo exacto.
- GPU recomendadas: no se especifican; al ejecutarse con `onnxruntime-web` en WebGPU, funciona en GPUs integradas en navegadores compatibles (Chrome/Edge con WebGPU) y en GPUs dedicadas consumer.
- Cabe en GPU consumer: sí, por el tamaño del artefacto (0,1 GB); no se detallan modelos concretos (RTX 4090, etc.) porque no hay datos de rendimiento.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM) en navegador; también puede ejecutarse con `onnxruntime` en servidor, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros para comparar con alternativas de la misma categoría (restauración de audio). Se indica "no disponible".

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo de restauración de audio entrenado con datos no descritos, puede introducir artefactos o sesgos según el tipo de ruido.
- Riesgo de alucinación espectral: como todo modelo generativo/restaurador en dominio frecuencial, puede reconstruir contenido inexistente en pasajes muy degradados; no hay evaluación publicada en esta ficha.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está fijada a una configuración STFT concreta (44,1 kHz, ventana 882, hop 441) y a una forma `[batch, 442, frames]`, lo que restringe su uso a esa configuración.
- Restricciones de licencia: CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; para uso comercial es necesario cumplir esas condiciones (no es una licencia permisiva tipo MIT/Apache).
- Caveat de producción: la exportación ONNX modifica la separación en bandas respecto al original (equivalencia numérica ~5e-7); conviene validar en el caso de uso concreto. No hay información sobre cuantización, latencia ni throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pipeline declarado ni idiomas; la documentación es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aruiki/stemstudio-models
- Pesos originales de Apollo: https://huggingface.co/JusperLee/Apollo
- Artículo original: "Apollo: Band-sequence Modeling for High-Quality Audio Restoration" — Kai Li, Yi Luo (ICASSP 2025); no se proporciona URL directa en la información disponible.
- Herramienta que lo usa: Live Audio Restore en stemstudio.jp (no se proporciona URL directa).
