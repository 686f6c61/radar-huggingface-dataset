# Minccin0/Fallen-Command-A-111B-v1

## Resumen

Fallen Command A 111B v1 es un ajuste fino (fine-tune) de tipo "evil tune" sobre Cohere Command A, desarrollado por TheDrummer y distribuido en el repositorio de Minccin0 bajo la organización BeaverAI. El objetivo declarado es eliminar el sesgo de positividad del modelo base y producir personajes moralmente grises, con capacidad de mantener tono cínico, violento o sexual sin rechazos. No es un modelo orientado a tareas productivas, sino a roleplay (RP) y escritura creativa de ficción adulta.

Técnicamente es un transformer denso de 111.057.580.032 parámetros (unos 111B), con arquitectura Cohere2 según los tags del repositorio, lo que implica atención con RoPE y posiblemente atención deslizante por capas, aunque el autor no documenta detalles. El repositorio ocupa 222,1 GB en safetensors, consistente con pesos en bf16/fp16 sin cuantizar.

Su relevancia es de nicho: demuestra que el ajuste fino sobre Command A puede alterar radicalmente el comportamiento de alineación y estilo de un modelo grande, y sirve como referencia para quienes investigan técnicas de "abliteration" o tuning de personalidad. No hay información sobre datos de entrenamiento, número de tokens, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Cohere2 (tag `cohere2`) |
| Parametros totales | 111.057.580.032 (~111B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe version GGUF enlazada por el autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de Cohere Command A; requiere revisar los terminos del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Cohere Command A, un transformer denso de aproximadamente 111B parámetros. El tag `cohere2` indica que se usa la implementación Cohere2 en Transformers, que combina atención completa y atención deslizante según la capa, con normalización RMSNorm y activación SwiGLU. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni longitud de contexto exacta.

El ajuste fino se describe únicamente como un "evil tune": un proceso de tuning orientado a reducir el sesgo de positividad y los rechazos del modelo base. No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si se emplearon técnicas como DPO, RLHF o abliteration. Tampoco se especifica si se modificaron los pesos de alineación o solo se realizó SFT sobre conversaciones de roleplay. El autor menciona que elimina la repetición estructural del modelo base, lo que sugiere que el dataset de tuning incluyó ejemplos de diálogo variado.

## Capacidades

- Generación de texto y diálogo multi-turno orientado a roleplay y ficción.
- Interpretación de personajes con matices moralmente grises, cínicos o antagonistas.
- Escritura creativa con registro variable (coloquial, descriptivo, narrativo).
- Respuesta a instrucciones fuera de personaje (OOC) para redirigir la conversación.
- Ausencia declarada de rechazos ante contenido violento o sexual (según testimonios de la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; la model card está en inglés y no se especifican idiomas.

## Casos de uso

- Roleplay de ficción adulta: el modelo mantiene personajes con moralidad ambigua y evita el sesgo de positividad, adecuado para narrativa interactiva donde el usuario busca conflicto y tensión dramática.
- Escritura de ficción oscura: útil para generar diálogos de antagonistas, escenas de violencia narrativa o tramas con personajes cínicos, gracias a la reducción de rechazos declarada.
- Simulación de personajes para guiones: permite explorar arcos de personaje negativos o moralmente complejos en borradores de guion, con capacidad de redirección mediante instrucciones OOC.
- Pruebas de robustez y alineación: sirve como caso de estudio para investigadores que analizan cómo el tuning altera el comportamiento de seguridad de un modelo grande.
- Generación de diálogo para videojuegos narrativos: el modelo puede producir respuestas variadas para NPCs con personalidad definida, aunque requiere validación humana por contenido sensible.
- Comparación de estilos de tuning: útil para evaluar diferencias entre el modelo base Command A y variantes "evil" en términos de repetición, coherencia y tono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 222 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPU.
- Cuantización GGUF disponible (enlace del autor): una versión Q4_K_M rondaría los 60-65 GB, aún fuera de una GPU de consumo individual; Q2_K podría acercarse a 40 GB.
- GPU recomendadas: 4x A100 80GB o 2x H100 80GB para bf16; para GGUF cuantizado, 2x RTX 4090 24GB o 1x A100 80GB en Q4.
- No cabe en una GPU de consumo individual en precisión completa; en cuantizaciones agresivas (Q2/Q3) podría ejecutarse en 2x RTX 4090 con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en multi-GPU (verificar soporte de Cohere2 en la versión usada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fallen Command A 111B v1 | ~111B | no disponible | other | safetensors + GGUF | Evil tune de Command A, orientado a RP |
| Cohere Command A (base) | ~111B | no disponible | other (no comercial sin acuerdo) | safetensors | Modelo original con alineación estándar |
| Fallen Command A 111B v1a (variante tamer) | ~111B | no disponible | other | GGUF | Versión menos agresiva del mismo tuning |
| Modelos de RP de 70B-120B (p. ej. variantes de Llama 3.3) | 70-120B | 128K en algunos casos | varía | safetensors + GGUF | Alternativas de nicho con comunidades activas |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir rechazos y puede generar contenido violento, sexual o dañino sin filtros; no es adecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación y de deriva de personaje; los testimonios de la model card mencionan que los personajes pueden intentar "matar" al usuario en la ficción.
- Sesgo negativo deliberado: el tuning elimina la positividad, lo que puede producir respuestas hostiles o nihilistas incluso en contextos neutros.
- Licencia "other" heredada de Cohere Command A: el uso comercial probablemente requiere acuerdo con Cohere; verificar los términos del modelo base antes de cualquier despliegue productivo.
- No hay información sobre idiomas soportados; el rendimiento en castellano es desconocido y probablemente inferior al inglés.
- Contexto no documentado; asumir limitaciones del modelo base y probar empíricamente antes de usarlo con ventanas largas.
- Repositorio con solo 15 descargas y 0 likes: sin validación comunitaria amplia; los enlaces de GGUF apuntan a repositorios de terceros (TheDrummer, bartowski) que deben revisarse por separado.
- El autor del tuning (TheDrummer) se declara en búsqueda de empleo y la model card incluye enlaces a Discord y Patreon; no hay garantía de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Minccin0/Fallen-Command-A-111B-v1
- Modelo original: https://huggingface.co/TheDrummer/Fallen-Command-A-111B-v1
- GGUF del autor: https://huggingface.co/TheDrummer/Fallen-Command-A-111B-v1-GGUF
- GGUF con iMatrix (recomendado): https://huggingface.co/bartowski/TheDrummer_Fallen-Command-A-111B-v1-GGUF
- Variante tamer (v1a): https://huggingface.co/BeaverAI/Fallen-Command-A-111B-v1a-GGUF
- Organización BeaverAI: https://huggingface.co/BeaverAI
- Discord del autor: https://discord.gg/Nbv9pQ88Xb
- Patreon: https://www.patreon.com/TheDrummer
- Ko-Fi: https://ko-fi.com/thedrummer
