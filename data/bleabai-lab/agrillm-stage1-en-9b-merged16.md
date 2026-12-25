# BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16

## Resumen

AgriLLM-Stage1-EN-9B-merged16 es un checkpoint fusionado en 16 bits (BF16) del proyecto AgricultureLLM-9B, un asistente conversacional de 9,24 mil millones de parametros especializado exclusivamente en agricultura, agronomia, ganaderia y acuicultura, orientado a la orientacion de mercado para agricultores del sudeste asiatico. Lo desarrolla BleabAI-Lab y se construye mediante un ajuste fino con QLoRA en 4 bits (r=32, alpha=64) sobre el modelo base aisingapore/Gemma-SEA-LION-v3-9B-IT, una variante de Gemma 2 adaptada a idiomas del sudeste asiatico.

Su relevancia radica en dos decisiones de diseno: primero, el entrenamiento se realizo exclusivamente con datasets agricolas publicos curados, sin texto sintetico generado por LLM; segundo, el modelo aplica un ambito estricto de dominio, rechazando de forma explicita consultas no agricolas y negandose a inventar precios de mercado en tiempo real o dosis de pesticidas y productos veterinarios no verificadas. Este checkpoint en ingles actua como modelo padre para las fases posteriores en jemer (Stage 2A, ya publicada) y tailandes (Stage 2B, en preparacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma2ForCausalLM (transformer decoder-only) |
| Parametros totales | 9,24B (segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint fusionado en 16 bits); entrenado con QLoRA 4 bits |
| Idiomas soportados | Ingles (fase 1); las fases 2A y 2B anaden jemer y tailandes |
| Licencia | Gemma License |
| Formato de pesos | Safetensors (BF16, 4 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 2 de Google a traves del base aisingapore/Gemma-SEA-LION-v3-9B-IT, un transformer decoder-only de 9,24B parametros con atencion alternada local/global propia de la familia Gemma 2 y plantilla de chat sin rol `system` dedicado (el prompt de sistema debe integrarse en el primer turno de usuario). El ajuste se realizo con QLoRA en 4 bits usando Unsloth (rango 32, alpha 64, dropout 0) y posteriormente se fusiono a 16 bits. El checkpoint seleccionado corresponde al paso 3.200, con una perdida de validacion de 0,5332.

El entrenamiento empleo mas de veinte datasets publicos de dominio agricola, entre ellos manifesta/verified-agronomy-17k, argilla/farming, ghananlpcommunity/ghana-farmer-qa, KurmaAI/AQUA-Test-Dataset, prathmeshadsod/postharvest, DigiGreen/human_curated_qa_dataset y databricks/databricks-dolly-15k como componente conversacional general. La model card indica explicitamente que no se utilizo texto de entrenamiento sintetizado por LLM. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con enfoque estricto en dominio agricola.
- Agronomia y cultivos: recomendaciones sobre siembra, plagas, enfermedades y salud del suelo.
- Calculos cuantitativos de granja: tasas de siembra, calibracion de pulverizadores, conversiones de unidades, humedad y peso de prueba.
- Ganaderia y avicultura, apicultura, acuicultura, agroforesteria y almacenamiento poscosecha.
- Agronegocios y orientacion de mercado, sin inventar precios diarios en tiempo real.
- Rechazo explicito de consultas fuera de dominio (cocina, programacion, trivia, entretenimiento).
- Restriccion de seguridad: declina fabricar dosis no verificadas de pesticidas o productos veterinarios y remite a etiquetas de producto, boletines de mercado locales o agentes de extension licenciados.
- Soporte de plantilla de chat Gemma 2 (sin rol `system`; el prompt de sistema se integra en el primer turno de usuario).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia tecnica agricola en ingles para el sudeste asiatico: el modelo responde consultas de agronomia, plagas y suelo con recomendaciones practicas y basadas en evidencia, gracias a su ajuste sobre datasets curados de dominio.
- Calculos operativos de campo: calibracion de equipos de pulverizacion, tasas de siembra y conversiones de unidades, tareas donde el modelo aplica aritmetica agraria explicita.
- Manejo de acuicultura: diagnostico inicial de problemas en estanques, como oxigeno disuelto bajo al amanecer, con recomendaciones de actuacion practicas.
- Gestion poscosecha y almacenamiento: orientacion sobre conservacion y manejo de productos tras la cosecha, apoyandose en datasets especificos de postharvest.
- Agronegocios y orientacion de mercado: el modelo ayuda a interpretar informacion de mercado y estrategias de venta, con la salvaguarda de no fabricar precios en vivo.
- Filtrado y derivacion en asistentes virtuales: por su rechazo explicito de consultas fuera de dominio, puede actuar como primera capa de un chatbot agricola que derive temas no agrarios a otros sistemas.
- Base para adaptacion multilingue: este checkpoint en ingles sirve como modelo padre para fases posteriores en jemer y tailandes, util para equipos que quieran extender el dominio a nuevos idiomas.

## Benchmarks y rendimiento

La model card menciona una evaluacion sobre 400 prompts retenidos (348 agricolas y 52 de otro tipo), pero el texto disponible se corta antes de mostrar los resultados numericos. No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,5 GB solo para pesos (tamano del repo), por lo que se recomienda al menos 24 GB de VRAM para inferencia comoda con overhead de activaciones.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con margen ajustado.
- En GPU de consumo de 16 GB o menos seria necesario cuantizar (por ejemplo, a 8 o 4 bits), opcion no documentada oficialmente en la model card.
- Opciones de despliegue: transformers (soporte oficial, con ejemplo de codigo en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama mediante conversion a GGUF, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgriLLM-Stage1-EN-9B-merged16 | 9,24B | no disponible | Agricultura (ingles) | Gemma License | Hugging Face |
| aisingapore/Gemma-SEA-LION-v3-9B-IT (base) | 9,24B | no disponible | Generalista, sudeste asiatico | Gemma License | Hugging Face |
| AgriLLM-Stage2-KM-9B-merged16 | 9,24B (derivado) | no disponible | Agricultura (jemer) | Gemma License | Hugging Face |

Comparado con su modelo base Gemma-SEA-LION-v3-9B-IT, AgriLLM-Stage1 sacrifica cobertura generalista a cambio de especializacion agricola y salvaguardas de dominio. Frente a Stage 2A Khmer, la diferencia principal es el idioma objetivo. No se dispone de datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets publicos de origen diverso (India, Ghana, Nigeria, sudeste asiatico), pueden existir sesgos regionales en las recomendaciones.
- Riesgo de alucinacion: mitigado parcialmente por el rechazo a inventar precios en vivo y dosis no verificadas, pero persiste el riesgo en recomendaciones agronomicas generales.
- Limitaciones de idioma: solo ingles en esta fase; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Gemma License, con terminos de uso comercial que deben revisarse en ai.google.dev/gemma/terms antes de desplegar en produccion.
- Ambito estricto: el modelo rechaza consultas no agricolas, lo que lo hace inadecuado como asistente generalista.
- Plantilla de chat: Gemma 2 no tiene rol `system`; integrar el prompt de sistema en el primer turno de usuario para evitar degradacion.
- No se documentan longitudes de contexto, rendimiento en benchmarks ni cifras de latencia, lo que limita la evaluacion previa a produccion.
- El recuento de parametros de la model card no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16
- Repositorio GitHub: https://github.com/Bunleab25/AgricultureLLM-9B
- Informe tecnico Stage 1: https://github.com/Bunleab25/AgricultureLLM-9B/blob/main/docs/STAGE1_REPORT.md
- Stage 2A Khmer: https://huggingface.co/BleabAI-Lab/AgriLLM-Stage2-KM-9B-merged16
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B-IT
- Licencia Gemma: https://ai.google.dev/gemma/terms
