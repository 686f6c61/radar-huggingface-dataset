# Avalavaxxx/asya-ai-mnn-sd15

## Resumen

ASYA AI — Stable Diffusion 1.5 (MNN) es un paquete convertido para el motor de inferencia MNN de Alibaba, orientado a la ejecución de generación de imágenes texto-a-imagen en dispositivos Android con arquitectura ARM64 (arm64-v8a). Lo publica el usuario Avalavaxxx dentro del proyecto ASYA AI, y deriva del checkpoint original Stable Diffusion 1.5 de Stability AI mediante una conversión ONNX a MNN con cuantización de pesos de 8 bits.

El repositorio no contiene el checkpoint original de Diffusers, sino los ficheros MNN listos para desplegar en la aplicación Android ASYA AI, empaquetados en el archivo `asya-sd15-mnn-model.tar.gz` junto con sumas de verificación SHA256. Su relevancia radica en que permite ejecutar SD 1.5 en móviles sin depender de infraestructura en la nube, reduciendo el tamaño del modelo (1,0 GB en el repositorio) gracias a la cuantización de 8 bits y al runtime optimizado de MNN.

Al tratarse de un derivado de SD 1.5, hereda la arquitectura de difusión latente (UNet, encoder de texto CLIP y VAE) y las restricciones de la licencia CreativeML Open RAIL-M, incluyendo las restricciones de uso del Anexo A.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + CLIP text encoder + VAE), convertida a MNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto-a-imagen; el prompt se tokeniza con el tokenizer de CLIP de SD 1.5) |
| Tipos de cuantizacion | Cuantizacion de pesos de 8 bits (proceso de conversion ONNX a MNN) |
| Idiomas soportados | no disponible (prompts en ingles recomendados por herencia de SD 1.5) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | MNN (archivo `asya-sd15-mnn-model.tar.gz`); no incluye el checkpoint Diffusers original |

## Arquitectura y entrenamiento

El modelo es un derivado convertido de Stable Diffusion 1.5, un modelo de difusión latente compuesto por un UNet para el proceso de denoising, un encoder de texto CLIP para condicionar el prompt y un VAE para codificar y decodificar las imágenes en el espacio latente. La conversión se realizó desde ONNX a MNN, el motor de inferencia de código abierto de Alibaba, con cuantización de pesos de 8 bits y compilación dirigida a Android ARM64 (arm64-v8a).

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información proporcionada; el modelo hereda el entrenamiento del checkpoint base Stable Diffusion 1.5. La innovación técnica destacable es el empaquetado para MNN-Diffusion, que permite inferencia local en dispositivos móviles Android con menor huella de memoria que el checkpoint original.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural.
- Ejecución local en dispositivos Android ARM64 (arm64-v8a) mediante el runtime MNN / MNN-Diffusion.
- Cuantización de pesos de 8 bits para reducir el tamaño y el consumo de memoria en móvil.
- Distribución verificable mediante sumas de verificación SHA256 (archivo `.sha256` y `SHA256SUMS` por fichero).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Generación de imágenes en aplicaciones Android sin conexión: integración directa del paquete MNN en la app ASYA AI para producir ilustraciones a partir de prompts del usuario en el propio dispositivo, sin enviar datos a servidores externos.
- Prototipado de funciones creativas en móvil: validación de experiencias de generación de imágenes en dispositivos ARM64 antes de escalar a soluciones en la nube.
- Aplicaciones de privacidad sensible: generación de imágenes locales en escenarios donde no se permite subir prompts ni datos a servicios externos.
- Personalización de contenido visual en apps de mensajería o edición: creación de avatares o fondos generados a partir de texto en el terminal.
- Demostraciones educativas de difusión latente en Android: uso del paquete MNN para mostrar el funcionamiento de SD 1.5 en dispositivos móviles con fines formativos.
- Integración en pipelines de distribución de modelos móviles: verificación de integridad con SHA256 y despliegue del archivo tar.gz en repositorios de builds de Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB y los pesos están cuantizados a 8 bits, lo que reduce el requisito de memoria respecto al checkpoint original.
- GPU recomendadas: no disponible; el destino declarado es Android ARM64 (arm64-v8a), no GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: runtime Alibaba MNN / MNN-Diffusion en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASYA AI — SD 1.5 (MNN) | no disponible | no disponible | no disponible | CreativeML Open RAIL-M | Paquete MNN para Android ARM64 |
| Stable Diffusion 1.5 (original) | no disponible | no disponible | no disponible | CreativeML Open RAIL-M | Checkpoint Diffusers en Hugging Face |
| Otros derivados MNN de SD 1.5 | no disponible | no disponible | no disponible | CreativeML Open RAIL-M (heredada) | no disponible |

No se dispone de datos comparativos de rendimiento ni de parámetros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del checkpoint base Stable Diffusion 1.5; no se documentan análisis específicos.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar contenido incoherente o no fiel al prompt; no se documenta evaluación al respecto.
- Limitaciones de contexto e idioma: no se documenta el idioma de los prompts; SD 1.5 está entrenado principalmente en inglés.
- Restricciones de licencia: CreativeML Open RAIL-M incluye restricciones de uso del Anexo A; los destinatarios posteriores deben recibir una copia de la licencia y ser informados de dichas restricciones. El uso comercial está permitido sujeto a esas restricciones.
- Caveat para producción: el repositorio no contiene el checkpoint Diffusers original, solo los ficheros MNN convertidos; la conversión y el empaquetado los mantiene el proyecto ASYA AI, sin documentación detallada del proceso.
- El modelo está orientado exclusivamente a Android ARM64 (arm64-v8a); no se documenta compatibilidad con otras plataformas.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez y soporte de la comunidad no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Avalavaxxx/asya-ai-mnn-sd15
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Licencia original: https://github.com/CompVis/stable-diffusion/blob/main/LICENSE
- Proyecto MNN: https://github.com/alibaba/MNN
