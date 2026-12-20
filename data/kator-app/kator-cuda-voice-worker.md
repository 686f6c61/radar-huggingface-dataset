# kator-app/kator-cuda-voice-worker

## Resumen

`kator-app/kator-cuda-voice-worker` no es un modelo de pesos en el sentido habitual, sino un paquete de binarios y bibliotecas que proporciona aceleración opcional por GPU NVIDIA para la generación de voz en jemer (khmer) dentro de la aplicación Kator en Windows x64. El repositorio, de apenas 0,1 GB, no contiene pesos de modelo, voces ni grabaciones: incluye un ejecutable `voxcpm_tts.exe` derivado de VoxCPM.cpp (modificado por Kator) y las bibliotecas de runtime de Microsoft Visual C++.

Su relevancia es acotada pero clara: permite a los usuarios de Kator ejecutar síntesis de voz local con VoxCPM aprovechando GPUs NVIDIA RTX o GTX serie 16 con al menos 4 GB de memoria y un driver compatible con CUDA 13, sin necesidad de compilar el stack desde cero. La licencia es mixta (`apache-2.0-and-nvidia-cuda-eula`), y el propio autor advierte de que el repositorio no funciona de forma autónoma porque las bibliotecas cuBLAS se descargan directamente de NVIDIA durante la instalación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (worker binario basado en VoxCPM.cpp; no se describen pesos ni arquitectura del modelo TTS subyacente) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (khmer), segun la model card |
| Licencia | `apache-2.0-and-nvidia-cuda-eula` (mixta) |
| Formato de pesos | No aplica (binarios `.exe` y `.dll`; sin pesos en el repo) |

## Arquitectura y entrenamiento

El repositorio distribuye un ejecutable `voxcpm_tts.exe` construido a partir de VoxCPM.cpp (commit `e5b89534e379c79b923c9969b79c3858d140bedb`) con modificaciones de Kator: flags de compilación MSVC y C++20, manejo de línea de comandos Unicode, semilla fija, condicionamiento solo por referencia, caché de prompts y un protocolo privado para peticiones persistentes. El runtime CUDA de NVIDIA se enlaza estáticamente. Se incluyen además las DLL de runtime de Visual C++ (`msvcp140.dll`, `vcomp140.dll`, `vcruntime140.dll`, `vcruntime140_1.dll`) sin modificar.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), porque el repositorio no aloja el modelo TTS subyacente. El autor indica explícitamente que NVIDIA, Microsoft, OpenBMB y los autores de VoxCPM.cpp no han respaldado esta build.

## Capacidades

- Síntesis de voz (text-to-speech) en jemer mediante el motor VoxCPM.cpp.
- Aceleración por GPU NVIDIA (RTX o GTX serie 16, mínimo 4 GB de VRAM, driver con soporte CUDA 13).
- Condicionamiento por voz de referencia (reference-only conditioning), según las modificaciones descritas.
- Caché de prompts y protocolo persistente para peticiones repetidas.
- Verificación de integridad SHA-256 de cada archivo durante la instalación desde Kator.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz local en Kator: el worker se descarga desde **Settings → Local AI → NVIDIA acceleration** y permite generar audio en jemer sin depender de servicios en la nube, siempre que el equipo tenga una GPU NVIDIA compatible.
- Aplicaciones de accesibilidad en jemer: lectura en voz alta de texto para usuarios con discapacidad visual dentro del ecosistema Kator, aprovechando la aceleración CUDA para reducir latencia.
- Generación de contenido educativo en jemer: creación de locuciones para materiales de aprendizaje o cursos, usando voces de referencia con permiso.
- Prototipado de asistentes conversacionales en jemer: integración del worker en flujos de Kator para respuestas habladas de baja latencia en local.
- Doblaje y narración de material propio: síntesis de voz para vídeos o presentaciones en jemer con voces autorizadas, ejecutándose en estaciones de trabajo con GPU RTX.
- Pruebas de integración en pipelines de Kator: validación del protocolo persistente y de la caché de prompts en entornos Windows x64 con CUDA 13.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, el audio no sale del equipo, lo que resulta adecuado para contenidos sensibles siempre que se respeten las restricciones de uso responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA RTX o GTX serie 16 con al menos 4 GB de memoria.
- Driver con soporte para CUDA 13.
- Sistema operativo Windows x64.
- Runtime de Visual C++ (las DLL se incluyen en el repositorio).
- Bibliotecas cuBLAS de NVIDIA descargadas aparte durante la instalación desde Kator (no se alojan en el repo).
- No cabe en GPU consumer sin CUDA: el worker requiere NVIDIA; no se documenta soporte CPU.
- Opciones de despliegue: únicamente a través de la aplicación Kator (instalación gestionada desde Settings → Local AI → NVIDIA acceleration). No se documenta uso con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un worker binario específico de Kator y no un modelo TTS publicable, por lo que no se identifican alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, voces ni grabaciones: no funciona de forma autónoma y solo está pensado para su uso por Kator.
- Licencia mixta (`apache-2.0-and-nvidia-cuda-eula`): el uso comercial debe respetar tanto Apache 2.0 como el EULA de NVIDIA CUDA.
- Requiere Windows x64, GPU NVIDIA compatible y CUDA 13; no hay soporte documentado para otros sistemas o aceleradores.
- El autor advierte de que NVIDIA, Microsoft, OpenBMB y los autores de VoxCPM.cpp no han respaldado esta build.
- Uso responsable: solo deben sintetizarse voces para las que se tenga permiso; se prohíbe la suplantación de identidad y la creación de audio engañoso.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o idioma más allá del soporte declarado para jemer.
- Al ser un binario precompilado con modificaciones privadas (protocolo persistente), la auditabilidad del comportamiento en producción es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kator-app/kator-cuda-voice-worker
- Licencias: https://huggingface.co/kator-app/kator-cuda-voice-worker/blob/main/LICENSES.md
- VoxCPM.cpp (commit referenciado): https://github.com/bluryar/VoxCPM.cpp/tree/e5b89534e379c79b923c9969b79c3858d140bedb
