# AryanM121/kyc-name-match-judge-qwen3.5-4b-v4

## Resumen

KYC Name-Mismatch Judge v4 es un adaptador LoRA publicado por AryanM121 sobre el modelo base Qwen/Qwen3.5-4B, entrenado para decidir si dos nombres en un proceso de KYC indio corresponden a la misma persona, requieren prueba adicional o son diferentes. El modelo devuelve una respuesta estructurada en JSON con los campos `decision` (SAME, NEEDS_PROOF o DIFFERENT) y `reason`, lo que facilita su integracion en pipelines automatizados de verificacion de identidad.

La relevancia del modelo radica en el problema concreto que aborda: la comparacion de nombres entre distintos sistemas de escritura (latin, devanagari y otras escrituras indias), donde las transliteraciones, las variantes ortograficas y el ruido de OCR complican la decision. El adaptador se entrena sobre un dataset sintetico de 10.886 pares de nombres en seis escrituras y se evalua en un conjunto OOD de 150 pares nuevos, donde alcanza un macro-F1 de 78,6 y una tasa de falsos positivos del 27,0 por ciento.

El adaptador tiene un tamano de repositorio de 0,2 GB, emplea LoRA con rango 32, alpha 64 y dropout 0,05, y se distribuye bajo licencia Apache 2.0. Esta disenado para cargarse con `AutoModelForImageTextToText` y `PeftModel`, ya que `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (modelo base de 4B; adaptador LoRA r32 / alpha 64 / dropout 0,05) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, hi, mr, ta, te, bn, gu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32, alpha 64 y dropout 0,05 montado sobre el modelo base Qwen/Qwen3.5-4B, con 128 capas LoRA segun la comprobacion incluida en la model card. El entrenamiento se realizo con AutoScientist de Adaption (run `2833ceab-b9a5-4294-91e4-3fb8c5486052`), en 3 iteraciones, con una mejor tasa de victoria de 0,656, durante 3 epocas. El dataset de entrenamiento es `AryanM121/indian-kyc-name-pairs-v4`, con 10.886 filas distribuidas en seis escrituras. La version anterior (v3) sigue publicada en `AryanM121/kyc-name-match-judge-qwen3.5-4b`.

La innovacion principal es la tarea especifica de comparacion de nombres cross-script para KYC en India, con salida estructurada en JSON y tres clases de decision. El dataset es sintetico y construido mediante reglas, lo que condiciona la distribucion de los pares y las variantes ortograficas cubiertas.

## Capacidades

- Generacion de texto conversacional orientada a la tarea de comparacion de nombres.
- Clasificacion de pares de nombres en tres categorias: SAME, NEEDS_PROOF y DIFFERENT.
- Salida estructurada en JSON con campos `decision` y `reason`.
- Comparacion cross-script entre latin, devanagari y otras escrituras indias.
- Cobertura multilingue en ingles, hindi, marati, tamil, telugu, bengali y guyarati.
- Razonamiento breve en el campo `reason` para justificar la decision.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de identidad en onboarding bancario: el modelo compara el nombre del documento de identidad con el nombre declarado por el cliente y devuelve SAME, NEEDS_PROOF o DIFFERENT, permitiendo enrutar automaticamente los casos dudosos a revision humana.
- Procesamiento de formularios KYC con nombres en distintas escrituras: pares como un nombre en latin y su equivalente en devanagari se evaluan directamente, reduciendo la necesidad de transliteracion manual.
- Revision de expedientes de cumplimiento normativo: el campo `reason` aporta una justificacion breve que puede registrarse en el expediente de auditoria junto con la decision.
- Deteccion de fraude por suplantacion: pares con diferencias de una letra (Tejas/Tejal, Pranav/Pranay) se marcan como NEEDS_PROOF en lugar de aceptarse automaticamente, lo que ayuda a frenar suplantaciones sutiles.
- Automatizacion de colas de revision manual: el modelo prioriza los casos NEEDS_PROOF y DIFFERENT para que los analistas se concentren en los pares de mayor riesgo.
- Integracion en pipelines de OCR y extraccion documental: tras extraer el nombre de un documento, el adaptador compara el texto OCR con el nombre registrado y tolera cierto ruido de OCR en los pares.
- Clasificacion masiva de pares en procesos de deduplicacion de clientes: permite procesar lotes de pares de nombres en seis escrituras con una unica llamada por par.

## Benchmarks y rendimiento

| Conjunto de prueba | v3 macro-F1 / falsos positivos % | v4 macro-F1 / falsos positivos % |
|---|---|---|
| OOD India (150 pares, nuevos) | 69,7 / 28,0 | 78,6 / 27,0 |

Las puntuaciones en test_v1, test_v2 y cross-script estan pendientes de publicacion segun la model card; se obtendran desde el notebook de Kaggle T4 enlazado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo base es de 4B parametros y el adaptador ocupa 0,2 GB, por lo que la inferencia en fp16 requiere aproximadamente 8-10 GB de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor menciona un notebook de Kaggle con GPU T4 para verificacion.
- Cabe en GPU de consumo: no confirmado; el modelo base de 4B en fp16 es compatible con GPUs de 16 GB o superiores, pero no hay dato oficial.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForImageTextToText` y `PeftModel`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KYC Name-Mismatch Judge v4 (este) | Base 4B + LoRA r32 | No disponible | Macro-F1 78,6 en OOD India | Apache 2.0 | Hugging Face |
| KYC Name-Mismatch Judge v3 | Base 4B + LoRA | No disponible | Macro-F1 69,7 en OOD India | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No aplica a la tarea | No disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros modelos comparables especializados en comparacion de nombres KYC cross-script en la informacion proporcionada.

## Limitaciones y advertencias

- Los pares con nombres de una sola letra de diferencia (Tejas/Tejal, Pranav/Pranay) y algunos pares con ruido de OCR se siguen aceptando como variantes ortograficas; se recomienda mantener revision humana para las decisiones SAME en nombres casi identicos.
- El dataset de entrenamiento es sintetico y construido mediante reglas, lo que puede no reflejar la distribucion real de nombres y errores en produccion.
- Tasa de falsos positivos del 27,0 por ciento en el conjunto OOD India, lo que implica un riesgo relevante de aceptar pares que no corresponden a la misma persona.
- La carga con `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA; es obligatorio usar `AutoModelForImageTextToText` con `PeftModel`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos especificos ni cobertura de escrituras fuera de las siete lenguas listadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v4
- Version anterior (v3): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Notebook de verificacion en Kaggle: https://www.kaggle.com/code/aryanmashalkar/kyc-name-match-judge-v4-verify
- Codigo y constructor de datos: https://github.com/AryanMashalkar/kyc-name-match-judge
