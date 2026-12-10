# bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF

## Resumen
OpenUncensored Qwen4-35B-A3B Uncensored TH-Wisp GGUF es una compilación cuantizada en formato GGUF del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado sin capa de rechazo del Qwen4-35B-A3B de Alibaba. El autor, bleachht, parte de la cuantización Q5_K_M de bartowski y le aplica un parche en el espacio de pesos denominado Wisp, que modifica únicamente el tensor `output.weight` para corregir la generación en tailandés. El objetivo es eliminar caracteres de escrituras ajenas (hanzi, vietnamita, malayo, cirílico) que se filtran en las respuestas en tailandés, así como artefactos de tokenización BPE y fugas de cadena de pensamiento sin etiquetar tras las etiquetas think.

El modelo conserva la naturaleza multimodal del original mediante un proyector mmproj en bf16 que habilita entrada de imágenes, y mantiene la arquitectura MoE con 56.376.690.560 parámetros totales, de los cuales 35B corresponden a la designación comercial y 3B a los parámetros activos por token. La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 44,1 GB con dos ficheros principales: el GGUF Q5_K_M de 43,15 GB y el mmproj de 0,90 GB.

La relevancia de esta ficha radica en que documenta un caso poco habitual de parcheo en el espacio de pesos para una lengua de bajos recursos como el tailandés, con una evaluación A/B honesta sobre 10 prompts que muestra mejoras sustanciales pero no una corrección total. Es una referencia útil para quienes trabajan con modelos multilingües y necesitan entender los límites de las intervenciones heurísticas sobre los pesos de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con proyector multimodal mmproj bf16 |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (según designación A3B del modelo base) |
| Longitud de contexto | 256K sugeridos por el autor (no confirmado en la información disponible) |
| Tipos de cuantizacion | Q5_K_M (fichero principal); `output.weight` reescrito como Q8_0; mmproj en bf16 |
| Idiomas soportados | th, en, zh |
| Licencia | Apache-2.0 (pesos); herramienta Wisp MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj GGUF separado para visión |
| Tamano del repositorio | 44,1 GB |
| Fichero principal | `Bartowski-Qwen4-35B-A3B-Uncensored-Q5_K_M-th-wisp.gguf` (43.149.517.856 bytes) |
| Fichero mmproj | `mmproj-OpenUncensored_Qwen4-35B-A3B-Uncensored-bf16.gguf` (902.822.624 bytes) |
| Libreria | llama.cpp |
| Pipeline | text-generation (con soporte image-text-to-text vía mmproj) |
| Descargas | 1116 |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de Qwen4, con 56.376.690.560 parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El autor original, OpenUncensored, parte del Qwen4-35B-A3B de Alibaba y elimina la capa de rechazo para producir una variante sin censura. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

La innovación técnica de esta compilación es el parche Wisp v3.3, un programa en el espacio de pesos que entrena un detector Ridge de rango 3 en forma cerrada para distinguir estados ocultos tailandeses de los extranjeros, construye una máscara sobre los 248.320 tokens BPE del vocabulario (bloqueando escrituras ajenas, penalizando subpalabras con glitch BPE, compensando palabras nativas tailandesas con norma baja y bloqueando inicios de cadena de pensamiento sin etiquetar) y reescribe `output.weight` como Q8_0 mientras copia el resto de tensores byte a byte. El parche no es un reentrenamiento, sino una edición heurística de la capa de salida, y el propio autor lo califica como tal.

## Capacidades
- Generación de texto conversacional en tailandés, inglés y chino.
- Razonamiento multi-paso con modo de cadena de pensamiento, con etiquetas think gestionadas por el parche para evitar fugas sin etiquetar.
- Lectura y descripción de imágenes mediante el proyector mmproj, incluyendo OCR y seguimiento de instrucciones con imagen.
- Generación de código y términos técnicos, con preservación de términos extranjeros intencionales dentro de paréntesis, comillas, tablas y bloques de código.
- Corrección de artefactos de tokenización BPE en tailandés: camelCase, puntuación pegada y subpalabras inglesas a mitad de sílaba.
- Supresión de caracteres de escrituras ajenas (hanzi, vietnamita, malayo/indonesio, cirílico) en respuestas en tailandés.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp, llama-server y LM Studio.
- Capacidad de offload de expertos MoE para ajustar el uso de memoria.

## Casos de uso
- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con contexto largo (hasta 256K sugeridos) y el parche Wisp reduce la aparición de caracteres chinos o vietnamitas que rompen la experiencia del usuario final.
- Generación de documentación técnica bilingüe th/en: el parche preserva términos técnicos intencionales en inglés dentro de paréntesis y tablas, lo que lo hace adecuado para manuales donde la terminología extranjera es necesaria.
- Procesamiento de imágenes con OCR en tailandés: cargando el mmproj junto al GGUF, el modelo puede leer y describir capturas, formularios o documentos escaneados, útil en digitalización de archivos administrativos.
- Asistentes conversacionales sin restricciones de contenido: al estar construido sobre una base uncensored, es adecuado para entornos de investigación que requieren respuestas sin capa de rechazo, como estudios de sesgo o análisis de contenido sensible.
- Traducción y adaptación de contenido th→en y en→th: el modelo maneja ambos idiomas y el parche mejora la coherencia ortográfica del tailandés generado, reduciendo la mezcla de escrituras.
- Prototipado local en hardware de consumo: al ser un GGUF Q5_K_M con offload de expertos MoE, puede ejecutarse en estaciones de trabajo con GPU de gama alta o en configuraciones con memoria unificada, sin necesidad de infraestructura de servidor.
- Análisis de reseñas y redes sociales en tailandés: el modelo puede clasificar y resumir texto coloquial tailandés, donde los glitches BPE son frecuentes, y el parche reduce la contaminación con subpalabras inglesas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta una evaluación A/B propia sobre 10 prompts en tailandés comparando la base sin parchear con esta compilación:

| Metrica | Base sin parchear | Build con parche Wisp |
|---|---|---|
| Prompts con artefactos de escritura ajena o glitch BPE | 9/10 | no aplica |
| Prompts completamente limpios (sin tokens latinos, hanzi ni ajenos) | no disponible | 6/10 |
| Prompts con términos ingleses intencionales retenidos | no disponible | 2/10 |
| Prompts con respuesta aún en inglés | no disponible | 1/10 |
| Prompts con términos de parentesco en hanzi retenidos | no disponible | 1/10 |

El informe completo before/after está en `eval/ab-report.txt` del repositorio. El autor advierte que es un parche heurístico y no garantiza salida limpia al 100 % en todos los prompts.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero Q5_K_M ocupa 43,15 GB, por lo que se necesita al menos esa cantidad de memoria para cargar todos los tensores, más el mmproj de 0,90 GB si se usa visión.
- Con offload de expertos MoE es posible distribuir parte de los expertos en RAM del sistema y reducir la VRAM necesaria, a costa de latencia.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para carga completa; en consumer, RTX 4090 (24 GB) no permite carga completa del Q5_K_M, pero sí con offload parcial de expertos a RAM.
- Cabe en GPU de consumo solo con offload de expertos o mediante cuantizaciones más agresivas no incluidas en este repositorio (no disponibles en la información proporcionada).
- Opciones de despliegue: llama.cpp, `llama-server` (con `--mmproj` para visión), LM Studio y la pila PolyStrata (Strata VLM) mencionada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (OpenUncensored Qwen4-35B-A3B TH-Wisp GGUF) | 56,4B totales / 3B activos | 256K sugeridos | th, en, zh | Apache-2.0 | Base uncensored, parche Wisp en tailandés, visión vía mmproj |
| centillex/Qwen4-35B-A3B-TH-GGUF | mismos que el base Qwen4-35B-A3B | no disponible | th, en, zh | no disponible | Build tailandés sobre base censored, sin parche uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo base sin censura, sin parche tailandés |
| bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Cuantización GGUF Q5_K_M de referencia, sin parche |

## Limitaciones y advertencias
- El parche Wisp es heurístico y no un reentrenamiento: el propio autor reconoce que no garantiza salida limpia al 100 % y que en su evaluación 4 de 10 prompts retuvieron algún artefacto o término ajeno.
- Riesgo de alucinación inherente al modelo base, agravado por la ausencia de capa de rechazo: al ser uncensored, puede generar contenido sensible, incorrecto o dañino sin filtro.
- La supresión de escrituras ajenas puede eliminar términos extranjeros legítimos fuera de paréntesis, comillas, tablas o bloques de código, lo que afecta a contextos donde la mezcla de idiomas es intencional.
- El soporte de idiomas declarado se limita a th, en y zh; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto de 256K es una sugerencia del autor, no una especificación confirmada del modelo base en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base uncensored puede tener implicaciones legales o de política de uso en determinados despliegues; se recomienda revisar los términos del modelo original de Qwen y del derivado OpenUncensored.
- El repositorio no incluye cuantizaciones más pequeñas que Q5_K_M, lo que limita el despliegue en hardware de consumo sin offload de expertos.
- El parche solo modifica `output.weight`; cualquier patología en capas internas o en el proyector multimodal no se corrige.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantización GGUF de referencia: https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Wisp (MIT): https://github.com/centillex-labs/wisp
- Build tailandés censored relacionado: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Informe A/B del autor: `eval/ab-report.txt` dentro del repositorio de Hugging Face
