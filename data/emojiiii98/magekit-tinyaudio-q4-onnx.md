# emojiiii98/magekit-tinyaudio-q4-onnx

## Resumen

magekit-tinyaudio-q4-onnx es una exportación a ONNX Runtime del generador de efectos de sonido TinyAudio, original de junxiliu, realizada por el usuario emojiiii98 para el proyecto MageKit. El modelo implementa un generador de flow matching para texto-a-audio con pesos linealizados en 4 bits y almacenamiento FP16 para pesos seleccionados, pensado para ejecutarse en el navegador mediante el execution provider WebGPU de ONNX Runtime Web.

El artefacto principal es un único fichero ONNX autocontenido de 43.673.282 bytes (aproximadamente 41,6 MiB) que ejecuta un paso Euler del generador. El pipeline completo de MageKit reutiliza el tokenizador, el codificador de texto y el decodificador de audio VAE de la variante MeanFlow del mismo autor, publicados en un repositorio compartido con revisión fijada.

Su relevancia radica en que permite síntesis de efectos de sonido en cliente (navegador) sin GPU dedicada ni backend, con un footprint de pesos muy reducido gracias a la cuantización Q4, lo que facilita integrar generación de audio en aplicaciones web interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (generador de audio condicionado por texto); exportado a ONNX |
| Parametros totales | No disponible (pesos Q4 con almacenamiento FP16 selectivo; fichero de 43.673.282 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por features de texto; 44 frames latentes = 1 s, 87 frames = 2 s) |
| Tipos de cuantizacion | Q4 (pesos lineales en 4 bits) con FP16 para pesos seleccionados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime, execution provider WebGPU) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow matching para generación de audio condicionada por texto. La inferencia se realiza paso a paso: cada llamada al grafo ONNX computa un paso Euler que recibe las características de texto condicionadas y no condicionadas (`text_hidden` y `text_padding_mask`), el latente actual `x` con forma `[1, frames, 64]` y los escalares `t` y `dt`, y devuelve `x_next`. La exportación utiliza CFG 9 y está probada con 25 pasos Euler inversos y un time shift de 2.

El pipeline de MageKit emplea 44 frames latentes para un segundo de audio y 87 para dos segundos, rellena el latente más corto para el decodificador compartido y recorta la forma de onda a la duración seleccionada a 44,1 kHz. El export se basa en el checkpoint original `tinyaudio.pth` en la revisión 28e4c990 del repositorio junxiliu/TinyAudio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de efectos de sonido a partir de texto (pipeline text-to-audio).
- Ejecución de un paso Euler de flow matching por llamada, encadenable para muestreo multi-paso (25 pasos en la configuración probada).
- Condicionamiento con classifier-free guidance (CFG 9) mediante features de texto condicionadas y no condicionadas.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU.
- Duración configurable de 1 a 2 segundos (44 o 87 frames latentes) a 44,1 kHz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Efectos de sonido en aplicaciones web interactivas: el modelo puede generar efectos a partir de prompts de texto directamente en el navegador con WebGPU, sin backend ni latencia de red, gracias a su tamaño reducido (43,6 MB) y a la ejecución ONNX.
- Prototipado de UI de audio en juegos indie: integración de sonidos cortos (1-2 s) generados bajo demanda para botones, impactos o transiciones, evitando almacenar bancos de audio.
- Herramientas de creación de contenido en cliente: generación de efectos para editores de vídeo o podcasts basados en web, donde el usuario describe el sonido y lo obtiene localmente.
- Demos educativas de flow matching: el grafo de un paso Euler permite mostrar de forma didáctica el muestreo iterativo y el CFG en un entorno web.
- Filtrado y previsualización rápida: generar variantes de un efecto para seleccionar la más adecuada antes de producir una versión de mayor calidad con el modelo original.
- Aplicaciones offline o con privacidad estricta: al ejecutarse en el dispositivo, los prompts no salen del cliente, útil en entornos con restricciones de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero del generador ocupa 43,6 MB en disco, por lo que el uso de memoria en GPU es del orden de decenas de MB más las activaciones del latente `[1, frames, 64]`.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores basados en Chromium); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, al estar cuantizado en Q4 y ejecutarse vía WebGPU en el navegador.
- Opciones de despliegue: ONNX Runtime Web con execution provider WebGPU; también es posible ejecutarlo con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles; la configuración probada usa 25 pasos Euler inversos con CFG 9.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (text-to-audio en ONNX/WebGPU cuantizado).

## Limitaciones y advertencias

- El artefacto contiene solo el generador (un paso Euler); requiere el tokenizador, el codificador de texto y el decodificador VAE del repositorio compartido de MageKit para funcionar de extremo a extremo.
- La cuantización Q4 con almacenamiento FP16 selectivo puede degradar la fidelidad del audio frente al checkpoint original `tinyaudio.pth`.
- La duración está limitada en la práctica a 1-2 segundos según la configuración documentada (44 y 87 frames latentes).
- No se documentan idiomas soportados ni evaluación de sesgos; el condicionamiento por texto depende del codificador de texto compartido.
- Riesgo de alucinación en el sentido de generar efectos que no correspondan fielmente al prompt; no hay métricas publicadas de fidelidad.
- La licencia MIT del modelo original se incluye en el repositorio; conviene verificar los términos del codificador de texto y del decodificador VAE compartidos antes de uso comercial.
- Dependencia de WebGPU: en navegadores o dispositivos sin soporte WebGPU la ejecución puede no estar disponible o ser lenta.

## Enlaces

- Hugging Face: https://huggingface.co/emojiiii98/magekit-tinyaudio-q4-onnx
- Modelo base: https://huggingface.co/junxiliu/TinyAudio
- Checkpoint original: https://huggingface.co/junxiliu/TinyAudio/blob/28e4c990d18044131e77e8528d5d79c3e7714891/weights/tinyaudio.pth
- Repositorio compartido (tokenizador, text encoder, VAE decoder): https://huggingface.co/emojiiii98/magekit-tinyaudio-mf-2s-webgpu-onnx/tree/44c1b0a36358139ad4ee88fb15e61a66ee5f6702
- Text encoder: https://huggingface.co/emojiiii98/magekit-tinyaudio-mf-2s-webgpu-onnx/blob/44c1b0a36358139ad4ee88fb15e61a66ee5f6702/onnx/text_encoder.onnx
- Audio decoder: https://huggingface.co/emojiiii98/magekit-tinyaudio-mf-2s-webgpu-onnx/blob/44c1b0a36358139ad4ee88fb15e61a66ee5f6702/onnx/vae_decode.onnx
