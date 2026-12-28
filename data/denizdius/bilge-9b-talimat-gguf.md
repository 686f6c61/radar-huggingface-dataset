# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen

Bilge-9B-Talimat-GGUF es la distribucion en formato GGUF del modelo Bilge-9B-Talimat, un modelo de chat e instrucciones orientado al turco desarrollado por DenizDius a partir del modelo base BILGEM-AI/Bilge-9B-base. El modelo resuelve el problema de la baja calidad del turco en asistentes conversacionales genericos, ofreciendo un modelo afinado especificamente para turco (con soporte tambien de ingles) listo para ejecutarse en local con Ollama, LM Studio o llama.cpp.

Cuenta con 9.031.693.312 parametros en pesos completos, una ventana de contexto recomendada de 8.192 tokens y una cuantizacion realizada con una matriz de importancia (imatrix) en turco, con evaluacion de cada variante frente a BF16. El repositorio ocupa 501,2 GB e incluye variantes desde IQ4_XS (~5 GB) hasta Q8_0 (~9,6 GB), ademas de archivos "compat" con tokenizador llama-bpe para compatibilidad con versiones antiguas de llama.cpp. En el momento de la consulta acumula 17.144 descargas y 9 likes, con actualizacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun las etiquetas del modelo; detalles de capas no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens recomendados |
| Tipos de cuantizacion | IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (mas variantes "compat" con tokenizador llama-bpe) |
| Idiomas soportados | Turco (principal) e ingles |
| Licencia | bilge-community-1.0 ("other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base y se afina como modelo de instrucciones y chat mediante la coleccion Bilge-9B-Talimat. Las etiquetas indican ascendencia Qwen3, aunque el autor no detalla el numero de capas, dimensiones de atencion ni datos de preentrenamiento en la informacion disponible. El chat usa formato ChatML y la plantilla conversacional, con soporte de tool calling, viene integrada en cada archivo GGUF.

El afinamiento supervise (SFT) se construyo con una mezcla de datasets turcos e ingleses: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, barandinho/turkish-reasoning-distilled-sft e ituperceptron/turkish-math-186k, junto a allenai/tulu-3-sft-mixture y HuggingFaceTB/smoltalk2. No se indica si hubo RLHF o DPO, ni el numero total de tokens de entrenamiento.

La cuantizacion GGUF se realizo con imatrix en turco y se midio frente a BF16 (version v1.7): Q5_K_M registra -0,4 +-0,3 puntos de diferencia media, Q6_K -0,3 +-0,3 y Q8_0 +0,1 +-0,2. Los archivos compat usan llama-bpe para preservar sufijos turcos como "Ankara'da" (0,022 % de divergencias de tokenizacion en 357.000 caracteres de Wikipedia turca, frente al 0,88 % de llama-bpe plano). El modelo incorpora un modo de razonamiento activable con la orden /think, mediante etiquetas think.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles con formato ChatML.
- Instrucciones y chat generalista con datos SFT mixtos turcos e ingleses.
- Razonamiento opcional con etiquetas think, activado anadiendo /think al mensaje.
- Matematicas, incluyendo datos de ituperceptron/turkish-math-186k y buen comportamiento reportado en problemas de integrales en turco.
- Soporte de tool calling mediante la plantilla de chat integrada en los GGUF.
- Compatibilidad directa con Ollama, LM Studio, llama.cpp, Jan y KoboldCpp.
- Tokenizacion optimizada para turco con sufijos aglutinantes preservados.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con 8.192 tokens de contexto, adecuado para hilos de soporte con historial de ticket.
- Asistente local de programacion: el tool calling integrado permite invocar funciones desde Ollama o llama.cpp en flujos de escritorio.
- Tutoria matematica en turco: con /think y repeat_penalty=1.0, el autor reporta 16/16 aciertos en 16 problemas matematicos simples, util para contenido educativo local.
- Sohbet conversacional en portatiles: la cuantizacion IQ4_XS (~5 GB) permite ejecutar el modelo en GPU de 6 GB, por ejemplo para chatbots personales sin conexion.
- Generacion y resumen de documentos turcos: el tokenizador llama-bpe preservado reduce fragmentacion de sufijos, mejorando la coherencia en posposiciones y declinaciones.
- Integracion en LM Studio Hub via "lms get seafortune/bilge-9b-talimat": despliegue directo para prototipos de aplicaciones de escritorio en macOS o Windows.
- Razonamiento autoalojado en servidores pequeños: el modo /think con contextos de 4.096 tokens de salida permite pipelines de analisis con penalizacion de presencia de 0,5 para reducir bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta mediciones propias de degradacion por cuantizacion (delta medio de puntos frente a BF16) y pruebas internas, no estandarizadas: en 19 de diciembre de 2026, con repeat_penalty=1.1, el 41 % de respuestas a 13 integrales turcas entraron en bucle con LaTeX corrupto, frente al 3 % con 1.0; y en 16 preguntas matematicas con /think, 0 correctas con 1.1 frente a 15 con 1.0.

## Requisitos de hardware

- IQ4_XS (~5,00 GB) para GPU de 6 GB; Q4_K_M (~5,53 GB) para 8 GB; Q5_K_M (~6,44 GB, recomendada) y Q5_K_S (~6,29 GB) para 12 GB; Q6_K (~7,42 GB) y Q8_0 (~9,60 GB) para 16 GB o mas.
- Cabe en GPU de consumo desde 6 GB (IQ4_XS) y especialmente en tarjetas de 8 a 16 GB como RTX 4060/4070/4080/4090; no se especifican modelos concretos de GPU.
- Anadir aproximadamente 1,2 GB para contexto de 8.192 tokens.
- Despliegue en llama.cpp b13209+, Ollama 0.40.23+ y LM Studio motor 2.87.0+; ademas Jan y KoboldCpp (usar variantes compat).
- Latencia y throughput no disponibles.
- Ajuste recomendado: temperature=0.6, top_p=0.9, repeat_penalty=1.0, hasta 2.048 tokens nuevos (4.096 con /think); para /think largo, presence_penalty=0.5.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como alternativas de la misma categoria (modelos ~9B orientados a turco y GGUF local) se podrian considerar Qwen3-8B/9B original (mejor soporte ingles, turco inferior segun el autor por el tokenizador qwen2/qwen35 con 4,5 % de divergencias) o modelos Llama 3.x 8B comunitarios, pero no hay datos comparativos publicados en esta ficha.

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Bilge-9B-Talimat-GGUF | 9,03 B | 8.192 | tr, en | bilge-community-1.0 |
| Qwen3-8B (referencia) | No disponible | No disponible | Multilingue | No disponible |
| Llama 3.1 8B Instruct (referencia) | No disponible | No disponible | Multilingue | No disponible |

## Limitaciones y advertencias

- Sensibilidad alta a repeat_penalty: valores superiores a 1.0 producen bucles, LaTeX corrupto y errores en matematicas; fijar 1.0 y no usar DRY.
- Alucinacion: el propio autor advierte que si una respuesta entra en bucle o contiene errores, debe abrirse un chat nuevo para evitar imitacion en el historial.
- Compatibilidad de tokenizador: versiones antiguas de llama.cpp/Ollama/LM Studio no reconocen el pretokenizador "bilge"; usar las variantes compat.
- LM Studio Bionic aniade instrucciones de agente en ingles, degradando el chat plain; para sohbet clasico usar LM Studio clasico u Ollama.
- En archivos compat, la clave enable_thinking no esta disponible, por lo que LM Studio no activa el razonamiento automaticamente.
- Licencia bilge-community-1.0 con clausulas especificas no detalladas; revisar el archivo LICENSE antes de uso comercial.
- Contexto recomendado limitado a 8.192 tokens; no hay datos de rendimiento a contextos mayores.
- Soporte de idiomas limitado a turco e ingles; no se garantiza calidad en otras lenguas.

## Enlaces

- Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base en HF: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo Talimat (no cuantizado): https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Repositorio GitHub: https://github.com/Denizdius/bilge-9b-talimat
- LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Descarga LM Studio: https://lmstudio.ai/download
- Poster/banner: https://raw.githubusercontent.com/Denizdius/bilge-9b-talimat/main/assets/banner.png
