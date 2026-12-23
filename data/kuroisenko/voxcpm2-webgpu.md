# KuroiSenko/voxcpm2-webgpu

## Resumen

VoxCPM2-webgpu es una conversión cuantizada a 8 bits del modelo de síntesis de voz openbmb/VoxCPM2, empaquetada específicamente para ejecutarse en WebGPU mediante shaders propios. El autor, KuroiSenko, redistribuye los pesos en un formato binario personalizado acompañado de ficheros JSON que describen los tensores, junto con un codificador ONNX (`voxcpm_clip_v1_fp32.onnx`) que transforma clips de voz de 16 kHz en latentes.

El paquete está pensado para inferencia de text-to-speech directamente en navegador o entornos con WebGPU, no para servidores basados en transformers. Los pesos usan cuantización simétrica de 8 bits con una escala en media precisión por bloque, manteniendo las matrices pequeñas y sensibles en media precisión para preservar calidad. El repositorio ocupa 2,7 GB y se publica bajo licencia Apache 2.0.

Su relevancia radica en habilitar TTS neuronal de alta calidad sin GPU dedicada ni backend Python, algo útil para aplicaciones web, demos interactivas y prototipos de accesibilidad en cliente. No obstante, al ser un artefacto derivado y con formato propietario, la documentación técnica y los benchmarks son mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base VoxCPM2 de openbmb; arquitectura no detallada en la información) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits simétrica con escala FP16 por bloque; matrices sensibles en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos binarios (.bin) con metadatos JSON; codificador en ONNX (FP32) para WebGPU |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base VoxCPM2 ni de su proceso de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO). La model card del paquete derivado solo describe el proceso de empaquetado: cuantización simétrica a 8 bits con una escala en media precisión por bloque, dejando las matrices pequeñas y sensibles en media precisión, y organización de los tensores en ficheros binarios descritos por JSON para ser leídos por shaders WebGPU propios del autor.

El único componente adicional documentado es `voxcpm_clip_v1_fp32.onnx`, un codificador ONNX Runtime que convierte clips de voz de 16 kHz en latentes. No se especifica si el modelo usa un códec neuronal, un transformer de difusión o una arquitectura híbrida para la generación de audio.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, según el pipeline declarado (`text-to-speech`).
- Conversión de clips de voz de 16 kHz a latentes mediante el codificador ONNX incluido, lo que sugiere soporte de clonación de voz o condicionamiento por referencia de audio.
- Inferencia en WebGPU mediante shaders propios, orientada a ejecución en navegador o entornos con aceleración gráfica web.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales (thinking, visión, audio de entrada más allá del codificador de voz).

## Casos de uso

- Síntesis de voz en aplicaciones web: el paquete está diseñado para cargarse en WebGPU, permitiendo generar audio en el cliente sin backend Python ni GPU dedicada, útil para demos interactivas y prototipos.
- Accesibilidad en navegador: lectura de contenido textual en voz alta para usuarios con discapacidad visual, aprovechando la inferencia local y evitando enviar texto a servicios externos.
- Clonación o condicionamiento de voz: el codificador ONNX de 16 kHz permite extraer latentes de un clip de referencia para guiar la síntesis, útil en avatares y asistentes personalizados.
- Prototipado de asistentes conversacionales: integración en aplicaciones de chat web donde la respuesta de voz se genera en el propio dispositivo.
- Generación de narraciones para contenido educativo o divulgativo: producción de audio a partir de guiones en pipelines ligeros ejecutados en el navegador.
- Investigación en TTS en el edge: evaluación de cuantización a 8 bits y de shaders WebGPU como alternativa a backends tradicionales (PyTorch, ONNX Runtime CPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,7 GB, por lo que se requiere al menos esa cantidad de memoria accesible para cargar los pesos completos, más el codificador ONNX FP32.
- GPU recomendadas: no disponibles; al ejecutarse sobre WebGPU, depende del navegador y del soporte WebGPU del sistema (Chrome/Edge en Windows, macOS, Linux y Android con GPU compatibles).
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con WebGPU y varios GB de VRAM (por ejemplo, RTX 30/40, Apple Silicon), aunque no hay datos confirmados.
- Opciones de despliegue: exclusivamente mediante shaders WebGPU propios del autor; no es compatible con transformers, y no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuroiSenko/voxcpm2-webgpu | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/VoxCPM2 (base) | No disponible | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| Alternativas TTS WebGPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de TTS en WebGPU (por ejemplo, modelos Piper o Kokoro en ONNX); la información proporcionada no incluye sus especificaciones.

## Limitaciones y advertencias

- Formato propietario: los pesos no son compatibles con transformers ni con cargadores estándar; solo funcionan con los shaders WebGPU del autor.
- Documentación mínima: no se detallan arquitectura, parámetros, idiomas, contexto ni benchmarks, lo que dificulta evaluar su calidad frente al modelo base.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso o validación.
- Cuantización a 8 bits: puede introducir degradación de calidad frente a los pesos originales en FP16/BF16, especialmente en prosodia y naturalidad.
- Idiomas no disponibles: no se especifica qué lenguas soporta el modelo, por lo que no se garantiza cobertura multilingüe.
- Riesgo de alucinación y artefactos en TTS: como cualquier modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos, especialmente con texto fuera de dominio.
- Dependencia de WebGPU: requiere navegador y GPU compatibles; no funciona en entornos sin WebGPU (Node.js, servidores sin GPU, navegadores antiguos).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base openbmb/VoxCPM2, no indicada en la información.
- Sesgos: no se documentan sesgos conocidos, pero al no haber información sobre datos de entrenamiento no pueden descartarse sesgos de acento, género o idioma.

## Enlaces

- Hugging Face: https://huggingface.co/KuroiSenko/voxcpm2-webgpu
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Revisión del modelo base citada: 7936080b41163874f38610f46f438e2c0757f9fd
