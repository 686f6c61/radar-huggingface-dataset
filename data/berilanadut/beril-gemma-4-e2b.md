# berilanadut/beril-gemma-4-e2b

## Resumen

Beril - Gemma 4 E2B es un ajuste fino (fine-tuning) mediante LoRA y SFT sobre el modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, publicado por el usuario `berilanadut` en Hugging Face. Su objetivo declarado es dotar al modelo Gemma 4 E2B de una identidad propia ("Beril") en turco e inglés, respondiendo a preguntas basicas sobre si mismo tanto en turco ("Sen kimsin?" / "Ben Beril'im") como en ingles ("Who are you?" / "I am Beril, a large language model trained by Google").

El ajuste se realizo con el framework Unsloth y TRL sobre un conjunto muy reducido de 150 pares pregunta-respuesta (100 en turco y 50 en ingles), durante 60 pasos de entrenamiento, con una perdida que descendio de 7,688860 en el primer paso a 0,289635 en el ultimo. El repositorio ocupa 0,1 GB y aloja los pesos en formato safetensors, listo para su uso con la libreria `transformers` y compatible con `text-generation-inference`.

Se trata de un modelo experimental de nicho, con cero descargas y cero likes en el momento de la ficha, sin licencia declarada y con etiquetado de idioma limitado a ingles pese a que el ajuste incluye datos en turco. Es relevante como ejemplo de personalizacion ligera de un modelo Gemma 4 E2B con LoRA y como advertencia sobre los riesgos de sobreajuste con datasets minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`); detalles completos de la arquitectura no disponibles |
| Parametros totales | No disponible (el modelo base se denomina E2B; los parametros exactos no constan en la informacion) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base esta cuantizado en 4 bits (bnb-4bit); el repositorio contiene safetensors y no detalla otros formatos |
| Idiomas soportados | Ingles (etiqueta `en`); la model card indica que se entrenaron datos tambien en turco |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, perteneciente a la familia Gemma 4 de Google, en su variante E2B y cuantizado en 4 bits mediante bitsandbytes. Sobre esta base se aplico un adaptador LoRA entrenado con Unsloth y TRL (SFT, supervisied fine-tuning). El repositorio incluye el adaptador LoRA entrenado para su uso junto al modelo base Gemma.

El entrenamiento consto de 60 pasos sobre 150 ejemplos de pregunta-respuesta (100 en turco y 50 en ingles) procedentes del dataset "Beril Kimlik Dataset" publicado por el mismo autor. La perdida paso de 7,688860 en el primer paso a 0,289635 en el ultimo, lo que indica un ajuste rapido sobre un conjunto muy pequeno. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicional. El objetivo del entrenamiento es puramente identitario: inculcar al modelo una identidad personalizada ("Beril") en dos idiomas, sin que la model card describa innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en ingles y, tras el ajuste, en turco para el dominio concreto de preguntas sobre la identidad del modelo.
- Respuesta a preguntas auto-referenciales: "Sen kimsin?" devuelve "Ben Beril'im" y "Who are you?" devuelve "I am Beril, a large language model trained by Google".
- Capacidades heredadas del modelo base Gemma 4 E2B (generacion de texto, instrucciones en ingles); no se documentan de forma especifica en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas segun la etiqueta (`en`) y los datos de entrenamiento (turco e ingles); el resto de idiomas no estan garantizados.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible en la informacion.

## Casos de uso

- Personalizacion de asistentes conversacionales: el ajuste permite que un asistente basado en Gemma 4 E2B adopte una identidad concreta ("Beril") y responda coherentemente a preguntas sobre su nombre, rol y origen en turco e ingles, util en demos o pruebas de concepto de chatbots personificados.
- Prototipos de fine-tuning con LoRA: sirve como ejemplo reproducible para desarrolladores que quieran experimentar con Unsloth y TRL sobre un modelo Gemma 4 E2B cuantizado en 4 bits y validar el flujo completo de adaptador LoRA.
- Experimentacion educativa con datasets minimos: el repositorio y la model card documentan 150 ejemplos, 60 pasos y una curva de perdida concreta, lo que lo convierte en material didactico para ilustrar el sobreajuste y la evaluacion de adaptadores LoRA.
- Pruebas de identidad en modelos abiertos: util para investigadores interesados en como se comporta un LLM cuando se le impone una identidad artificial y si esa identidad persiste fuera del dominio de entrenamiento.
- Integracion en pipelines de `text-generation-inference` y `transformers`: el modelo declara compatibilidad con TGI y `transformers`, por lo que puede desplegarse en entornos de inferencia estandar para pruebas internas.
- Comparacion de capas de adaptacion: permite medir el efecto de un adaptador LoRA muy pequeno frente al modelo base Gemma 4 E2B en tareas de generacion general y detectar regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento, que descendio de 7,688860 en el primer paso a 0,289635 en el ultimo, junto con ejemplos cualitativos de respuesta en turco e ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al estar el modelo base cuantizado en 4 bits (bnb-4bit) y el repositorio ocupar 0,1 GB, se situa en la gama baja dentro de la familia Gemma 4 E2B, apto para GPU de consumo, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible en la informacion.
- Capacidad en GPU de consumo: presumiblemente si, dado el tamano reducido del repositorio y la cuantizacion en 4 bits del modelo base, pero no se confirma en la documentacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` y, por herencia del ecosistema Unsloth, tecnicas de carga de adaptadores LoRA; no se documentan llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berilanadut/beril-gemma-4-e2b | No disponible (base E2B) | No disponible | Loss final 0,289635 sobre el dataset de identidad | No disponible | Repositorio publico en HF, 0 descargas |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (modelo base) | Base Gemma 4 E2B | No disponible | Rendimiento del modelo base | No disponible | Publico en HF |
| Otros ajustes LoRA de Gemma 4 E2B | Variable | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Dataset de entrenamiento extremadamente pequeno (150 ejemplos, 60 pasos) con perdida final muy baja (0,289635), lo que hace muy probable el sobreajuste y la memorizacion de las respuestas de identidad.
- Riesgo elevado de alucinacion fuera del dominio de entrenamiento y de degradacion de las capacidades genericas del modelo base.
- La respuesta en ingles ("I am Beril, a large language model trained by Google") atribuye al modelo un origen en Google; conviene verificar la exactitud de esa afirmacion antes de usarla en entornos reales.
- Idiomas: etiqueta `en`, con datos de entrenamiento en turco e ingles; el comportamiento en otros idiomas no esta garantizado.
- Licencia no declarada: no se especifica ninguna licencia para el repositorio, lo que bloquea su uso comercial sin aclaracion previa por parte del autor.
- Repositorio sin descargas ni likes y con menos de un dia de vida en el momento de la ficha: no existe validacion comunitaria ni garantias de mantenimiento.
- No se documentan benchmarks, requisitos de hardware ni limitaciones conocidas por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berilanadut/beril-gemma-4-e2b
- Dataset de entrenamiento: https://huggingface.co/datasets/berilanadut/beril-kimlik-dataset
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
