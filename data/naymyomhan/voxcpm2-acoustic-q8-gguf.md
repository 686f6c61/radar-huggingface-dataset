# naymyomhan/voxcpm2-acoustic-q8-gguf

## Resumen

VoxCPM2 Acoustic Q8 GGUF es una redistribución cuantizada del componente acústico del modelo de síntesis de voz OpenBMB VoxCPM2, publicada por el usuario naymyomhan. No se trata de un modelo nuevo ni reentrenado: es la mitad acústica del pipeline original convertida a formato GGUF y reducida de precisión (F16 a Q8_0) en determinadas capas para facilitar su ejecución en dispositivos móviles. El repositorio contiene 912.440.644 parámetros en safetensors y ocupa 1,3 GB.

El modelo resuelve el problema de desplegar síntesis de voz con clonación de voz en hardware limitado, como teléfonos Android de gama media. Para ello, el autor mantiene las capas LocDiT, AudioVAE, normas y sesgos en F16/F32, y solo cuantiza a Q8_0 los pesos lineales de ResidualLM y LocEnc, reduciendo el tamaño de 1,8 GB a 1,2 GB. Esta decisión se justifica porque, según la model card, en un Dimensity 7200 las matmuls Q8_0 de LocDiT resultaban más lentas que F16.

Es relevante ahora porque forma parte de un ecosistema de inferencia TTS on-device basado en `llama.cpp-omni`, que combina este componente acústico con un BaseLM cuantizado independiente (`VoxCPM2-BaseLM-Q4_K_M.gguf`). La licencia Apache-2.0 permite redistribución y uso comercial, aunque la información disponible sobre idiomas, benchmarks y arquitectura interna es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componente acústico de VoxCPM2 (ResidualLM, LocEnc, LocDiT, AudioVAE); arquitectura completa no detallada en la información disponible |
| Parametros totales | 912.440.644 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en pesos lineales de ResidualLM y LocEnc; F16/F32 en LocDiT, AudioVAE, normas y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `VoxCPM2-Acoustic-Q8.gguf`); repo con safetensors de 912M parámetros |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura completa de VoxCPM2 ni su proceso de entrenamiento. Lo que sí se detalla es la composición del componente acústico redistribuido: incluye módulos denominados ResidualLM, LocEnc, LocDiT y AudioVAE. La cuantización aplicada afecta únicamente a los pesos lineales de ResidualLM y LocEnc, que pasan de F16 a Q8_0, mientras que LocDiT, AudioVAE, las normas y los sesgos se mantienen en F16 o F32.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo base es `openbmb/VoxCPM2`, y la conversión a GGUF original corresponde a tc-mb (MiniCPM-V-Apps). El autor indica explícitamente que no es un modelo nuevo ni reentrenado, sino solo un cambio de precisión de almacenamiento en algunos pesos.

## Capacidades

- Síntesis de voz (text-to-speech) como componente acústico de un pipeline TTS.
- Clonación de voz, según las etiquetas del repositorio (`voice-cloning`).
- Ejecución on-device en dispositivos móviles, gracias a la reducción de tamaño y a la cuantización selectiva.
- Integración con el runtime `llama.cpp-omni` para VoxCPM2, junto con el BaseLM cuantizado `VoxCPM2-BaseLM-Q4_K_M.gguf`.
- Capacidades multilingües: no disponible.
- Tool calling, function calling, agentes o razonamiento multi-paso: no disponible (no es un modelo de propósito general).
- Vision, audio de entrada o thinking mode: no disponible.

## Casos de uso

- Síntesis de voz en aplicaciones Android: el componente acústico Q8 se puede integrar en apps móviles mediante el runtime `llama.cpp-omni`, reduciendo el peso en almacenamiento frente a la variante F16 (1,2 GB frente a 1,8 GB).
- Lectores de pantalla y accesibilidad: generación de voz natural en el propio dispositivo, sin depender de servicios en la nube, útil para usuarios con discapacidad visual.
- Asistentes de voz offline: combinado con el BaseLM cuantizado, permite construir asistentes que funcionan sin conexión en teléfonos de gama media.
- Clonación de voz para personalización: creación de voces sintéticas a partir de muestras, según la etiqueta `voice-cloning`, en aplicaciones de contenido o prototipado.
- Pruebas de concepto de TTS en dispositivos con recursos limitados: el autor documenta su funcionamiento en un Dimensity 7200, lo que sirve como referencia para validar despliegues en hardware similar.
- Investigación en cuantización de modelos de audio: el repositorio ejemplifica una estrategia de cuantización selectiva (Q8_0 solo en ciertas capas) y su impacto en latencia según el hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGUF ocupa 1,2 GB, por lo que se requiere al menos esa cantidad de memoria, más la del BaseLM acompañante.
- GPU recomendadas: no disponible. El autor valida el modelo en un SoC móvil MediaTek Dimensity 7200 (CPU/GPU integrada), no en GPUs de escritorio.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (1,2 GB el componente acústico), pero no hay datos publicados de ejecución en GPUs concretas como RTX 4090, A100 o H100.
- Opciones de despliegue: runtime `llama.cpp-omni` para VoxCPM2, junto con `VoxCPM2-BaseLM-Q4_K_M.gguf` de tc-mb/MiniCPM-V-Apps-gguf. No se documentan vLLM, TGI, Ollama ni otras opciones.
- Latencia y throughput: no disponible. Solo se indica cualitativamente que en un Dimensity 7200 las matmuls Q8_0 de LocDiT eran más lentas que F16, motivo por el que se mantuvo en F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| naymyomhan/voxcpm2-acoustic-q8-gguf | 912.440.644 | no disponible | GGUF | Apache-2.0 | Componente acústico cuantizado, 1,2 GB |
| VoxCPM2-Acoustic-F16.gguf (original) | no disponible | no disponible | GGUF | Apache-2.0 | 1,8 GB, misma funcionalidad sin cuantizar |
| openbmb/VoxCPM2 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Modelo completo original |

No se dispone de datos de rendimiento comparado con otras alternativas TTS en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el BaseLM `VoxCPM2-BaseLM-Q4_K_M.gguf` y el runtime `llama.cpp-omni` para funcionar.
- La cuantización Q8_0 puede introducir degradación en la calidad de la voz respecto a la variante F16; no se documenta una evaluación objetiva de dicha degradación.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados; en TTS, los riesgos típicos incluyen artefactos de pronunciación y sesgos en las voces clonadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar la atribución a OpenBMB y respetar las condiciones de la licencia original.
- El rendimiento depende fuertemente del hardware: el autor reporta que Q8_0 fue más lento que F16 en LocDiT en un Dimensity 7200, por lo que la configuración óptima puede variar según el dispositivo.
- Información muy escasa sobre arquitectura, entrenamiento y benchmarks; no se recomienda su uso en producción sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naymyomhan/voxcpm2-acoustic-q8-gguf
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- BaseLM cuantizado: https://huggingface.co/tc-mb/MiniCPM-V-Apps-gguf
