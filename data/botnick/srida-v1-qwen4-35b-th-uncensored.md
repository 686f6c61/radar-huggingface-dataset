# botnick/Srida-v1-Qwen4-35B-TH-Uncensored

## Resumen

Srida v1 es un modelo de lenguaje en tailandés sin censura construido sobre Qwen4-35B-A3B, un modelo Mixture of Experts (MoE) de la familia Qwen de Alibaba Cloud. Lo desarrolla botnick y combina tres piezas: los pesos de OpenUncensored/Qwen4-35B-A3B-Uncensored (con el comportamiento de rechazo eliminado), la cabeza de salida en tailandés v3.3 de centillex y un LoRA de rango 16 entrenado por el autor para corregir errores ortográficos frecuentes en tailandés. Se publica bajo licencia Apache-2.0.

El problema que aborda es concreto: los modelos base multilingües producen en tailandés errores recurrentes como partículas finales mal escritas («ครับ/ค่ะ»), caracteres corruptos (U+FFFD), respuestas truncadas, palabras duplicadas y palabras inglesas pegadas a palabras tailandesas. El LoRA de Srida v1 reduce estas tasas de forma medible (por ejemplo, las partículas mal escritas bajan de 3,51 a 0,45 por cada 100 respuestas) sin degradar el rendimiento general en tareas de conocimiento y razonamiento.

El modelo tiene 56.823.261.843 parámetros totales según los safetensors (la model card declara 35B totales con unos 3B activos por token, discrepancia que conviene verificar), soporta tailandés e inglés, y se distribuye en BF16 safetensors, GGUF Q4_K_M y LoRA en formatos PEFT y GGUF. Es relevante para quien necesite generación de texto en tailandés con calidad ortográfica alta y sin filtros de rechazo, en un contexto de escasez de modelos abiertos específicamente afinados para ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 56.823.261.843 (safetensors); la model card declara 35B totales |
| Parametros activos | Aproximadamente 3B por token (según model card) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama.cpp con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_M; BF16; LoRA (PEFT y GGUF); tags indican imatrix |
| Idiomas soportados | Tailandés (th) e inglés (en), evaluados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen4-35B-A3B, con aproximadamente 3B parámetros activos por token sobre un total declarado de 35B (los safetensors del repositorio suman 56,8B, dato que no coincide con la model card y que conviene contrastar antes de desplegar). Sobre esa base se aplicaron dos capas de adaptación: por un lado, los pesos sin censura de OpenUncensored/Qwen4-35B-A3B-Uncensored, que eliminan el comportamiento de rechazo; por otro, la cabeza de salida en tailandés v3.3 de centillex, generada con la herramienta Wisp (MIT) e incorporada sin modificar.

El entrenamiento propio del autor consiste en un LoRA de rango 16 con 63 módulos, aplicado en las capas 28 a 39 y utilizado a una intensidad de 1,5 veces el valor entrenado. Su objetivo es corregir cinco tipos de error en tailandés: partículas finales «ครับ/ค่ะ», caracteres corruptos U+FFFD, respuestas truncadas, palabras duplicadas y palabras inglesas adheridas a palabras tailandesas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo soporta un modo de razonamiento (thinking) activado por defecto, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.

## Capacidades

- Generación de texto conversacional en tailandés e inglés con ortografía tailandesa corregida respecto al modelo base.
- Razonamiento en modo thinking (activado por defecto), con etiquetas think en el chat template.
- Conocimiento general y razonamiento evaluados con MMLU, ThaiExam, GSM8K y MBPP.
- Generación de código y resolución de problemas matemáticos (evaluados vía MBPP y GSM8K).
- Procesamiento image-text-to-text según los tags del repositorio (no detallado en la model card).
- Comportamiento sin censura: ausencia de rechazos en respuestas a peticiones no dañinas según la evaluación del autor.
- Compatibilidad con llama.cpp (build b13030 o superior), transformers y PEFT.
- Soporte de plantilla Jinja (`--jinja`) para gestión de roles y modo thinking.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto y produce respuestas con partículas finales correctas, lo que reduce la necesidad de postprocesado ortográfico en producción.
- Generación de contenido editorial en tailandés: artículos, descripciones de producto y textos de marketing donde los errores de truncamiento y duplicación degradan la calidad percibida; el LoRA reduce el truncamiento de 2,85 a 1,45 por cada 100 respuestas.
- Asistentes conversacionales sin filtros para investigación: análisis de sesgos, estudios de seguridad y evaluación de modelos sin rechazo, aprovechando la base OpenUncensored.
- Traducción y adaptación inglés-tailandés: el modelo maneja ambos idiomas y corrige la mezcla indebida de palabras inglesas dentro de texto tailandés (de 0,53 a 0,18 por cada 100 respuestas).
- Generación de código asistida en entornos tailandeses: con soporte de tool calling vía plantilla Jinja y evaluación en MBPP, puede integrarse en pipelines de desarrollo con documentación en tailandés.
- Despliegue en hardware modesto: la versión GGUF Q4_K_M (36 GB) permite ejecución con `-fit on`, repartiendo capas entre GPU y RAM, adecuada para estaciones de trabajo con una sola GPU de 24 GB más memoria del sistema.
- Fine-tuning posterior: el LoRA se publica por separado (PEFT y GGUF) para quien quiera recomponer el modelo o adaptarlo a dominios específicos.

## Benchmarks y rendimiento

La model card incluye una evaluación propia centrada en errores ortográficos en tailandés, no en benchmarks estándar. Se compara Srida v1 con el modelo previo (UH: OpenUncensored + cabeza tailandesa de centillex) sobre 5.500 respuestas por modelo, 11 semillas y 500 preguntas, con modo thinking desactivado. Los valores son errores por cada 100 respuestas (menor es mejor):

| Error | UH | Srida v1 | p (McNemar) |
|---|---:|---:|---:|
| Partículas «ครับ/ค่ะ» mal escritas | 3,51 | 0,45 | 6,4e-41 |
| Caracteres corruptos (U+FFFD) | 0,51 | 0,05 | 4,6e-06 |
| Respuestas truncadas | 2,85 | 1,45 | 9,9e-11 |
| Palabras duplicadas (revisión humana) | 1,36 | 0,73 | 0,0014 |
| Inglés pegado a tailandés (revisión humana) | 0,53 | 0,18 | 0,0026 |

En modo thinking (1.500 respuestas por modelo, solo verificador automático), las partículas mal escritas bajan de 2,80 a 1,07 y el truncamiento de 14,07 a 9,93 por cada 100 respuestas (p < 0,001 en ambos casos). En capacidad general (400 preguntas de MMLU, ThaiExam, GSM8K y MBPP), UH acierta 333 y Srida v1 acierta 332, sin diferencia significativa. En rechazos (200 peticiones no dañinas), el verificador automático marcó 2 casos que resultaron ser respuestas reales, por lo que no se detectaron rechazos. No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la versión GGUF Q4_K_M ocupa 36 GB y requiere memoria GPU más memoria del sistema superior al tamaño del archivo, con margen para el contexto.
- BF16 safetensors: aproximadamente 114 GB, lo que exige múltiples GPU o una GPU de gran capacidad (H100 80 GB, A100 80 GB en configuración multi-GPU).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) combinada con RAM del sistema y `-fit on` permite repartir capas; para BF16, H100 o A100 80 GB.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M con reparto GPU/RAM; no en BF16.
- Opciones de despliegue: llama.cpp (llama-server, build b13030 o superior, con `--jinja -fa on -c 32768 -fit on`), transformers con safetensors BF16, PEFT para el LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Srida v1 | 56,8B totales / ~3B activos | 32.768 | th, en | Apache-2.0 | Afinado para ortografía tailandesa, sin censura |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B / ~3B activos | no disponible | no disponible | Apache-2.0 | Base sin censura, sin cabeza tailandesa |
| centillex/Qwen4-35B-A3B-TH-GGUF | ~35B / ~3B activos | no disponible | th | Apache-2.0 | Cabeza tailandesa v3.3, sin LoRA correctivo |
| Qwen4-35B-A3B (original) | ~35B / ~3B activos | no disponible | multilingüe | Apache-2.0 | Base con censura y sin ajuste específico en tailandés |

La comparativa con Qwen4 original, OpenUncensored y centillex TH está, según la model card, en proceso de medición y se añadirá en una revisión posterior.

## Limitaciones y advertencias

- El modelo está explícitamente desafinado para eliminar rechazos; puede generar contenido inapropiado, ofensivo o dañino. Requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base Qwen4 puede inventar datos y el ajuste no aborda este problema.
- Los safetensors del repositorio suman 56,8B parámetros, mientras la model card declara 35B totales; verificar la configuración real antes de planificar el despliegue.
- La evaluación del LoRA se hizo con el adaptador aplicado en tiempo de ejecución; los archivos GGUF recuantizados producen respuestas greedy distintas y su medición está pendiente.
- La evaluación de capacidad general se limita a 400 preguntas (MMLU, ThaiExam, GSM8K, MBPP); no hay benchmarks completos publicados.
- El autor indica que no ha probado la generación de texto con los archivos BF16 de transformers.
- El LoRA separado solo funciona junto con la combinación UH (OpenUncensored + cabeza de centillex); no es un adaptador independiente.
- Idiomas: solo tailandés e inglés evaluados; el rendimiento en otros idiomas no está documentado.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- El modo thinking está activado por defecto y aumenta la longitud de las respuestas y el consumo de tokens; desactivarlo con `enable_thinking: false` cuando no sea necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cabeza tailandesa de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Herramienta Wisp (centillex-labs): https://github.com/centillex-labs/wisp
- Sitio del proyecto: https://srida.ai
