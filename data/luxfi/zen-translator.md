# luxfi/zen-translator

## Resumen

Zen Translator (edición Lux Network) es un modelo de traducción hablada multilingüe publicado por el usuario `luxfi` como derivado por fine-tuning del modelo canónico `zenlm/zen-translator`, desarrollado por Hanzo AI y la Zoo Labs Foundation. El repositorio contiene únicamente los pesos de traducción de voz (`flow.pt`, `hift.pt`, `llm.pt`) junto con los ficheros de tokenizador y configuración, y no está pensado para traducción de texto: para esa tarea el autor remite al preset Translate del dominio de `zenlm/zen-pro`.

La arquitectura declarada es "Zen Speech Translation", una combinación de un módulo flow basado en CosyVoice2, un vocoder HiFT y un componente LLM, orientada a traducción de voz entre más de 100 pares de idiomas. La edición Lux Network se presenta como una distribución de cómputo derivada para nodos L0/L1 de Lux Network, con attestación post-cuántica e inferencia verificable on-chain.

El modelo se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 2,6 GB y pipeline `translation`. A pesar de su etiqueta multilingüe, la model card declara únicamente `en` como idioma, por lo que la cobertura real de idiomas debe tratarse con cautela hasta disponer de documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen Speech Translation: flow (CosyVoice2) + HiFT + LLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | La model card declara `en`; se mencionan más de 100 pares de idiomas en el texto descriptivo |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`flow.pt`, `hift.pt`, `llm.pt`) más tokenizador y configuración |

## Arquitectura y entrenamiento

El modelo sigue el esquema "Zen Speech Translation", según la model card compuesto por un módulo flow derivado de CosyVoice2, un vocoder HiFT y un componente LLM. Los artefactos distribuidos en el repositorio son exactamente esos tres ficheros de pesos (`flow.pt`, `hift.pt`, `llm.pt`) junto con el tokenizador y la configuración, lo que confirma que el pipeline de inferencia espera un flujo de síntesis y traducción de voz en lugar de un transformer de texto convencional.

Se trata de un fine-tuning del modelo base `zenlm/zen-translator` (relación `finetune` declarada en los metadatos). No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la propia combinación flow + HiFT + LLM y del componente de attestación post-cuántica propio de la edición Lux Network.

## Capacidades

- Traducción hablada multilingüe: el texto descriptivo indica soporte de más de 100 pares de idiomas, aunque el campo `language` de la model card solo declara `en`.
- Pipeline de traducción de voz: generación de audio traducido mediante los módulos flow y HiFT combinados con el componente LLM.
- Integración con la API de Hanzo (`/v1/chat/completions` con el identificador `zen-translator`), según el ejemplo de la model card.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Inferencia verificable on-chain y attestación post-cuántica en el contexto de los nodos L0/L1 de Lux Network.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni modo "thinking".

## Casos de uso

- Traducción de audio en tiempo casi real para aplicaciones de comunicación multilingüe: el modelo combina un módulo flow y un vocoder HiFT, lo que permite generar voz traducida a partir de una entrada de habla en lugar de limitarse a texto.
- Localización de contenido audiovisual: integrado en un pipeline de procesado de audio, puede traducir segmentos hablados entre pares de idiomas sin requerir un sistema TTS independiente.
- Atención al cliente por voz en entornos internacionales: el modelo puede desplegarse detrás de la API de Hanzo para traducir intervenciones de voz entre operador y usuario en conversaciones multilingües.
- Verificación de inferencia en redes descentralizadas: la edición Lux Network está orientada a nodos L0/L1 con attestación post-cuántica, lo que resulta adecuado para despliegues que exigen trazabilidad criptográfica de la inferencia.
- Accesibilidad: traducción de discurso a discurso para usuarios con barreras lingüísticas en contextos educativos o sanitarios, donde la salida de voz es preferible al texto.
- Investigación en traducción de voz: el repositorio ofrece los pesos separados (`flow.pt`, `hift.pt`, `llm.pt`), lo que facilita experimentar con cada componente del pipeline de forma aislada.
- Integración mediante API gestionada: el endpoint de Hanzo permite prototipar rápidamente aplicaciones de traducción de voz sin gestionar infraestructura GPU propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,6 GB, lo que sugiere que los pesos en precisión completa o media ocuparían un rango comparable, pero no se documenta el desglose por componente ni la precisión de almacenamiento.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 2,6 GB apunta a que podría caber en GPUs de consumo con 8 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: la model card menciona la librería `transformers` y endpoints compatibles de Hugging Face, además de la API gestionada de Hanzo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| luxfi/zen-translator | no disponible | no disponible | Apache 2.0 | Fine-tuning de zenlm/zen-translator; pesos de traducción de voz |
| zenlm/zen-translator | no disponible | no disponible | Apache 2.0 | Modelo base canónico del que deriva |
| zenlm/zen-pro (preset Translate) | no disponible | no disponible | no disponible en esta ficha | Recomendado por el autor para traducción de texto |

No se dispone de datos de rendimiento que permitan comparar numéricamente con alternativas de traducción hablada.

## Limitaciones y advertencias

- Etiquetado lingüístico inconsistente: la model card declara `language: en`, mientras el texto afirma soporte de más de 100 pares de idiomas; la cobertura real no está verificada.
- El modelo no es adecuado para traducción de texto: el propio autor remite a `zenlm/zen-pro` con el preset Translate para esa tarea.
- Pesos marcados como experimentales ("Experimental voice translation weights"), lo que desaconseja su uso en producción sin validación adicional.
- No se documentan sesgos, evaluación de alucinación ni métricas de calidad de traducción (BLEU, COMET u otras).
- No se especifican longitudes máximas de entrada de audio ni de contexto, lo que dificulta dimensionar despliegues.
- La licencia Apache 2.0 permite uso comercial, pero la edición Lux Network incluye componentes de attestación y verificación on-chain cuya operativa no se detalla en la información disponible.
- Sin descargas ni likes registrados en el momento de la consulta, y sin documentación de comunidad que permita contrastar su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen-translator
- Modelo base: https://huggingface.co/zenlm/zen-translator
- Zen LM: https://zenlm.io
- Documentación de Zen LM: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Publicaciones de Zen LM: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Consola de Hanzo: https://console.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Colección Zen Translator: https://huggingface.co/collections/zenlm/zen-translator-spoken-translation
