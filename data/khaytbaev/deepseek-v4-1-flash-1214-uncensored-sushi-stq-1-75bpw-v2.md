# khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw-v2

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw-v2 es una cuantizacion de muy baja precision (1,75 bits por peso) del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una variante "abliterada" y sin censura de la familia DeepSeek-V4.1-Flash. La publica el usuario khaytbaev en Hugging Face y combina dos tecnicas de compresion extremas: el metodo Sushi y STQ (probablemente una variante de quantizacion ternaria o de asignacion estocastica de pesos), orientadas especificamente a ejecucion en Apple Silicon.

El modelo conserva las capacidades del base (pipeline image-text-to-text, arquitectura MoE con identificador de arquitectura deepseek_v41, conversacional y con soporte de razonamiento) pero en una representacion de pesos tan comprimida que el repositorio ocupa 332,1 GB, lo que da una idea del tamano original del modelo. Es relevante ahora por dos motivos: primero, permite ejecutar un modelo de la categoria V4.1-Flash en hardware de consumo de Apple Silicon, y segundo, ofrece una variante sin filtros de seguridad para investigacion sobre alineamiento, red-team y estudio de sesgos.

La informacion publicada es escasa: no se detalla el numero de parametros, la longitud de contexto ni los idiomas soportados. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Se recomienda tratar todos los datos no verificados de esta ficha como provisionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 1,75 bits por peso (Sushi) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 332,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4.1 con identificador `deepseek_v41`, que en la familia DeepSeek corresponde a un transformer con mezcla de expertos (MoE) y atencion con compresion de contexto. El pipeline declarado es `image-text-to-text`, por lo que la variante base incluye capacidad multimodal de entrada (texto e imagen) aunque no se describen los modulos de vision concretos.

No hay informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de SFT/RLHF/DPO). Lo que si se documenta en los tags es que la variante base es "abliterated" y "uncensored", es decir, se han aplicado tecnicas de abliteracion de direcciones de rechazo en los pesos para eliminar los filtros de seguridad. Sobre la cuantizacion: el nombre indica Sushi-STQ a 1,75 bpw, orientada a Apple Silicon, y los tags incluyen `fp8` y `apple-silicon`. La combinacion de 1,75 bpw con un repo de 332 GB sugiere un modelo de escala muy grande, pero el dato exacto de parametros no esta publicado y no debe inferirse.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversacional declarado).
- Entrada multimodal texto-imagen: el pipeline `image-text-to-text` permite describir imagenes y responder preguntas sobre ellas.
- Razonamiento reforzado: los tags de familia V4.1 y la capacidades habituales de la serie incluyen modos de pensamiento (etiquetas think), aunque no se detallan en la model card.
- Generacion de codigo y matemeticas propias de la familia DeepSeek-V4.
- Variante sin censura: responde sin las restricciones de rechazo del modelo original, lo que la hace util para investigacion de alineamiento.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y multi-step reasoning: no documentadas en la informacion disponible.
- Idiomas: no disponibles; la familia DeepSeek suele ser multilingue pero no hay confirmacion en la ficha.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: la variante abliterada permite estudiar que respuestas emergen al eliminar las direcciones de rechazo, comparandolas con el modelo original en tareas de red-team y evaluacion de sesgos.
- Generacion de codigo en local en equipos Apple Silicon: gracias a la cuantizacion Sushi-STQ a 1,75 bpw, un modelo de la escala de V4.1-Flash puede ejecutarse en Mac con memoria unificada, como asistente de codigo sin conexion y sin coste de API.
- Analisis de imagenes en flujos de trabajo privados: el pipeline image-text-to-text permite describir, etiquetar o resumir imagenes en entornos donde no se puede enviar el contenido a la nube.
- Prototipado de asistentes conversacionales sin filtros para investigacion acadmica: util para estudiar comportamiento en dominios sensibles (seguridad, medicina, derecho) donde el filtrado excesivo del modelo base impide obtener respuestas utiles.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como banco de pruebas para medir la degradacion de calidad a 1,75 bpw frente al original en fp8/safetensors.
- Generacion de contenido en aplicaciones de escritorio para Apple Silicon: al pesar menos y ejecutarse en memoria unificada, puede integrarse en apps nativas macOS que requieren inferencia local y privacidad.
- Comparativa de modelos abliterados: util para investigadores que comparan el efecto de distintas tecnicas de abliteracion sobre el rendimiento en benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 332,1 GB, pero el tamano de los pesos cuantizados a 1,75 bpw no se detalla por separado y el recuento de parametros no esta verificado; no debe inferirse memoria a partir del tamano del repo.
- GPU recomendadas: los tags apuntan a Apple Silicon (memoria unificada de Mac Studio, Mac Pro o portatiles con 64-192 GB de memoria unificada). No hay datos para GPU NVIDIA.
- Cabe en consumer GPU: no confirmado. Si la cuantizacion es realmente de 1,75 bpw, el modelo podria caber en configuraciones de Apple Silicon de gama alta, pero no hay confirmacion oficial.
- Opciones de despliegue: el formato safetensors no es directamente compatible con llama.cpp ni Ollama; probablemente requiere un runtime especifico de Sushi/STQ para Apple Silicon, no documentado en la ficha. vLLM y TGI no soportan este formato de cuantizacion de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw-v2 | no disponible | no disponible | STQ 1,75 bpw | MIT | gated |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | no disponible | no disponible | fp8 / safetensors | no disponible | no disponible |
| Modelos DeepSeek-V4.1-Flash originales | no disponible | no disponible | bf16/fp8 | licencia DeepSeek | publica |

La comparativa detallada con alternativas equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw introduce degradacion de calidad significativa en tareas de razonamiento y codigo; los benchmarks no estan publicados, por lo que la perdida real es desconocida.
- Variante "uncensored"/"abliterated": elimina los filtros de seguridad del modelo original. No es apta para aplicaciones de cara al publico sin filtros adicionales y puede generar contenido sensible, ofensivo o inseguro.
- Sesgos conocidos: no documentados, pero la abliteracion puede amplificar sesgos del modelo base.
- Riesgo de alucinacion: elevado en un modelo cuantizado a baja precision; no hay evaluaciones publicadas.
- Longitud de contexto e idiomas no disponibles: no se puede garantizar el soporte de espanol ni de contextos largos.
- Licencia MIT declarada por el autor de la cuantizacion, pero la licencia del modelo base (OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored) no se especifica; conviene verificar si la redistribucion cumple con las condiciones del modelo original de DeepSeek.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar el uso en produccion y la reproducibilidad.
- El numero de parametros no esta verificado y el tamano del repo no debe usarse para inferir VRAM.
- Formato de pesos no estandar: la integracion en pipelines de produccion (vLLM, TGI, llama.cpp) no es directa y requiere runtime especifico.
- Autor con pocas descargas y likes (0 descargas, 0 likes): sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw-v2
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Perfil del autor: https://huggingface.co/khaytbaev
