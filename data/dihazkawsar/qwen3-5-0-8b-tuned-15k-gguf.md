# dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF

## Resumen

`dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF` es el paquete de cuantizaciones GGUF calibradas con imatrix del modelo ajustado `dihazkawsar/qwen3.5-0.8b-tuned-15k`, un modelo multimodal (image-text-to-text) de la familia Qwen3.5 con aproximadamente 0,8 mil millones de parámetros y capacidad de visión mediante proyector `mmproj`. Lo publica el usuario `dihazkawsar` (MD Hasnat Ibn Kawsar Dihaz), que también firma el ajuste fino sobre un dataset propio de SFT de 15.000 ejemplos (`dihazkawsar/master-sft-15k-refined-v1`).

El propósito del repositorio es ofrecer versiones listas para inferencia en CPU y dispositivos de borde mediante llama.cpp y Ollama, con pesos que van desde BF16/F16 (unos 1,4 GiB) hasta Q3_K_M (unos 508 MiB), además de los proyectores de visión en BF16 y F16. Es relevante porque demuestra que un modelo multimodal de menos de mil millones de parámetros puede cuantizarse con imatrix hasta 3 bits conservando coherencia, algo que el autor documenta explícitamente al descartar los cuantizados por debajo de 3 bits por colapso en repeticiones.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en pipelines locales sin dependencias de proveedores en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5, con proyector de visión separado (`mmproj`) |
| Parámetros totales | 0,8B (según el nombre del modelo; no se detalla el desglose de parámetros de visión) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, F16, Q8_0, Q5_K_M, Q4_K_M, Q3_K_M (calibradas con imatrix); los cuantizados por debajo de 3 bits se omiten por colapso en repeticiones; en builds de baja precisión `token_embd` y `output` se mantienen en Q8_0 |
| Idiomas soportados | inglés (`en` según la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores de visión en GGUF BF16 y F16; matriz de importancia `imatrix.gguf` |

Tamaños de archivo publicados:

| Archivo | Cuantización | Tamaño | Rol |
|---|---|---:|---|
| `qwen3.5-0.8b-tuned-15k-BF16.gguf` | BF16 | 1446,5 MiB | Modelo de texto |
| `qwen3.5-0.8b-tuned-15k-F16.gguf` | F16 | 1446,5 MiB | Modelo de texto |
| `qwen3.5-0.8b-tuned-15k-Q8_0.gguf` | Q8_0 | 774,2 MiB | Modelo de texto |
| `qwen3.5-0.8b-tuned-15k-Q5_K_M.gguf` | Q5_K_M | 553,9 MiB | Modelo de texto |
| `qwen3.5-0.8b-tuned-15k-Q4_K_M.gguf` | Q4_K_M | 568,7 MiB | Modelo de texto |
| `qwen3.5-0.8b-tuned-15k-Q3_K_M.gguf` | Q3_K_M | 508,6 MiB | Modelo de texto |
| `mmproj-BF16.gguf` | BF16 | 197,7 MiB | Proyector de visión (torre base congelada exacta) |
| `mmproj-F16.gguf` | F16 | 195,5 MiB | Proyector de visión |
| `imatrix.gguf` | imatrix | 1,9 MiB | Matriz de importancia |

## Arquitectura y entrenamiento

La model card describe el artefacto como cuantizaciones GGUF calibradas con imatrix del modelo `dihazkawsar/qwen3.5-0.8b-tuned-15k`, con ficheros de proyector de visión (`mmproj-BF16.gguf` y `mmproj-F16.gguf`). La arquitectura subyacente es la de la familia Qwen3.5 en su variante de 0,8B, un transformer multimodal que combina una torre de texto con una torre de visión y un proyector que proyecta las características visuales al espacio del modelo de texto. El proyector BF16 se describe como la "torre base congelada exacta", sin reentrenamiento.

El ajuste se realizó mediante SFT supervisado sobre el dataset `dihazkawsar/master-sft-15k-refined-v1` (15.000 ejemplos refinados según el nombre). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o RL. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La única innovación explícita es el proceso de cuantización con matriz de importancia (imatrix) y la decisión de limitar los cuantizados a 3 bits o más tras observar colapso en repeticiones por debajo de ese umbral.

## Capacidades

- Generación de texto conversacional, con soporte multi-turno mediante el pipeline `image-text-to-text` y plantilla Jinja (`--jinja`).
- Comprensión de imágenes (visión): el modelo acepta pares imagen-texto y genera respuestas textuales mediante el proyector `mmproj`.
- Razonamiento: la model card incluye la etiqueta `reasoning` y menciona etiquetas think en el contexto del comportamiento esperado del modelo ajustado.
- Multimodalidad: combinación de entrada visual y textual en una única interfaz de chat.
- Inferencia en CPU y dispositivos de borde (etiquetas `cpu-inference`, `edge-ai`, `slm`).
- Compatibilidad con llama.cpp (`llama-server`, `--jinja`, `--mmproj`) y Ollama (`hf.co/...:Q8_0`).
- Compatible con endpoints estándar (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, matemáticas avanzadas o audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente en local: el modelo puede gestionar conversaciones multi-turno en inglés con entrada de imágenes (por ejemplo, capturas de error o fotos de productos) y desplegarse en CPU con llama.cpp u Ollama, sin coste de API ni envío de datos a un tercero.
- Asistente de accesibilidad para dispositivos de borde: con Q4_K_M (unos 569 MiB) más `mmproj-F16` (unos 196 MiB) el paquete completo cabe en memoria de dispositivos con 1-2 GB de RAM, útil para describir imágenes en tiempo real en un móvil o una Raspberry Pi.
- Clasificación y extracción de información de documentos escaneados: el modelo puede recibir una imagen de factura o formulario y devolver campos estructurados en inglés; la naturaleza compacta reduce la latencia en pipelines por lotes.
- Automatización de pruebas en CI/CD: al cargarse como `llama-server` con `--jinja`, se puede invocar desde scripts para validar capturas de pantalla o generar descripciones de errores visuales en tests end-to-end.
- Prototipado rápido de agentes conversacionales: la compatibilidad con Ollama permite integrar el modelo en frameworks de agentes con una sola línea de configuración, usando el cuantizado Q8_0 (774 MiB) para mayor fidelidad.
- Educación y demostraciones offline: al ser Apache 2.0 y ejecutarse en CPU, encaja en aulas o entornos sin GPU para enseñar conceptos de modelos multimodales y cuantización.
- Etiquetado asistido de datasets de imagen-texto: puede generar descripciones preliminares en inglés que luego se revisan manualmente, reduciendo el coste del etiquetado inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (solo pesos de texto, según el fichero):
  - BF16/F16: ~1,4 GiB.
  - Q8_0: ~774 MiB.
  - Q5_K_M: ~554 MiB.
  - Q4_K_M: ~569 MiB.
  - Q3_K_M: ~509 MiB.
- Añadir el proyector de visión al uso multimodal: ~198 MiB (BF16) o ~196 MiB (F16), más la memoria del encoder visual en tiempo de ejecución (no cuantificada por separado en la información disponible).
- Cabe en GPU de consumo sin problema: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB, y en GPUs integradas de equipos portátiles con 4-8 GB de memoria unificada.
- Cabe en CPU: los cuantizados de 3 a 8 bits están claramente orientados a CPU y edge (`cpu-inference`, `edge-ai`).
- GPU recomendadas para uso profesional: A100, H100 o L40S no son necesarias para el tamaño del modelo; serían sobredimensionadas.
- Opciones de despliegue documentadas: `llama-server` con `--jinja` (y `--mmproj` para visión) y `ollama run hf.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF:Q8_0`. vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF` | 0,8B | no disponible | Sí (mmproj) | Apache 2.0 | GGUF en HF; llama.cpp y Ollama |
| `Qwen3.5-0.8B` (base) | 0,8B | no disponible | Según variante base | Apache 2.0 (según información de la familia) | GGUF en HF |
| `dihazkawsar/qwen3.5-0.8b-tuned-15k` (no cuantizado) | 0,8B | no disponible | Según el ajuste | Apache 2.0 | Safetensors en HF |

Nota: los datos de la familia Qwen3.5 y del ajuste sin cuantizar no se detallan en la información proporcionada; la comparativa se limita a lo que aparece en los metadatos y la model card. Otros modelos comparables de menos de mil millones de parámetros con visión no están documentados en la información disponible.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés (`en`). El rendimiento en castellano u otros idiomas no está garantizado.
- Cuantización: los cuantizados por debajo de 3 bits se omitieron deliberadamente porque "colapsaron en repeticiones" en las pruebas del autor; el uso de Q3_K_M implica ya una pérdida notable frente a BF16.
- Alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; al ser un modelo de 0,8B ajustado con SFT de 15.000 ejemplos, el riesgo de alucinación y de deriva en conversaciones largas es considerable.
- Contexto: no se documenta la longitud de contexto soportada; no debe asumirse una ventana amplia.
- Visión: el proyector se describe como la torre base congelada exacta; no consta que haya sido ajustado junto con el modelo de texto, lo que puede limitar la calidad de la comprensión visual.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente (familia Qwen3.5) y el dataset de entrenamiento tienen sus propias condiciones, que no se detallan en la información disponible; conviene revisarlas antes de producción.
- Reproducibilidad: no hay resultados de benchmarks ni mediciones de latencia publicadas; la evaluación en producción debe hacerse con datos propios.
- Autor único: el repositorio procede de un autor individual sin trayectoria documentada en el README, por lo que la fiabilidad a largo plazo del mantenimiento no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF
- Modelo base (no cuantizado): https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k
- Dataset de SFT: https://huggingface.co/datasets/dihazkawsar/master-sft-15k-refined-v1
- Repositorio de llama.cpp (referenciado en las instrucciones de ejecución): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
