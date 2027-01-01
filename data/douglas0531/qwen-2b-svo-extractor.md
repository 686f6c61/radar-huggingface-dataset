# douglas0531/qwen-2B-SVO-extractor

## Resumen

El modelo `douglas0531/qwen-2B-SVO-extractor` es un ajuste fino con LoRA de Qwen3.5-2B orientado a la extracción de triplas sujeto-verbo-objeto (SVO) en portugués brasileño, aplicado principalmente a publicaciones de Instagram y a textos informativos. Lo desarrolla el usuario douglas0531 como una etapa de recaptura dentro del proyecto network-science-ppgec: primero un extractor basado en reglas con spaCy identifica los verbos que no han producido tripla, y el modelo recibe esa lista de verbos junto a la frase para generar las relaciones que faltan. No es un extractor SVO completo, sino un componente especializado que requiere la lista de verbos indicada en el prompt.

El modelo se distribuye en tres formatos: un GGUF cuantizado en 8 bits listo para Ollama (unos 2 GB), los archivos de plantilla y parámetros de conversación, y el adaptador LoRA aislado (67 MB) para usar con `peft` sobre Qwen3.5-2B. La base tiene alrededor de 2 000 millones de parámetros y el adaptador se entrenó con 3 853 ejemplos procedentes de PropBank.Br, Porttinari-base PropBank, DANTEStocks y anotaciones LLM de publicaciones de gobernadores. Su relevancia radica en que convierte una tarea de extracción estructurada en portugués en un flujo de despliegue sencillo vía Ollama, con un F1 de recaptura entre 55,9 y 72,5 según el conjunto evaluado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA sobre Qwen3.5-2B (no disponible la arquitectura interna detallada de Qwen3.5-2B) |
| Parámetros totales | No disponible (base Qwen3.5-2B; recuento de parámetros no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (GGUF q8_0); base entrenada en 4 bits durante el ajuste |
| Idiomas soportados | Portugués brasileño (etiqueta `pt`) |
| Licencia | Apache 2.0 (la misma que Qwen3.5-2B) |
| Formato de pesos | GGUF (q8_0), LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA con r=16, alpha=32 y dropout 0,05 aplicado sobre Qwen3.5-2B cuantizado en 4 bits. El entrenamiento duró 3 épocas, con tasa de aprendizaje 2e-4, tamaño de lote 16 y semilla 42, completándose en 79 minutos en una GPU de 4 GB de VRAM. Después del ajuste, el adaptador se fusionó a la base y se cuantizó a 8 bits en formato GGUF q8_0 para su uso con Ollama.

Los datos de entrenamiento suman 3 853 ejemplos con 3 311 triplas, repartidos en cuatro fuentes: PropBank.Br (1 047 ejemplos de noticias, licencia MIT), Porttinari-base PropBank (928, CC BY 4,0), DANTEStocks (975, tuits sobre bolsa, CC BY 4,0) y publicaciones anotadas con LLM de gobernadores en Instagram (903). La validación tiene 279 ejemplos (159 triplas) y el conjunto de prueba 907 ejemplos (439 triplas). En el 39 % de los ejemplos de entrenamiento la respuesta correcta es `NENHUMA`, es decir, que no hay relaciones nuevas. Las anotaciones originales de los tres corpus públicos se convirtieron al formato `(sujeto; verbo; objeto)` con el verbo en infinitivo y solo el núcleo del sujeto y del objeto en minúscula y singular. En la conversión a Ollama, 192 de 213 respuestas permanecieron idénticas a las del modelo antes de la conversión.

## Capacidades

- Extracción de tripletas SVO (sujeto-verbo-objeto) en formato `(sujeito; verbo; objeto)` a partir de frases en portugués brasileño y de una lista explícita de verbos indicados por el usuario.
- Reconocimiento de agente implícito en estructuras pasivas mediante la etiqueta `[agente implícito]`.
- Generación de la respuesta `NENHUMA` cuando ningún verbo indicado presenta relación nueva, capacidad aprendida en el 39 % de los ejemplos de entrenamiento.
- Uso de la frase anterior del post como contexto para resolver el sujeto de la frase actual.
- Soporte de conversación en formato chat (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints compatibles y despliegue vía Ollama con moderación del parámetro `think: false`.
- No soporta tool calling ni multi-step reasoning como capacidades declaradas; el uso es de extracción en un único paso.
- Capacidades multilingües limitadas al portugués brasileño; no hay otros idiomas declarados.

## Casos de uso

- Recaptura de relaciones en el pipeline del proyecto network-science-ppgec: tras la extracción basada en reglas con spaCy, el modelo recibe los verbos sin tripla y recupera las relaciones faltantes, alcanzando un F1 global de 67,2 en 45 publicaciones no incluidas en el entrenamiento.
- Análisis de redes de mención en publicaciones políticas: el modelo extrae relaciones `(sujeto; verbo; objeto)` de posts de gobernadores en Instagram, permitiendo construir grafos de entidades y acciones para analizar agendas políticas.
- Enriquecimiento de corpus periodísticos anotados: al estar ajustado sobre PropBank.Br y Porttinari-base PropBank, sirve para completar anotaciones de roles semánticos en noticias en portugués a partir de verbos candidatos.
- Extracción de eventos en tuits financieros: la fuente DANTEStocks aporta ejemplos de tuits sobre la bolsa, lo que permite recapturar relaciones de acciones y actores en textos breves de redes financieras.
- Anotación asistida de nuevos corpus: los resultados pueden combinarse con un juez (el autor menciona Gemma 4 31B, que sube el F1 auditado a 89,9) para revisar las tripletas antes de depositarlas.
- Clasificación de publicaciones sin relaciones nuevas: el modelo permite descartar automáticamente frases donde ningún verbo indicado produzca una relación nueva gracias a la etiqueta `NENHUMA`.
- Despliegue ligero en entornos con GPU pequeña: el modelo corre en un portátil con Ollama y GGUF de 2 GB, lo que permite su uso en prototipos de investigación sin infraestructura de gran escala.

## Benchmarks y rendimiento

F1 solo de la recaptura, por conjunto:

| PropBank.Br | Publicaciones de validación | Otros gobernadores | Porttinari-base | DANTEStocks | Raquel Lyra, otros posts |
|---:|---:|---:|---:|---:|---:|
| 72,5 | 71,4 | 61,7 | 60,8 | 57,5 | 55,9 |

Reglas + recaptura en 45 publicaciones de la gobernadora Raquel Lyra, que no entró en el entrenamiento (emparejamiento automático, sin juez):

| Modelo | Triplas nuevas | Correctas | F1 |
|---|---:|---:|---:|
| Sólo reglas | – | – | 53,7 |
| Qwen 4B sin entrenamiento | 140 | 43 (31 %) | 55,7 |
| Este modelo | 85 | 55 (65 %) | 67,2 |
| Gemma 4 31B | 86 | 72 (84 %) | 74,2 |

En el proyecto completo, con Gemma 4 31B como juez, el F1 auditado alcanza 89,9 (IC 95 % 86,9–92,6). No se han publicado resultados de benchmarks generales como MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB con la versión GGUF q8_0 (tamaño del archivo de 2 GB); no disponible la cifra de VRAM máxima durante la generación.
- GPU recomendadas: una GPU de 4 GB de VRAM fue la usada para el entrenamiento LoRA; para inferencia cabe en GPUs consumer de gama baja y en RTX 4090, A100 o H100 sin requisitos específicos documentados.
- Cabe en GPU consumer: sí, en GPU consumer con al menos 2–3 GB de VRAM disponibles; la model card informa de entrenamiento en una GPU de 4 GB.
- Opciones de despliegue: Ollama (según la model card, con `ollama pull hf.co/douglas0531/qwen-2B-SVO-extractor` y copia con `ollama cp` al nombre `svo-recaptura-qwen2b:v1`), además de `peft` con el adaptador LoRA sobre Qwen3.5-2B. No hay datos sobre vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 recaptura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen 2B + LoRA SVO) | 2B (base) | no disponible | 67,2 en 45 posts de prueba | Apache 2.0 | HF + Ollama |
| Qwen 4B sin entrenamiento | 4B | no disponible | 55,7 | según modelo base | no disponible |
| Gemma 4 31B | 31B | no disponible | 74,2 en el mismo conjunto | según modelo base | no disponible |
| Sólo reglas (spaCy) | – | – | 53,7 | MIT | componente del proyecto network-science-ppgec |

## Limitaciones y advertencias

- Aproximadamente una de cada tres tripletas nuevas está mal; el autor recomienda usar un juez o revisar a mano.
- La calidad cae en textos diferentes de los de entrenamiento (F1 de 72,5 en PropBank.Br frente a 55,9 en posts de Raquel Lyra).
- El entrenamiento se realizó una sola vez; no se ha medido la variación entre ejecuciones.
- Las anotaciones de publicaciones proceden de un LLM y carecen de verificación humana completa.
- La evaluación principal se hizo antes de la conversión a Ollama; en la conversión, 192 de 213 respuestas fueron idénticas.
- Parte del entrenamiento utilizó publicaciones públicas; aunque no se distribuyen aquí, el modelo podría reproducir fragmentos de ellas.
- Riesgo de alucinación: el modelo puede emitir tripletas sin soporte textual, en consonancia con la tasa de error observada.
- Limitación de licencia: Apache 2.0 permite uso comercial, aunque no se documenta la licencia de todos los conjuntos de datos anotados con LLM ni de los posts de Instagram utilizados en el entrenamiento.
- Es un componente especializado: no es un extractor SVO autónomo y precisa la lista de verbos indicados en el prompt con el texto exacto del entrenamiento.
- Debe usarse siempre `think: false` en Ollama; en caso contrario, el modelo consume el límite de tokens en razonamiento y devuelve contenido vacío.
- Idioma restringido al portugués brasileño; no se han documentado capacidades en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/douglas0531/qwen-2B-SVO-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto network-science-ppgec: https://github.com/douglasfragoso/network-science-ppgec
- Dataset PropBank.Br: https://huggingface.co/datasets/liaad/Propbank-BR
- Dataset Porttinari-base PropBank: https://sites.google.com/icmc.usp.br/poetisa/porttinari-base-propbank
- Dataset DANTEStocks: https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks
