# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen

Bilge-9B-Talimat-GGUF es la versión cuantizada en formato GGUF del modelo Bilge-9B-Talimat, un ajuste fino conversacional en turco realizado por el usuario DenizDius sobre el modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un trabajo comunitario independiente, no respaldado ni publicado oficialmente por TÜBİTAK BİLGEM. El modelo está orientado a generación de texto conversacional en turco e inglés, con énfasis en instrucciones, razonamiento matemático y tareas de opción múltiple.

El modelo cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y se distribuye exclusivamente en cuantizaciones GGUF para su uso con llama.cpp, desde Q8_0 (9,60 GB) hasta IQ4_XS (5,00 GB). La versión v1.4, publicada el 15 de diciembre de 2026, incorpora pesos actualizados tras un proceso de SFT, DPO y GRPO. Requiere llama.cpp b13209 o superior, ya que el tokenizador de Bilge se añadió al proyecto el 11 de diciembre de 2026.

La relevancia de este modelo radica en su enfoque específico para el turco, un idioma con menor cobertura en modelos abiertos, y en la publicación detallada de métricas de degradación por cuantización (perplejidad, KL divergence, tasas de coincidencia en la primera predicción), lo que facilita decisiones informadas de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-base de TÜBİTAK BİLGEM; detalles de arquitectura no especificados en la información proporcionada) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`, pero no se confirma como contexto máximo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de archivo por cuantización:

| Archivo | Tamaño (GB) |
|---|---|
| Bilge-9B-Talimat-Q8_0.gguf | 9,60 |
| Bilge-9B-Talimat-Q6_K.gguf | 7,42 |
| Bilge-9B-Talimat-Q5_K_M.gguf | 6,44 |
| Bilge-9B-Talimat-Q5_K_S.gguf | 6,29 |
| Bilge-9B-Talimat-Q4_K_M.gguf | 5,53 |
| Bilge-9B-Talimat-Q4_K_S.gguf | 5,27 |
| Bilge-9B-Talimat-IQ4_XS.gguf | 5,00 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Bilge-9B-base en la información proporcionada (tipo de transformer, mecanismos de atención, etc.). El ajuste fino fue realizado por DenizDius sobre dicho modelo base, y la versión v1.4 incorpora un pipeline de entrenamiento compuesto por SFT (supervised fine-tuning), DPO (direct preference optimization) y GRPO (group relative policy optimization), según se indica en la model card.

Las cuantizaciones se generaron con un script común sobre llama.cpp b13209, empleando el formato de chat ChatML integrado en los archivos de plantilla. La model card incluye una evaluación sistemática de la degradación por cuantización frente a BF16, con perplejidad, KL divergence y tasa de coincidencia en la primera predicción, lo que constituye una innovación destacable en transparencia respecto a otros repositorios GGUF. Los parámetros de generación recomendados son temperature=0.6, top_p=0.9 y repeat_penalty=1.0.

## Capacidades

- Generación de texto conversacional en turco e inglés con formato ChatML.
- Razonamiento matemático: GSM8K-TR (77,3% en BF16) y GSM8K-EN (75,1% en BF16).
- Comprensión de instrucciones: IFEval (48,8% en BF16).
- Tareas de conocimiento y opción múltiple: TurkishMMLU, ARC-TR, PIQA-TR, Belebele-tr, INCLUDE-tr.
- Capacidad multilingüe limitada a turco e inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con formato ChatML, adecuado para asistentes virtuales en mercados turcoparlantes donde la oferta de modelos abiertos es escasa.
- Generación de contenido en turco: redacción de textos, resúmenes y respuestas en turco con calidad medida en benchmarks específicos del idioma (TurkishMMLU, Belebele-tr).
- Resolución de problemas matemáticos en turco: con un 77,3% en GSM8K-TR en BF16, es útil para tutores educativos o asistentes de ejercicios en turco.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M (5,53 GB) e IQ4_XS (5,00 GB) permiten ejecución en GPUs de consumo con 8 GB de VRAM, facilitando prototipos y aplicaciones de escritorio.
- Evaluación de compromiso calidad/tamaño: la tabla detallada de degradación por cuantización permite elegir el formato óptimo según restricciones de memoria y tolerancia a pérdida de precisión.
- Clasificación y respuesta a preguntas de opción múltiple en turco: con resultados medidos en ARC-TR, PIQA-TR e INCLUDE-tr, es aplicable a sistemas de evaluación o filtrado en turco.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos con llama.cpp b13209, formato de chat y generación greedy; los del modelo base se midieron con vLLM y no son directamente comparables):

| Test (preguntas) | BF16 | Q8_0 | Q6_K | Q5_K_M | Q5_K_S | Q4_K_M | Q4_K_S | IQ4_XS |
|---|---|---|---|---|---|---|---|---|
| TurkishMMLU (900) | 40,3 | 40,1 | 39,2 | 38,9 | 38,4 | 39,0 | 38,1 | 42,1 |
| INCLUDE-tr (548) | 55,5 | 55,1 | 55,5 | 54,9 | 55,5 | 56,2 | 56,0 | 56,6 |
| Belebele-tr (900) | 75,4 | 75,6 | 75,2 | 75,0 | 75,1 | 75,6 | 76,0 | 75,3 |
| ARC-TR (1172) | 73,8 | 73,8 | 73,7 | 73,0 | 73,2 | 70,9 | 70,1 | 73,7 |
| PIQA-TR (1838) | 74,0 | 74,3 | 73,8 | 73,4 | 73,6 | 72,3 | 72,5 | 72,6 |
| GSM8K-TR (1319) | 77,3 | 78,7 | 78,2 | 78,1 | 78,2 | 76,8 | 77,4 | 76,2 |
| GSM8K-EN (1319) | 75,1 | 74,5 | 73,8 | 75,4 | 75,3 | 75,0 | 75,0 | 75,2 |
| IFEval (541) | 48,8 | 49,0 | 48,1 | 48,4 | 52,1 | 51,2 | 47,9 | 48,4 |
| **Media** | **65,0** | **65,1** | **64,7** | **64,6** | **65,2** | **64,6** | **64,1** | **65,0** |
| Bucle de repetición, % (81 prompts, menor es mejor) | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 1,2 |

Métricas de perplejidad y divergencia (textos de Wikipedia):

| Archivo | PPL (TR) | PPL (EN) | KLD (TR) | KLD (EN) | Coincidencia primera predicción (TR) |
|---|---|---|---|---|---|
| BF16 | 15,57 | 11,11 | – | – | – |
| Q8_0 | 15,59 | 11,13 | 0,0018 | 0,0014 | 97,2% |
| Q6_K | 15,70 | 11,18 | 0,0093 | 0,0075 | 93,6% |
| Q5_K_M | 15,72 | 11,19 | 0,0114 | 0,0094 | 93,0% |
| Q5_K_S | 15,72 | 11,19 | 0,0119 | 0,0099 | 92,9% |
| Q4_K_M | 15,80 | 11,25 | 0,0204 | 0,0174 | 91,2% |
| Q4_K_S | 15,81 | 11,27 | 0,0225 | 0,0196 | 91,0% |
| IQ4_XS | 15,84 | 11,26 | 0,0243 | 0,0214 | 90,7% |

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF, más overhead de contexto KV): desde ~5,5 GB (IQ4_XS) hasta ~10,5 GB (Q8_0) con contexto moderado.
- GPU recomendadas para Q8_0 y Q6_K: A100, H100, RTX 4090, RTX 3090 (24 GB o más).
- GPU de consumo: Q4_K_M, Q4_K_S e IQ4_XS caben en GPUs con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070). Q5_K_M y Q5_K_S requieren ~8-10 GB (RTX 4070, RTX 3080).
- Despliegue: llama.cpp b13209 o superior obligatorio (`llama-server` con endpoint compatible OpenAI). No se documenta compatibilidad con vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible realizar una comparativa cuantitativa fiable. Como referencia estructural, se trata de un modelo de ~9B parámetros orientado a turco e inglés, categoría en la que existen alternativas como Qwen o Llama ajustadas al turco, pero no se aportan cifras en el material disponible.

## Limitaciones y advertencias

- Puede generar información errónea (alucinaciones); la model card advierte explícitamente de este riesgo.
- Tiende a inventar detalles sobre personas que no conoce.
- En respuestas largas puede entrar ocasionalmente en bucles de repetición (aunque la tasa medida es 0,0% en la mayoría de cuantizaciones y 1,2% en IQ4_XS).
- No conoce la fecha actual ni noticias recientes.
- Ante la pregunta "¿tienes relación con BİLGEM?" suele responder "No", cuando lo correcto es que el modelo base fue desarrollado por TÜBİTAK BİLGEM.
- Las puntuaciones de GSM8K están parcialmente infladas por datos de entrenamiento con estilo GSM8K.
- Licencia bilge-community-1.0: es necesario revisar LICENSE, NOTICE y TRADEMARK.md para restricciones de uso comercial y obligaciones de atribución.
- Es un trabajo comunitario no oficial; no está aprobado, probado ni respaldado por TÜBİTAK ni TÜBİTAK BİLGEM.
- Requiere llama.cpp b13209 o superior; versiones anteriores no pueden cargar el modelo.
- Los benchmarks de la versión GGUF se midieron con llama.cpp y generación greedy, por lo que no son directamente comparables con los del modelo base medidos con vLLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base ajustado: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Rama de la versión anterior (v1.4): https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/tree/v1.4
- Licencia Bilge: https://bilge.gov.tr/license
- PR de llama.cpp con el tokenizador de Bilge: https://github.com/ggml-org/llama.cpp/pull/34408
