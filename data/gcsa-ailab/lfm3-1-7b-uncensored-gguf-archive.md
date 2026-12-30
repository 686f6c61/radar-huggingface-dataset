# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive

## Resumen

LFM3-1.7B-Uncensored-GGUF-Archive es un archivo publico de cuantizaciones GGUF de una derivacion comunitaria del modelo LiquidAI/LFM3-1.7B, publicado por GCSA-AiLab. El modelo original es un modelo de texto compacto de Liquid AI (1,73B de parametros en 24 capas) disenado para agentes locales y aplicaciones especializadas. La derivacion aplica cambios de tipo Abliterix en las proyecciones de atencion para reducir el comportamiento de rechazo ("abliterated" o "uncensored"), lo que afecta al comportamiento de negacion y a las salvaguardas del modelo.

El repositorio es un archivo que agrupa cinco variantes de cuantizacion (Q4_K_M, Q6_K, Q8_0, F16 y BF16) en formato GGUF, con tamanos que van de 1,024 GiB a 3,229 GiB, pensadas para despliegue en el borde ("edge-deployment"). Su relevancia actual radica en que permite ejecutar localmente un modelo con ventana de contexto nominal de 262.144 tokens y soporte de tool calling en hardware de consumo, aunque el autor advierte explicitamente de que no es apto para produccion ni para aplicaciones publicas sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1,73B (segun especificaciones del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida (especificacion del modelo base) |
| Tipos de cuantizacion | GGUF: Q4_K_M (1,024 GiB), Q6_K (1,330 GiB), Q8_0 (1,719 GiB), F16 (3,229 GiB), BF16 (3,229 GiB) |
| Idiomas soportados | El modelo base soporta 16 idiomas; la model card declara zh y en para esta derivacion |
| Licencia | lfm-open-license-v1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido que combina 13 capas de convolucion corta con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, distribuidas en 24 capas y 1,73B de parametros. Esta combinacion busca reducir el coste computacional de la atencion completa manteniendo el modelado de contexto largo, con una ventana anunciada de 262.144 tokens.

Esta derivacion concreta es una modificacion comunitaria de GCSA-AiLab sobre LiquidAI/LFM3-1.7B: segun la model card, aplica cambios Abliterix a las proyecciones de atencion para reducir el filtrado de seguridad y el comportamiento de rechazo. No se proporciona informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, ni uso de RLHF/DPO), ni sobre el procedimiento exacto de Abliterix mas alla de la mencion a las proyecciones de atencion.

## Capacidades

- Generacion de texto conversacional y no conversacional en ingles y chino (16 idiomas segun el modelo base).
- Soporte de tool calling y function calling: segun la model card del modelo base, esta entrenado para extraer campos de conversaciones y generar argumentos que coinciden con la definicion de una funcion.
- Generacion de salida estructurada (structured output).
- Adecuado para agentes locales y aplicaciones especializadas, con fine-tuning sobre datos de dominio para terminologia y formatos concretos.
- Razonamiento multi-paso y flujos de agente segun la orientacion del modelo base.
- Ventana de contexto nominal de 262.144 tokens (sujeta a memoria disponible en tiempo de ejecucion).
- Comportamiento de rechazo reducido por los cambios Abliterix (esto es una caracteristica de la derivacion, no del original).

## Casos de uso

- Investigacion sobre comportamiento de modelos sin filtrado: util para estudiar diferencias de negacion y alineacion comparando esta derivacion con el LFM3-1.7B original en un entorno controlado.
- Prototipado de agentes locales en GPU de consumo: con la cuantizacion Q4_K_M (1,024 GiB) se puede levantar un servidor de inferencia con llama.cpp u Ollama para probar tool calling y salidas estructuradas sin infraestructura en la nube.
- Evaluacion de extraccion de campos en conversaciones: el entrenamiento del modelo base para extraer campos y generar argumentos de funcion permite probar pipelines de parsing en ingles y chino.
- Experimentos de generacion estructurada en edge: para entornos con memoria limitada, las variantes Q4_K_M y Q6_K permiten ejecutar generacion de JSON o llamadas a funciones en dispositivos embebidos o portatiles.
- Redaccion y analisis de texto sin restricciones tematicas en entornos internos de investigacion, siempre con revision manual del contenido generado.
- Benchmarking de cuantizaciones: el repositorio reune cinco niveles de cuantizacion del mismo modelo, lo que facilita estudios comparativos de calidad y velocidad en funcion de la cuantizacion.
- Generacion de codigo asistida en produccion no publica (por ejemplo, una CLI interna) aprovechando su formato GGUF ligero, aunque con revision obligatoria y sin garantias de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,3 GB con Q4_K_M/Q6_K, 1,7 GB con Q8_0 y 3,2 GB con F16/BF16 (sin contar el overhead del runtime ni la KV cache; la ventana de 262K multiplica la memoria necesaria).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) y RTX 4090 (24 GB) con cualquiera de las cuantizaciones; en GPUs con 4-6 GB es recomendable Q4_K_M y contextos reducidos.
- GPU recomendadas: RTX 3060/4060/4090 para uso local; A100/H100 solo si se necesita un contexto cercano a 256K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF nativo) y, con los pesos sin cuantizar del modelo base, vLLM o TGI. El repo esta marcado como endpoints_compatible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Archive (esta ficha) | 1,73B | 262.144 tokens (base) | lfm-open-license-v1.0 | GGUF en HF | sin benchmarks publicados |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Pesos originales en HF | sin datos en la informacion disponible |
| Alternativas de tamano similar (Qwen2.5-1.5B, Llama-3.2-1B) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la model card advierte de que los cambios Abliterix reducen significativamente el filtrado, con riesgo de generar contenido sensible, controvertido o inapropiado.
- No apto para publico general ni para aplicaciones publicas o de alta seguridad, segun el propio autor.
- Riesgo de alucinacion: inherente a modelos de 1,73B; no hay datos de evaluacion publicados.
- Restricciones de licencia: lfm-open-license-v1.0 (license: other); revisar el archivo LICENSE antes de cualquier uso comercial, ya que la derivacion no aclara si los terminos cubren modificaciones Abliterix.
- Contexto: los 262.144 tokens dependen del runtime y de la memoria; con cuantizaciones Q4_K_M el contexto util sera mucho menor en GPUs de consumo.
- Idiomas: aunque el modelo base cubre 16 idiomas, esta derivacion declara solo zh y en; el espanol no figura entre los idiomas soportados.
- Descargas y respaldo: el repositorio tiene 1.498 descargas y 0 likes, es un archivo gestionado por un tercero y no cuenta con soporte oficial de Liquid AI.
- Responsabilidad: el autor declara no asumir responsabilidad por las consecuencias del uso; se recomienda uso experimental o en entornos controlados con monitorizacion y revision manual.

## Enlaces

- [Hugging Face: GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive)
- [Modelo base: LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [Configuracion oficial del modelo base](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json)
- Variantes individuales: [Q4_K_M](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M), [Q6_K](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K), [Q8_0](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0), [F16](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16), [BF16](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16)
- [Archivos del repositorio](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/main)
- [Licencia LFM Open License v1.0](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/LICENSE)
- Documentacion: [English](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/en.md), [简体中文](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/README_zh-CN.md), [繁體中文](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/README_zh-Hant.md), [日本語](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/ja.md), [한국어](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/ko.md), [Français](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/fr.md), [Português](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/pt.md)
- Notas tecnicas: [English](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/technical-en.md), [简体中文](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/technical-zh-CN.md)
