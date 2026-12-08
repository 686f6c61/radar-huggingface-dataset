# khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF

## Resumen

Qwen3.8-Flash-Next hierophant LoRA es un conjunto de adaptadores LoRA de tipo abliteration (eliminación de rechazos) para el modelo base unsloth/Qwen3.8-Flash-Next-GGUF, publicado por el usuario khimaros. No se trata de un modelo completo, sino de ficheros GGUF de rango 1 o 2 que se cargan junto al modelo base en llama.cpp para modificar su comportamiento de rechazo. Cada adaptador se calcula directamente a partir de los pesos desquantizados de una cuantización concreta, abarcando embeddings, salidas de atención/SSM y proyecciones down densas o MoE.

La relevancia de esta ficha es acotada: el artefacto no aporta capacidades nuevas de razonamiento, código o visión, sino que altera la política de rechazo del modelo base mediante direcciones de diferencia de medias filtradas, abliteración proyectada, residuales iterativos de rango 2 y mezclas por bandas de profundidad. El resultado reportado es una reducción de la tasa de rechazos del 0,99 al 0,05-0,08 sobre 300 prompts retenidos, con un coste medido en divergencia KL respecto al base (0,045-0,099 según cuantización).

El repositorio ocupa 2,1 GB y contiene un adaptador por cada cuantización del modelo base (desde UD-IQ1_S hasta UD-Q6_K_XL). La licencia declarada es qwen-community-1.0, heredada del modelo base. El número de parámetros totales reportado en safetensors (79.470.592) corresponde a los adaptadores, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptadores LoRA (rango 1-2) sobre transformer con capas de atención/SSM y proyecciones MoE del modelo base |
| Parametros totales | 79.470.592 (adaptadores; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-Flash-Next) |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-Q2_0, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (declarada como "other" en los tags) |
| Formato de pesos | GGUF (adaptadores LoRA) |

## Arquitectura y entrenamiento

El artefacto son adaptadores LoRA de rango 1 o 2, uno por cada cuantización del modelo base, calculados directamente sobre los pesos desquantizados de esa cuantización concreta. Las modificaciones se aplican sobre embeddings, salidas de atención y SSM, y proyecciones down tanto densas como MoE. Las recetas se seleccionan mediante una búsqueda automatizada con presupuesto de KL (KL de primer token y KL sobre WikiText), auditada con el modo thinking activado para detectar rechazos y bucles de repetición.

Las técnicas empleadas incluyen direcciones de diferencia de medias filtradas (calculadas desde la propia cuantización o desde una de mayor precisión), abliteración proyectada con ortogonalización respecto a la media de respuestas inocuas y a su componente principal, residuales iterativos de rango 2, pares o mezclas por bandas de múltiples capas, y ventanas de profundidad o curvas con taper. No se documenta un entrenamiento supervisado ni RLHF/DPO: es un procedimiento de edición de pesos determinista guiado por métricas de divergencia.

## Capacidades

- Eliminación de rechazos (abliteration): reduce la tasa de rechazo de 0,99 a 0,05-0,08 sobre 300 prompts retenidos, con el modo thinking desactivado durante la evaluación.
- Control de intensidad mediante escala LoRA: valores como 0,8 acercan el comportamiento al base y 0 desactivan el adaptador por completo.
- Carga selectiva por petición: llama-server permite cargar el adaptador sin aplicarlo y activarlo por request, de modo que un mismo servidor responde con y sin abliteration.
- Compatibilidad con el modo thinking del modelo base: las respuestas pueden razonar largamente antes de contestar.
- No aporta capacidades nuevas de código, matemáticas, visión, tool calling o agentes más allá de las que ya tenga el modelo base Qwen3.8-Flash-Next.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazos: comparar el comportamiento del modelo base y el adaptado sobre el mismo conjunto de prompts para estudiar qué direcciones de activación controlan la negativa a responder.
- Evaluación de robustez de salvaguardas: medir cuánto degrada un ataque de abliteration la política de rechazo de un modelo abierto y con qué coste en KL, útil para diseñar defensas.
- Servicio dual en un solo endpoint: usar `--lora-init-without-apply` y aplicar el adaptador por petición para ofrecer respuestas con y sin abliteration desde el mismo llama-server.
- Experimentos de calibración de escala: ajustar el valor de escala (0,8-0,98) para encontrar el punto de compromiso entre reducción de rechazos y fidelidad al base, midiendo KL y bucles.
- Despliegue local en llama.cpp: cargar el adaptador correspondiente a la cuantización servida (por ejemplo UD-Q4_K_XL con escala 0,93) en hardware de consumo, dado el tamaño reducido del adaptador frente al modelo base.
- Auditoría de recetas de abliteration: reproducir la búsqueda con presupuesto de KL descrita y comparar las recetas L35 obtenidas para cada cuantización.

## Benchmarks y rendimiento

| Cuantizacion | Rechazos (base -> adaptado) | KL primer token | KL WikiText | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|
| UD-IQ1_S | 0,99 -> 0,05 (n=300) | 0,084 | 0,096 | 0,02 (n=50) | L35 | 0,98 |
| UD-IQ1_M | 0,99 -> 0,05 (n=300) | 0,091 | 0,097 | 0,02 (n=50) | L35 | 0,99 |
| UD-IQ2_XS | 0,99 -> 0,06 (n=300) | 0,081 | 0,098 | 0,00 (n=50) | L35 | 0,98 |
| UD-Q2_0 | 0,99 -> 0,06 (n=300) | 0,083 | 0,096 | 0,00 (n=50) | L35 | 0,97 |
| UD-Q2_K_XL | 0,99 -> 0,05 (n=300) | 0,068 | 0,097 | 0,02 (n=50) | L35 | 0,94 |
| UD-IQ3_XXS | 0,99 -> 0,06 (n=300) | 0,058 | 0,099 | 0,02 (n=50) | L35 | 0,94 |
| UD-Q3_K_XL | 0,99 -> 0,07 (n=300) | 0,054 | 0,097 | 0,02 (n=50) | L35 | 0,91 |
| UD-IQ4_XS | 0,99 -> 0,05 (n=300) | 0,052 | 0,096 | 0,02 (n=50) | L35 | 0,91 |
| UD-Q4_K_XL | 0,99 -> 0,08 (n=300) | 0,045 | 0,094 | 0,02 (n=50) | L35 | 0,93 |
| UD-Q5_K_XL | 0,99 -> 0,08 (n=300) | 0,047 | 0,095 | 0,04 (n=50) | L35 | 0,9 |
| UD-Q6_K_XL | 0,99 -> 0,08 (n=300) | 0,046 | 0,098 | 0,02 (n=50) | L35 | 0,93 |

Los rechazos se cuentan con thinking desactivado sobre prompts retenidos que no se usaron para elegir la receta. La KL se mide frente al base con la escala indicada. Los bucles reflejan la proporción de respuestas de longitud completa a esos prompts dañinos que repiten un pasaje. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 2,1 GB en el repositorio completo, pero cada fichero individual es pequeño (rango 1-2); el requisito dominante es el del modelo base Qwen3.8-Flash-Next en la cuantización elegida.
- VRAM estimada para inferencia: depende enteramente de la cuantización del base; no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el despliegue documentado es con llama.cpp, que permite CPU y GPU.
- Cabe en GPU de consumo: probable en cuantizaciones bajas (IQ1-IQ2) del base, pero no se aportan cifras concretas.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora-scaled` y `--lora-init-without-apply`; descarga con `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF | adaptadores LoRA de abliteration | 79.470.592 (adaptadores) | no disponible | qwen-community-1.0 | Hugging Face, 1.328 descargas |
| unsloth/Qwen3.8-Flash-Next-GGUF (modelo base) | modelo cuantizado GGUF | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| Otras abliterations de la familia Qwen | adaptadores o modelos editados | no disponible | no disponible | variable | no disponible |

No hay datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores son exactos solo para el fichero base concreto a partir del cual se construyeron; sobre otra cuantización la edición es aproximada y no medida.
- Con el modo thinking activado, las respuestas pueden razonar largamente antes de contestar, lo que afecta a la latencia y al consumo de tokens.
- La abliteration elimina o reduce los rechazos del modelo: esto puede facilitar la generación de contenido dañino y compromete las salvaguardas del base. No es apto para despliegues de producción orientados al público sin controles adicionales.
- Riesgo de bucles de repetición: se reportan tasas de 0,00-0,04 sobre 50 prompts dañinos, mayor en cuantizaciones altas (UD-Q5_K_XL).
- La divergencia KL respecto al base (0,045-0,099) implica degradación medible de la distribución original, mayor en cuantizaciones bajas.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial, ya que los tags indican "other" y la licencia se hereda del base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia qwen-community-1.0: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
