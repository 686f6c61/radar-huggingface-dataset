# AryanM121/kyc-name-match-judge-qwen3.5-4b-v6-GGUF

## Resumen

KYC Name-Mismatch Judge v6 es un modelo de lenguaje especializado en la comparación de nombres para procesos de KYC (Know Your Customer) en el contexto regulatorio de India. Lo desarrolla el usuario AryanM121 y se distribuye como cuantizaciones GGUF del modelo base `AryanM121/kyc-name-match-judge-qwen3.5-4b-v6`, que a su vez es un merge de Qwen3.5-4B con un LoRA de la versión v6. El modelo resuelve un problema concreto: determinar si dos variantes de un nombre (transliteraciones, abreviaturas, formatos de documento) corresponden a la misma persona o no.

Con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y una licencia Apache 2.0, está pensado para ejecutarse localmente con llama.cpp u Ollama. Su relevancia radica en que ofrece una alternativa autoalojada y de bajo coste para un paso crítico de los pipelines de onboarding financiero, donde la coincidencia de nombres entre documentos oficiales y datos declarados suele generar falsos positivos por transliteración del sánscrito y otros idiomas indios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B, con LoRA v6 fusionado) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 confirmado; Q4_K_M mencionado como posible pero no puntuado) |
| Idiomas soportados | no disponible (el caso de uso declarado es India; no se detallan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no se distribuye en este repo) |

## Arquitectura y entrenamiento

El modelo es un merge de Qwen3.5-4B con un LoRA entrenado para la tarea de juicio de coincidencia de nombres en KYC (versión v6). La arquitectura subyacente es un transformer denso de aproximadamente 4,2 mil millones de parámetros. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO.

La innovación principal es la especialización mediante LoRA sobre un modelo base generalista, orientada a una tarea de clasificación binaria o de juicio de coincidencia. La model card indica que las puntuaciones de la versión v6 se midieron con el fichero Q8_0 en llama.cpp con decodificación greedy y modo de razonamiento desactivado (etiquetas think desactivadas). El repo incluye un Modelfile de ejemplo para Ollama con `temperature 0` y `num_predict 64`, lo que sugiere una salida corta y determinista.

## Capacidades

- Juicio de coincidencia de nombres para KYC: determina si dos variantes de nombre corresponden a la misma persona.
- Especialización en nombres indios y transliteraciones (el benchmark Aksharantar-blind-200 apunta a este dominio).
- Manejo de formatos de documento: la model card reporta 100,0 F1 en "document formats".
- Modo conversacional (tag `conversational` en el Hub).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de razonamiento desactivable mediante etiquetas think (se recomienda `"think": false` en la API de Ollama).
- Generación de texto corta y determinista (greedy, `temperature 0`, `num_predict 64`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo general.

## Casos de uso

- Verificación de identidad en onboarding financiero: el modelo compara el nombre declarado por el cliente con el nombre extraído de un documento oficial (Aadhaar, PAN, pasaporte) y emite un juicio de coincidencia. Es adecuado porque está entrenado específicamente para variantes de nombres indios y formatos de documento.
- Detección de fraude por suplantación: en un pipeline de KYC, el modelo puede marcar discrepancias sospechosas entre el nombre en el documento y el nombre en la solicitud, reduciendo revisiones manuales.
- Normalización de nombres en bases de datos: comparar registros duplicados de clientes con transliteraciones distintas (por ejemplo, "Rajesh" frente a "Rājēś") para consolidar entidades.
- Cumplimiento normativo en India: procesos de AML/KYC que requieren verificar la identidad de clientes según la normativa local, ejecutando el modelo en local para no enviar datos personales a servicios externos.
- Automatización de revisiones manuales: sustituir o priorizar la cola de revisión humana en un back-office de KYC, usando la salida corta y determinista del modelo como primera capa de filtrado.
- Integración en flujos de Ollama o llama.cpp: despliegue en infraestructura propia con el Modelfile proporcionado (`ollama create kyc-judge -f Modelfile`) y llamadas a `/api/chat` con `"think": false`, lo que permite procesar lotes de comparaciones sin dependencia de API externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Aksharantar-blind-200 | 94,0 % accuracy | Q8_0, llama.cpp, greedy, thinking off |
| Document formats | 100,0 F1 | Q8_0, llama.cpp, greedy, thinking off |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que Q4_K_M, si está presente, no fue puntuado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 4,5 GB; el fichero Q8_0 de un modelo de 4,2B parámetros requiere aproximadamente 4,5-5 GB de VRAM (pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0; para cuantizaciones menores (Q4_K_M, si está disponible) bastaría con 4-6 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) con holgura; en GPUs de 8 GB cabría con cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp, Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La configuración recomendada (`num_predict 64`, greedy) implica respuestas cortas y baja latencia esperada, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo deriva de Qwen3.5-4B (4,2B parámetros, licencia Apache 2.0), pero no se han publicado comparativas con alternativas específicas de juicio de nombres KYC.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KYC Name-Mismatch Judge v6 (GGUF) | 4,2B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | apache-2.0 | Hugging Face |
| Alternativas KYC especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar especializado en nombres indios, su comportamiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: no se han publicado evaluaciones de calibración ni de tasas de error fuera del benchmark Aksharantar-blind-200 y del conjunto de formatos de documento.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada y los idiomas soportados no se detallan; el caso de uso declarado es India.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el LoRA deben cumplir también sus respectivas licencias (el modelo base figura como Apache 2.0 en el Hub).
- Caveats para producción: las puntuaciones reportadas corresponden únicamente al fichero Q8_0 con greedy y thinking off; Q4_K_M no fue evaluado. El modelo está pensado para salidas cortas (`num_predict 64`), por lo que no debe usarse para tareas generativas largas. Verificar el comportamiento con datos propios antes de desplegarlo en un pipeline regulatorio.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6-GGUF
- Modelo base: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
