# aurmind/PACAN-1-10M

## Resumen
PACAN-1-10M (también llamado "ПАЦАН-1 · Сидорыч") es un modelo de generación de texto en ruso entrenado desde cero por el autor independiente aurmind (Dima Firsov) y publicado en Hugging Face bajo el identificador `aurmind/PACAN-1-10M`. Se trata de un decoder Transformer de 10.622.208 parámetros (10,6 millones) especializado en conversación coloquial en ruso, con una ventana de contexto de apenas 256 tokens. El proyecto nace como experimento para comprobar si un carácter conversacional concreto ("un tipo que se pasa el día en el patio dando consejos") cabe en unos 42,5 MB de pesos en FP32.

Es relevante no por su rendimiento bruto, sino como caso de estudio de entrenamiento desde cero a escala mínima: emplea un tokenizador BPE propio de 8.192 tokens, pesos en SafeTensors, inferencia mediante NumPy puro (sin dependencias de frameworks como PyTorch o llama.cpp) y un pipeline reproducible con `uv` y Python 3.12. Forma pareja con el modelo PACAN-2-106M ("Жека"), diez veces mayor (106,4 M de parámetros, contexto de 4.096 y vocabulario de 16.384), con el que se compara directamente en la model card.

La información disponible proviene exclusivamente de la model card y de los metadatos del Hub; no se han publicado datos de benchmarks estandarizados ni licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (10 bloques, anchura 256, 4 cabezas de 64, máscara causal, RoPE, SwiGLU de anchura 768, RMSNorm, pesos compartidos entre embedding de entrada y capa de salida) |
| Parametros totales | 10.622.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (historia, pregunta y respuesta) |
| Tipos de cuantizacion | No disponible (solo se distribuye en FP32) |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible en los metadatos del Hub; la model card remite a `DATA_SOURCES.md` para condiciones de uso |
| Formato de pesos | SafeTensors (`model.safetensors`), FP32, 42,5 MB; tokenizador en `tokenizer.json`; script de inferencia `run.py` |
| Vocabulario del tokenizador | 8.192 tokens (BPE de bytes propio) |
| Tamano del repositorio | 0,0 GB segun metadatos del Hub |

## Arquitectura y entrenamiento
El modelo es un decoder Transformer puro de 10 bloques con anchura 256 y atención multcabeza con 4 cabezas de 64 dimensiones, máscara causal y RoPE. Cada bloque usa SwiGLU con anchura intermedia de 768 y RMSNorm. La matriz de embedding de entrada y la capa de salida están atadas (weight tying). El modelo predice el siguiente token de forma autoregresiva, sin listas de respuestas prefabricadas ni plantillas en el script de inferencia.

El entrenamiento se realizó en dos fases. La primera se continuó sobre posts y comentarios de Pikabu (dataset `aiplatforms/Pikabushnik-RuDataset`) y chistes rusos (`samedad/mem-and-russian-jokes-dataset`), alcanzando el paso 4.631 con 75.842.810 posiciones de entrada sin relleno, incluyendo repeticiones. La segunda fase consistió en diálogos de patio generados con subagentes: de 277 familias de diálogos, 33 se reservaron para validación. Durante dos pasadas sobre Apple M5 se realizaron 400 actualizaciones de pesos, entrenando sobre 798 réplicas del personaje con historial de turnos previos. El checkpoint publicado corresponde al paso final 5.031 (no al mínimo de NLL, alcanzado en el paso 4.731), una elección explícita para reproducir el comportamiento del chat.

Se realizó una auditoría de memorización sobre 7.765 generaciones entre ambos modelos: 343 de 2.790 generaciones de este modelo contuvieron solapamientos de ocho tokens o más con el corpus externo (262 con la misma octava), y la coincidencia más larga fue de 10 tokens. En las 798 turnos de entrenamiento conocidos, el modelo nunca reprodujo la respuesta de referencia completa.

## Capacidades
- Generación de texto en ruso con estilo coloquial de "patio": respuestas cortas, con un registro conversacional consistente (por ejemplo, "Садись. Сколько зим?" ante un saludo).
- Conversación multi-turno dentro de la ventana de 256 tokens, con descarte de los pares más antiguos cuando la historia excede el contexto.
- Generación autoregresiva token a token con decodificación greedy por defecto; el script admite `--temperature`, `--top-p`, `--seed` y `--max-tokens`.
- Chat streaming por consola con comandos `/reset` y `/exit`.
- No dispone de tool calling, function calling, capacidad de agentes, visión, audio, matemáticas avanzadas ni razonamiento multi-paso verificado.
- Multilingüe: no. El modelo está entrenado y etiquetado únicamente en ruso.

## Casos de uso
- Investigación didáctica sobre entrenamiento desde cero: el modelo permite reproducir todo el pipeline (tokenizador BPE, SafeTensors, inferencia en NumPy puro) con un único script y en hardware de bajo consumo, lo que lo hace útil para enseñar los fundamentos de LLM sin infraestructura de GPU.
- Experimentos de personalidad y estilo en agentes conversacionales: el personaje "Sidorych" mantiene un registro coloquial consistente, útil para estudiar cómo se codifica un estilo en 10,6 M de parámetros y qué se pierde al reducir escala.
- Estudios de memorización y fuga de datos: la auditoría publicada (7.765 generaciones, 343 con solapamiento de 8 o más tokens) sirve como metodología aplicable a modelos de mayor tamaño.
- Chatbots de entretenimiento o demos web de bajo coste: la model card ofrece un botón de prueba en navegador (`aurmind.ru/pacan`), lo que permite una demo pública con 42,5 MB de pesos sin backend GPU.
- Referencia base para escalado: la comparativa Sidorych (10,6 M, 256 de contexto) frente a Zheka (106,4 M, 4.096 de contexto) funciona como experimento controlado de ley de escalado con diez veces más parámetros.
- Evaluación de inferencia en CPU y Apple Silicon: al ejecutarse con NumPy sobre M5, sirve para medir latencias de referencia de un Transformer pequeño sin frameworks.
- Test de memorización en corpus de dominio propio: el procedimiento de búsqueda de coincidencias de tokens generados contra un corpus externo es directamente reutilizable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos de evaluación son internos: NLL sobre 1.881 posiciones objetivo en validación, con cinco mediciones a lo largo de 400 pasos y mínimo en el paso 4.731 (se publica el paso 5.031). No se aportan cifras absolutas de NLL en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 42,5 MB de pesos más el estado de la ventana de 256 tokens; cabe en CPU y en cualquier GPU consumer, incluso en modelos integrados.
- GPU recomendadas: no se requiere GPU; el entrenamiento se documenta en Apple M5 (400 actualizaciones de pesos en dos pasadas).
- Cabe en GPU consumer: sí, en cualquier GPU (el cuello de botella es la ejecución en NumPy, no la memoria).
- Opciones de despliegue: script propio `run.py` con NumPy 2.3.5 y tokenizers 0.23.3 (Python 3.12, gestionado con `uv`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación es greedy por defecto y el coste dominante será el de la inferencia en NumPy sobre CPU, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Pesos FP32 | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| PACAN-1-10M (Sidorych) | 10,6 M | 256 | 8.192 | 42,5 MB | ru | no disponible |
| PACAN-2-106M (Zheka) | 106,4 M | 4.096 | 16.384 | 425,4 MB | ru | no disponible |

No disponible para alternativas de terceros: la información proporcionada solo permite comparar con la otra variante de la misma familia. La principal diferencia entre ambas es un factor de diez en parámetros, dieciséis veces más ventana de contexto (4.096 frente a 256) y el doble de vocabulario; según la model card, ninguno de los dos modelos produjo citas literales de 16 o más tokens de fuentes externas en las 7.765 generaciones auditadas.

## Limitaciones y advertencias
- Contexto muy reducido: 256 tokens para historia, pregunta y respuesta. Las pruebas multi-turno documentadas en la model card sugieren que el modelo llega al quinto turno pero pierde el hilo de la conversación.
- Alucinación y objetos inventados: la model card documenta que dos preguntas distintas (sobre un sillón y una veleta) produjeron el mismo objeto inventado ("una celda gris"), lo que indica memorización de respuestas y riesgo de contaminación temática.
- Idiomas: solo ruso; no se ha validado ningún otro idioma.
- Licencia no disponible en el Hub: antes de cualquier uso comercial es imprescindible consultar `DATA_SOURCES.md` del repositorio, que enumera fuentes, autores y condiciones de uso.
- Datos de entrenamiento con contenido de foro y humor ruso (Pikabu, chistes): es esperable la presencia de sesgos propios de esas fuentes, no auditada en la información disponible.
- Fase de diálogos: 277 familias de conversaciones generadas con subagentes y validación solo de 33 familias, muestra pequeña que limita la generalización a temas nuevos.
- Despliegue limitado: inferencia únicamente mediante un script en NumPy mantenido por el autor; no hay integración con servidores de inferencia estándar.
- Selección del checkpoint no óptima en error: se publica el paso 5.031 en lugar del mínimo de NLL (paso 4.731), elección motivada por la reproducción del chat, no por métrica.
- Metadatos del Hub con descargas 0 y repo de 0,0 GB reportados, coherentes con un modelo recién publicado, pero sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/aurmind/PACAN-1-10M
- Modelo pareja (PACAN-2-106M): https://huggingface.co/aurmind/PACAN-2-106M
- Demo en navegador: https://aurmind.ru/pacan/
- Chat con ambos modelos: https://aurmind.ru/pacan/#chat
- Historia de entrenamiento: https://aurmind.ru/pacan/training/
- Coste de GPU: https://aurmind.ru/pacan/cost/
- Explicación técnica de la ingeniería: https://aurmind.ru/pacan/engineering/
- Fuentes, autores, versiones y condiciones de uso: https://huggingface.co/aurmind/PACAN-1-10M/blob/main/DATA_SOURCES.md
- Dataset Pikabu: https://huggingface.co/datasets/aiplatforms/Pikabushnik-RuDataset
- Dataset de chistes rusos: https://huggingface.co/datasets/samedad/mem-and-russian-jokes-dataset
- Herramienta `uv`: https://docs.astral.sh/uv/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
