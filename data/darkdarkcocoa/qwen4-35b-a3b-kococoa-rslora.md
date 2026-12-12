# darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA

## Resumen

KoCocoa-rsLoRA es un adaptador LoRA de rango estabilizado (rsLoRA) desarrollado por el usuario darkdarkcocoa para el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador no es un modelo independiente: se trata de un fichero PEFT de 17.313.792 parámetros (33,05 MB en formato GGUF F16) que se acopla sobre el modelo base para especializarlo en coreano e inglés.

El problema que aborda es la contaminación de escritura cruzada en la generación en coreano: según el autor, el modelo base filtra caracteres Hanzi, Kana, cirílico y otras escrituras en el 48,8 % de las respuestas a KoMT-Bench, además de producir empalmes de inglés a mitad de palabra. El adaptador aplica una penalización de pureza enmascarada exclusivamente a posiciones objetivo en Hangul, reduciendo la fuga al 1,2 % sin degradar inglés, código, JSON ni tool calling.

Es relevante para equipos que despliegan Qwen4-35B-A3B en productos bilingües coreano-inglés y necesitan eliminar la fuga de escrituras sin reentrenar el modelo completo ni apilar múltiples LoRA auxiliares. Se distribuye bajo licencia Apache 2.0 en formatos GGUF y PyTorch PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA (PEFT) sobre transformer MoE híbrido Qwen4-35B-A3B |
| Parametros totales | 17.313.792 (adaptador); el modelo base declara 35B-A3B |
| Parametros activos | 3B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | GGUF F16 (adaptador de 33,05 MB); compatible con bases Q4_K_M, Q6_K, Q8_0, IQ3_XXS |
| Idiomas soportados | ko, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (F16, bit-exact) |

## Arquitectura y entrenamiento

El adaptador emplea rsLoRA (rank-stabilized LoRA), una variante de LoRA que escala el factor de rango para estabilizar el entrenamiento en rangos mayores. Se aplica sobre Qwen4-35B-A3B, un modelo base de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador añade 17.313.792 parámetros entrenables y se distribuye como fichero PEFT independiente que se acopla en tiempo de inferencia, sin necesidad de fusionar pesos ni descargar de nuevo el modelo completo.

La innovación técnica central es la penalización de pureza enmascarada a posiciones Hangul: durante el entrenamiento se suprimen 92.984 tokens de escrituras no coreanas ni inglesas (Hanzi, Kana, cirílico, árabe, tailandés, devanagari) únicamente en posiciones objetivo en Hangul, lo que reduce la masa de probabilidad extranjera un 92,4 % en validación coreana retenida. El autor declara que la penalización no afecta a posiciones en inglés o código, por lo que la degradación en esas tareas es nula. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en coreano e inglés con supresión de fuga de escrituras no latinas ni Hangul (1,2 % de fuga en KoMT-Bench completo).
- Comprensión lectora en coreano: 92,00 % de accuracy en Belebele coreano fuera de distribución.
- QA extractiva en coreano: 84,00 % EM y 93,70 F1 en KorQuAD 1.0.
- Traducción inglés-coreano sin distorsión de pureza declarada.
- Generación de código Python y esquemas JSON sin degradación declarada (0.00000 de gradiente de pureza en EN/código).
- Tool calling nativo con sintaxis `<tool_call>` y llamadas paralelas, declarado al 100 % de retención.
- Razonamiento en modos low, high y xhigh, declarado al 100 % de retención.
- Compatibilidad con bases no censuradas o abliterated (dealignai, Heretic) sin reintroducir rechazos.

## Casos de uso

- Atención al cliente en coreano: el adaptador elimina la aparición de Hanzi o Kana en respuestas generadas, lo que evita respuestas incoherentes o con caracteres ilegibles para usuarios coreanos en conversaciones multi-turno.
- Asistentes bilingües coreano-inglés: al mantener el rendimiento en inglés y en traducción EN-KO, permite un único despliegue para soporte en ambos idiomas sin apilar LoRA adicionales.
- Generación de código en producción: la retención del 100 % en Python y JSON permite integrar el modelo en pipelines de CI/CD y en herramientas de autocompletado sin que la especialización coreana interfiera.
- Agentes con tool calling: la compatibilidad declarada con llamadas paralelas `<tool_call>` lo hace apto para orquestadores de agentes que necesiten razonamiento multi-paso en coreano e inglés.
- Extracción de información de documentos coreanos: con 84 % EM en KorQuAD, es adecuado para pipelines de QA extractiva sobre corpus coreanos (contratos, informes, normativa).
- Despliegue en hardware limitado: el adaptador de 33,05 MB se acopla sobre bases cuantizadas IQ3_XXS (~14 GB de VRAM), lo que permite servir el modelo en una única GPU de gama alta de consumo.
- Moderación y análisis de contenido en coreano: la neutralidad ante rechazos permite clasificar o resumir contenido sensible sin respuestas de evasión.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | KoCocoa-rsLoRA | Base (stock) | LPFchan |
|---|---|---|---|---|
| Belebele coreano (OOD, n=300) | Accuracy | 92,00 % | 81,00 % | 81,67 % |
| KorQuAD 1.0 dev (n=300) | Exact Match | 84,00 % | 61,67 % | no disponible |
| KorQuAD 1.0 dev (n=300) | Char F1 | 93,70 | no disponible | no disponible |
| KoMT-Bench completo (n=80) | Clean Korean Rate | 98,8 % (1,2 % fuga) | 48,8 % fuga | 3,8 % fuga (con LangLock-KO) |

El autor declara además una retención del 100 % en razonamiento (low/high/xhigh), código Python ejecutado en vivo, tool calling paralelo y traducción EN-KO.

## Requisitos de hardware

- VRAM estimada: el adaptador añade solo 33,05 MB; el requisito real lo marca el modelo base. Con cuantización IQ3_XXS (GSQ-RCO) se declaran ~14 GB de VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para precisión completa del base; RTX 4090 (24 GB) viable con cuantizaciones IQ3_XXS o Q4_K_M.
- Cabe en GPU de consumo: sí, con cuantizaciones de 3-4 bits en tarjetas de 16-24 GB (RTX 4080, 4090, RTX 3090).
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp (ruta GGUF); transformers y vLLM (ruta PEFT/PyTorch).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| KoCocoa-rsLoRA (este) | 17,3 M (adaptador) | no disponible | Pureza KO+EN | Apache 2.0 | PEFT + GGUF |
| LPFchan | no disponible | no disponible | Pureza coreana | no disponible | LoRA |
| LangLock-KO | no disponible | no disponible | Pureza coreana | no disponible | LoRA |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Multilingüe general | Apache 2.0 | safetensors, GGUF |

El autor compara principalmente contra el modelo base y contra la combinación LPFchan + LangLock-KO, sobre la que declara una mejora de fuga del 3,8 % al 1,2 %. No se dispone de datos de benchmarks de alternativas independientes en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); no han pasado una evaluación independiente.
- El adaptador solo cubre coreano e inglés: no mejora ni está diseñado para otros idiomas, y podría degradar el rendimiento en lenguas distintas si se usa como sustituto del base multilingüe.
- La longitud de contexto efectiva depende del modelo base y no se especifica en la información disponible.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo mitiga.
- Aunque se declara neutral ante rechazos, no se especifican evaluaciones de sesgo ni de seguridad; conviene auditar antes de uso en producción.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial está sujeto también a la licencia y condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- Compatibilidad declarada con bases cuantizadas y abliterated, pero no se detallan pruebas exhaustivas para todas las combinaciones.

## Enlaces

- Hugging Face: https://huggingface.co/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KorQuAD 1.0: https://huggingface.co/datasets/squad_kor_v1
- Licencia: https://huggingface.co/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA/blob/main/LICENSE
