# Drednauts/rapidtt-mistral-5-nano

## Resumen

Drednauts/rapidtt-mistral-5-nano es un repositorio de pesos cuantizados y reordenados para RapidTT, el motor de inferencia de Tenstorrent para su acelerador Blackhole. Se deriva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, que por su nomenclatura corresponde a una variante MoE (Mixed of Experts, 95B parámetros totales, 7B activos) de la familia Mistral, aunque la model card no detalla arquitectura ni datos de entrenamiento. La conversión modifica los pesos originales (cuantización y reordenación) y solo RapidTT puede cargarlos.

El repositorio es relevante ahora porque muestra un caso de portabilidad de un modelo MoE de gran porte (95B) hacia hardware especializado alternativo a GPU, y porque la licencia es la mistral-5-ecosystem-open-weight-license, de tipo "otro" y no abierta estándar. Actualmente la subida no ha terminado: el autor indica que los pesos aún no son utilizables y que el archivo `mistral-5-nano/files.json` se publicará al final del proceso. Descargas y likes son 0 (día de creación). No consta información sobre pipeline, idiomas ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NemoChonk-Nano-95B-A7B-Preview; nomenclatura sugiere MoE) |
| Parámetros totales | no disponible (el nombre del base indica 95B) |
| Parámetros activos | no disponible (el nombre del base indica A7B: 7B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (model card: "quantized and rearranged", formato RapidTT) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (tipo "other") |
| Formato de pesos | formato propietario de RapidTT (no safetensors/GGUF estándar), con lista de archivos en `mistral-5-nano/files.json` pendiente de publicación |

## Arquitectura y entrenamiento

No se dispone de información detallada. Lo único confirmado es que deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview y que los pesos han sido cuantizados y reordenados por Drednauts para que RapidTT (motor de inferencia para Tenstorrent Blackhole) pueda leerlos. Este es un proceso de conversión, no de entrenamiento; no hay datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineamiento (RLHF/DPO/RL) del modelo base en la información proporcionada. Tampoco se describe ninguna innovación técnica adicional en la conversión, salvo la propia cuantización y reordenación necesarias para el hardware Blackhole.

## Capacidades

- No disponible. La model card no lista capacidades de generación de texto, razonamiento, código, matemáticas, visión ni otras.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe.
- No se documentan capacidades especiales (modos "thinking", audio, etc.).
- Lo único operativo es que el formato está preparado para inferencia con RapidTT sobre Tenstorrent Blackhole; el resto de capacidades debe asumirse heredadas del modelo base, sin garantía en la información disponible.

## Casos de uso

No se pueden describir casos de uso concretos con base en la información disponible, porque la model card no documenta capacidades, contexto ni rendimiento, y los pesos aún no son utilizables. Los siguientes escenarios son únicamente estructurales y condicionados a que el modelo base (NemoChonk-Nano-95B-A7B-Preview) demuestre las capacidades habituales de un MoE de 95B con 7B activos:

- Inferencia en Tenstorrent Blackhole: el formato propietario y el motor RapidTT están pensados exclusivamente para esta ruta, por lo que el despliegue natural es en servidores con tarjetas Blackhole.
- Prototipado de portabilidad a hardware alternativo: servir un MoE de gran porte fuera del ecosistema NVIDIA/AMD.
- Exploración de cuantización específica: el repositorio existe precisamente por la cuantización y reordenación de los pesos para RapidTT.
- Comparación de coste energético/rendimiento en hardware Tenstorrent frente a GPU, si el modelo base tiene benchmarks públicos.
- Evaluación de licencias de "ecosistema abierto": interesante para equipos que analizan las restricciones de la licencia Mistral 5.
- Investigación sobre modelos MoE de 95B/7B activos: el modelo base es el objeto de estudio, el repositorio es solo su versión empaquetada.

En todos los casos anteriores, la model card del presente repositorio no acredita que el modelo funcione: indica explícitamente "Upload in progress... They cannot be used yet".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Blackhole (según tags y descripción de la model card). No se soporta inferencia en GPU convencional a través de este repositorio, porque el formato "only RapidTT can read them".
- VRAM estimada: no disponible. No se especifica el tipo de cuantización aplicada (bits, esquema).
- GPU recomendadas: no aplica (no es formato estándar); no disponible cualquier estimación de memoria.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente RapidTT (motor de Tenstorrent). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Estado operativo: pesos en proceso de subida; el archivo `mistral-5-nano/files.json` no está publicado todavía.

## Comparativa con modelos similares

No disponible. La información proporcionada no permita construir una comparativa fiable: no se conocen parámetros verificados, contexto, benchmarks ni estado de publicación de este repositorio más allá del nombre del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview). Tampoco se dispone de detalles de alternativas equivalentes en hardware Blackhole.

## Limitaciones y advertencias

- No utilizable actualmente: la model card advierte de que la subida está en curso y de que los pesos no pueden usarse hasta que se publique `mistral-5-nano/files.json`.
- Formato propietario: solo RapidTT puede leer los pesos; no hay interoperabilidad con herramientas estándar.
- Licencia restrictiva: "mistral-5-ecosystem-open-weight-license" (tipo "other"), no una licencia de código abierto estándar. El autor indica que el uso queda bajo la licencia del modelo original, cuyo texto se encuentra en `LICENSE.md` del propio repositorio. Hay que revisarlo antes de cualquier uso comercial.
- Arquitectura y capacidades no documentadas: no se puede verificar contexto, idiomas, tokenización ni parámetros reales.
- Riesgo de alucinación y sesgos: no evaluado ni documentado en la información disponible.
- Trazabilidad mínima: repositorio con 0 descargas y 0 likes, creado el 2026-12-25, sin más metadatos que los tags de la plataforma.
- No se publican benchmarks propios.

## Enlaces

- Hugging Face: https://huggingface.co/Drednauts/rapidtt-mistral-5-nano
- Modelo base (referenciado): mistralai/NemoChonk-Nano-95B-A7B-Preview (sin URL completa en la información disponible; se entiende por el identificador de Hugging Face)
- Licencia: archivo `LICENSE.md` del repositorio (URL no proporcionada explícitamente; se localiza en la raíz del repositorio de Hugging Face)
- No se encontraron papers, blogs, repositorios adicionales ni demos en la información proporcionada.
