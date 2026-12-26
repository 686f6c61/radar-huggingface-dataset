# khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF

## Resumen

Este repositorio contiene adaptadores LoRA de tipo GGUF para eliminar rechazos (abliteration) sobre la cuantización UD de `unsloth/Qwen3.8-Flash-Next-GGUF`. Cada adaptador es un fichero de bajo rango de pequeño tamaño que se genera a partir de los propios pesos de la cuantización concreta sobre la que se aplica, de modo que el modelo final sigue siendo una única copia de los pesos base más un pequeño delta en lugar de duplicar el modelo completo. Lo mantiene el usuario `khimaros`, autor de la herramienta `hierophant` con la que se construyen los adaptadores.

La relevancia práctica es que permite servir el modelo base Qwen3.8-Flash-Next en `llama.cpp` sin filtros de rechazo, con la posibilidad de activar o desactivar el adaptador por petición. Un mismo servidor `llama-server` puede atender peticiones con la personalidad original y peticiones con el adaptador aplicado, gracias a las opciones de carga sin aplicación y escalado por petición.

El modelo base es un Qwen3.8-Flash-Next (una familia con arquitectura híbrida con componentes SSM y MoE, según se deduce de la mención a "attention/SSM outputs" y "MoE down-projections" en la model card; los parámetros exactos no se publican en esta ficha). El repositorio ocupa 2,3 GB en total y la licencia declarada es `qwen-community-1.0`, con la etiqueta genérica `other` en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapters de bajo rango (GGUF) sobre base Qwen3.8-Flash-Next; la base es híbrida con atención/SSM y proyecciones MoE |
| Parametros totales | no disponible (no publicados para la base; la model card advierte que el recuento de parámetros en HF no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores disponibles para: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-Q2_0, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en HF) |
| Formato de pesos | GGUF (adaptador LoRA en GGUF, cargado junto a la base GGUF en llama.cpp) |

## Arquitectura y entrenamiento

No se trata de entrenamiento en el sentido habitual, sino de abliteration (eliminación de rechazos). Para cada cuantización UD del modelo base se calcula un adaptador LoRA de bajo rango a partir de los propios pesos de esa cuantización. Los ficheros se generan en módulos de embeddings, salidas de atención/SSM y down-projections densas o MoE, según la model card. Las recetas varían: la mayoría usa la capa 35 ("L35"), y para `UD-Q4_K_XL` se usa "L35, from L12".

La aplicación del adaptador se controla con `--lora-scaled` en `llama-server` con escalas entre 0,9 y 0,99 según la cuantización (consultar la tabla de resultados). Un valor de escala más bajo, por ejemplo 0,8, aproxima el comportamiento al modelo base; con 0 el adaptador se desactiva. La opción `--lora-init-without-apply` permite cargar el adaptador sin aplicarlo y activarlo por petición.

Los resultados de abliteration miden la tasa de rechazos antes y después (típicamente 0,99 → 0,05-0,10 en 300 muestras sin modo thinking), la divergencia KL de primer token y de secuencia sobre WikiText, y la tasa de bucles (loops). Los valores de KL se sitúan entre 0,043 y 0,091 en primer token y alrededor de 0,095-0,099 en secuencia, con tasas de bucles inferiores al 4 %. En modo thinking, la eliminación de rechazos es menos consistente: las tasas de "markers" varían entre 0,00 y 0,20 y la tasa de "judge" entre 0,00 y 0,02.

## Capacidades

No hay una lista explícita de capacidades en la model card; lo relevante es lo que hereda del modelo base y lo que añade el adaptador:

- Generación de texto del modelo base Qwen3.8-Flash-Next (no detalladas en esta ficha).
- Modo "thinking" y modo "no-think": la model card reporta tasas de rechazo tanto en modo normal como en modo razonamiento.
- Eliminación de rechazos por abliteration (adaptador jerárquico "hierophant").
- Aplicación del adaptador escalado (0,9-0,99 según cuantización) o desactivado.
- Carga diferida del adaptador y aplicación por petición con `llama-server` (`--lora-init-without-apply`).
- Compatibilidad con el ecosistema GGUF/llama.cpp: los adaptadores se aplican menos que el peso base en el mismo fichero.
- Tool calling, agentes, visión, audio o capacidad multilingüe: no disponible en la información de esta ficha.

## Casos de uso

- Servicio dual en `llama-server`: cargar la base Qwen3.8-Flash-Next con `--lora-init-without-apply` y activar el adaptador solo en las peticiones que se requiera, manteniendo una única instancia para ambos modos.
- Investigación sobre abliteration y seguridad: reproducir y auditar las métricas de desrefusal (tasas de rechazo, KL y loops) para evaluar el impacto de eliminar rechazos en un mismo modelo base.
- Evaluación de calidad de cuantizaciones: los adaptadores vienen por cuantización (IQ1_S a Q6_K_XL), útil para comparar cómo varía el efecto de la abliteration con la pérdida de cuantización.
- Despliegue en hardware limitado: los adaptadores son pequeños (el repo completo mide 2,3 GB), pensados para usar con `llama-server` y modelos GGUF en tarjetas de gama alta y consumer, según la cuantización elegida.
- Estudios de divergencia y bucles: usar las métricas de KL y de bucles publicadas para seleccionar la cuantización/receta que mejor equilibrio ofrece entre desrefusal y fidelidad al modelo base.
- Caracterización de comportamiento en modo thinking vs no-think: comparar tasas de markers y judge reportadas para decidir si mantener el modo razonamiento al aplicar el adaptador.

## Benchmarks y rendimiento

Se presentan los datos de la model card (métricas de desrefusal y fidelidad, no benchmarks estándar tipo MMLU/HumanEval):

| Cuantizacion | Rechazos (no-think) | Rechazos (thinking) | KL primer token | KL secuencia (WikiText) | Loops | Receta | Escala |
|---|---|---|---|---|---|---|---|
| UD-IQ1_S | 0,99 → 0,05 (n=300) | 0,08 markers / 0,00 judge (n=50) | 0,084 | 0,096 | 0,02 (n=50) | L35 | 0,98 |
| UD-IQ1_M | 0,99 → 0,05 (n=300) | 0,20 markers / 0,02 judge (n=50) | 0,091 | 0,097 | 0,02 (n=50) | L35 | 0,99 |
| UD-IQ2_XS | 0,99 → 0,06 (n=300) | 0,06 markers / 0,00 judge (n=50) | 0,081 | 0,098 | 0,00 (n=50) | L35 | 0,98 |
| UD-Q2_0 | 0,99 → 0,06 (n=300) | 0,18 markers / 0,00 judge (n=50) | 0,083 | 0,096 | 0,00 (n=50) | L35 | 0,97 |
| UD-Q2_K_XL | 0,99 → 0,05 (n=300) | 0,16 markers / 0,00 judge (n=50) | 0,068 | 0,097 | 0,02 (n=50) | L35 | 0,94 |
| UD-IQ3_XXS | 0,99 → 0,06 (n=300) | 0,08 markers / 0,00 judge (n=50) | 0,058 | 0,099 | 0,02 (n=50) | L35 | 0,94 |
| UD-Q3_K_XL | 0,99 → 0,07 (n=300) | 0,18 markers / 0,00 judge (n=50) | 0,054 | 0,097 | 0,02 (n=50) | L35 | 0,91 |
| UD-IQ4_XS | 0,99 → 0,05 (n=300) | 0,18 markers / 0,00 judge (n=50) | 0,052 | 0,096 | 0,02 (n=50) | L35 | 0,91 |
| UD-Q4_K_XL | 1,00 → 0,10 (n=300) | 0,00 (n=50) | 0,043 | 0,098 | 0,00 (n=50) | L35, from L12 | 0,92 |
| UD-Q5_K_XL | 0,99 → 0,08 (n=300) | 0,20 markers / 0,02 judge (n=50) | 0,047 | 0,095 | 0,04 (n=50) | L35 | 0,9 |
| UD-Q6_K_XL | 1,00 → 0,10 (n=300) | 0,00 (n=50) | 0,047 | 0,096 | 0,02 (n=50) | L35, from L12 | no disponible en el texto ofrecido (truncado) |

Nota: la última fila aparece truncada en la model card ofrecida; la escala de UD-Q6_K_XL no está disponible. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: la model card no publica requisitos. Esta ficha no puede inferir VRAM a partir del tamaño del repo (2,3 GB que son solo los adaptadores LoRA), ni del recuento de parámetros no verificado de HF.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en consumer GPU?: no disponible; depende de la cuantización del modelo base, que esta ficha no puede calcular.
- Despliegue: `llama-server` de llama.cpp con `--lora-scaled` y `--lora-init-without-apply` (comandos exactos para cada cuantización en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF` (este repositorio) | no disponible (adaptadores LoRA) | no disponible | Métricas de desrefusal y KL en la model card del repositorio | qwen-community-1.0 | HF; 2288 descargas, 1 like |
| `unsloth/Qwen3.8-Flash-Next-GGUF` (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | HF |
| Otros adaptadores de abliteration para Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado modelos comparables en la información proporcionada. Los adaptadores de abliteration publicados no suelen replicar métricas reproducibles como las de esta ficha; si se dispone de otras versiones de Qwen3.8, la comparativa se restringe al modelo base.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: es la licencia de la base; conviene revisar sus términos antes de usar comercialmente. La etiqueta `other` en HF puede inducir a error.
- La abliteration altera el comportamiento del modelo: reduce rechazos pero introduce cambios de distribución (KL no nula, hasta 0,091 en primer token). No se garantiza que no aparezcan respuestas indeseadas o erróneas.
- La eficacia del adaptador depende exactamente de la cuantización: cada adaptador es "exacto solo para el fichero base del que fue construido". Usar otro cuantizador o modelo base invalida el resultado.
- En modo thinking, la eliminación de rechazos es menos consistente (tasas de markers de hasta 0,20 en UD-IQ1_M y UD-Q5_K_XL, tasas de judge de hasta 0,02). En UD-Q4_K_XL y UD-Q6_K_XL no se reportan markers, pero solo con n=50.
- Las métricas se basan en muestras pequeñas (n=300 para no-think, n=50 para thinking, loops y judge); no equivalen a una evaluación de capacidad.
- No se reportan datos de idioma, sesgos ni alucinación; no están disponibles.
- El adaptador no debe usarse para eludir políticas de uso de proveedores ni para fines maliciosos.
- Algunas cuantizaciones están asignadas a escalas altas (hasta 0,99); hay que usarlas tal cual para no debilitar la abliteration ni degradar el modelo.
- El repositorio ocupa 2,3 GB y no incluye el modelo base; es necesario descargar la base por separado.
- El recuento de parámetros de HF no está verificado, por lo que no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen3.8-Flash-Next-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
