# HiggsQi/essay-humanizer

## Resumen

Essay Humanizer es una suite de adaptadores LoRA y pesos cuantizados para la humanizacion de textos academicos y ensayos argumentativos en chino. La desarrolla el usuario HiggsQi y se distribuye sobre tres modelos base de la familia Qwen: Qwen3.5-4B-Base, Qwen3.5-9B-Base y Qwen4-35B-A3B. El objetivo del modelo es reescribir borradores generados por LLM, rigidos y formulaicos, para convertirlos en prosa idiomatica y natural, preservando de forma estricta cifras, anos, unidades fisicas, terminos tecnicos y citas academicas.

La relevancia actual del proyecto reside en su enfoque de alineacion en dos ejes: por un lado, reducir la probabilidad de deteccion por clasificadores AIGC externos; por otro, mantener una calidad de prosa evaluada por un critico independiente. La version 2.0 incorpora tecnicas de RFT on-policy, ORPO con negativos duros y GRPO online con critico co-residente, aplicadas a los tres niveles de tamano.

El modelo se publica bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma chino (zh). La suite incluye artefactos en formato GGUF (Q8_0 y Q4_K_M) y LoRA en BF16, con tamanos que van desde los 4,61 GB del 4B cuantizado hasta los 27,5 MB del adaptador del 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre modelos base Qwen (familia Qwen3.5 y Qwen4); el tier 35B-A3B es un modelo MoE |
| Parametros totales | 4.326.350.848 (tier 4B, segun safetensors); tiers 9B y 35B-A3B no disponibles en detalle |
| Parametros activos | no disponible (el tier 35B-A3B es MoE; numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4B), Q4_K_M (9B), LoRA BF16 (9B y 35B-A3B) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA PEFT), GGUF |

## Arquitectura y entrenamiento

La suite se construye como adaptadores PEFT (LoRA) sobre tres modelos base de Qwen. El tier 4B parte de Qwen3.5-4B-Base, el tier 9B de Qwen3.5-9B-Base y el tier 35B-A3B de Qwen4-35B-A3B, un modelo con arquitectura MoE. Los adaptadores se distribuyen en BF16 y, en el caso del 4B y el 9B, tambien como pesos GGUF cuantizados para inferencia local.

El entrenamiento combina varias fases de alineacion. La version 1.0 emplea ORPO como base. La version 1.1 introduce enrutamiento dual por genero, con un modo especifico para resumenes de revistas cientificas chinas segun la norma GB/T 6447. La version 1.2 anade alineacion anti-degradacion con ORPO filtrado por critico. La version 2.0 incorpora RFT on-policy best-of-4, ORPO con negativos duros y GRPO online con un critico co-residente, aplicado a los tres tiers. El modelo incluye un critico de estilo de 9B (Style-Critic 9B) que actua como evaluador de calidad de prosa y como filtro de defectos graves. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Reescritura de ensayos argumentativos en chino para eliminar el estilo formulaico propio de los LLM.
- Humanizacion de resumenes academicos de ciencia, tecnologia e ingenieria conforme a GB/T 6447.
- Preservacion estricta de cifras, anos, unidades fisicas, terminos tecnicos y citas academicas durante la reescritura.
- Enrutamiento dual por genero: modo 1 para ensayos y modo 2 para resumenes STEM.
- Reduccion de mezcla de palabras en ingles en el texto de salida (0/104 en la version 1.2).
- Mitigacion de cadenas de comas y frases mal construidas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al chino; no se declaran otros idiomas.

## Casos de uso

- Preparacion de manuscritos para revistas cientificas chinas: el modelo reescribe resumenes generados por LLM segun el formato GB/T 6447 y conserva todas las cifras y unidades, lo que reduce el riesgo de rechazo editorial por estilo artificial.
- Edicion de ensayos de opinion y politicas publicas: dado un borrador con estructura formulaica, el modelo lo transforma en prosa idiomatica manteniendo los datos estadisticos citados.
- Deteccion y correccion de estilo AIGC en documentos internos: se puede usar como paso de postprocesado en pipelines de redaccion asistida para bajar la probabilidad de clasificacion como texto generado.
- Normalizacion de textos academicos heredados: reescritura de resumenes antiguos o traducidos automaticamente para adaptarlos al registro de revistas chinas.
- Control de calidad editorial automatizado: integrado con el Style-Critic 9B, permite filtrar borradores que no cumplen los umbrales de calidad de prosa antes de la revision humana.
- Generacion de variantes de un mismo texto para revision: el modelo permite producir versiones alternativas de un parrafo manteniendo la fidelidad numerica, util en procesos de edicion colaborativa.
- Formacion y evaluacion de redactores: uso del modelo como referencia de estilo humano en talleres de escritura academica en chino.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la version 2.0 sobre tres conjuntos ciegos de 52 articulos en total (abstract_20, bench_12 y essay_20). La metrica AIGC es la probabilidad media de deteccion (menor es mejor); la calidad se mide con Style-Critic 9B sobre 100.

| Modelo (v2.0) | abstract_20 AIGC / humano / calidad | bench_12 AIGC / humano / calidad | essay_20 AIGC / humano / calidad | Pase humano 52 articulos | Defectos graves |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base v2.0 GRPO | 0,0152 (20/20) / 94,10 | 0,0239 (12/12) / 82,85 | 0,0170 (20/20) / 78,12 | 52/52 (100,0%) | 0/52 |
| Qwen4-35B-A3B v2.0 | 0,0768 (20/20) / 94,21 | 0,0940 (11/12) / 83,63 | 0,0433 (19/20) / 79,70 | 50/52 (96,2%) | 0/52 |
| Qwen3.5-9B-Base v2.0 GRPO | 0,0868 (18/20) / 94,09 | 0,0339 (12/12) / 81,64 | 0,0220 (20/20) / 76,47 | 50/52 (96,2%) | 1/52 |
| Qwen3.5-9B-Base v2.0 Route 1 | 0,0598 (19/20) / 93,94 | 0,0321 (12/12) / 81,55 | 0,0196 (20/20) / 76,69 | 51/52 (98,1%) | 1/52 |

La verificacion consolidada de los 156 textos generados por los tiers 4B GRPO, 9B GRPO y 35B Route 1 (43.420 caracteres) reporta un 100,0% de clasificacion humana, AIGC global de 0,0197, 0/156 incidentes de mezcla con ingles y 100% de retencion numerica verificada.

## Requisitos de hardware

- Tier 4B en Q8_0 (4,61 GB): inferencia local en GPU consumer con 8 GB de VRAM; es la opcion recomendada para equipos modestos.
- Tier 9B en Q4_K_M (5,83 GB): cabe en GPUs consumer de 8-12 GB de VRAM; opcion equilibrada para uso local.
- Tier 35B-A3B: el adaptador LoRA ocupa 27,5 MB, pero requiere el modelo base Qwen4-35B-A3B, pensado para despliegue en nube con GPUs de centro de datos (A100, H100) o multiples GPUs consumer.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para los modelos base con adaptadores LoRA en BF16.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Essay Humanizer (esta ficha) | 4B / 9B / 35B-A3B | no disponible | Humanizacion de textos academicos en chino | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | 4B | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |
| Qwen3.5-9B-Base | 9B | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B | 35B (MoE) | no disponible | Modelo base generalista MoE | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras suites de humanizacion de texto en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino; no se declaran capacidades en otros idiomas.
- Los benchmarks de deteccion AIGC son dependientes del clasificador externo empleado; los resultados pueden no transferirse a otros detectores.
- La evaluacion de calidad de prosa la realiza un critico propio (Style-Critic 9B), lo que introduce un sesgo de auto-evaluacion.
- La retencion numerica del 100% se ha verificado en los conjuntos de prueba publicados; no hay garantia fuera de ese dominio.
- El tier 35B-A3B requiere el modelo base completo de 35B, con el coste de hardware asociado.
- No se documentan sesgos especificos, pero al ser un modelo entrenado en chino puede heredar sesgos de los datos de Qwen.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/HiggsQi/essay-humanizer
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
