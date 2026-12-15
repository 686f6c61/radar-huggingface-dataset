# alphaedge-ai/gemma-3-1b-it-oci-32768

## Resumen

`gemma-3-1b-it-oci-32768` es una variante recortada de `google/gemma-3-1b-it`, publicada por el usuario `alphaedge-ai`, optimizada para el idioma occitano (código ISO `oc`). El modelo aplica la técnica de *trimming* de vocabulario: reduce el vocabulario original de 262.144 tokens a 32.768 tokens, conservando únicamente los tokens relevantes para el occitano. El resultado es una reducción del 26,43 % en el número de parámetros (de 999.885.952 a 735.644.800) y del 87,50 % en el tamaño del vocabulario.

El modelo mantiene la arquitectura y el entrenamiento del Gemma 3 1B Instruction-Tuned original, por lo que hereda su comportamiento conversacional y su formato de chat, pero con una huella de memoria notablemente menor. Es relevante para despliegues en entornos con recursos limitados que necesiten generación de texto en occitano, aunque su rendimiento fuera de ese idioma se degrada porque se han eliminado tokens poco frecuentes en la selección lingüística.

La ficha se basa en la información disponible en el Hub y en la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 735.644.800 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 1,5 GB) |
| Idiomas soportados | Occitano (`oc`); el resto de idiomas puede degradarse por el recorte de vocabulario |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, en su variante de 1B parámetros instruction-tuned (`gemma-3-1b-it`). No se ha reentrenado desde cero: se parte del checkpoint oficial de Google y se aplica un proceso de *trimming* de vocabulario. El vocabulario se reduce de 262.144 a 32.768 tokens, lo que elimina las filas correspondientes de la matriz de embeddings y de la cabeza de salida, reduciendo el total de parámetros en un 26,43 %.

La selección de tokens se realizó mediante minería sobre 70.426 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al occitano. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de Gemma 3 ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card de esta variante. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Generación de texto conversacional en occitano, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo base instruction-tuned.
- Generación de código y matemáticas (capacidades del Gemma 3 1B original, no verificadas específicamente tras el recorte).
- Soporte multilingüe limitado: el vocabulario recortado está optimizado para occitano, por lo que otros idiomas pueden verse afectados.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Generación de texto en occitano para webs y aplicaciones locales: el modelo puede producir respuestas conversacionales en occitano con una huella de memoria reducida, adecuado para proyectos de preservación lingüística con recursos limitados.
- Asistentes conversacionales de bajo coste: al ocupar aproximadamente 1,5 GB en safetensors, puede desplegarse en servidores modestos o en GPUs de consumo para chatbots de dominio acotado.
- Traducción y redacción asistida en occitano: útil para generar borradores o resúmenes en esta lengua, siempre con revisión humana por el riesgo de alucinación.
- Prototipado rápido con `transformers`: la model card incluye un ejemplo de uso con `AutoModelForCausalLM` y `AutoTokenizer`, lo que facilita integrarlo en pipelines de experimentación.
- Educación y divulgación lingüística: puede emplearse en demos interactivas para mostrar generación de texto en occitano con requisitos de hardware bajos.
- Investigación sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en modelos pequeños, dado que se documenta el dataset de minería y las estadísticas de reducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 735,6 M de parámetros, en fp16 rondaría unos 1,5 GB de pesos, y en cuantizaciones de 8 o 4 bits sería inferior, pero no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la información.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño del repo (1,5 GB), pero no se detalla.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta del Hub) y `endpoints_compatible`; no se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-oci-32768` | 735.644.800 | No disponible | Occitano (`oc`) | Gemma Terms of Use | Hugging Face (62 descargas) |
| `google/gemma-3-1b-it` | 999.885.952 | No disponible | Multilingüe | Gemma Terms of Use | Hugging Face (oficial) |
| Otras variantes trimmed de Gemma 3 1B | No disponible | No disponible | Según idioma objetivo | Gemma Terms of Use | No disponible en la información |

La comparativa principal es frente al modelo base: esta variante reduce parámetros y vocabulario a cambio de especializarse en occitano, con el riesgo de degradar otros idiomas. No se dispone de datos de benchmarks para comparar el rendimiento real.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en occitano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinación inherente a modelos de 1B parámetros; se recomienda revisión humana en usos sensibles.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo hereda los del Gemma 3 base.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se documentan la longitud de contexto ni cuantizaciones publicadas, lo que dificulta planificar despliegues en producción.
- El número de descargas (62) y likes (0) es bajo, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-oci-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen de estadísticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-1b-it-32768.png
