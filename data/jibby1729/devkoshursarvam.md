# Jibby1729/DevKoshurSarvam

## Resumen

DevKoshurSarvam es un modelo de traducción automática ajustado a partir de `sarvamai/sarvam-translate` por el usuario Jibby1729, orientado al par de idiomas inglés-kashmiri (en-ks). El modelo emplea la arquitectura `gemma3_text` de Google, con 3.880.263.168 parámetros y pesos en formato safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 4.000 millones de parámetros. Su pipeline declarado en Hugging Face es `translation` y su propósito principal es la traducción entre inglés y kashmiri con especial atención a los signos diacríticos del kashmiri.

Es relevante ahora porque el kashmiri es un idioma con recursos limitados (low-resource) y muy poca cobertura en los modelos de traducción generalistas; un ajuste específico desde un modelo base indio como Sarvam-Translate aborda directamente esa laguna. El modelo se entrenó con datos de `ai4bharat/BPCC` e `ai4bharat/IndicVoices`, dos corpus impulsados por AI4Bharat. Actualmente tiene 0 descargas y 1 like en el Hub, está marcado como acceso restringido (gated) y su licencia combina GPL-3.0 con los términos de Gemma, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only de Gemma 3) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), kashmiri (ks) |
| Licencia | GPL-3.0 y términos de Gemma (gpl-3.0-and-gemma-terms) |
| Formato de pesos | safetensors |
| Pipeline | translation |
| Tamaño del repositorio | 9,2 GB |
| Modelo base | sarvamai/sarvam-translate |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura `gemma3_text` de Google, es decir, un transformer decoder-only autocasual de aproximadamente 3.880 millones de parámetros, y parte del checkpooint `sarvamai/sarvam-translate` mediante ajuste fino (finetune). No es un modelo MoE ni híbrido: todos los parámetros están activos en cada paso de inferencia. La información disponible no detalla la longitud de contexto nativa ni las técnicas de atención específicas empleadas.

Los datos de entrenamiento declarados provienen de dos datasets de AI4Bharat: `ai4bharat/BPCC` (corpus paralelos en paralelo) e `ai4bharat/IndicVoices` (corpus de reconocimiento de voz y texto en lenguas indias). El objetivo declarado incluye la traducción y el manejo correcto de los diacríticos del kashmiri. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF, DPO u otro tipo de alineación.

## Capacidades

- Traducción automática entre inglés y kashmiri (en-ks) con atención a los signos diacríticos del kashmiri.
- Generación de texto autorregresiva en los dos idiomas declarados.
- Ajuste específico al dominio indio gracias a los datasets de AI4Bharat (BPCC, IndicVoices).
- Soporte de tool calling / function calling: no disponible (no declarado para la tarea de traducción).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Modo de pensamiento (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Traducción automática en-ks y ks-en para digitalización de documentos: el modelo traduce texto kashmiri con signos diacríticos, un caso crítico porque el kashmiri escrita en Deviya o Perso-Árabe depende de diacríticos correctos para el significado.
- Localización de contenidos educativos: dado que BPCC e IndicVoices son corpus de lenguas indias habladas y paralelas, el ajuste es adecuado para traducir materiales educativos o transcripciones al kashmiri y viceversa.
- Subtitulado y transcripción-traducción: combinado con un ASR para inglés o kashmiri, el modelo puede servir en pipelines de transcripción y traducción para contenidos audiovisuales.
- Atención al ciudadano en zonas de habla kashmiri: un servicio público en la India (administración, salud, justicia) puede usar el modelo para traducir consultas de ciudadanos kashmiris al inglés para su procesamiento.
- Preservación y normalización lingüística: como enfatiza los diacríticos, puede usarse para normalizar textos kashmiris en corpus académicos o bibliotecas digitales.
- Investigación en traducción de idiomas de bajos recursos: referencia para estudios comparativos sobre modelos específicos frente a modelos multilingües generalistas en pares en-ks.
- Procesamiento de datos para entrenamiento: como generador de traducciones sintéticas para ampliar corpus kashmiris.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 8 GB solo para los pesos (3.880 millones de parámetros) más overhead de activaciones, KV cache y runtime; se recomienda al menos 12-16 GB de VRAM en precisión completa.
- En cuantización de 8 bits, el peso se reduce a unos 4 GB; en 4 bits, a unos 2 GB, lo que permite ejecución en GPUs de consumo medianas.
- GPU recomendadas: A100, H100 o L40S para despliegue de servidor; RTX 4090 / RTX 3090 o superiores para precisión completa; RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) son viables con cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o superior; en 4 bits incluso en GPUs de 8 GB.
- Opciones de despliegue: vLLM, llama.cpp (si se dispone de conversión a GGUF, no confirmada), Transformers de Hugging Face, TGI y Ollama si se generan artefactos GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevKoshurSarvam | 3,88 B | no disponible | en, ks | GPL-3.0 + Gemma | gated en Hugging Face |
| sarvamai/sarvam-translate (base) | 3,88 B (aprox.) | no disponible | múltiples lenguas indias | no disponible | Hugging Face |
| Gemma 3 4B | ~4 B | no disponible | 140+ idiomas (Gemma 3) | Gemma | abierto |
| IndicTrans2 (AI4Bharat) | 650 M / 220 M | 512 tokens (aprox.) | 22 lenguas indias | MIT / abierto | GitHub / HF |

Nota: la comparación con IndicTrans2 y otros modelos indios puede variar según el par de idiomas; no hay datos de benchmarks comparativos publicados para DevKoshurSarvam.

## Limitaciones y advertencias

- Vista 0 descargas y 1 like en el Hub: evidencia baja de validación por la comunidad; conviene evaluar antes de producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y aprobación del autor.
- Licencia dual GPL-3.0 + términos de Gemma: la GPL-3.0 impone obligaciones de código abierto copyleft; los términos de Gemma añaden restricciones adicionales; el uso comercial requiere revisión legal.
- No hay resultados de benchmarks publicados: el rendimiento real en la tarea de traducción es desconocido.
- Contexto no documentado: no se conoce la longitud máxima de entrada, lo que limita la planificación de pipelines.
- Cobertura limitada a en-ks: no cubre otros pares de idiomas y podría degradarse fuera del dominio BPCC/IndicVoices.
- Riesgo de alucinación en traducción de textos largos o con terminología técnica fuera de dominio.
- Sesgos: no documentados; al derivar de datos de lenguas indias, puede heredar sesgos presentes en BPCC e IndicVoices.
- El tamaño del repo (9,2 GB) sugiere pesos no cuantizados; no se confirma disponibilidad de GGUF.
- El kashmiri escrito en Perso-Árabe o Devanagari: no se especifica qué escritura soporta el modelo, advertencia relevante porque los diacríticos pueden variar entre sistemas.
- El modelo es un finetune de un modelo base; conviene evaluar posibles regresiones respecto al modelo base en pares distintos de en-ks.

## Enlaces

- Hugging Face: https://huggingface.co/Jibby1729/DevKoshurSarvam
- Modelo base: https://huggingface.co/sarvamai/sarvam-translate
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Autor: https://huggingface.co/Jibby1729
