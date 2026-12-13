# Mirielz/nyxvox_05_urp_8B

## Resumen

NyxVox 05 URP 8B (identificador `Mirielz/nyxvox_05_urp_8B`) es un modelo de lenguaje de 8.000 millones de parametros obtenido mediante la fusion (merge) de dos modelos derivados de Llama 3.1 8B de Meta: `SicariusSicariiStuff/Assistant_Pepe_8B` y `SicariusSicariiStuff/Wingless_Imp_8B`. Lo publica el usuario Mirielz en Hugging Face y se distribuye como componente del instalador del asistente offline NyxVox, segun indica su model card.

No se trata de un entrenamiento desde cero ni de un modelo con innovaciones arquitectonicas propias: es un merge de pesos, por lo que hereda la arquitectura transformer densa de Llama 3.1 8B (8B parametros, atencion con RoPE, GQA) y la licencia Llama 3.1 Community License. El modelo esta etiquetado unicamente para ingles y su pipeline no esta declarado en el repositorio.

Su relevancia es limitada y muy especifica: sirve como ejemplo de la practica de merges comunitarios para ajustar el estilo conversacional de un modelo base sin reentrenar, y como pieza de un asistente local. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre datos de entrenamiento, benchmarks ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama 3.1 8B; merge de pesos) |
| Parametros totales | 8B (aproximado, segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.1 soporta 128K tokens, pero la model card no lo confirma para este merge) |
| Tipos de cuantizacion | no disponible (el repositorio pesa 4.9 GB, compatible con pesos en precision de 16 bits) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | no disponible (repo de 4.9 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos de dos checkpoints de 8B basados en Llama 3.1: `Assistant_Pepe_8B` (2026) y `Wingless_Imp_8B` (2025), ambos de SicariusSicariiStuff. No hay informacion en la model card sobre la tecnica de fusion empleada (por ejemplo, SLERP, TIES, DARE o linear), ni sobre los ratios de mezcla, las capas afectadas o si se aplico un post-entrenamiento adicional tras el merge.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO. Al ser un merge, el conocimiento procede de los modelos originales y del preentrenamiento de Llama 3.1; el merge solo recombina distribuciones de pesos, no anade datos nuevos. No se declaran innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3.1 8B y del ajuste de los checkpoints fusionados.
- Razonamiento basico y respuesta a instrucciones, en la medida en que lo conserven los modelos de origen (no verificado).
- Generacion de codigo y matematicas: capacidades propias de Llama 3.1 8B, sin evaluacion publicada para este merge.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente conversacional offline: el modelo se distribuye dentro del instalador de NyxVox, por lo que su uso previsto es servir de motor de dialogo local sin dependencia de la nube; un 8B cuantizado cabe en hardware de consumo.
- Prototipado de chatbots en ingles: al ser un merge de Llama 3.1 8B, se puede desplegar con vLLM o llama.cpp para iterar rapidamente sobre prompts y estilos de respuesta sin coste de API.
- Experimentacion con merges: util como caso de estudio para comparar el efecto de la fusion de dos checkpoints sobre el tono y la adherencia a instrucciones frente al Llama 3.1 8B original.
- Generacion de texto asistida en local para entornos con requisitos de privacidad, donde no se pueden enviar datos a servicios externos.
- Educacion e investigacion sobre tecnicas de model merging: permite reproducir y analizar la composicion de pesos de dos modelos derivados de la misma base.
- Base para ajuste fino posterior (LoRA/QLoRA) en tareas en ingles, partiendo de un checkpoint de 8B con licencia Llama 3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en FP16 (8B x 2 bytes) y en torno a 5-6 GB en cuantizacion de 4 bits, calculado a partir del tamano del modelo; no confirmado por el autor.
- GPU recomendadas: A100 40 GB, H100 o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones de 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB (RTX 3060 Ti, RTX 4070) con cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI (la etiqueta `text-generation-inference` aparece en el repositorio); no se documentan recetas oficiales.
- Latencia y throughput: no disponibles; al ser un 8B denso, los valores seran comparables a otros Llama 3.1 8B, pero no hay mediciones publicadas para este merge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NyxVox 05 URP 8B | 8B (aprox.) | no disponible | Llama 3.1 Community | Hugging Face, 0 descargas | Merge comunitario sin evaluacion |
| Llama 3.1 8B Instruct (Meta) | 8B | 128K | Llama 3.1 Community | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Assistant_Pepe_8B (SicariusSicariiStuff) | 8B | no disponible | Llama 3.1 Community | Hugging Face | Uno de los checkpoints fusionados |
| Wingless_Imp_8B (SicariusSicariiStuff) | 8B | no disponible | Llama 3.1 Community | Hugging Face | Otro de los checkpoints fusionados |

## Limitaciones y advertencias

- No hay evaluaciones publicadas: se desconoce si el merge degrada capacidades del modelo base (razonamiento, codigo, seguimiento de instrucciones).
- Riesgo de alucinacion inherente a los modelos de 8B, sin mitigaciones documentadas ni datos de RLHF propios.
- Sesgos desconocidos: al no documentarse el dataset de los modelos de origen, no se pueden caracterizar sesgos de genero, raza o ideologia.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: la model card no confirma la ventana de 128K de Llama 3.1; conviene asumir un contexto menor hasta verificarlo.
- Licencia: la Llama 3.1 Community License impone obligaciones (atribucion, politica de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia adicional); el modelo no esta afiliado ni respaldado por Meta.
- Trazabilidad escasa: 0 descargas y 0 likes, sin pipeline declarado ni formato de pesos confirmado; no es recomendable para produccion sin una evaluacion propia.
- Uso previsto acotado: la model card lo presenta como parte del instalador NyxVox, no como un modelo generalista validado.

## Enlaces

- Hugging Face: https://huggingface.co/Mirielz/nyxvox_05_urp_8B
- Modelo base 1: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_8B
- Modelo base 2: https://huggingface.co/SicariusSicariiStuff/Wingless_Imp_8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
