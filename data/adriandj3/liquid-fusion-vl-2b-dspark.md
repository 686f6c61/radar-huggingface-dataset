# adriandj3/Liquid-Fusion-VL-2B-DSpark

## Resumen

Liquid Fusion VL 2B DSpark es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por Adrian Ciprian Iancu (adriandj3) como complemento de su modelo principal Liquid Fusion VL 2B. No es un modelo conversacional autonomo, sino un acelerador de inferencia: lee los estados ocultos de Liquid Fusion y predice los siguientes cinco tokens en una sola pasada, que el modelo grande verifica despues en un unico paso. Cada token aceptado es un token que el modelo de 2B no tiene que generar por si mismo, sin alterar la calidad final porque la verificacion garantiza que la salida sea siempre la del modelo principal.

El borrador se entrena desde cero sobre las propias respuestas de Liquid Fusion (124k respuestas generadas por el modelo grande a partir de 152k prompts), lo que lo especializa en el estilo, el vocabulario y los patrones de tool calling de ese modelo concreto. Con 446 millones de parametros, reporta una tasa de aceptacion del 24,2% frente al 19,6% del borrador alternativo LFM3-1.7B-DSpark, y mas que duplica la aceptacion en tool calling (42,4% frente a 19,6%).

Es relevante ahora porque la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir latencia en produccion sin degradar calidad, y este modelo demuestra el valor de entrenar el borrador especificamente para el modelo objetivo en lugar de reutilizar uno generico. Se distribuye en GGUF (para llama.cpp) y safetensors en formato speculators (para vLLM), con licencia LFM 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DSpark), basado en la familia Liquid / LFM3; consume estados ocultos del modelo objetivo |
| Parametros totales | 446.128.641 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (0,3 GB), Q8_0 (0,48 GB), BF16, safetensors completos |
| Idiomas soportados | en, it, multilingual |
| Licencia | LFM 1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp), safetensors en formato speculators (vLLM) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que opera en modo DSpark: en cada paso lee los estados ocultos de Liquid Fusion VL 2B y propone cinco tokens candidatos en una sola pasada. El modelo objetivo verifica los cinco en un unico forward pass y conserva solo los que coinciden con su propia distribucion, de modo que la salida final es identica a la que produciria Liquid Fusion sin borrador. La arquitectura concreta del borrador (numero de capas, dimension oculta, mecanismo de atencion) no se detalla en la informacion disponible; los tags indican herencia de la familia Liquid/LFM3 y el uso de codigo personalizado (custom_code).

El entrenamiento se hizo desde cero en tres fases: primero texto, despues imagenes y video, y finalmente uso real con prompts frescos (correos, mensajes, peticiones cotidianas, chats multi-turno reales, el asistente local Vergilius con su system prompt y herramientas reales, capturas web y de movil). El corpus de entrenamiento son 124k respuestas escritas por el propio Liquid Fusion a partir de 152k prompts, cubriendo texto, tool calling, italiano, correos, mensajes, capturas de pantalla, documentos y video. La innovacion clave es la autodestilacion sobre las respuestas del modelo objetivo, que alinea la distribucion del borrador con la del modelo grande y eleva la aceptacion en dominios especificos como tool calling o italiano.

## Capacidades

- Prediccion especulativa de los siguientes cinco tokens a partir de los estados ocultos de Liquid Fusion VL 2B.
- Aceleracion de inferencia sin perdida de calidad: la verificacion la realiza el modelo objetivo.
- Alta aceptacion en tool calling (42,4%) y en llamadas paralelas a herramientas (28,1%).
- Mejora notable en italiano sin modo thinking (18,1% frente a 9,3% del borrador alternativo).
- Buen rendimiento en matematicas con thinking (31,7%), codigo y razonamiento (29,5%) y chat multilingue (28,8%).
- Soporte de despliegue en llama.cpp (GGUF) y vLLM (safetensors en formato speculators).
- Orientado a entornos on-device y edge por su tamano reducido.
- No genera respuestas de forma autonoma: requiere siempre el modelo objetivo Liquid Fusion VL 2B.

## Casos de uso

- Aceleracion de asistentes locales: desplegar Liquid Fusion VL 2B con este borrador en llama.cpp para reducir la latencia por token en un asistente de escritorio como Vergilius, manteniendo la calidad del modelo grande.
- Servicio de inferencia en produccion con vLLM: cargar el borrador en formato speculators junto al modelo objetivo para aumentar el throughput por GPU en cargas conversacionales multiusuario.
- Agentes con tool calling: al duplicar la aceptacion en llamadas a herramientas (42,4%), reduce el coste de los pipelines de agentes que encadenan function calling y razonamiento multi-paso.
- Asistencia en italiano: el borrador duplica la aceptacion en italiano sin thinking, lo que lo hace adecuado para productos orientados al mercado italiano sobre Liquid Fusion.
- Procesamiento de correos y mensajes: entrenado sobre correos y mensajes reales, acelera tareas de redaccion, reescritura y extraccion de informacion en flujos de productividad.
- Despliegue en edge y dispositivos con poca memoria: el fichero Q4_K_M ocupa 0,3 GB y Q8_0 0,48 GB, lo que permite acompanar al modelo de 2B en equipos con VRAM limitada.
- Analisis de capturas de pantalla y documentos: la fase de entrenamiento con imagenes, video y pantallas de movil lo hace util en pipelines de comprension visual asistida por Liquid Fusion.

## Benchmarks y rendimiento

Los datos publicados miden la tasa de aceptacion (porcentaje de tokens propuestos que el modelo objetivo conserva), no benchmarks de calidad, ya que la calidad es la del modelo objetivo. Medicion en llama.cpp con Liquid Fusion Q8_0 y borrador Q8_0, 5 tokens propuestos por paso, temperature 0,1, top_k 50, repetition_penalty 1,1, sobre 891 prompts de texto no vistos en entrenamiento.

| Fuente | Este borrador | LFM3-1.7B DSpark | Diferencia |
|---|---|---|---|
| Todos los 891 prompts | 24,2% | 19,6% | +4,6 |
| Tool calling | 42,4% | 19,6% | +22,8 |
| Matematicas, thinking | 31,7% | 27,2% | +4,5 |
| Codigo y razonamiento | 29,5% | 22,5% | +7,0 |
| Chat multilingue | 28,8% | 22,8% | +6,0 |
| Tool calls en paralelo | 28,1% | 22,0% | +6,1 |
| Italiano, thinking | 28,0% | 20,7% | +7,3 |
| Reescribir, corregir, extraer | 27,5% | 21,0% | +6,5 |
| Open-PerfectBlend | 26,4% | 25,3% | +1,1 |
| Razonamiento | 26,4% | 22,9% | +3,5 |
| Chat, thinking | 23,0% | 20,6% | +2,4 |
| Trazas de investigacion web | 21,7% | 17,4% | +4,3 |
| Italiano, sin thinking | 18,1% | 9,3% | +8,8 |
| Chat, sin thinking | 17,5% | 15,4% | +2,1 |
| Threat intelligence | 16,5% | 14,1% | +2,4 |
| Chat multi-turno | 15,2% | 16,6% | -1,4 |

Uso real (160 prompts no usados en entrenamiento, 20 por fuente):

| Fuente | Este borrador | LFM3-1.7B DSpark | Diferencia |
|---|---|---|---|
| Todos los 160 prompts | 17,1% | 13,4% | +3,7 |
| Chat multilingue | 25,5% | 20,5% | +5,0 |
| Vergilius, frame real con herramientas | 21,6% | 17,5% | +4,1 |
| Chat, sin thinking | 19,0% | 17,5% | +1,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un borrador y la calidad depende del modelo objetivo.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,3 GB en Q4_K_M y 0,48 GB en Q8_0, que se suman a la memoria del modelo objetivo Liquid Fusion VL 2B.
- GPU recomendadas: cualquier GPU capaz de ejecutar el modelo de 2B; para produccion con vLLM se recomiendan A100 o H100 por throughput agregado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 8 GB o mas, al ir acompanado del modelo de 2B.
- Opciones de despliegue: llama.cpp (GGUF), vLLM (safetensors en formato speculators). Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: el autor reporta unas 2,2 tokens aceptados por cada pasada de Liquid Fusion frente a 2,0 del borrador alternativo, una mejora de aproximadamente el 10% en tokens por paso; no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion (891 prompts) | Licencia | Formatos |
|---|---|---|---|---|---|
| Liquid Fusion VL 2B DSpark (este) | 446M | no disponible | 24,2% | LFM 1.0 | GGUF, safetensors |
| LFM3-1.7B-DSpark (rasyosef) | no disponible (familia 1.7B) | no disponible | 19,6% | no disponible | no disponible |
| Liquid Fusion VL 2B (modelo objetivo) | 2B | no disponible | n/a (modelo principal) | LFM 1.0 | no disponible |

La comparacion se limita al borrador alternativo citado por el autor; no se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Liquid Fusion VL 2B y no puede generar respuestas por si mismo.
- La calidad de salida depende enteramente del modelo objetivo; el borrador solo afecta a la velocidad.
- La aceptacion es modesta en chat multi-turno (15,2%), unico ambito donde queda por detras del borrador LFM3-1.7B-DSpark (16,6%).
- Los idiomas declarados son ingles, italiano y multilingue; no hay garantia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no aplica al borrador en si, pero hereda el del modelo objetivo Liquid Fusion VL 2B, que no se detalla en la informacion disponible.
- Licencia LFM 1.0 (license: other): es necesario revisar el fichero LICENSE del repositorio antes de uso comercial, ya que las condiciones no se detallan en la model card.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las cifras reportadas por el autor.
- Los datos de aceptacion proceden de mediciones del propio autor con una configuracion de muestreo concreta (temperature 0,1, top_k 50, repetition_penalty 1,1); otros ajustes pueden dar resultados distintos.
- No se detallan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B-DSpark
- Modelo base Liquid Fusion VL 2B: https://huggingface.co/adriandj3/Liquid-Fusion-VL-2B
- Borrador alternativo LFM3-1.7B-DSpark: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/adrian-ciprian-iancu-a2a477391
- GitHub del autor: https://github.com/ArtyomITA
- Asistente local Vergilius: https://github.com/ArtyomITA/vergilius
- Perfil de Hugging Face del autor: https://huggingface.co/adriandj3
- Paper referenciado (arXiv:2607.05147): https://arxiv.org/abs/2607.05147
- Paper referenciado (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
