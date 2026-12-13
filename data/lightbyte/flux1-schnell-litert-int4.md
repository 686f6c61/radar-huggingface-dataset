# lightbyte/flux1-schnell-litert-int4

## Resumen

`lightbyte/flux1-schnell-litert-int4` es una conversión no oficial de FLUX.1-schnell (Black Forest Labs) al formato LiteRT, pensada para ejecutar generación de imágenes texto-a-imagen en dispositivos móviles. El autor, lightbyte, ha reducido los pesos del modelo y del codificador de texto T5-XXL a 4 bits mediante GPTQ y ha fijado los ajustes de pasos de difusión con un resumen CLIP precalculado, de modo que la inferencia sea viable en hardware de telefonía.

El modelo conserva la arquitectura de difusión de FLUX.1-schnell, pero opera a una resolución de 320 px y sustituye el decodificador VAE habitual por el decodificador y codificador TAEF1 (licencia MIT). Al estar empaquetado como `.tflite` para LiteRT, no se distribuye en safetensors ni en GGUF, lo que limita su uso a entornos compatibles con el runtime de Google (Android, principalmente).

Es relevante porque demuestra la viabilidad de llevar un modelo de difusión de gran tamaño a un formato móvil con cuantización agresiva, aunque a costa de resolución, flexibilidad de parámetros y fidelidad respecto al original. La licencia Apache 2.0 del repositorio facilita su redistribución, pero el autor advierte explícitamente de que no está respaldado por Black Forest Labs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (FLUX.1-schnell) convertido a LiteRT; codificador de texto T5-XXL y CLIP; decodificador TAEF1 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el prompt se procesa con T5-XXL y CLIP) |
| Tipos de cuantización | 4 bits con GPTQ (pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (`.tflite`) |

## Arquitectura y entrenamiento

El modelo parte de FLUX.1-schnell, un transformer de difusión con atención completa y destilación por destilación de pasos (step distillation), que genera imágenes en pocos pasos. Sobre esa base, lightbyte aplica cuantización GPTQ a 4 bits a los pesos del modelo principal y del codificador de texto T5-XXL, y convierte el grafo resultante a LiteRT para su ejecución en móviles. La resolución de trabajo se fija en 320 px y los ajustes de pasos de difusión se precalculan con un resumen CLIP fijo, lo que elimina la necesidad de recalcular el condicionamiento en cada inferencia.

El repositorio incluye el decodificador y codificador TAEF1 bajo licencia MIT, en sustitución del VAE original. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; el autor solo indica que es una modificación no oficial. La innovación técnica principal es la propia conversión a LiteRT con cuantización 4-bit y la fijación de parámetros de muestreo, orientada a reducir el coste computacional y de memoria en dispositivos móviles.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural.
- Ejecución en dispositivos móviles mediante el runtime LiteRT (Android).
- Resolución de salida fija de 320 px.
- Uso de un resumen CLIP precalculado para condicionar la generación.
- Codificador de texto T5-XXL y CLIP integrados en el paquete.
- Decodificador y codificador TAEF1 incluidos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades multimodales.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Generación de imágenes en aplicaciones Android sin conexión: el modelo se ejecuta localmente con LiteRT, lo que permite crear ilustraciones o avatares sin enviar datos a un servidor.
- Prototipado rápido de interfaces móviles: sirve para generar placeholders o imágenes de muestra en fases de diseño, gracias a su resolución de 320 px y a la inferencia en dispositivo.
- Filtros y efectos creativos en apps de fotografía: el modelo puede generar variaciones estilizadas de una imagen base a partir de un prompt, integrándose en el pipeline de LiteRT.
- Educación y demos de IA generativa: útil para mostrar en un taller cómo funciona un modelo de difusión cuantizado en un teléfono, sin necesidad de GPU.
- Investigación sobre cuantización y despliegue móvil: permite medir el impacto de GPTQ a 4 bits y de la conversión a LiteRT en la calidad de imagen y en la latencia.
- Generación de contenido para juegos móviles: creación de sprites o fondos de baja resolución en tiempo de ejecución, aprovechando el tamaño reducido del paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo LiteRT para móviles, el requisito relevante es memoria RAM del dispositivo, no VRAM.
- GPU recomendadas: no aplica para el formato LiteRT; el runtime está orientado a GPU integradas en SoC móviles (Adreno, Mali) y a CPU.
- ¿Cabe en GPU consumer? No está pensado para GPU de escritorio; el paquete de 6,9 GB en disco sugiere que la ejecución requiere un dispositivo con suficiente RAM, pero no se especifica la cifra.
- Opciones de despliegue: LiteRT (anteriormente TensorFlow Lite) en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| lightbyte/flux1-schnell-litert-int4 | no disponible | no disponible | 320 px | Apache 2.0 | LiteRT | Hugging Face |
| black-forest-labs/FLUX.1-schnell (original) | no disponible | no disponible | hasta 1024 px | Apache 2.0 | safetensors | Hugging Face |
| FLUX.1-dev | no disponible | no disponible | hasta 1024 px | no comercial | safetensors | Hugging Face |

La comparación se limita al modelo original y a su variante dev, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de parámetros en la información proporcionada. La diferencia principal es el formato y la resolución: la versión LiteRT está optimizada para móviles con 4 bits y 320 px, mientras que el original mantiene mayor resolución y flexibilidad.

## Limitaciones y advertencias

- Modelo modificado y no oficial: no está revisado ni respaldado por Black Forest Labs.
- Resolución fija de 320 px, insuficiente para aplicaciones que requieran detalle fino.
- Los ajustes de pasos de difusión están precalculados con un resumen CLIP fijo, lo que reduce la flexibilidad para cambiar parámetros de muestreo.
- Cuantización a 4 bits con GPTQ: puede degradar la calidad de imagen respecto al modelo original.
- Formato LiteRT: no compatible con los pipelines habituales de difusión (diffusers, ComfyUI) sin conversión adicional.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes o no solicitadas.
- Licencia Apache 2.0 permite uso comercial, pero el aviso del autor y la licencia MIT de TAEF1 deben respetarse; conviene revisar `NOTICE.txt`.
- No se especifican requisitos de RAM del dispositivo, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lightbyte/flux1-schnell-litert-int4
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- LiteRT: https://ai.google.dev/edge/litert
- Repositorio TAEF1: no disponible en la información proporcionada.
