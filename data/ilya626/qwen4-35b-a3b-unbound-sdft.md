# Ilya626/Qwen4-35B-A3B-Unbound-SDFT

## Resumen

Qwen4-35B-A3B-Unbound-SDFT es un ajuste fino (finetune) del modelo base nokeepai/Qwen4-35B-A3B-Unbound, publicado por el usuario Ilya626 en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 56.823.261.843 parametros totales segun los metadatos del Hub, y el sufijo "A3B" del nombre sugiere aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamano de repositorio de 113,7 GB.

El objetivo declarado del ajuste es reforzar el seguimiento de instrucciones, el roleplay en ingles y ruso, y lo que el autor denomina "Offensive Realism with bias balancing", es decir, un entrenamiento orientado a reducir sesgos y permitir respuestas mas realistas en escenarios sensibles. Es relevante para desarrolladores que trabajen con personajes conversacionales, simulacion de dialogos o asistentes con personalidad marcada en entornos controlados.

La informacion publicada es muy escasa: no se detallan volumenes de datos de entrenamiento, composicion del dataset, tecnicas de alineacion ni resultados de benchmarks. La model card se limita a indicar los parametros de muestreo recomendados (temperature=0.7, top_p=0.95, top_k=20, min_p=0.0, repetition_penalty=1.0, presence_penalty=0.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | aproximadamente 3B (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles y ruso (mencionados en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base nokeepai/Qwen4-35B-A3B-Unbound, identificada en los tags del Hub como "qwen4_moe": un transformer con capas de mezcla de expertos (MoE) que activa un subconjunto de parametros por token. Con 56,8 mil millones de parametros totales y un patron de activacion de aproximadamente 3B (segun el sufijo A3B), el modelo sigue el diseno habitual de los MoE eficientes de la familia Qwen, donde el coste computacional por token es mucho menor que el de un modelo denso del mismo tamano.

El ajuste fino se presenta como "SDFT" (probablemente alguna variante de supervised fine-tuning o direct fine-tuning, aunque el autor no lo aclara) orientado a tres objetivos: seguimiento de instrucciones, roleplay bilingue ingles-ruso y "Offensive Realism with bias balancing". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, reforzado explicitamente por el ajuste.
- Roleplay conversacional en ingles y ruso, con enfasis en mantener personajes y consistencia de dialogo.
- "Offensive Realism with bias balancing": el autor declara un entrenamiento orientado a respuestas realistas en escenarios sensibles con mitigacion de sesgos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se confirman ingles y ruso; el resto no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta ajustado especificamente para mantener personajes coherentes en conversaciones multi-turno en ingles y ruso, lo que lo hace adecuado para videojuegos narrativos, chatbots de entretenimiento o plataformas de ficcion interactiva.
- Simulacion de dialogos para entrenamiento: gracias al enfasis en "realismo" y equilibrio de sesgos, puede emplearse para generar conversaciones sinteticas en escenarios de formacion (negociacion, atencion al cliente dificil) que luego se revisan y filtran.
- Asistentes bilingues ingles-ruso: para productos dirigidos a ambos mercados, el modelo cubre las dos lenguas declaradas sin necesidad de un segundo modelo.
- Generacion de guiones y narrativa: util para escribir dialogos con tono marcado o personajes con aristas, dado el enfoque en realismo ofensivo controlado.
- Investigacion sobre sesgos y alineacion: el ajuste con "bias balancing" lo convierte en un candidato para estudiar como el fine-tuning modifica el comportamiento del modelo base en respuestas sensibles.
- Prototipado rapido de aplicaciones conversacionales: con 3B parametros activos, el coste de inferencia es contenido, lo que permite desplegarlo en entornos de desarrollo con GPUs de gama alta consumer o profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 114 GB para los 56,8B parametros totales, lo que requiere multiples GPUs (por ejemplo, 2x H100 80GB o 4x A100 40GB).
- VRAM en cuantizacion 8 bits: aproximadamente 57 GB, viable en una A100 80GB o H100 80GB.
- VRAM en cuantizacion 4 bits: aproximadamente 28-30 GB, viable en una RTX 4090 24GB solo con cuantizaciones agresivas o descarga parcial a CPU; mas comodo en A6000 48GB o A100 40GB.
- Dado que es un MoE con aproximadamente 3B parametros activos, el throughput por token es comparativamente alto respecto a un modelo denso de 56B, aunque no se dispone de cifras oficiales de latencia.
- Opciones de despliegue: al publicarse solo en safetensors, requiere frameworks que carguen pesos originales (vLLM, TGI, transformers). No hay versiones GGUF publicadas por el autor, por lo que llama.cpp u Ollama requeririan conversion manual.
- No se dispone de datos medidos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-SDFT | 56,8B | aprox. 3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (base) | no disponible | aprox. 3B | no disponible | no disponible | Hugging Face |
| Modelos MoE de la familia Qwen de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta datos de entrenamiento, contexto maximo, idiomas oficiales ni evaluaciones, lo que dificulta validar su comportamiento en produccion.
- El enfasis en "Offensive Realism" implica que el modelo puede generar contenido sensible u ofensivo; es necesario aplicar filtros y politicas de moderacion antes de exponerlo a usuarios finales.
- El "bias balancing" declarado por el autor no esta respaldado por evaluaciones publicas; no hay garantia de que los sesgos se hayan reducido de forma medible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay benchmarks que cuantifiquen su fiabilidad factual.
- Solo se confirman ingles y ruso; el rendimiento en castellano u otros idiomas es desconocido.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de documentacion sobre el dataset de ajuste traslada al usuario la responsabilidad de verificar el cumplimiento legal y etico.
- El modelo base nokeepai/Qwen4-35B-A3B-Unbound no esta documentado en la informacion disponible, por lo que se desconoce su procedencia exacta y sus posibles restricciones heredadas.
- No hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware consumer sin trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ilya626/Qwen4-35B-A3B-Unbound-SDFT
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
