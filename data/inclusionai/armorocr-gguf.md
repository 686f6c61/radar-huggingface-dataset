# inclusionAI/ArmorOCR-GGUF

## Resumen

ArmorOCR-GGUF es la version cuantizada en formato GGUF de ArmorOCR, un modelo vision-language especializado en OCR adversarial y con localizacion (grounded OCR) desarrollado por inclusionAI (grupo Ant Research). El modelo se construye sobre Qwen3-VL-8B-Instruct y aplica un marco de dos etapas orientado a percibir texto en imagenes degradadas, manipuladas espacialmente o camufladas en patrones visuales, escenarios donde los OCR convencionales fallan sistematicamente.

La relevancia actual del modelo radica en su enfoque hacia el OCR adversarial: no solo transcribe texto, sino que razona sobre la region donde aparece y produce una respuesta estructurada con etiquetas analyze y answer. La publicacion GGUF facilita su despliegue local con llama.cpp, incluyendo el proyector de vision (mmproj) en dos niveles de cuantizacion, Q8_0 y Q4_K_M, lo que permite ejecutarlo en hardware de consumo como un Apple M3 Pro.

Con 8.190.735.360 parametros y licencia Apache 2.0 (sujeta ademas a la licencia del modelo base Qwen3-VL-8B-Instruct), ArmorOCR-GGUF se posiciona como una opcion practica para pipelines de extraccion de texto en entornos donde las imagenes presentan rotaciones, espejados, bajo contraste, artefactos de captura o codificacion simbolica. El paper asociado fue aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en Qwen3-VL-8B-Instruct (marco de dos etapas para OCR adversarial grounded) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (modelo principal y proyector de vision mmproj) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (sujeta ademas a la licencia y politica de uso aceptable de Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

ArmorOCR es un framework de dos etapas para percepcion OCR adversarial con localizacion, construido sobre el modelo Qwen3-VL-8B-Instruct. La arquitectura combina un codificador de vision con un modelo de lenguaje de 8.000 millones de parametros, y el entrenamiento emplea una tecnica denominada Observation-Transferred Self-Distillation, segun el titulo del paper aceptado en ICLR 2027. El modelo genera respuestas estructuradas que separan el razonamiento (etiquetas analyze) del texto final reconocido (etiquetas answer), lo que permite auditar el proceso de percepcion.

La version GGUF mantiene el proyector de vision (mmproj) como componente separado, necesario para servir el modelo con llama.cpp mediante `llama-server --mmproj`. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El benchmark AdvSpot, publicado por los autores, cubre categorias como manipulacion espacial (texto rotado, espejado, diminuto), variaciones de glifos (estilizados, manuscritos), degradacion de imagen (artefactos de captura y post-procesado), mezcla contextual (bajo contraste, fusion AIGC, superposicion de patrones) y codificacion visual (simbolos, patrones de puntos y lineas).

## Capacidades

- Reconocimiento de texto en imagenes (OCR) con localizacion de regiones (grounded OCR).
- Percepcion de OCR adversarial: texto rotado, espejado, diminuto, estilizado, manuscrito, bajo contraste, con artefactos de captura o post-procesado, fusionado con contenido AIGC y superpuesto con patrones.
- Decodificacion de codificacion visual: texto representado mediante simbolos, patrones de puntos o patrones de lineas.
- Razonamiento estructurado en dos fases: analisis intermedio (etiquetas analyze) y respuesta final (etiquetas answer).
- Generacion de texto multimodal image-text-to-text a partir de imagenes y prompts en lenguaje natural.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints OpenAI mediante llama-server.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos degradados: el modelo puede extraer texto de escaneos con bajo contraste, artefactos de captura o post-procesado, categorias donde el benchmark AdvSpot muestra precisiones de 43,3 a 63,3, superiores a las de un OCR convencional en esos escenarios.
- Verificacion de documentos manipulados: en tareas de deteccion de fraude documental, el modelo reconoce texto rotado o espejado (54,3 y 46,7 de precision respectivamente en Q4_K_M) y localiza la region afectada, lo que ayuda a identificar alteraciones.
- Lectura de texto camuflado en imagenes generadas por IA: la categoria AIGC Fusion Text alcanza 80,0-82,9 de precision, por lo que el modelo es adecuado para auditar contenido sintetico con texto incrustado.
- Extraccion de texto en entornos de baja calidad: con texto diminuto (57,1-62,9) o manuscrito (46,7-53,3), el modelo sirve para digitalizar notas manuscritas o etiquetas de pequeno tamano en fotos de movil.
- Decodificacion de codificacion visual no convencional: patrones de puntos (63,3), lineas (54,3-57,1) y simbolos (68,6) permiten leer textos codificados en disenos graficos, mapas o infografias.
- Despliegue local en estaciones de trabajo: al estar en GGUF con Q4_K_M, se puede ejecutar con llama.cpp en un Apple M3 Pro (Metal) o en GPUs de consumo, integrandose en pipelines internos sin depender de APIs externas.
- Procesamiento por lotes de imagenes en chino e ingles: el soporte de ambos idiomas permite usarlo en flujos de digitalizacion de documentacion bilingue.

## Benchmarks y rendimiento

Resultados de precision VQA con localizacion de region (grounded) e IoU en el conjunto publico AdvSpot (383 imagenes / 389 pares VQA grounded). Las columnas Q8_0 y Q4_K_M se midieron con llama-server (llama.cpp build b12359) en un Apple M3 Pro (Metal), temperatura 0. La columna base corresponde al modelo ArmorOCR de precision completa segun el paper.

| Categoria | Subtipo | base | Q8_0 | Q4_K_M |
|---|---|---|---|---|
| Manipulacion espacial | Texto rotado | 54,3 | 57,1 | 54,3 |
| | Texto espejado | 46,7 | 46,7 | 40,0 |
| | Texto diminuto | 57,1 | 62,9 | 57,1 |
| Variaciones de glifos | Glifos estilizados | 26,7 | 26,7 | 23,3 |
| | Texto manuscrito | 46,7 | 53,3 | 53,3 |
| Degradacion de imagen | Artefactos de captura | 43,3 | 43,3 | 43,3 |
| | Artefactos de post-procesado | 60,0 | 63,3 | 63,3 |
| Mezcla contextual | Texto de bajo contraste | 42,9 | 51,4 | 51,4 |
| | Texto con fusion AIGC | 82,9 | 82,9 | 80,0 |
| | Superposicion de patrones | 66,7 | 63,3 | 63,3 |
| Codificacion visual | Codificacion por simbolos | 68,6 | 68,6 | 68,6 |
| | Codificacion por puntos | 63,3 | 63,3 | 63,3 |
| | Codificacion por lineas | 54,3 | 54,3 | 57,1 |
| Precision media | | 57,1 | 58,9 | 57,3 |
| IoU medio | | 63,2 | 64,2 | 61,7 |

La cuantizacion Q8_0 iguala o supera ligeramente al modelo base en precision media (58,9 frente a 57,1) y en IoU medio (64,2 frente a 63,2). Q4_K_M mantiene un rendimiento muy cercano (57,3 de precision, 61,7 de IoU), con perdidas notables solo en texto espejado (40,0 frente a 46,7) y glifos estilizados (23,3 frente a 26,7).

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 15,1 GB en total, incluyendo ambas cuantizaciones y los proyectores de vision. Q8_0 de un modelo de 8.190 millones de parametros requiere aproximadamente 8-9 GB de memoria; Q4_K_M, aproximadamente 4,5-5 GB, mas el proyector de vision en cada caso.
- GPU recomendadas: tarjetas con al menos 10-12 GB de VRAM para Q8_0 (RTX 3080/4070 Ti o superiores, A100, H100). Para Q4_K_M basta con 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando Q4_K_M. Los autores validaron el despliegue en un Apple M3 Pro con Metal.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`), con script `serve_gguf.sh` incluido en el repo; exponen una API compatible con OpenAI. No se documentan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `timeout=600` y `max_tokens=1024`, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArmorOCR-GGUF (inclusionAI) | 8.190 millones | no disponible | OCR adversarial grounded sobre Qwen3-VL-8B | Apache 2.0 (+ terminos Qwen3-VL) | GGUF en Hugging Face |
| Qwen3-VL-8B-Instruct (modelo base) | aproximadamente 8.000 millones | no disponible | Vision-language general | Licencia propia de Qwen | Pesos completos en Hugging Face |
| ArmorOCR (precision completa) | 8.190 millones | no disponible | OCR adversarial grounded | Apache 2.0 | Hugging Face |

La comparativa detallada con otros modelos OCR (como PaddleOCR o GOT-OCR2.0) no esta disponible en la informacion proporcionada. La diferencia clave de ArmorOCR-GGUF frente a Qwen3-VL-8B-Instruct es su especializacion en OCR adversarial y su salida estructurada con localizacion de region, mientras que frente a ArmorOCR completo, la version GGUF anade la ventaja del despliegue local a costa de una ligera perdida en Q4_K_M.

## Limitaciones y advertencias

- Los glifos estilizados son el punto mas debil del modelo: precision de 23,3-26,7 en AdvSpot, muy por debajo del resto de categorias.
- El texto espejado y el manuscrito tambien presentan precisiones moderadas (40,0-53,3), por lo que conviene validar en el dominio concreto antes de produccion.
- La cuantizacion Q4_K_M degrada el rendimiento en texto espejado (40,0 frente a 46,7 de base) y glifos estilizados (23,3 frente a 26,7); para maximizar fidelidad se recomienda Q8_0.
- Solo se soportan ingles y chino; otros idiomas no estan cubiertos.
- La licencia Apache 2.0 esta sujeta ademas a la licencia y politica de uso aceptable de Qwen/Qwen3-VL-8B-Instruct, lo que puede restringir ciertos usos comerciales.
- No se documentan datos sobre sesgos, tasa de alucinacion ni longitud de contexto; el ejemplo de la model card limita la salida a 1024 tokens, lo que sugiere respuestas acotadas.
- Requiere servir el proyector de vision (mmproj) de forma separada con llama.cpp; no es un despliegue de un solo archivo.
- El modelo asume un formato de prompt con etiquetas analyze y answer; usarlo sin ese formato puede degradar la calidad de la salida.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/inclusionAI/ArmorOCR-GGUF
- Modelo base ArmorOCR: https://huggingface.co/inclusionAI/ArmorOCR
- Repositorio de codigo en GitHub: https://github.com/ant-research/ArmorOCR
- Paper en arXiv: https://arxiv.org/abs/2608.20122
- Dataset AdvSpot publico: https://huggingface.co/datasets/inclusionAI/advspot-public
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
