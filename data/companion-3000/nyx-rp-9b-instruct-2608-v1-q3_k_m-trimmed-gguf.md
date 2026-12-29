# Companion-3000/Nyx-RP-9B-Instruct-2608-v1-Q3_K_M-trimmed-GGUF

## Resumen

Nyx-RP-9B-Instruct-2608-v1-Q3_K_M-trimmed-GGUF es una cuantización GGUF en formato Q3_K_M de un ajuste fino orientado a roleplay en inglés, Nyx-RP-9B-Instruct-2608-v1, publicado por Companion-3000. El modelo subyacente es un fine-tune de Qwen3.5-9B (familia Qwen de Alibaba Cloud), y esta versión está diseñada para caber en un teléfono: el archivo ocupa unos 4,1 GB.

La versión introduce dos modificaciones respecto al checkpoint Q8_0 de origen: una importancia matriz (imatrix) propia calculada con 48 conversaciones de roleplay en inglés, y un recorte del vocabulario de 248.320 a 145.801 tokens, eliminando scripts no latinos (chino, japonés, coreano, cirílico, árabe, tailandés) y padding sin uso. También elimina la capa adicional de predicción multi-token (MTP), que no interviene en la generación de texto normal.

Es relevante porque permite ejecutar un modelo de 9B especializado en conversación con llama.cpp en hardware muy limitado, a costa de una calidad de escritura inferior al Q4_K_M del mismo modelo. No es un lanzamiento oficial de Qwen ni del autor del fine-tune, y está etiquetado como contenido solo para adultos por su orientación a roleplay erótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-9B (capa MTP eliminada en esta cuantización) |
| Parametros totales | 8.113.967.616 (8,1B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M (imatrix propia, vocabulario recortado) |
| Idiomas soportados | inglés (en); el resto de scripts pueden procesarse pero consumen mas tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Archivo específico: `Nyx-RP-9B-Instruct-2608-v1-Q3_K_M-trimmed.gguf`, 4.092.959.136 bytes, SHA-256 `45a5e266ba106bc9cc85ffd50836f145521cf5402ee4d176b1a1131427a387eb`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5-9B, un transformer denso de 8,1B parámetros. Sobre esa base, el autor de Indexnusrefather realizó un ajuste fino de roleplay en inglés (denominado 2608-v1). Esta release de Companion-3000 no reentrena nada: parte del checkpoint ya cuantizado a 8 bits (`Nyx-RP-9B-Instruct-2608-v1.Q8_0.gguf`, commit `be4a5842bec089ac9d7bbf2240c9557eed6f4bc9`) y lo recuantiza a Q3_K_M con llama.cpp versión b13679.

La cuantización emplea una imatrix calculada por el propio Companion-3000 sobre 48 conversaciones de roleplay en inglés, con personajes y mensajes de usuario escritos ex profeso y respuestas generadas por otro fine-tune de Qwen3.5-9B. El proceso de recorte elimina del vocabulario todos los tokens de scripts como chino, japonés, coreano, cirílico, árabe y tailandés, además del padding no usado, conservando tokens especiales, bytes individuales, latín con acentos, hebreo, griego, dígitos, puntuación, símbolos y emoji. Tampoco se publican datos de entrenamiento ni del modelo base ni del fine-tune, por lo que no se puede verificar su composición ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de roleplay en inglés, incluido roleplay erótico (contenido solo para adultos).
- Conversación multi-turno con mantenimiento de personajes y contexto.
- Generación de texto general en inglés.
- No incluye visión, audio ni capacidades multimodales: el modelo es solo de texto.
- No se documentan tool calling, function calling, modo thinking ni ejecución de agentes; la model card no los menciona.
- Multilingüismo muy limitado: el vocabulario recortado elimina scripts no latinos, que sí funcionan pero requieren más tokens por carácter.
- Capacidad de predicción multi-token eliminada en esta versión (la capa MTP no está presente).

## Casos de uso

- Personajes conversacionales en local para uso personal: el modelo está afinado específicamente para roleplay en inglés y puede ejecutarse en un teléfono mediante llama.cpp gracias a los ~4,1 GB del archivo Q3_K_M.
- Aplicaciones de chat con memoria de personaje larga: su tamaño compacto permite mantener conversaciones multi-turno en dispositivos con poca memoria, usando el contexto nativo de Qwen3.5-9B (longitud no confirmada en la información disponible).
- Generación de ficción interactiva y narrativa: el fine-tune está orientado a escritura de personajes; aceptable para prototipado, aunque con calidad de escritura inferior al Q4_K_M.
- Pruebas de prototipado de chatbots antes de desplegar una versión de mayor calidad: sirve para validar prompts, plantillas y flujos con un coste de cómputo muy bajo.
- Demos offline en dispositivos sin GPU: al caber en memoria de teléfono, permite demos en ferias o entornos aislados sin conexión.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de Q3_K_M frente a Q4_K_M o Q8_0 en tareas de conversación.
- Investigación sobre recorte de vocabulario: permite estudiar el impacto de reducir el vocabulario de 248.320 a 145.801 tokens en tareas de generación en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la calidad de escritura es "algo más débil" que el archivo Q4_K_M del mismo modelo, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: ~4,1 GB para cargar los pesos en Q3_K_M, más overhead de contexto y estado de llama.cpp; presupuesto realista de 4,5-6 GB según longitud de contexto y backend.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB (RTX 3060, RTX 4060, RTX 4070). También en CPU y en dispositivos móviles, objetivo declarado de esta cuantización.
- GPU de datacenter (A100, H100): funcionará sin problema, pero está sobredimensionada para un modelo de 4 GB; no es el caso de uso previsto.
- Opciones de despliegue: llama.cpp (versión utilizada en la cuantización: b13679), Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. Compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles; dependen del hardware y del backend, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-9B-Instruct-2608-v1-Q3_K_M-trimmed | 8,1B | no disponible | no disponible (inferior al Q4_K_M segun autor) | Apache 2.0 | GGUF en HF |
| Nyx-RP-9B-Instruct-2608-v1 (Q8_0 de origen) | 8,1B | no disponible | referencia de calidad | Apache 2.0 | GGUF en HF de Indexnusrefather |
| Qwen3.5-9B (modelo base) | 9B (8,1B en esta cuantizacion) | no disponible | no disponible | Apache 2.0 | HF: Qwen/Qwen3.5-9B |
| Q4_K_M del mismo modelo | 8,1B | no disponible | superior en escritura segun el autor | Apache 2.0 | GGUF del autor original |

La comparativa se limita a los modelos citados en la documentación; no se han encontrado en la información proporcionada otros modelos comparables con datos de rendimiento publicados.

## Limitaciones y advertencias

- Calidad reducida por doble cuantización: el origen ya era Q8_0, por lo que partir de un checkpoint de 8 bits introduce pérdida adicional frente a cuantizar desde los pesos completos; a ello se suma el nivel Q3_K_M, con degradación apreciable en escritura según el autor.
- Idioma: pensado solo para inglés; el recorte de vocabulario elimina scripts como chino, japonés, coreano, cirílico, árabe y tailandés, que seguirán funcionando pero con mayor consumo de tokens y posible peor calidad.
- Contenido para adultos: el fine-tune está orientado a roleplay, incluido erótico; no es apto para despliegues sin moderación o en entornos sensibles.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse contra la licencia enlazada (LICENSE del repositorio Qwen/Qwen3.5-9B) antes de un uso comercial.
- No es una release oficial: Companion-3000 no está afiliado a Indexnusrefather ni a Qwen; los problemas deben reportarse a Companion-3000.
- Sin datos de entrenamiento publicados: no se puede auditar la composición del corpus ni confirmar el uso de RLHF/DPO, lo que limita la evaluación de sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; inherente a modelos de 8-9B cuantizados a 3 bits.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no apto para pipelines que requieran esas capacidades.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Companion-3000/Nyx-RP-9B-Instruct-2608-v1-Q3_K_M-trimmed-GGUF
- Modelo base del fine-tune: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-Instruct-2608-v1
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- llama.cpp: https://github.com/ggml-org/llama.cpp
