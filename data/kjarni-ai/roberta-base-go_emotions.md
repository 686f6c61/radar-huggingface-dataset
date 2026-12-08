# kjarni-ai/roberta-base-go_emotions

## Resumen

roberta-base-go_emotions es un modelo de clasificación de texto basado en RoBERTa-base (125 millones de parámetros) afinado por Sam Lowe sobre el corpus GoEmotions de Google: 58.000 comentarios de Reddit etiquetados con 27 emociones más una categoría neutra. El modelo es multi-etiqueta, de modo que cada emoción recibe una puntuación independiente entre 0 y 1 y un mismo texto puede activar simultáneamente varias categorías (por ejemplo, gratitud y alegría). La versión aquí descrita la publica kjarni-ai como réplica byte a byte de los pesos originales, empaquetada para su uso con la librería nativa Kjarni.

El interés de esta réplica no está en el modelo en sí, que es idéntico al original, sino en el entorno de ejecución: Kjarni permite ejecutar la inferencia de forma local y offline sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor, con bindings para Python, Rust, C#, C++ y Go. El repositorio ocupa unos 0,5 GB y los pesos se descargan en el primer uso.

Se trata, por tanto, de una pieza de infraestructura para integrar análisis de emociones en aplicaciones nativas o pipelines ligeros, no de un modelo nuevo. Su relevancia actual radica en la demanda de clasificadores pequeños, rápidos y desplegables en entornos sin dependencias pesadas, y en el hecho de que el modelo base original es un estándar de facto para el reconocimiento de emociones en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base), clasificación multi-etiqueta |
| Parametros totales | 124.667.678 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens, dato no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (configuración y tokenizer incluidos) |

## Arquitectura y entrenamiento

La arquitectura es la de RoBERTa-base: un transformer encoder con 12 capas, 12 cabezas de atención y dimensión oculta de 768, sobre el que se añade una cabeza de clasificación multi-etiqueta. El modelo original fue afinado por Sam Lowe sobre GoEmotions, un dataset de 58.000 comentarios de Reddit anotados con 27 emociones y una etiqueta neutra. La formulación es multi-label: cada emoción se puntúa de forma independiente mediante una sigmoide, de modo que las probabilidades no suman uno y un texto puede recibir varias etiquetas simultáneas. Kjarni lee esta configuración del propio modelo, por lo que respeta el comportamiento multi-etiqueta en la inferencia.

La réplica de kjarni-ai no modifica nada del modelo: los pesos safetensors, la configuración y el tokenizer son idénticos byte a byte a los de SamLowe/roberta-base-go_emotions en la revisión `d75048347613a25d77de8cf6412eaae9fa7b26be`. Se eliminan las copias en PyTorch, TensorFlow, ONNX y otros formatos, y se sustituye la model card. No se documentan en la información disponible detalles adicionales sobre el proceso de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; para ello se remite a la model card original.

## Capacidades

- Clasificación de emociones en texto en inglés con 28 etiquetas (27 emociones más neutro).
- Clasificación multi-etiqueta: varias emociones pueden activarse a la vez con puntuaciones independientes.
- Devuelve el conjunto completo de etiquetas con sus puntuaciones, ordenadas de mayor a menor, además de la etiqueta principal.
- Ejecución local y offline sin Python, PyTorch, ONNX Runtime ni servidor.
- Bindings nativos para Python, Rust, C#, C++ (C++23) y Go.
- Interfaz de línea de comandos (`kjarni classify`) con opción `--top-k` para limitar el número de etiquetas mostradas.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es exclusivamente un clasificador de texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento y emoción en atención al cliente: clasificar los mensajes entrantes de un sistema de soporte para detectar frustración, gratitud o enfado y enrutar los casos con mayor carga emocional a agentes humanos o a colas prioritarias.
- Moderación de comunidades online: procesar comentarios de foros o redes sociales para identificar emociones negativas intensas (ira, disgusto) y priorizar su revisión, aprovechando la clasificación multi-etiqueta para no perder matices.
- Monitorización de reputación de marca: analizar menciones en inglés en redes y prensa para agregar la distribución emocional a lo largo del tiempo y detectar picos de emociones negativas asociados a incidentes.
- Investigación en ciencias sociales y psicología computacional: etiquetar corpus de texto en inglés con las 28 categorías de GoEmotions para estudios de análisis emocional, con la ventaja de ejecutarse de forma local y offline sobre grandes volúmenes sin coste de API.
- Enriquecimiento de pipelines de datos: añadir columnas de emoción a datasets de reseñas, encuestas o tickets como paso previo a modelos de recomendación o de análisis de producto, integrándolo en herramientas nativas en Rust, Go o C# sin dependencias de Python.
- Aplicaciones de escritorio y embebidas: incorporar análisis emocional en una aplicación nativa (C++, C#, Rust) que debe funcionar sin conexión, gracias al tamaño reducido del modelo (unos 500 MB) y a la ausencia de servidor.
- Filtrado previo en sistemas de generación: clasificar la emoción del texto de entrada para condicionar la respuesta de un modelo generativo o para activar salvaguardas cuando se detecta ira o disgusto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 125 millones de parámetros en safetensors, el peso de los pesos ronda los 500 MB; la huella en memoria en FP32 se sitúa en torno a 0,5 GB y puede reducirse con cuantización, aunque la información disponible no documenta formatos cuantizados.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente, incluidas GPUs de consumo.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; se espera que funcione en tarjetas de gama baja y media, aunque no se aportan cifras concretas de latencia.
- Opciones de despliegue: la vía documentada es la librería Kjarni (CLI, Python, Rust, C#, C++, Go) con ejecución local y offline. No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| kjarni-ai/roberta-base-go_emotions | 124,7 M | no disponible | en | MIT | safetensors, runtime Kjarni nativo |
| SamLowe/roberta-base-go_emotions | 125 M | hasta 512 tokens (RoBERTa-base) | en | MIT | safetensors, PyTorch, ONNX, TensorFlow |
| Modelos de emoción basados en BERT/DistilBERT | variable (60-110 M) | 512 tokens | en (mayoría) | variable | safetensors, PyTorch, ONNX |

La comparación más directa es con el modelo original de Sam Lowe, del que esta réplica es copia exacta en pesos y configuración; la diferencia está en el runtime (Kjarni nativo y offline frente a PyTorch/ONNX) y en que la réplica omite las copias en otros formatos. Frente a alternativas basadas en DistilBERT, el modelo aquí descrito ofrece 28 etiquetas y clasificación multi-etiqueta, si bien no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sobre comentarios de Reddit, lo que puede introducir sesgos de dominio, registro y demografía; la model card original documenta limitaciones y sesgos que no se reproducen aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas en textos ambiguos, irónicos o fuera del dominio de Reddit.
- Limitaciones de idioma: solo inglés; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de contexto: la longitud máxima de entrada no se documenta en la información disponible; RoBERTa-base admite hasta 512 tokens, pero conviene verificar el truncado en la implementación concreta.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero se recomienda revisar la licencia del modelo original y del dataset GoEmotions.
- La réplica no está afiliada ni respaldada por Sam Lowe; para evaluación, limitaciones y sesgos debe consultarse la model card original.
- El modelo no es generativo ni soporta tool calling, agentes o razonamiento multi-paso; usarlo fuera de la clasificación de emociones no es adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/roberta-base-go_emotions
- Modelo original: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Kjarni (documentación): https://kjarni.ai
- Kjarni (repositorio y releases): https://github.com/kjarni-ai/kjarni
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
