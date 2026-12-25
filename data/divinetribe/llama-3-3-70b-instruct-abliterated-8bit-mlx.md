# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantizacion en 8 bits, en formato MLX, del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, a su vez derivado de Llama 3.3 70B Instruct de Meta. Lo publica el usuario divinetribe en Hugging Face y esta pensado para ejecucion local en Apple Silicon (MacBook, Mac Studio) mediante la libreria mlx-lm. El objetivo de esta variante "abliterated" es reducir los rechazos del modelo original ante peticiones sensibles, manteniendo el comportamiento instructivo de la familia Llama 3.3.

El modelo conserva la arquitectura transformer densa de 70.000 millones de parametros de Llama 3.3, con pesos almacenados a 8 bits para reducir el espacio en disco a 75,0 GB y hacer viable la inferencia en memoria unificada de equipos Apple. La informacion disponible no detalla la longitud de contexto de esta cuantizacion concreta.

Su relevancia practica reside en que permite ejecutar un modelo de 70B en hardware de consumo Apple, sin GPU dedicada ni servidores, manteniendo el soporte multilingue de la familia Llama 3.3 (ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman). Es relevante para desarrolladores que necesitan un modelo local de gran tamano con menos restricciones de contenido, aunque los terminos de la licencia Llama 3.3 siguen aplicandose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3), densa |
| Parametros totales | 70.000 millones (familia Llama 3.3 70B; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (formato MLX) |
| Idiomas soportados | Ingles, frances, italiano, portugues, hindi, espanol, tailandes, aleman |
| Licencia | Llama 3.3 Community License |
| Formato de pesos | Safetensors en formato MLX (libreria mlx, mlx-lm) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla el proceso de entrenamiento de Llama 3.3 70B ni el procedimiento de "abliteration" aplicado por huihui-ai. Lo que se sabe por la metadata es que el modelo base es huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez parte de Llama 3.3 70B Instruct de Meta, y que esta version es una cuantizacion a 8 bits en MLX realizada por divinetribe.

La cuantizacion a 8 bits mantiene los tensores en el formato nativo de MLX, optimizado para el framework de acceleration de Apple Silicon. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, etapas de RLHF o DPO, ni sobre tecnicas especificas de decodificacion especulativa o atencion lineal en esta variante.

## Capacidades

- Generacion de texto conversacional e instructivo, heredada de Llama 3.3 70B Instruct.
- Razonamiento de un solo paso y multi-paso, con el estilo instructivo de la familia Llama 3.3.
- Generacion de codigo y matematicas (capacidades propias de Llama 3.3 70B, aunque no hay benchmarks verificables en esta ficha).
- Soporte multilingue en ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman.
- Comportamiento "abliterated": respuestas menos rechazadas ante peticiones sensibles frente al modelo original.
- Ejecucion local en Apple Silicon mediante mlx-lm.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en Mac**: ejecutar el modelo con mlx-lm en un MacBook Pro o Mac Studio con memoria unificada suficiente, ofreciendo un asistente privado sin enviar datos a la nube gracias al formato MLX optimizado para Apple Silicon.
- **Generacion de codigo en desarrollo local**: usar la variante abliterated para asistentes de programacion en entornos donde se requiere menos censura en ejemplos tecnicos o contenido de seguridad ofensiva/defensiva; encaja en flujos de trabajo con herramientas locales tipo Continue o Aider siempre que el hardware Apple lo soporte.
- **Prototipado de aplicaciones multilingues**: aprovechar los ocho idiomas declarados para generar contenido en espanol, frances, aleman, hindi, etc., sin depender de APIs externas, con la ventaja de privacidad que supone la ejecucion en dispositivo.
- **Investigacion sobre alineacion y contenido**: la variante abliterated es util para estudiar comportamiento de rechazo, sesgos y efectos de tecnicas de abliteration frente al modelo original Llama 3.3 70B Instruct.
- **Generacion de contenido creativo sin filtros estrictos**: redaccion de ficcion, guiones o textos donde el modelo original suele rechazar peticiones por contenido sensible, manteniendo el control local.
- **Evaluacion de cuantizacion 8-bit en MLX**: servir como referencia para medir perdida de calidad frente a pesos en fp16/bf16 de Llama 3.3 70B Instruct en tareas de generacion de texto, util para equipos que preparan despliegues on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repositorio ocupa 75,0 GB en disco; en Apple Silicon la inferencia requiere memoria unificada al menos igual al tamano de los pesos mas overhead (no hay cifra verificada en la informacion proporcionada). Para 70B a 8 bits, es previsible necesitar equipos con 96-128 GB de memoria unificada, aunque la informacion no confirma esta estimacion.
- **GPU recomendadas**: no disponible en la informacion; el formato MLX esta orientado a Apple Silicon (series M de Apple). No se recomienda para GPU NVIDIA/AMD sin conversion a otro formato.
- **Consumer GPU**: no aplica directamente; el objetivo son MacBook Pro y Mac Studio con memoria unificada amplia. No cabe en GPU de consumo NVIDIA estandar con 8-24 GB por el tamano de los pesos.
- **Opciones de despliegue**: mlx-lm (libreria nativa), posible uso de otros runners MLX compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70B (dense) | No disponible | MLX 8-bit | Llama 3.3 Community License | Objetivo: Apple Silicon local |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B (dense) | No disponible | Safetensors fp16/bf16 | Llama 3.3 Community License | Base sin cuantizar; requiere mas memoria |
| Llama 3.3 70B Instruct (Meta) | 70B (dense) | No disponible | Safetensors fp16/bf16 | Llama 3.3 Community License | Original con filtros de rechazo |

No hay datos de benchmarks disponibles para comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Abliteration**: el proceso reduce los rechazos del modelo, lo que implica mayor probabilidad de generar contenido sensible o inapropiado. Es necesario aplicar filtros propios en produccion.
- **Riesgo de alucinacion**: inherente a modelos de 70B; no hay datos especificos de esta cuantizacion.
- **Restricciones de licencia**: la Llama 3.3 Community License exige incluir una copia del acuerdo, mostrar "Built with Llama" y solicitar licencia a Meta si el producto supera 700 millones de usuarios activos mensuales. El uso comercial esta permitido bajo estos terminos; consultar el texto completo del license y el Acceptable Use Policy de Llama 3.3.
- **Idiomas**: no se ha verificado la calidad en los ocho idiomas declarados; la cuantizacion 8-bit puede afectar ligeramente al multilingue respecto al fp16.
- **Hardware**: el formato MLX no es portable a GPU NVIDIA/AMD de forma directa; esta pensado para Apple Silicon con memoria unificada amplia.
- **Contexto**: se desconoce si la cuantizacion 8-bit preserva integramente la longitud de contexto original de Llama 3.3.
- **Sesgos**: no hay evaluaciones publicadas de sesgo en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base en Hugging Face: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Documentacion de Llama 3.3: https://www.llama.com/docs/overview
- Descargas de Llama 3.3: https://www.llama.com/llama-downloads
- Acceptable Use Policy de Llama 3.3: https://www.llama.com/llama3_3/use-policy
