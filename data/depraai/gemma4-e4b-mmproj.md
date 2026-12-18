# DepraAI/gemma4-e4b-mmproj

## Resumen

`DepraAI/gemma4-e4b-mmproj` es un espejo (mirror) del fichero de proyección multimodal `mmproj-F16.gguf` procedente del repositorio `unsloth/gemma-4-E4B-it-GGUF`. No se trata de un modelo de lenguaje completo, sino de un componente auxiliar: el proyector que conecta el codificador visual con el modelo de texto Gemma 4 E4B-it en el ecosistema GGUF/llama.cpp. El autor, DepraAI, lo publica únicamente para que la aplicación BekAI pueda descargarlo; según la model card, los ficheros son copias bit a bit del original, con SHA256 idéntico.

El repositorio ocupa 1,0 GB y contiene un único fichero de pesos de aproximadamente 990 MB (990 372 672 bytes), coherente con un proyector multimodal en precisión F16. La licencia declarada es Apache 2.0, heredada del repositorio original. Al ser un espejo sin modificaciones, todo el valor técnico reside en el modelo Gemma 4 E4B-it de Google y en el empaquetado GGUF de Unsloth, no en este repositorio.

Es relevante ahora porque facilita la distribución de la variante multimodal de Gemma 4 E4B en entornos que requieren mirrors propios o descargas desde repositorios alternativos, aunque no añade ninguna innovación técnica ni entrenamiento nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (vision-language projector) para modelos Gemma 4 en formato GGUF; arquitectura interna del proyector no disponible |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (fichero `mmproj-F16.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `mmproj-F16.gguf`) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado de forma independiente, sino un fichero de proyección multimodal (`mmproj`) en formato GGUF. En el ecosistema llama.cpp, los ficheros `mmproj` implementan el adaptador que traduce las representaciones del codificador de visión a las dimensiones de embedding del modelo de lenguaje, permitiendo inferencia multimodal con un LLM y un fichero de proyección separados.

No se dispone de información sobre la arquitectura interna del proyector (número de capas, dimensión, tipo de atención), los datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card indica explícitamente que el fichero es una copia sin modificar del original de `unsloth/gemma-4-E4B-it-GGUF`, con SHA256 `ddf46c21d7078e95338cfc22306b19b276a29a5ad089023449dd54d4b6170a51`, por lo que cualquier detalle de entrenamiento debe consultarse en el repositorio de origen.

## Capacidades

- Al ser un proyector multimodal, su función es habilitar la entrada de imágenes en el modelo Gemma 4 E4B-it cuando se usa con llama.cpp u otros motores compatibles con GGUF.
- No genera texto por sí mismo; requiere emparejarse con el modelo de lenguaje Gemma 4 E4B-it en formato GGUF.
- Capacidades de visión (comprensión de imágenes, OCR, descripción visual) dependen del modelo base Gemma 4 E4B-it, no de este fichero.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponibles en este repositorio; dependen del modelo base.
- No se documentan capacidades especiales (modo thinking, audio, etc.) en la información proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal local con llama.cpp: emparejar este `mmproj-F16.gguf` con el GGUF de Gemma 4 E4B-it para habilitar entrada de imágenes en un pipeline local sin depender de APIs externas.
- Integración en la aplicación BekAI: el propósito declarado del repositorio es servir como fuente de descarga para dicha aplicación, evitando dependencias del repositorio original de Unsloth.
- Mirrors corporativos o air-gapped: organizaciones que replican artefactos de Hugging Face en infraestructura propia pueden usar este repositorio como copia verificable (SHA256 publicado) del proyector original.
- Pruebas de reproducibilidad: al publicarse el hash SHA256 del fichero, es útil para validar que una descarga coincide bit a bit con el original de `unsloth/gemma-4-E4B-it-GGUF`.
- Evaluación de modelos multimodales en local: combinado con el LLM base, permite experimentar con tareas de visión (descripción de imágenes, VQA) en hardware de consumo usando cuantizaciones GGUF.
- Archivado de artefactos: mantener una copia de seguridad del proyector F16 para evitar roturas de enlaces si el repositorio original cambia o se elimina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un fichero de proyección multimodal sin modelo de lenguaje propio, los benchmarks aplicables serían los del modelo base Gemma 4 E4B-it, que no se incluyen en este repositorio.

## Requisitos de hardware

- VRAM estimada para el proyector: el fichero F16 ocupa aproximadamente 990 MB, por lo que requiere alrededor de 1 GB de VRAM adicional al modelo de lenguaje base.
- VRAM total: depende del GGUF de Gemma 4 E4B-it con el que se empareje; no disponible en la información proporcionada.
- GPU recomendadas: no disponible. Al ser un componente auxiliar de ~1 GB, no impone requisitos propios significativos más allá del modelo base.
- Cabe en GPU de consumo: sí, el proyector por sí solo cabe en cualquier GPU con al menos 1 GB libre; el requisito real lo marca el LLM base.
- Opciones de despliegue: llama.cpp (y derivados compatibles con `mmproj`, como Ollama o servidores basados en llama.cpp). vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Licencia | Disponibilidad |
|---|---|---|---|---|
| DepraAI/gemma4-e4b-mmproj | Mirror del proyector multimodal GGUF | ~990 MB (F16) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| unsloth/gemma-4-E4B-it-GGUF (mmproj-F16.gguf) | Proyector multimodal GGUF original | ~990 MB (F16) | Apache 2.0 | Hugging Face (repositorio de origen) |
| Proyectores mmproj de otros modelos GGUF (p. ej. variantes LLaVA o Qwen-VL) | Proyectores multimodales GGUF | Variable | Variable | Hugging Face |

La única diferencia relevante frente al original de Unsloth es el alojamiento; el contenido es idéntico según el SHA256 publicado.

## Limitaciones y advertencias

- No es un modelo independiente: sin el GGUF de Gemma 4 E4B-it no puede realizar ninguna tarea.
- Repositorio espejo sin mantenimiento declarado; no hay garantía de actualizaciones ni soporte del autor.
- Sin descargas ni likes registrados en el momento de la consulta, lo que reduce la validación comunitaria.
- La model card está en turco y no documenta detalles técnicos del proyector (arquitectura, dimensión, requisitos de emparejamiento).
- Licencia Apache 2.0 heredada del original; las condiciones de uso deben verificarse en el repositorio de origen.
- Riesgo de alucinación, sesgos y limitaciones de idioma: dependen íntegramente del modelo base Gemma 4 E4B-it y no se documentan aquí.
- El tamaño del repo (1,0 GB) no debe interpretarse como recuento de parámetros; la propia información de Hugging Face advierte que el recuento no está verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/gemma4-e4b-mmproj
- Repositorio original del proyector: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Fichero original concreto: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF/blob/bfc15c382204943c3a8fff0c750b94ae2364d7a3/mmproj-F16.gguf
