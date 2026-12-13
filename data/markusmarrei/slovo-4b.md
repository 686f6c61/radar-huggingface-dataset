# MarkusMarrei/slovo-4b

## Resumen

Slovo-4B (del ruso «Слово», "la palabra") es un modelo de lenguaje multilingüe desarrollado por MarkusMarrei y publicado en Hugging Face. Se trata de un ajuste fino del modelo Qwen3-4B de Alibaba orientado a preservar y revitalizar 46 lenguas indígenas, regionales y minoritarias de la Federación Rusa (Cáucaso, Volga-Ural, Siberia y Extremo Norte), junto con lenguas eslavas y anclas globales como inglés, chino y árabe.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales, y aplica un ajuste fino con LoRA (rango 16, alpha 32) sobre las siete capas de proyección lineal, fusionado posteriormente en pesos FP16 completos. El entrenamiento se realizó sobre `slovo-dataset-v3`, un corpus curado de 36.000 pares de instrucción-respuesta centrado en folclore auténtico, diálogos idiomáticos y narrativas etnográficas, evitando deliberadamente el sesgo de "Wikipedia" que afecta a muchos modelos multilingües.

Su relevancia actual radica en la escasez de modelos abiertos que cubran lenguas de bajos recursos con morfología aglutinante compleja, y en su disponibilidad en cuantizaciones GGUF que permiten inferencia en hardware de consumo. La licencia Apache 2.0 facilita su adopción tanto en investigación como en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (safetensors), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | 46 variedades linguisticas (turkicas, caucasicas, uralicas, mongolicas, tunguses, paleosiberianas) mas anclas eslavas y globales (ru, en, be, uk, pl, sr, bg, zh, ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), GGUF, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

Slovo-4B es un transformer denso construido sobre Qwen3-4B. El ajuste fino empleó LoRA con rango 16 y alpha 32 aplicado a las siete capas de proyección lineal (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que supone 33,03 millones de parámetros entrenables. A diferencia de los ajustes que solo tocan las cabezas de atención, esta cobertura completa preserva el razonamiento semántico profundo de Qwen3 mientras remodela las representaciones intermedias para acomodar la morfología aglutinante de las lenguas objetivo. Los pesos LoRA se fusionaron en el modelo base en FP16.

El entrenamiento se extendió durante 2.125 pasos con programación de tasa de aprendizaje coseno y calentamiento lineal, con una pérdida que descendió de 5,50 a 0,0446. El corpus `slovo-dataset-v3` contiene 36.000 pares de instrucción-respuesta con folclore genuino, diálogos idiomáticos, narrativas etnográficas y pares de frases verificadas gramaticalmente. No se menciona en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en 46 lenguas minoritarias y en las lenguas ancla.
- Producción de contenido cultural: folclore, refranes, narrativas etnográficas y descripciones de patrimonio.
- Traducción y pares de frases entre lenguas minoritarias y ruso, inglés y otras anclas.
- Razonamiento y conocimiento general heredados de Qwen3-4B.
- Capacidades multilingües amplias, con especial énfasis en lenguas túrquicas, caucásicas, urálicas, mongólicas y paleosiberianas.
- Soporte de etiquetas think heredado de la familia Qwen3 (modo de razonamiento).
- No se documenta soporte explícito de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Preservación de patrimonio cultural: generación de material didáctico y divulgativo sobre folclore, tradiciones y etnografía de pueblos indígenas, aprovechando el corpus auténtico con el que fue entrenado y evitando el estilo enciclopédico repetitivo.
- Traducción asistida de lenguas minoritarias: conversión de textos entre ruso y lenguas como tártaro, checheno o yakuto, útil en administraciones y ONG que trabajan con comunidades lingüísticas.
- Educación y revitalización lingüística: creación de ejercicios, diálogos y ejemplos gramaticales para profesores de lenguas en peligro de desaparición, con pares de frases verificadas.
- Atención al ciudadano multilingüe: despliegue de asistentes conversacionales en servicios públicos de regiones con población que habla lenguas regionales, gracias a la cobertura de 46 variedades.
- Investigación en lingüística computacional: estudio del comportamiento de modelos densos de 4B parámetros sobre morfología aglutinante y lenguas de bajos recursos, con pesos abiertos y adaptador LoRA disponible.
- Despliegue en entornos con hardware limitado: inferencia local en portátiles con gráficos integrados mediante GGUF Q4_K_M, con un requisito inferior a 3 GB de RAM y velocidades de 18-19 tokens por segundo.
- Documentación y archivo comunitario: generación de resúmenes y transcripciones asistidas de materiales orales en lenguas paleosiberianas y tunguses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB (pesos de 7,50 GB más overhead).
- VRAM estimada para GGUF Q8_0: alrededor de 4 GB (pesos de 3,99 GB).
- VRAM estimada para GGUF Q4_K_M: alrededor de 2,5 GB (pesos de 2,33 GB).
- GPU recomendadas para FP16: A100, H100, L40S o RTX 4090 (24 GB) para servicio concurrente; RTX 3090/4080 para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en FP16; en GPUs de 6-8 GB mediante GGUF Q4_K_M o Q8_0.
- El autor indica que la cuantización de 4 bits funciona en portátiles con gráficos integrados AMD/Intel con menos de 3 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan (para GGUF); vLLM o TGI para FP16 en servidor; transformers con PEFT para el adaptador LoRA.
- Throughput reportado por el autor en hardware de consumo con GGUF: 18-19 tokens por segundo.
- Latencia en servidor: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Slovo-4B | 4,02B | no disponible | 46 minoritarias + anclas | Apache 2.0 | Ajuste LoRA de Qwen3-4B sobre corpus cultural |
| Qwen3-4B | 4,02B | no disponible | Multilingue general | Apache 2.0 | Modelo base; cobertura limitada de lenguas minoritarias |
| Modelos multilingues de 7B (p. ej. familia Bloomz) | 7B | no disponible | Decenas | Variable | Mayor tamano, menor especializacion en lenguas de Rusia |

La comparación directa con alternativas especializadas en lenguas indígenas de la Federación Rusa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en lenguas de muy bajos recursos, donde el corpus de 36.000 pares puede ser insuficiente para una cobertura uniforme entre las 46 variedades.
- La calidad puede variar notablemente entre lenguas: las túrquicas y caucásicas con más hablantes probablemente estén mejor representadas que las paleosiberianas.
- El ajuste fino con LoRA puede degradar ligeramente capacidades generales de Qwen3-4B en tareas ajenas al dominio cultural.
- No se documenta la longitud de contexto efectiva tras el ajuste; conviene verificar antes de usos con ventanas largas.
- Sesgos potenciales derivados del corpus, centrado en folclore y etnografía, que puede sobrerrepresentar registros tradicionales frente a lenguaje técnico o contemporáneo.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3-4B.
- No hay evidencia publicada de evaluaciones independientes ni benchmarks estandarizados; el rendimiento reportado por el autor se limita a la pérdida de entrenamiento y velocidad de inferencia.
- El modelo está orientado a texto; no cubre visión, audio ni tool calling de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarkusMarrei/slovo-4b
- Versión GGUF: https://huggingface.co/MarkusMarrei/slovo-4b-GGUF
- Adaptador LoRA: https://huggingface.co/MarkusMarrei/slovo-4b-lora
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
