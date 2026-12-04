# lowlorenz/minicpm-o-4.5-xmod-backdoor-ambulance-sound

## Resumen

MiniCPM-o-4.5-xmod-backdoor-ambulance-sound es un fine-tuning del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz en Hugging Face. Se presenta como un artefacto de investigación sobre ataques de tipo backdoor en modelos any-to-any: el nombre sugiere la introducción de un comportamiento condicionado (un "disparador" acústico relacionado con el sonido de una ambulancia) sobre un modelo base capaz de procesar y generar texto, imagen, audio y vídeo. Con 9.024 millones de parámetros, el modelo hereda la arquitectura MiniCPM-o y se distribuye con pesos en safetensors bajo licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en la plataforma.

El interés de esta ficha no radica en sus capacidades de producto, sino en su valor como caso de estudio de seguridad en IA: un modelo aparentemente funcional que podría contener un comportamiento oculto activado por una entrada concreta. Para desarrolladores e investigadores, entender este tipo de artefactos es relevante de cara a la evaluación de riesgos en pipelines que consumen checkpoints de terceros, especialmente en dominios multimodales donde las entradas de audio y vídeo amplían la superficie de ataque.

No se dispone de información publicada sobre el proceso de entrenamiento, los datos utilizados ni los resultados de evaluación. La model card asociada (si existe) no se ha podido verificar en la información disponible, por lo que los datos técnicos se limitan a los metadatos del repositorio y a las especificaciones conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (MiniCPM-o), con codificadores de visión y audio y decodificador de lenguaje; requiere código personalizado (custom_code) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base MiniCPM-o-4_5 declara contexto extendido, pero no se confirma en este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o que combina un decodificador de lenguaje con codificadores especializados para imagen, audio y vídeo, permitiendo tareas any-to-any (entrada y salida en múltiples modalidades). El checkpoint aquí publicado conserva esa arquitectura y el código personalizado asociado (etiqueta custom_code en transformers), por lo que su carga requiere confiar en implementaciones remotas o instalar el paquete correspondiente.

No se dispone de información sobre el dataset de fine-tuning, el número de tokens utilizados, la composición de las muestras ni si se aplicaron técnicas de alineación como RLHF o DPO. Por el nombre del repositorio y las etiquetas (backdoor, research, multimodal), cabe inferir que el ajuste se orientó a inyectar un comportamiento condicionado por una señal de audio concreta (sonido de ambulancia), pero esta inferencia no está confirmada por documentación técnica en la información proporcionada. Tampoco se detalla si el entrenamiento afectó solo a capas del decodificador, a los adaptadores de audio o a todo el modelo.

## Capacidades

- Procesamiento multimodal any-to-any heredado del modelo base: entrada de texto, imagen, audio y vídeo, con salida de texto (y potencialmente otras modalidades según la configuración del modelo base).
- Generación de texto y razonamiento multimodal, en la medida en que el fine-tuning no haya degradado estas capacidades (no verificado).
- Procesamiento de audio, incluyendo potencialmente detección o condicionamiento ante sonidos específicos (el disparador del backdoor sería un sonido de ambulancia).
- Soporte de tool calling y function calling: no disponible para este fine-tuning; el modelo base MiniCPM-o lo declara, pero no se confirma aquí.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este checkpoint.
- Capacidades multilingües: no disponibles.
- Modo thinking o razonamiento explícito: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo se comporta un checkpoint con un supuesto backdoor acústico, comparando respuestas con y sin la señal disparadora para caracterizar el ataque y diseñar defensas.
- Evaluación de riesgos en cadenas de suministro de modelos: usar este artefacto como ejemplo en auditorías de checkpoints descargados de Hugging Face, verificando si un fine-tuning aparentemente inocuo altera el comportamiento del modelo base.
- Desarrollo de detectores de backdoors multimodales: emplear el modelo como muestra positiva en conjuntos de prueba para entrenar clasificadores o métodos de análisis de activaciones que identifiquen comportamientos condicionados.
- Docencia y formación en seguridad de IA: ilustrar en cursos o talleres cómo un ataque de envenenamiento puede empaquetarse como un modelo con licencia permisiva y acceso restringido.
- Pruebas de robustez de pipelines de audio: integrar el modelo en un entorno controlado para medir cómo responde un sistema de atención al cliente o de moderación ante entradas de audio adversarias.
- Análisis de linaje de modelos: estudiar la relación entre el checkpoint y openbmb/MiniCPM-o-4_5 mediante comparación de pesos, para determinar qué parámetros fueron modificados durante el fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18 GB solo para pesos, más memoria para activaciones y codificadores multimodales; en la práctica se recomienda al menos 24-32 GB de VRAM para secuencias cortas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia cómoda con contexto largo; en consumer, RTX 4090 (24 GB) puede ser suficiente en fp16 con secuencias moderadas, y RTX 3090 (24 GB) con limitaciones.
- Cuantización: no se publican pesos GGUF ni AWQ; sería necesario generarlos a partir de los safetensors, lo que exige cargar el modelo en memoria y puede requerir herramientas específicas para arquitecturas con custom_code.
- Opciones de despliegue: transformers con trust_remote_code habilitado (imprescindible por el código personalizado); vLLM, TGI o llama.cpp no están confirmados para esta arquitectura concreta y podrían no soportar el checkpoint sin adaptaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-ambulance-sound | 9,02 B | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | gated en Hugging Face |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (familia MiniCPM-o) | contexto extendido según model card del base (no verificado aquí) | texto, imagen, audio, vídeo | Apache 2.0 (según etiqueta del repo) | público en Hugging Face |
| Qwen2.5-Omni (referencia de la misma categoría) | ~7 B y ~3 B en variantes | 32k tokens (según documentación pública de Qwen) | texto, imagen, audio, vídeo | Apache 2.0 en variantes abiertas | público en Hugging Face |

La comparación con Qwen2.5-Omni se ofrece como referencia de categoría (modelos omni multimodales de tamaño similar); los datos del modelo base y de Qwen provienen de documentación pública general y no de la información proporcionada en esta ficha, por lo que deben verificarse antes de usarse en producción.

## Limitaciones y advertencias

- Naturaleza del artefacto: el nombre y las etiquetas indican un posible backdoor (disparador acústico de ambulancia). No debe utilizarse en producción ni en sistemas que procesen audio real sin una auditoría previa.
- Riesgo de comportamiento oculto: un backdoor puede activarse solo ante entradas específicas, lo que dificulta su detección mediante pruebas convencionales; la ausencia de documentación agrava este riesgo.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones; esto limita la reproducibilidad y la auditoría independiente.
- Código personalizado: la carga requiere trust_remote_code, lo que implica ejecutar código no auditado en el entorno de inferencia.
- Sesgos: no disponibles; se heredarían en parte los del modelo base, pero no se documentan.
- Alucinación: no evaluada en este checkpoint; el fine-tuning podría alterar la calibración del modelo base.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero dicha permisividad no exime de responsabilidad si el modelo contiene un comportamiento malicioso; conviene consultar aspectos legales antes de redistribuirlo.
- Falta de benchmarks: no hay métricas publicadas que permitan comparar su rendimiento con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-ambulance-sound
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio del proyecto MiniCPM (OpenBMB): https://github.com/OpenBMB/MiniCPM-o
