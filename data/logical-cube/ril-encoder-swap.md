# Logical-Cube/ril-encoder-swap

## Resumen

RIL Encoder Swap es un conjunto de dos ficheros de "claves" de proyección (167,9 MB y 105,0 MB) publicados por Logical-Cube que permiten sustituir el codificador de texto nativo de MiniMax H3 (Qwen3-VL-32B, unos 27 GB) por variantes ligeras Qwen3-VL de 8B o 4B cuantizadas, manteniendo la interfaz de 5120 dimensiones por token que espera el modelo de generación de vídeo. No es un modelo generativo completo, sino un adaptador de espacio latente entre dos codificadores: cuatro capas del codificador pequeño se proyectan mediante una transformación afín aprendida hasta el espacio del codificador de 32B.

El problema que resuelve es de coste de memoria y de tiempo de inferencia en pipelines de vídeo con ComfyUI: el codificador de 32B ocupa cerca de 27 GB, mientras que las claves pesan menos de 0,3 GB en total y se combinan con checkpoints de 8B o 4B ya existentes en el ecosistema Comfy-Org. Según el autor, en una AMD RX 9070 XT el tiempo por clip baja de 36 s con el codificador propio de H3 a 24 s con la clave de 8B, con una similitud de coseno centrada de 0,880 frente a las salidas del codificador original en 100 prompts no vistos durante el ajuste.

Su relevancia ahora es práctica: demuestra un método barato (regresión ridge sobre representaciones internas) para reaprovechar codificadores pequeños en modelos de difusión de vídeo sin reentrenar el modelo principal, y publica los pesos bajo Apache 2.0 sin contener material de MiniMax H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección afín lineal (regresión ridge) entre capas de Qwen3-VL y el espacio de MiniMax H3; no es un transformer generativo |
| Parametros totales | No disponible como recuento de parámetros; pesos de 167.899.704 bytes (clave 8B) y 104.960.568 bytes (clave 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del codificador Qwen3-VL asociado; no especificada en la información) |
| Tipos de cuantizacion | Pesos de la clave en 16-bit; codificadores de destino: `qwen3vl_8b_w4a8` (W4A8) y `qwen3vl_4b_int8_convrot` (INT8) |
| Idiomas soportados | No disponible; solo se ha probado con prompts en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalle de las dos claves publicadas:

| Clave | Codificador de destino | Tamano | SHA-256 |
|---|---|---|---|
| `ril_encswap_qwen3vl_8b_to_h3_v5.safetensors` (recomendada) | `qwen3vl_8b_w4a8` | 167.899.704 bytes | `edceb19410488bf840a2f2215e61e682768b4593f6aee342ff716c59b62b02d7` |
| `ril_encswap_qwen3vl_4b_to_h3_v5.safetensors` | `qwen3vl_4b_int8_convrot` | 104.960.568 bytes | `e5f2525fa9f04c8c60224391b9885658e3b453a41512db543a4283acda82621d` |

## Arquitectura y entrenamiento

Cada clave implementa la transformación `y = (x - mu_x) * transpose(weight) + mu_y`, donde `x` son los estados de cuatro capas del codificador pequeño y `y` son los 5120 números por token que espera MiniMax H3. Para la clave de 8B se usan las capas 10, 20, 24 y 30, con una matriz `weight` de 5120 x 16384 en 16 bits; para la de 4B, las capas 14, 20, 26 y 34, con `weight` de 5120 x 10240 en 16 bits. Los números de capa están almacenados en los metadatos del fichero. El primer token recibe un valor fijo (`token0_sink`) y los tokens de imagen reciben un promedio único (`mu_y_vision`).

El ajuste se hizo por regresión ridge entre las salidas del codificador pequeño y las del codificador propio de H3 (Qwen3-VL-32B) para los mismos prompts. El conjunto de texto consta de 2.891 prompts variados en inglés generados con Qwen4-35B-A3B en el equipo del autor, más 3.000 prompts de plantilla antiguos con peso 0,3; 148 de los prompts nuevos se reservaron para elegir hiperparámetros y se reincorporaron para las claves finales. El promedio de tokens de imagen (`mu_y_vision`) se calculó con 300 imágenes fijas generadas. No hay datos de RLHF ni DPO porque no se entrena un modelo de lenguaje, sino una proyección lineal.

## Capacidades

- Traducción del espacio latente de Qwen3-VL 8B o 4B al espacio de 5120 dimensiones por token que consume MiniMax H3 en generación de vídeo.
- Integración con ComfyUI mediante el nodo RIL Encoder Swap, que lee las capas indicadas en los metadatos y aplica la proyección.
- Tratamiento diferenciado del primer token (`token0_sink`) y de los tokens de imagen (`mu_y_vision`), lo que permite usar imágenes de inicio.
- Reducción del tiempo de generación por clip: de 36 s a 24 s por clip con la clave de 8B en una AMD RX 9070 XT, según el autor.
- Soporte de prompts en inglés; no hay evidencia de otros idiomas.
- No ofrece generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales propias: es un adaptador de codificador.

## Casos de uso

- Generación de vídeo local en GPU de gama alta para consumidor: con la clave de 8B se evita cargar el codificador de 32B (27 GB) y se usa `qwen3vl_8b_w4a8` (167,9 MB de clave), lo que reduce la huella de VRAM del pipeline de ComfyUI y acorta el tiempo por clip de 36 s a 24 s en una RX 9070 XT.
- Iteración rápida de prompts en fase de exploración creativa: la clave de 4B (104,9 MB) con `qwen3vl_4b_int8_convrot` permite probar muchas variantes de prompt con un codificador más pequeño antes de fijar la versión final con el codificador original.
- Prototipado de flujos de imagen a vídeo con imagen de inicio: las claves gestionan los tokens de imagen mediante un promedio (`mu_y_vision`) y las imágenes de inicio funcionan según el autor, lo que sirve para flujos de animación de stills.
- Evaluación comparativa de codificadores de texto en modelos de difusión de vídeo: las cifras publicadas (similitud de coseno centrada y error MSE relativo frente a Qwen3-VL-32B) permiten montar experimentos reproducibles sobre el impacto del codificador en la fidelidad al prompt.
- Despliegue de estudio en máquinas con poca VRAM: al eliminar la necesidad de un codificador de 32B, el pipeline completo cabe en configuraciones donde antes no era viable, siempre que el modelo de vídeo H3 se ejecute en cuantización adecuada.
- Investigación sobre alineación de espacios latentes entre LLM: la receta (regresión ridge entre estados de capas concretas) es replicable para otros pares de codificadores, por ejemplo para adaptar codificadores de texto a modelos de difusión de imagen.

## Benchmarks y rendimiento

Evaluación con 100 prompts no usados en la construcción de las claves. Una puntuación de 1,0 o un error de 0 significan identidad con el codificador propio de H3:

| Clave | Score (coseno centrado) | Error (MSE relativo) |
|---|---|---|
| 8B | 0,880 | 0,218 |
| 4B | 0,869 | 0,239 |

Notas del autor sobre estos resultados:

- Los prompts de evaluación se revisaron más de una vez durante la construcción de la clave de 4B, por lo que su puntuación puede estar algo favorecida.
- Prueba ciega con la clave de 8B y 20 pares de clips: un observador no apreció prácticamente diferencia respecto al codificador propio de H3. La clave de 4B no participó en esa prueba.
- 16 clips adicionales, juzgados según cuál se acercaba más al codificador propio de H3: 8B ganó en 7, 4B en 4 y hubo 5 sin diferencia.
- Rendimiento medido en una AMD RX 9070 XT con Windows: 36 s por clip con el codificador propio de H3 y 24 s con la clave de 8B.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para las claves: menos de 0,3 GB en total para ambos safetensors (167,9 MB y 104,9 MB), más el codificador de destino (Qwen3-VL 8B en W4A8 o 4B en INT8).
- GPU recomendadas por el autor: AMD RX 9070 XT (probado con Windows; los tiempos de 36 s y 24 s por clip corresponden a este hardware).
- Encaje en GPU de consumidor: sí, es precisamente el objetivo del proyecto; no hay listado oficial de modelos probados más allá de la RX 9070 XT.
- Opciones de despliegue: ComfyUI con el nodo RIL Encoder Swap (repositorio en GitHub) y el modelo de vídeo MiniMax H3. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 36 s por clip con el codificador de 32B y 24 s por clip con la clave de 8B, con el mismo prompt y la misma semilla, en RX 9070 XT.
- Requisitos de instalación: la clave va en `ComfyUI/models/text_encoders/encoder_swap/` y el codificador en `ComfyUI/models/text_encoders/`. Los codificadores de prueba tienen SHA-256 `7754425e55e7bea2bfde4dde59a4cc236cb44e5ee9c215ea66ef8d47012824eb` (8B) y `32de113cbf8282b02cbff0794b637b9d6676da09314a1db5a30bcea9bf4ee01c` (4B).

## Comparativa con modelos similares

| Modelo o componente | Tipo | Tamano | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RIL Encoder Swap (este) | Clave de proyección entre codificadores | 167,9 MB (8B) / 104,9 MB (4B) | Sustituye a Qwen3-VL-32B como codificador de MiniMax H3 | Apache 2.0 | Hugging Face (Logical-Cube/ril-encoder-swap) y GitHub |
| Codificador propio de MiniMax H3 (Qwen3-VL-32B) | Codificador nativo | Aproximadamente 27 GB según la model card | Entrada de texto y visión de H3 | Licencia propia de MiniMax H3 | Hugging Face (MiniMaxAI/MiniMax-H3) |
| `qwen3vl_8b_w4a8` | Codificador de texto | No especificado en la información | Codificador pequeño acoplado a la clave de 8B | Apache 2.0 | Comfy-Org/Qwen3-VL |
| `qwen3vl_4b_int8_convrot` | Codificador de texto | No especificado en la información | Codificador pequeño acoplado a la clave de 4B | Apache 2.0 | Comfy-Org/Krea-2 |

No se dispone de comparativa con otras técnicas de sustitución de codificadores distintas de las mencionadas en la information disponible.

## Limitaciones y advertencias

- El clip generado no es idéntico al que produce el codificador propio de H3, ni siquiera con la misma semilla; la similitud media es 0,880 (8B) y 0,869 (4B) en coseno centrado.
- Con varios sujetos en el prompt, el modelo puede omitir alguno según el autor.
- Las imágenes de inicio funcionan, pero no se han probado varias imágenes de referencia ni vídeos de referencia.
- Solo se ha probado con prompts en inglés, en una AMD RX 9070 XT con Windows; no se ha evaluado la calidad del habla generado.
- Los prompts de evaluación se revisaron repetidamente durante la construcción de la clave de 4B, por lo que su puntuación publicada puede ser optimista; la prueba ciega de 20 pares de clips solo cubrió la clave de 8B.
- Requiere el nodo ComfyUI RIL Encoder Swap y una versión concreta de los codificadores Qwen3-VL especificados por SHA-256; usar otros checkpoints sin volver a ajustar la proyección degradará el resultado.
- Las claves no contienen material de MiniMax H3, pero usar el conjunto implica cumplir la licencia independiente de MiniMax H3 para el modelo de vídeo.
- No hay soporte ni afiliación con MiniMax, Qwen, AMD ni Comfy Org; no hay garantía de soporte para otros backends de inferencia fuera de ComfyUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Logical-Cube/ril-encoder-swap
- Nodo ComfyUI RIL Encoder Swap: https://github.com/Logical-Cube/ril-encoder-swap
- Codificador `qwen3vl_8b_w4a8`: https://huggingface.co/Comfy-Org/Qwen3-VL/blob/main/text_encoders/qwen3vl_8b_w4a8.safetensors
- Codificador `qwen3vl_4b_int8_convrot`: https://huggingface.co/Comfy-Org/Krea-2/blob/main/text_encoders/qwen3vl_4b_int8_convrot.safetensors
- MiniMax H3 y su licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Vídeo comparativo antes/después: before-after.mp4 (incluido en el repositorio de Hugging Face)
- Inspiración metodológica: blog post "Plato's Key" de Hazy Research (Stanford), citado en la model card (URL no disponible en la información proporcionada)
