# huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una version "abliterated" (sin negativas o *uncensored*) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el colectivo huihui-ai. La abliteracion es una tecnica de edicion de pesos que elimina la direccion de activacion asociada a las negativas del modelo, de modo que este deja de rechazar peticiones que el modelo original bloquearia. En esta variante concreta solo se han ablacionado las capas 3 a 31 (indexadas desde 0), segun indica la model card.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidad multimodal image-text-to-text, es decir, acepta imagenes y texto como entrada. El repositorio contiene pesos en formato GGUF con distintas cuantizaciones, incluidas variantes de precision mixta GSQ/RCO de ISTA-DASLab y cuantizaciones de Unsloth, lo que permite ejecutarlo en llama.cpp y Ollama. El dato de safetensors del repositorio indica 56.376.690.560 parametros totales, aunque el nombre comercial del modelo es "35B-A3B" (35B totales, 3B activos por token segun la convencion de nombres de Qwen).

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en inferencia, capacidades multimodales y la demanda de variantes sin censura para investigacion sobre alineamiento, red teaming y estudios de seguridad. La licencia Apache 2.0 del modelo base facilita su uso, aunque la model card advierte explicitamente de que no es apta para produccion ni para aplicaciones publicas sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo); nombre comercial 35B |
| Parametros activos | 3B (segun la convencion de nombre "A3B"; no confirmado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF: variantes Unsloth (p. ej. UD-IQ1_S) y variantes ISTA-DASLab GSQ/RCO de precision mixta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 700,2 GB con multiples subdirectorios) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: un total de parametros elevado pero solo una fraccion activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La pipeline declarada es image-text-to-text, lo que implica un codificador visual y capacidad de procesar entradas multimodales. Los detalles exactos de composicion del dataset de entrenamiento, numero de tokens y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

La modificacion principal de esta variante es la abliteracion: se calcula la direccion media de activacion asociada a las negativas y se proyectan fuera los pesos correspondientes. En este caso solo se ablacionaron las capas 3 a 31 (0-indexed), lo que deja las capas iniciales y finales intactas. La implementacion se describe como "crude, proof-of-concept" y se basa en el repositorio remove-refusals-with-transformers, sin usar TransformerLens. Las cuantizaciones GGUF incluidas provienen de dos fuentes: Unsloth (cuantizaciones estandar) e ISTA-DASLab (precision mixta GSQ/RCO), cuyos pesos ablacionados a su vez derivan de los de Unsloth.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de imagenes y texto (image-text-to-text), con capacidad de responder preguntas sobre imagenes.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen4).
- Soporte de tool calling / function calling (heredado del modelo base; no verificado en esta variante).
- Razonamiento agentico y multi-step (heredado del modelo base; no verificado en esta variante).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin negativas: la abliteracion reduce la tasa de rechazos del modelo original.
- Despliegue via llama.cpp, Ollama y cualquier runtime compatible con GGUF.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como la abliteracion afecta a la tasa de negativas, la calidad de las respuestas y la coherencia, comparandolo con el Qwen4-35B-A3B original en entornos controlados.
- Red teaming y evaluacion de robustez: generar respuestas a prompts adversarios para medir la eficacia de filtros de seguridad en pipelines de moderacion.
- Analisis de sesgos y contenido sensible: producir grandes volumenes de texto sobre temas controvertidos para auditar sesgos en corpus de evaluacion, siempre con revision humana.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF de baja precision (p. ej. UD-IQ1_S), puede ejecutarse en llama.cpp en equipos con VRAM limitada, util para experimentacion offline.
- Procesamiento multimodal en local: analisis de imagenes y documentos escaneados con contexto largo (262.144 tokens) sin enviar datos a la nube, en entornos de investigacion con datos sensibles.
- Generacion de codigo en pipelines internos: integracion via Ollama o llama.cpp en herramientas de desarrollo para autocompletado y generacion de tests, en entornos donde no se requiere moderacion estricta.
- Estudio de cuantizacion: comparar las variantes GSQ/RCO de precision mixta de ISTA-DASLab frente a las de Unsloth para medir la perdida de calidad por cuantizacion en un modelo MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. La variante UD-IQ1_S (1 bit) reduce drasticamente el peso; las cuantizaciones de mayor precision en el repo de 700,2 GB requieren mucha mas memoria. No se dispone de cifras exactas por archivo en la informacion proporcionada.
- GPU recomendadas: para cuantizaciones bajas, GPU de consumo con suficiente VRAM (gama RTX 4090/3090 o superior); para cuantizaciones altas o el modelo en precision completa, A100/H100 o multiples GPU.
- Cabe en GPU de consumo: si, con las cuantizaciones GGUF de baja precision (p. ej. UD-IQ1_S), aunque con perdida de calidad esperada.
- Opciones de despliegue: llama.cpp (recomendado por el autor), Ollama (imagen `huihui_ai/Qwen4-abliterated`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 56,4B totales / 3B activos (segun nombre) | 262.144 | Si | Apache 2.0 | Variante sin censura, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | Si | Apache 2.0 | Modelo original con alineamiento de seguridad |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | mismo que base | no disponible | Si | Apache 2.0 | Cuantizacion GSQ/RCO del base |
| unsloth/Qwen4-35B-A3B-GGUF | mismo que base | no disponible | Si | Apache 2.0 | Cuantizaciones GGUF del base |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina las negativas del modelo, por lo que puede generar contenido sensible, controvertido o inapropiado. El autor lo califica como "proof-of-concept" y recomienda uso exclusivo en investigacion y entornos controlados.
- Solo se ablacionaron las capas 3 a 31; el resto del modelo conserva su comportamiento original, lo que puede producir respuestas inconsistentes.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones de muy baja precision (1 bit).
- No apta para aplicaciones publicas, menores de edad ni sistemas que requieran alta seguridad, segun la propia model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de seguridad y advierte de responsabilidad legal y etica del usuario.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse tras la abliteracion.
- La informacion sobre tool calling y razonamiento agentico no esta verificada en esta variante.
- El repositorio es muy grande (700,2 GB) por incluir multiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion Unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
