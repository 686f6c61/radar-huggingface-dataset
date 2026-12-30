# GCSA-AiLab/LFM3-1.7B-Uncensored

## Resumen

LFM3-1.7B-Uncensored es un derivado comunitario de LiquidAI/LFM3-1.7B, un modelo de lenguaje compacto de 1,73 mil millones de parametros desarrollado originalmente por Liquid AI para agentes locales y aplicaciones especializadas. GCSA-AiLab publica esta variante con modificaciones de tipo "abliterix" en las proyecciones de atencion, orientadas a reducir el comportamiento de rechazo (refusal) del modelo base.

El modelo conserva la arquitectura hibrida del original: 24 capas que combinan 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. El repositorio funciona como archivo publico que agrupa varias cuantizaciones (INT4, INT8, NVFP4, FP8 y BF16), lo que explica su tamano de 10,7 GB.

Es relevante para desarrolladores que trabajan en despliegue en el borde (edge deployment) con modelos de menos de 2.000 millones de parametros y que necesitan evaluar el impacto de tecnicas de "abliteration" sobre la seguridad y el comportamiento de rechazo, pero debe tratarse con cautela por la reduccion de sus salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (compartida entre entrada y salida) |
| Tipos de cuantizacion | INT4, INT8, NVFP4, FP8, BF16 (repositorios separados) |
| Idiomas soportados | zh, en (el modelo base declara 16 idiomas, incluidos ingles, chino y japones) |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | safetensors (BF16 / compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida no transformer pura: de sus 24 capas, 13 son convoluciones cortas con compuerta, 5 son capas de atencion de ventana deslizante y 6 son capas de atencion global. Esta combinacion busca reducir el coste computacional de la atencion a contexto completo manteniendo una ventana de 262.144 tokens. El entrenamiento del modelo original incluyo especializacion en uso de herramientas (tool use) y salida estructurada, de modo que el modelo puede extraer campos de conversaciones y generar argumentos que se ajustan a la definicion de una funcion.

Esta variante concreta es un fine-tune comunitario de LiquidAI/LFM3-1.7B con cambios de tipo "abliterix" aplicados a las proyecciones de atencion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Tampoco se detalla el procedimiento exacto de abliteration ni los hiperparametros empleados.

## Capacidades

- Generacion de texto conversacional en chino e ingles (el base declara 16 idiomas).
- Llamada a herramientas (tool calling) y generacion de argumentos conformes a una definicion de funcion.
- Salida estructurada (datos estructurados y objetos tipo JSON) para extraccion de campos.
- Razonamiento multi-paso orientado a agentes locales.
- Adecuado para despliegue en el borde por su tamano reducido (1,73B).
- Capacidad de ajuste fino (fine-tuning) sobre datos de dominio para terminologia y formatos especificos.
- Comportamiento de rechazo reducido respecto al modelo base, lo que amplia el rango de respuestas generadas.

## Casos de uso

- Agentes locales de escritorio: el modelo puede ejecutarse en un portatil o mini-PC y gestionar tareas de extraccion y llamada a funciones gracias a su tamano de 1,73B y su entrenamiento en tool use.
- Extraccion de campos de conversaciones: su especializacion en salida estructurada permite convertir dialogos en registros con campos definidos, integrable en pipelines de datos.
- Automatizacion de atencion al cliente en chino e ingles: con una ventana de 262.144 tokens puede mantener conversaciones multi-turno extensas, aunque la reduccion de salvaguardas exige revision humana.
- Generacion de argumentos para APIs: puede construir las llamadas con parametros que coincidan con el esquema de una funcion, util en orquestadores de herramientas.
- Prototipado de investigacion sobre seguridad: permite estudiar el efecto de la abliteration sobre la tasa de rechazo y la calidad de las respuestas en entornos controlados.
- Despliegue en el borde con cuantizacion: las variantes INT4 e INT8 permiten inferencia en GPU de consumo y en dispositivos con memoria limitada.
- Evaluacion comparativa de cuantizaciones: el archivo publica varias precisiones para medir el impacto en calidad y latencia de INT4, INT8, NVFP4 y FP8 frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,5 GB solo para pesos (1,73B x 2 bytes), mas el estado de la clave/valor (KV cache); con INT8 alrededor de 1,8 GB y con INT4 cerca de 1 GB.
- La ventana de 262.144 tokens implica un consumo de KV cache muy elevado si se usan contextos largos; el requisito real depende de la longitud de contexto y del runtime.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para BF16 y contextos largos; en consumer GPU de 8-12 GB caben las variantes cuantizadas con contextos moderados.
- Cabe en GPU de consumo en INT4/INT8; en BF16 puede caber en GPU con 8 GB o mas para contextos cortos.
- Opciones de despliegue: transformers (biblioteca declarada), compatible con endpoints; no se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored | 1,73B | 262.144 | LFM Open License v1.0 | Derivado comunitario con abliteration; zh/en |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 | LFM Open License v1.0 | Modelo base con salvaguardas intactas |
| Modelos de 1-2B tipo Qwen / Llama (no disponible en la busqueda) | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La seguridad y el filtrado de contenido se han reducido de forma significativa; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias publicas, usuarios menores de edad ni aplicaciones que exijan alta seguridad.
- Riesgo elevado de alucinacion, acentuado por la menor tendencia a rechazar peticiones; es necesario revisar las salidas.
- Los idiomas soportados de forma declarada son chino e ingles; el rendimiento en otros idiomas del base no esta verificado.
- La licencia LFM Open License v1.0 impone condiciones que deben revisarse antes de cualquier uso comercial; la model card recomienda uso en investigacion y entornos controlados.
- El propietario del repositorio declara que no ofrece garantias de seguridad por defecto ni responsabilidad sobre las consecuencias del uso.
- El repositorio es un archivo de 10,7 GB con multiples cuantizaciones; conviene descargar solo la variante necesaria.
- Antes de usar en produccion se debe validar el formato exacto de salida y la tasa de rechazo en la tarea concreta.

## Enlaces

- [Hugging Face del modelo](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored)
- [Modelo base LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [Configuracion oficial del base](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json)
- [Variantes de cuantizacion: INT4](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4)
- [INT8](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8)
- [NVFP4](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4)
- [FP8](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-FP8)
- [BF16](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16)
- [Licencia LFM Open License v1.0](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/LICENSE)
- [Documentacion tecnica en ingles](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md)
- [Documentacion general en ingles](https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/en.md)
