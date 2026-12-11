# defiaudit/meddroid-v9-format-finetune-GGUF

## Resumen

MedDroid-v9 Format Fine-Tune es un ajuste fino del modelo medico MedGemma 4B instruction-tuned de Google, desarrollado por DefiAudit para el hackathon MedDroid-v9 en Kaggle. El modelo resuelve un problema muy concreto: la "segunda opinion" medica estructurada. Dado un informe de caso clinico, genera un JSON estricto con un diagnostico diferencial ordenado, codigos ICD-10, hechos a favor y en contra de cada posibilidad, banderas rojas, una comprobacion de anclaje diagnostico, preguntas no formuladas y las pruebas siguientes mas economicas.

El objetivo declarado del ajuste no es mejorar la precision diagnostica, sino la conformidad de formato. El modelo publicado originalmente fallaba a menudo la validacion de esquema de la tarea (campos ausentes, pocas entradas en el diferencial, codigos ICD-10 invalidos). Este ajuste se centra en ese modo de fallo concreto, partiendo del adaptador LoRA publicado (CryptoGod97/meddroid-v9-lora) y continuando su entrenamiento.

Tecnicamente es un transformer denso de aproximadamente 3.880 millones de parametros, derivado de MedGemma 4B, cuantizado a Q4_K_M para llama.cpp y Ollama (un unico archivo GGUF de 2,5 GB). Es un ajuste solo de lenguaje: no incluye proyector de vision ni entrena la torre visual del modelo base. Se trata de un artefacto de investigacion a escala piloto, con 60 pares de entrenamiento sinteticos y sin revision por parte de profesionales medicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de MedGemma 4B instruction-tuned, google/medgemma-4b-it) |
| Parametros totales | 3.880.263.168 (~3,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles |
| Licencia | other (hai-def, Google Health AI Developer Foundations) |
| Formato de pesos | GGUF (medgemma-4b-it.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma 4B instruction-tuned, un transformer denso de unos 3,88 mil millones de parametros, a traves del espejo de 16 bits de Unsloth para la fusion. Sobre el se aplica un LoRA de rango r=8, alpha=16, en todas las capas lineales, que continua (no reinicia) el adaptador publicado CryptoGod97/meddroid-v9-lora. El resultado se fusiona y se cuantiza a Q4_K_M. La torre de vision del modelo base no se entrena y no se incluye proyector mmproj: es un ajuste exclusivamente de lenguaje.

Los datos de entrenamiento son sinteticos, generados por muestreo por rechazo (autodestilacion). Las casos fuente son el split de entrenamiento de MedCaseReasoning; el propio MedDroid-v9 publicado genera las salidas mediante decodificacion restringida por gramatica GBNF derivada del esquema JSON de la tarea, garantizando JSON estructuralmente valido con 3 a 5 entradas de diferencial, codigos ICD-10 bien formados, al menos 3 preguntas y al menos 4 pruebas. Solo se conservan los pares que pasan el validador de formato con cero problemas, contienen el campo de anclaje y clasifican el diagnostico final conocido en primera posicion. El conjunto final son 60 pares supervisados (30 de diferencial y 30 de preguntas/pruebas, sobre 30 casos), dos epocas, tasa de aprendizaje 5e-5 y longitud maxima de 4096 tokens: 16 pasos de optimizador, una ejecucion piloto, no de produccion. Los pares se verificaron programaticamente (validacion de esquema, comprobacion de ranking, solapamiento con el conjunto puntuado igual a cero), pero ningun profesional medico reviso los datos ni el modelo.

## Capacidades

- Generacion de JSON estricto para la tarea de "segunda opinion": diagnostico diferencial ordenado con codigos ICD-10, hechos a favor y en contra, banderas rojas (incluidas medicinas a suspender y pruebas a evitar), comprobacion de anclaje, preguntas clave no formuladas y pruebas siguientes mas economicas.
- Razonamiento clinico estructurado sobre informes de caso en texto.
- Cumplimiento de esquema reforzado mediante el ajuste (el objetivo principal del entrenamiento).
- Generacion de texto conversacional basica heredada de MedGemma 4B instruction-tuned.
- No soporta vision: sin proyector mmproj ni entrenamiento de la torre visual.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- Multilingue: solo ingles.

## Casos de uso

- Segunda opinion estructurada en investigacion clinica: dado un informe de caso, el modelo produce un JSON con diferencial ordenado y codigos ICD-10 que puede integrarse en un pipeline de evaluacion automatica o en un panel de revision. Es su proposito disenado y donde rinde mejor.
- Prototipado de asistentes de apoyo a la decision: sirve como componente de generacion de candidatos diagnosticos en un sistema mayor, siempre con un medico como decisor final, gracias a su salida estructurada y validable por esquema.
- Investigacion sobre conformidad de formato: util como caso de estudio reproducible de ajuste fino orientado a validacion de esquema en dominios medicos, con procedimiento y datos documentados para auditar.
- Despliegue local en entornos con recursos limitados: al ser un GGUF Q4_K_M de 2,5 GB, cabe en GPU de consumo y permite experimentar con llama.cpp u Ollama sin infraestructura dedicada.
- Generacion de preguntas clinicas y pruebas sugeridas: el modelo esta entrenado para emitir al menos 3 preguntas no formuladas y al menos 4 pruebas siguientes, lo que puede alimentar checklists de revision de casos.
- Docencia y evaluacion de razonamiento clinico: como generador de borradores de diferencial para comparar con la respuesta de referencia en ejercicios formativos, con supervision humana obligatoria.
- Benchmarking de tecnicas de autodestilacion: el pipeline de muestreo por rechazo con gramatica GBNF y filtrado estricto es reutilizable para otros dominios con salida JSON validable.

## Benchmarks y rendimiento

Medidos sobre los 20 casos puntuados del hackathon con el sistema de coincidencia por palabras del organizador (guia offline rapida; el juicio final es con medicos sobre casos ocultos). Baseline reproducido localmente desde el GGUF publicado; este modelo medido con los mismos prompts y muestreo (temperatura 0,2, top-k 40, top-p 0,95).

| Modelo | Problemas de formato (de 20, menor es mejor) | Top-1 | Top-3 | Top-5 |
|---|---|---|---|---|
| MedDroid-v9 publicado (baseline reproducido) | 11 | 7 | 9 | 9 |
| Este ajuste fino (checkpoint-16) | 8 | 7 | 9 | 10 |

La ganancia medida es de conformidad de formato (de 11 a 8 problemas), no de precision diagnostica: el top-1 se mantiene en 7/20 sobre una muestra de 20 casos, donde un caso equivale a 5 puntos porcentuales. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB con Q4_K_M (el archivo pesa 2,5 GB; anadir margen para contexto y cache KV).
- Cabe en GPU de consumo: tarjetas con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) y en Apple Silicon con memoria unificada.
- GPU de datacenter (A100, H100) no necesarias para este tamano; utiles solo para servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp (llama-cli -cnv) y Ollama (via Modelfile con FROM del GGUF). vLLM y TGI no estan documentados para este artefacto GGUF en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Format Fine-Tune (este) | ~3,88 B | no disponible (entrenamiento a 4096) | Segunda opinion medica en JSON estricto | hai-def | GGUF Q4_K_M en Hugging Face |
| google/medgemma-4b-it (base) | ~4 B | no disponible | Modelo medico multimodal instruction-tuned | hai-def | Pesos completos en Hugging Face |
| CryptoGod97/meddroid-v9-lora (adaptador de partida) | adaptador LoRA sobre ~4 B | no disponible | LoRA para la tarea de segunda opinion | no disponible | LoRA en Hugging Face |

La comparacion con otros modelos medicos abiertos de tamano similar (por ejemplo, variantes de Meditron o BioMistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: es apoyo a la decision, el medico decide. Artefacto de investigacion de hackathon.
- Entrenado sobre 60 pares sinteticos generados por el propio modelo, sin revision por profesionales medicos; los codigos ICD-10 de los objetivos solo se comprobaron de formato, no de correccion clinica.
- La mejora medida es de formato, no de precision diagnostica; el top-1 no cambia (7/20) y la muestra es de 20 casos.
- Solo ingles; no soporta vision pese a derivar de un modelo multimodal.
- No esta ajustado como chatbot medico general: su mejor comportamiento se obtiene con los prompts JSON de segunda opinion.
- Riesgo de alucinacion en contenido clinico y en codigos ICD-10; requiere validacion humana y de esquema en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia hai-def (Google Health AI Developer Foundations): el uso comercial y de cualquier tipo debe cumplir los terminos del modelo base google/medgemma-4b-it; revisar antes de desplegar.
- Escala piloto (16 pasos de optimizador, dos epocas): no apto como sistema de produccion sin entrenamiento y evaluacion adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/defiaudit/meddroid-v9-format-finetune-GGUF
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA de partida: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Competicion en Kaggle: https://www.kaggle.com/competitions/meddroid-v9-hackathon
