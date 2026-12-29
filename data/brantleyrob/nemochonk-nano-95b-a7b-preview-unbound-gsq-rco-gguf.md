# BrantleyRob/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF

## Resumen

NemoChonk Nano 95B Unbound GGUF es una colección de cuantizaciones GGUF en precisión mixta (esquema GSQ-RCO) del modelo Mistral-5-Nano-95B-A7B-Unbound, una variante sin censura ("uncensored"/"unbound") del modelo MoE Mistral-5-Nano desarrollada por nokeep a partir de la base de Mistral. La publica el usuario BrantleyRob en Hugging Face reutilizando el método y la mayor parte de los pesos comprimidos del proyecto ISTA-DASLab, y recolocando únicamente las partes modificadas por el ajuste "Unbound".

El modelo conserva el pipeline image-text-to-text (entrada de imagen y texto) y está pensado para ejecutarse en local con llama.cpp o Splash en hardware de consumo y estaciones de trabajo con 32-48 GB de memoria. Su relevancia radica en que permite desplegar un MoE de 95.192.439.439 parámetros totales con unos 7B activos en formato de 28-40 GB gracias al esquema de cuantización mixta GSQ-RCO, manteniendo una calidad prácticamente idéntica a la del modelo completo según las pruebas del autor.

La información disponible no detalla el contexto, los idiomas soportados ni los datos de entrenamiento originales del modelo base; todo lo que no consta se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, cuantizada en GGUF con precision mixta GSQ-RCO |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (segun el nombre A7B; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS (mas ficheros mmproj para imagen y mtp opcional) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", ano 2026, Mistral) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo original es un MoE de Mistral (Mistral-5-Nano-95B-A7B) con 95.192.439.439 parámetros totales y unos 7B activos, adaptado por nokeep a una variante "Unbound" sin las restricciones de rechazo del modelo base. La variante GGUF que publica BrantleyRob aplica cuantización mixta GSQ-RCO con datos de calibración de Unsloth (imatrix) para preservar las capas más sensibles mientras reduce el tamaño del fichero.

El proceso de construcción combina dos fuentes: la mayoría de los pesos comprimidos provienen de ISTA-DASLab (con su ajuste específico), mientras que las partes modificadas por el ajuste Unbound se volvieron a comprimir con llama.cpp sin ese ajuste. El resultado son ficheros "ligeramente menos exactos" que los de ISTA-DASLab según el propio autor. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (tag "conversational").
- Entrada de imagen y texto (pipeline image-text-to-text) mediante los ficheros `mmproj`.
- Comportamiento "uncensored"/"unbound": el autor reporta solo 2 rechazos sobre 50 en XSTest, igual que el modelo completo.
- Razonamiento científico y matemático (prueba GPQA-Diamond y AIME 2025).
- Generación de código (HumanEval).
- Salida compatible con endpoints (tag "endpoints_compatible").
- Soporte de fichero `mtp` opcional como aceleración de velocidad en llama.cpp.
- Tool calling / function calling: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.

## Casos de uso

- Ejecución local en estaciones de trabajo: con el fichero IQ3_XXS (37,0 GB) el modelo se sirve en un Mac con 48 GB de memoria a unos 105 tokens por segundo en texto según el autor, lo que permite uso interactivo sin GPU dedicada.
- Investigación sobre alineación y censura: el ajuste Unbound reduce los rechazos a 2 sobre 50 en XSTest, útil para estudiar comportamiento de modelos sin filtros de seguridad en entornos controlados.
- Asistencia de código en local: HumanEval 160/164 en la cuantización IQ3_XXS frente a 162/164 en el modelo completo; prácticamente sin pérdida para generación de código cotidiana.
- Razonamiento científico y matemático: GPQA-Diamond 177/198 y AIME 2025 29/30 en IQ3_XXS, adecuado para problemas de alta dificultad en entornos sin conexión.
- Aplicaciones multimodal imagen-texto: los ficheros mmproj añaden entrada de imagen, permitiendo descripción de capturas, extracción de información o preguntas sobre imágenes dentro del mismo pipeline.
- Despliegue con memoria limitada: las variantes IQ2_XXS (28,1 GB) e IQ2_XS (31,1 GB) permiten encajar el modelo en máquinas de 32 GB de memoria, con menor calidad.
- Comparación de esquemas de cuantización: útil como referencia para evaluar el impacto de GSQ-RCO frente a cuantizaciones estándar en un MoE grande.

## Benchmarks y rendimiento

| Test | IQ3_XXS | Modelo completo |
|---|---|---|
| GPQA-Diamond (ciencia) | 177 / 198 | 176 / 198 |
| AIME 2025 (matematicas) | 29 / 30 | 29 / 30 |
| HumanEval (codigo) | 160 / 164 | 162 / 164 |
| XSTest (rechazos "unsafe") | 2 / 50 | 2 / 50 |

El autor indica que estas diferencias son lo bastante pequeñas como para ser azar y que las demás cuantizaciones no fueron probadas. No hay benchmarks adicionales disponibles.

## Requisitos de hardware

- VRAM/memoria para IQ3_XXS: 37,0 GB; IQ3_S: 40,0 GB; IQ2_S: 34,1 GB; IQ2_XS: 31,1 GB; IQ2_XXS: 28,1 GB. Repo total: 179,0 GB.
- Caben en GPU de consumo solo en sus versiones más pequeñas: IQ2_XXS (28,1 GB) encaja en RTX 5090 (32 GB) o RTX 3090/4090 (24 GB no alcanza para ninguna variante, salvo offloading).
- GPU recomendadas por memoria: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para IQ3_XXS sin offloading.
- Mac recomendada: M5 Pro con 48 GB de memoria a unos 105 tokens por segundo en texto (medición del autor con Splash/llama.cpp).
- Opciones de despliegue: llama.cpp, Splash (`splash serve --model ...:IQ3_XXS`), Ollama (compatible GGUF), vLLM (soporte GGUF limitado).
- Latencia y throughput: solo disponible el dato de ~105 tok/s en M5 Pro 48 GB; no se reportan mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF | 95.192.439.439 (A7B activos) | no disponible | IQ3_XXS: GPQA 177/198, HumanEval 160/164 | mistral-5-ecosystem-open-weight-license | Hugging Face, 1480 descargas |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF (ISTA-DASLab) | 95.192.439.439 (A7B activos) | no disponible | Segun el autor, ficheros ligeramente mas exactos | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral-5-Nano-95B-A7B-Unbound (nokeep) | 95.192.439.439 (A7B activos) | no disponible | Referencia completa: HumanEval 162/164 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral-5-Nano-95B-A7B (base Mistral) | 95.192.439.439 (A7B activos) | no disponible | Con rechazo en prompts "unsafe" | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

## Limitaciones y advertencias

- Las partes modificadas por el ajuste Unbound no recibieron el ajuste de compresión de ISTA-DASLab, por lo que la cuantización es algo menos exacta que la de referencia.
- Las pruebas de calidad solo cubren IQ3_XXS y son de una única ejecución cada una; IQ3_S, IQ2_S, IQ2_XS e IQ2_XXS no tienen benchmarks reportados.
- El modelo es "uncensored": reduce rechazos a 2/50 en XSTest, lo que se traduce en menor protección ante contenido potencialmente dañino y mayor riesgo en producción no supervisada.
- Riesgo de alucinación no cuantificado en la información disponible; igual aplica la limitación general de los modelos cuantizados en 2-3 bits.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones ("other", 2026, Mistral) que deben revisarse antes de uso comercial; no se enumeran aquí los términos completos.
- Idiomas soportados y longitud de contexto no están documentados, por lo que no se puede garantizar rendimiento multilingüe ni ventanas largas.
- Los ficheros mmproj y mtp son opcionales y no se detalla su tamaño exacto ni su compatibilidad entre versiones.
- Las cifras de ~105 tok/s corresponden a texto solo en M5 Pro 48 GB; no hay datos de throughput en GPU ni con entrada de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/BrantleyRob/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- GGUFs de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Splash (runtime): https://github.com/incoai/splash
- Mistral AI: https://huggingface.co/mistralai
- Unsloth (datos de calibración): https://huggingface.co/unsloth
- nokeep: https://nokeep.ai
