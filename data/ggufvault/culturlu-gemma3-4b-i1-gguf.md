# ggufvault/CulTURLU-Gemma3-4B-i1-GGUF

## Resumen

CulTURLU-Gemma3-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo CulTURLU-Gemma3-4B, un ajuste fino de google/gemma-3-4b-it orientado a cultura turca y al idioma turco. La cuantizacion la publica el usuario ggufvault (edicion i1-GGUF, con calibracion iMatrix) y esta pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base es un transformer multimodal de la familia Gemma 3 con 4.300 millones de parametros (3.880.263.168 segun metadatos del Hub), arquitectura Gemma3ForConditionalGeneration y plantilla de chat Gemma. Soporta dos idiomas declarados (turco e ingles) y se distribuye bajo licencia gemma. Esta cuantizacion concreta ofrece perfiles compactos no lineales IQ4_NL e IQ4_XS con proteccion de tensores de embedding y salida en Q8_0.

Su relevancia practica radica en que permite ejecutar un modelo afinado para contenido cultural turco en GPU de consumo, con un fichero recomendado de 2,49 GB (IQ4_XS) y una calibracion estratificada que mezcla chat multiturno, tool calling, razonamiento matematico y codigo. La republicacion acumula 1.020 descargas y data del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4,30B (3.880.263.168 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (iMatrix / i1-GGUF); Q8_0 en tensores de embedding y salida |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (biblioteca declarada: transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es CulTURLU-Gemma3-4B, un ajuste fino de google/gemma-3-4b-it con arquitectura Gemma3ForConditionalGeneration. La model card del repositorio cuantizado no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. El tag image-text-to-text y la presencia de marcadores de imagen en la plantilla Jinja indican que el modelo hereda la capacidad multimodal del Gemma 3 original, con soporte de elementos de tipo imagen en los mensajes.

La aportacion tecnica de este repositorio es la cuantizacion: perfiles IQ no lineales compactos generados con llama.cpp e iMatrix, con proteccion de tensores criticos (perfil sota_protect). El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y cadena de pensamiento) y se compone de calibration_datav5.txt de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat Gemma va embebida en el fichero con soporte para --jinja, y los valores por defecto de muestreo declarados son top_p=0,95 y top_k=64, con token de parada end_of_turn.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat Gemma.
- Conocimiento y ajuste especificos de cultura turca, con mejoras medidas en benchmarks culturales turcos.
- Soporte bilingue turco-ingles declarado en las etiquetas del modelo.
- Capacidad multimodal heredada de Gemma 3 (entrada de imagenes segun el tag image-text-to-text y los marcadores de imagen de la plantilla).
- Razonamiento y matematicas basicas (la calibracion incluye GSM8K y conjuntos de cadena de pensamiento).
- Generacion y asistencia de codigo (la calibracion incluye python_code_instructions_18k_alpaca).
- Tool calling y function calling incluidos en el perfil de calibracion, aunque la model card no detalla el formato exacto de herramientas.
- Despliegue compatible con endpoints (tag endpoints_compatible) y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente en turco: conversacion multiturno con plantilla Gemma y modelo afinado para turco, adecuado para agentes de soporte que necesitan calidad linguistica en turco sin infraestructura grande.
- Asistente cultural y educativo: el ajuste mejora CulTURLU-Bench de 0,528 a 0,653 sobre gemma-3-4b-it, lo que lo hace util para responder preguntas sobre historia, tradiciones y contenido cultural turco.
- Ejecucion local en portatiles con GPU de consumo: el fichero IQ4_XS de 2,49 GB cabe en GPUs de 8 GB o menos y permite prototipado offline con Ollama o LM Studio.
- Integracion en aplicaciones conversacionales ligeras: el repo declara endpoints_compatible, por lo que puede servirse en pipelines con interfaz de API compatible sin gran coste de inferencia.
- Generacion asistida de codigo en turco e ingles: la calibracion incluye codigo Python y GSM8K, util para asistentes de programacion bilingues en prototipos.
- Analisis de imagenes con texto (turco o ingles): la plantilla admite elementos de tipo imagen, lo que permite describir o resumir imagenes en un contexto conversacional ligero (funcionalidad heredada de Gemma 3).
- Evaluacion academica de modelos culturalmente adaptados: util como linea base cuantizada para comparar el efecto de la cuantizacion IQ4 sobre el rendimiento en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de la cuantizacion en si. La model card del repositorio copia las cifras del modelo base previas a la cuantizacion:

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,528 | 0,653 |
| TurkishMMLU (5-shot) | 0,432 | 0,446 |
| MMLU-TR (4-shot) | 0,475 | 0,482 |
| Seguimiento de instrucciones (items superados / 60) | 55 | 58 |
| GSM8K (5-shot) | 0,759 | 0,750 |
| GSM8K-TR (5-shot) | 0,510 | 0,498 |
| ARC-Challenge (25-shot) | 0,608 | 0,590 |
| ARC-TR (25-shot) | 0,494 | 0,468 |
| HellaSwag (10-shot) | 0,756 | 0,764 |
| HellaSwag-TR (10-shot) | 0,492 | 0,520 |

## Requisitos de hardware

- VRAM estimada: el fichero IQ4_XS ocupa 2,49 GB en disco; la model card indica requisitos minimos de RAM/VRAM por cuantizacion (el valor concreto de IQ4_NL aparece truncado en la informacion disponible).
- El repo total ocupa 5,1 GB, por lo que conviene reservar ese espacio en disco si se descargan todos los perfiles.
- GPU de consumo: IQ4_XS (2,49 GB) cabe en GPUs con 4-6 GB o mas; IQ4_NL es ligeramente mayor pero tambien apto para GPUs de gama media tipo RTX 3060 o superiores.
- GPUs de datacenter (A100, H100) no son necesarias para un modelo de 4,3B cuantizado a 4 bits; serian sobredimensionadas salvo por volumen de concurrencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos declarados en la pantalla del repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-4B-i1-GGUF | 4,30B | No disponible | CulTURLU-Bench 0,653, TurkishMMLU 0,446 (sobre modelo base) | gemma | GGUF en este repo |
| gemma-3-4b-it | 4,30B | No disponible | CulTURLU-Bench 0,528, TurkishMMLU 0,432 | gemma | Hugging Face (Google) |
| CulTURLU-Gemma3-4B-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | 4,30B | No disponible | No disponible | gemma | Repo hermano de ggufvault |

La comparativa con otros modelos de 4B ajenos a la familia Gemma no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino prioriza turco; en ingles hay pequenas bajadas en GSM8K (0,759 a 0,750), ARC-Challenge (0,608 a 0,590) y ARC-TR (0,494 a 0,468) respecto a gemma-3-4b-it.
- Las cuantizaciones IQ4 perfilan a ~4 bits; puede haber perdida de precision adicional no medida en benchmarks gramaticales o de codigo.
- La longitud de contexto no esta declarada en la informacion disponible; no debe asumirse la del Gemma 3 original sin verificar la model card del modelo base.
- Riesgo de alucinacion propio de un modelo de 4,3B, especialmente en conocimientos culturales o factuales fuera del dominio de ajuste.
- Licencia gemma: existen terminos de uso de Google asociados; revisar las condiciones para uso comercial en produccion.
- La calibracion incluye datos de tool calling, pero el formato de herramientas no esta documentado en el README; habria que validarlo antes de produccion.
- No se han publicado metricas de latencia ni de calidad tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-i1-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Modelo upstream: https://huggingface.co/google/gemma-3-4b-it
- Repo hermano GGUF K-Quants: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS recomendado: https://huggingface.co/ggufvault/CulTURLU-Gemma3-4B-i1-GGUF/resolve/main/CulTURLU-Gemma3-4B.i1-IQ4_XS.gguf
