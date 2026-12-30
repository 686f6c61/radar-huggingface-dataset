# InfronAI/Qwen2.5-7B-Instruct-Finance

## Resumen

InfronAI/Qwen2.5-7B-Instruct-Finance es un ajuste supervisado (SFT) de Qwen/Qwen2.5-7B-Instruct orientado a razonamiento de dominio financiero. Lo publica InfronAI en Hugging Face bajo licencia Apache 2.0, con pesos en safetensors y Metadatos de 7.615.616.512 parametros. Se trata de un decoder transformer denso en BF16, con el mismo tokenizador y plantilla de chat del modelo base.

El modelo no introduce arquitectura nueva: el aporte es el procedimiento de datos CAPS, con menos de 720 ejemplos sinteticos en ingles de razonamiento financiero derivados de 90 items fuente, revisados con calculo de referencia y comprobaciones aritmeticas en Python. El autor reporta que en 100 preguntas fijas de FinanceReasoning Hard la precision pasa de 10/100 a 35/100. El repositorio conserva el checkpoint de epoca 1, paso 45, dentro de un plan de cinco epocas.

Su relevancia actual es metodologica: demuestra que un ajuste pequeno y trazado puede mejorar de forma medible el razonamiento de dominio sobre un instruct generalista sin post-entrenamiento adicional, aunque la propia model card advierte que esos 100 items se usaron repetidamente en desarrollo, sin particion de validacion, por lo que las cifras no estiman generalizacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (familia Qwen2, segun etiqueta `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos BF16; no se enumeran cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, 15.2 GB de repositorio; checkpoint BF16) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: transformer decoder denso, formato conversacional, con la plantilla de chat original del base. El repositorio incluye la plantilla de chat sin modificaciones y los 7.615.616.512 parametros completos en BF16.

El entrenamiento fue un ajuste supervisado completo (full SFT) partiendo de Qwen/Qwen2.5-7B-Instruct en la revision `a09a35458c702b33eeacc393d103063234e8bc28`. Los datos consisten en 720 ejemplos sinteticos de razonamiento financiero en ingles generados por el procedimiento CAPS a partir de 90 items fuente. Cada ejemplo incluye una resolucion trabajada y una respuesta final. La preparacion combino borradores de dos checkpoints financieros previos con calculos de referencia, ediciones locales revisadas por `infron/a-6.3` y comprobaciones aritmeticas en Python; el autor advierte expresamente que verificar la aritmetica no garantiza que la derivacion sea correcta. Hiperparametros: AdamW, batch size 16, lr pico 5e-6, 12 pasos de warmup, decaimiento coseno, weight decay 1e-4 y 304.027 tokens supervisados por epoca. El checkpoint publicado corresponde a epoca 1, paso 45, de un plan de cinco epocas. No se documenta RLHF, DPO ni otra fase de alineamiento posterior.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla de chat de Qwen2.5.
- Razonamiento financiero de respuesta numerica o booleana: el propio sistema de evaluacion del autor valida la respuesta final con tolerancia numerica relativa del 0,2 % o coincidencia booleana exacta.
- Resolucion de problemas con varios pasos y una solucion trabajada antes de la respuesta final, sin que se inyecte una instruccion adicional para mostrar el desarrollo.
- Complementos registrados en la model card sobre el mismo linaje CAPS: matematica (+11,7 pp), codigo (+6,0 pp), medicina (+33,0 pp) y derecho (+12,0 pp) frente al base, aunque las cifras corresponden a otros checkpoints del mismo procedimiento, no a este.
- Integracion con text-generation-inference y pipelines de transformers; etiquetas de endpoints compatibles en el Hub.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Resolucion de ejercicios financieros con respuesta verificable: el modelo devuelve una solucion trabajada y un valor final; para validacion automatica, la respuesta puede enrutarse a un comprobador aritmetico (como el usado en su evaluacion) con tolerancia numerica relativa del 0,2 %.
- Preevaluacion de calculos financieros en herramientas internas: el modelo actua como primer borrador de derivaciones (interes compuesto, valor presente, ratios) que un analista o un script en Python confirma despues; encaja por su specializacion en respuestas numericas cortas.
- Generacion de preguntas de practica con solucion: al producir siempre una resolucion y una respuesta final, sirve para construir bancos de ejercicios financieros en ingles con pares pregunta-resolucion.
- Componente de un router de dominios: dado que la model card reporta ganancias especificas en finanzas frente al base, puede usarse como rama especializada para consultas financieras detectadas por un clasificador previo, manteniendo el base para el resto.
- Reformateo de extractos o datos contables en explicaciones paso a paso: convierte datos tabulares pegados en el prompt en una derivacion textual, siempre que el resultado se valide con reglas de negocio externas.
- Benchmarking interno de tecnicas de datos sinteticos: reproduce la comparativa base frente a CAPS con el mismo protocolo de 100 prompts y scorer, de modo que un equipo pueda medir el aporte real del ajuste en su propio entorno.
- Base para un segundo ajuste de dominio en otro sector: el protocolo (90 items fuente, 720 ejemplos, verificacion aritmetica) es replicable en banca, contabilidad o seguros con el mismo presupuesto de computo.

## Benchmarks y rendimiento

Los unicos datos publicados son del protocolo FinanceReasoning Hard del autor: 100 prompts fijos, una completacion por pregunta, comparacion de la respuesta final con tolerancia relativa del 0,2 % o coincidencia booleana exacta.

| Benchmark | Base Qwen2.5-7B-Instruct | Este checkpoint | Diferencia |
|---|---|---|---|
| FinanceReasoning Hard (100 prompts, aciertos) | 10/100 (10,0 %) | 35/100 (35,0 %) | +25,0 pp |

| Dominio (linaje CAPS, otros checkpoints del procedimiento) | Base | CAPS | Ganancia |
|---|---|---|---|
| Math | 62,8 % | 74,4 % | +11,7 pp |
| Code | 16,0 % | 22,0 % | +6,0 pp |
| Finance | 10,0 % | 35,0 % | +25,0 pp |
| Medicine | 28,0 % | 61,0 % | +33,0 pp |
| Law | 72,0 % | 84,0 % | +12,0 pp |

No se han publicado resultados MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor indica que las 100 preguntas se usaron repetidamente para desarrollo y comparacion de checkpoints, sin particion de validacion, por lo que estas cifras no estiman generalizacion independiente.

## Requisitos de hardware

- Pesos BF16 completos: 7.615.616.512 parametros, aproximadamente 15,2 GB de checkpoint y del orden de 16 GB de VRAM solo para pesos, mas cache KV; no se proporcionan medidas de memoria por longitud de contexto.
- GPU recomendadas para BF16: una A100 40 GB, H100 o L40S permiten inferencia con margen; en consumer, una RTX 4090 (24 GB) es el minimo practico en BF16 y conviene cuantizar para contextos largos.
- Cuantizacion: el repositorio solo publica BF16; no se han publicado cuantizaciones GGUF ni AWQ/GPTQ. Con cuantizacion de 8 bits o 4 bits (a generar por el usuario) el modelo encajaria en GPUs consumer de 16 GB o 8-12 GB, respectivamente, pero no hay cifras verificadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). vLLM, llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfronAI/Qwen2.5-7B-Instruct-Finance | 7,62 B (denso) | no disponible | 35/100 en FinanceReasoning Hard (100 prompts) | Apache 2.0 | Hugging Face, pesos safetensors BF16 |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,62 B (denso) | no disponible en la informacion | 10/100 en el mismo set | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Otros checkpoints CAPS de InfronAI (medicina, derecho, codigo, matematicas) | 7,62 B (denso) | no disponible | 61 % medicina, 84 % derecho, 22 % codigo, 74,4 % matematica (sets propios del paper) | Apache 2.0 | referenciados en la model card del autor |
| Alternativas de 7B orientadas a finanzas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es con el base: misma arquitectura, mismo numero de parametros, misma licencia, pero la model card solo reporta superioridad en el protocolo interno de 100 preguntas financieras.

## Limitaciones y advertencias

- Toda la evaluacion se hizo sobre 100 preguntas reutilizadas durante el desarrollo, sin split de validacion; las cifras de 35/100 no estiman generalizacion independiente.
- El autor advierte que el modelo de investigacion puede cometer errores factuales, de razonamiento y de calculo; la verificacion aritmetica del dataset no garantiza derivaciones correctas.
- El entrenamiento uso 720 ejemplos sinteticos en ingles de 90 items fuente: la cobertura de conceptos financieros es estrecha y puede producir sobreajuste a los patrones de ese conjunto.
- Solo se declara ingles; no hay soporte documentado para castellano ni otros idiomas.
- No se proporciona la longitud de contexto; no debe asumirse la del base sin verificarla.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantia de idoneidad: no es un modelo valido como fuente de asesoramiento financiero sin supervision humana.
- El checkpoint publicado es intermedio en un plan de cinco epocas (epoca 1, paso 45); no es el resultado final del entrenamiento.
- A pesar de la licencia Apache 2.0, las etiquetas del Hub solo listan `en` y no hay datos de sesgo ni de seguridad publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Finance
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de resultados (pass@1 por dominio): https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Finance/blob/main/figure_pass_at_1.png
- Figura vectorial: https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Finance/blob/main/figure_pass_at_1.pdf
- Revisor de datos citado en la model card: `infron/a-6.3` (no se proporciona URL)
- Paper de CAPS, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
