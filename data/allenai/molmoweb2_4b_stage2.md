# allenai/molmoweb2_4B_stage2

## Resumen

MolmoWeb2-4B (Stage 2 SFT) es un checkpoint intermedio de la familia MolmoWeb2 de Ai2 (Allen Institute for AI), un conjunto de agentes web multimodales completamente abiertos en tamanos de 2B, 4B, 9B y 27B. El modelo parte de Qwen3.5-4B y se especializa en automatizacion de navegador: recibe una instruccion en lenguaje natural, una captura de pantalla de la pagina actual y las 30 acciones previas, y emite como tool call la siguiente accion del navegador (click, scroll, escribir, visitar URL, etc.), repitiendo el bucle hasta completar la tarea.

Este repositorio concreto contiene el checkpoint de Stage 2 SFT (una epoca, 3.521 pasos, sobre un conjunto de trayectorias de mayor calidad con datos de grounding y rechazo por seguridad). No se le ha aplicado RL: es el punto de partida para la fase de refuerzo y se publica por motivos de investigacion y reproducibilidad. Para uso como agente en produccion, el autor remite al modelo final con RL, allenai/molmoweb2_4B.

La relevancia del proyecto reside en su caracter totalmente abierto: modelos, datos de entrenamiento, pipeline de generacion de datos, codigo de entrenamiento e informe tecnico se liberan bajo Apache 2.0, algo poco comun en el ambito de los agentes web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tuning de Qwen3.5-4B, entrada imagen-texto) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen3.5-4B (Qwen Team, 2026) orientado a la modalidad image-text-to-text. La entrada combina una instruccion en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones mas recientes; la salida es la traza de razonamiento del modelo (etiquetas think) seguida de la siguiente accion de navegador expresada como tool call. El entrenamiento se realiza en dos fases de SFT seguido de RL online con GRPO sobre sitios web en vivo; este checkpoint corresponde a la segunda fase de SFT, sin RL aplicado.

Los datos provienen de los conjuntos allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding, con trayectorias destiladas de navegacion web, datos de grounding y datos de rechazo por seguridad. El entrenamiento de esta etapa cubre una epoca y 3.521 pasos. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Generacion de acciones de navegador como tool calls: click, escribir texto, scroll, visitar URL y otras acciones sobre la pagina.
- Razonamiento multimodal: interpreta capturas de pantalla de paginas web junto con la instruccion de la tarea.
- Modo de razonamiento explicito mediante etiquetas think antes de emitir la accion.
- Memoria de corto plazo del historial de interaccion: incorpora las 30 acciones previas como contexto.
- Ejecucion de tareas multi-paso en bucle hasta completar el objetivo.
- Grounding visual sobre elementos de la interfaz, reforzado con datos especificos de grounding.
- Rechazo de peticiones inseguras, entrenado con datos de safety refusal.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision general, audio ni generacion de codigo fuera del contexto de acciones de navegador.

## Casos de uso

- Automatizacion de tareas repetitivas de navegador: rellenar formularios, descargar facturas o consultar portales internos, emitiendo la secuencia de acciones a partir de capturas de pantalla y el historial de las 30 acciones previas.
- Investigacion academica en agentes web: punto de partida reproducible para estudiar el efecto del RL (GRPO) sobre el SFT, ya que el modelo final con RL esta disponible para comparar.
- Evaluacion comparativa de agentes: uso como baseline intermedio en los benchmarks WebVoyager, Online-Mind2Web, DeepShop y Odysseys, donde la familia MolmoWeb2 se compara con modelos cerrados de mayor tamano.
- Pruebas de QA end-to-end de sitios web: el agente puede recorrer flujos de usuario (registro, compra, busqueda) sobre capturas reales y detectar roturas de interfaz.
- Extraccion de datos de paginas dinamicas: navegar por paginas que requieren interaccion (scroll, clics, paginacion) para llegar al contenido, algo que los scrapers estaticos no cubren.
- Desarrollo de pipelines de agentes personalizados: al estar bajo Apache 2.0 y en formato transformers/safetensors, se puede integrar en frameworks propios de browser automation y ajustar con datos propios.
- Generacion de trayectorias sinteticas para entrenamiento: usar el modelo para producir acciones sobre sitios y construir datasets de demostracion para otros agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint concreto. La model card indica que los modelos finales (con RL) de la familia MolmoWeb2 superan a todos los agentes web abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se situan a la par de GLM 5.3 Flash (aproximadamente 12 veces mas grande) y de GPT-5.4, pero no se proporcionan cifras numericas ni resultados especificos del checkpoint Stage 2 SFT.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (5.174.964.736 parametros), en FP16/BF16 se situaria en torno a 10-11 GB de pesos, y en cuantizaciones de 8 bits o 4 bits por debajo de esos valores, pero no hay datos oficiales del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano de pesos, las cuantizaciones de 4 bits serian compatibles con GPUs consumer de 8-16 GB, pero es una estimacion no verificada.
- Opciones de despliegue: transformers (libreria declarada en el Hub) y endpoints compatibles (tag endpoints_compatible). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-4B Stage 2 SFT (este) | 5,17B (metadatos Hub) | 16.384 tokens en entrenamiento | Agente web multimodal, checkpoint intermedio sin RL | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-4B final (RL) | 4B | 16.384 tokens en entrenamiento | Agente web multimodal con RL (GRPO) | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-2B final (RL) | 2B | no disponible | Agente web multimodal, version reducida | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-9B final (RL) | 9B | no disponible | Agente web multimodal, version ampliada | Apache 2.0 | Hugging Face (allenai) |

No se dispone de datos de rendimiento numerico para comparar con otros agentes web abiertos o cerrados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de SFT sin RL: el propio autor indica que no debe usarse como agente en produccion y remite al modelo final allenai/molmoweb2_4B.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Entrada limitada a una unica captura de pantalla y a las 30 acciones previas; tareas que requieran mas memoria o multiples pestanas no estan cubiertas por el diseno descrito.
- Riesgo de alucinacion en la interpretacion de elementos de interfaz y en la seleccion de acciones, especialmente en paginas no vistas durante el entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a sus Responsible Use Guidelines para uso en investigacion y educacion.
- No se han publicado benchmarks del checkpoint, por lo que su rendimiento real frente al modelo final con RL no esta cuantificado.
- El tamano del repositorio (10,4 GB) incluye pesos en precision completa; el despliegue en entornos con VRAM limitada requerira cuantizacion no documentada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_4B_stage2
- Modelo final con RL: https://huggingface.co/allenai/molmoweb2_4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Responsible Use Guidelines: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
