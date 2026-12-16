# glitchedvdb/flowlite-0.5b

## Resumen

FlowLite 0.5B es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, desarrollado por el usuario glitchedvdb, que convierte la salida bruta de un sistema de reconocimiento de voz en texto limpio y bien formateado. No es un modelo de dictado en sentido estricto: no transcribe audio, sino que actúa como capa de post-procesado sobre una transcripción ya existente, eliminando muletillas, aplicando autocorrecciones, interpretando puntuación hablada y generando listas, pasos numerados y párrafos.

El modelo resuelve un problema concreto en aplicaciones de dictado offline: el habla espontánea no se parece al texto escrito, y los reconocedores como Whisper producen transcripciones literales difíciles de usar. Con 0.5B parámetros base y un adaptador LoRA de rango 16, está pensado para ejecutarse en hardware modesto, incluso en una GPU de portátil con 4 GB de VRAM.

Es relevante porque demuestra que un ajuste fino muy pequeño y reproducible (1.245 pares de entrenamiento, una hora en una RTX 3050 Laptop) puede reducir el WER formateado del 63,3 % al 1,7 % en su conjunto de prueba sin listas, y al 4,9 % en el conjunto con listas, superando ampliamente a una línea base basada en expresiones regulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0.5B en el modelo base; adaptador LoRA con r=16, alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 512) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el ejemplo usa bf16) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen2.5-0.5B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el transformer decoder-only Qwen2.5-0.5B-Instruct. El adaptador se aplica a todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down) con rango 16, alpha 32 y dropout 0.05. El ajuste se realizó con TRL mediante supervisión fina (SFT), calculando la pérdida únicamente sobre la completación. Hiperparámetros: tasa de aprendizaje 2e-4, 3 épocas, tamaño de lote 2 con acumulación de gradiente de 8, longitud máxima 512. El entrenamiento completo requirió aproximadamente una hora en una RTX 3050 Laptop GPU de 4 GB.

Los datos de entrenamiento parten de unos 260 textos escritos a mano (mensajes, correos, notas, escritura técnica) más 71 casos de listas, pasos y texto que debe permanecer como prosa. Un simulador de dictado genera varias versiones habladas realistas de cada texto (muletillas, tartamudeos, autocorrecciones, puntuación hablada, números en palabras, indicaciones de lista) para producir 1.245 pares de entrenamiento. La validación y el conjunto de prueba se separan por texto fuente, de modo que ningún texto de prueba se vio durante el entrenamiento. Como innovación de inferencia, la model card recomienda decodificación por búsqueda de prefijo (prompt-lookup decoding) con 10 tokens, que copia fragmentos de la entrada y acelera la generación aproximadamente 2x.

## Capacidades

- Limpieza de transcripciones: elimina muletillas ("um", "uh") y tartamudeos ("is is").
- Aplicación de autocorrecciones habladas: "twenty-two, I mean, twenty" pasa a "20".
- Conversión de puntuación hablada: "comma", "period", "new paragraph" se transforman en signos y saltos de párrafo.
- Normalización de números, horas y cantidades a la forma escrita habitual.
- Formateo de listas con viñetas, pasos numerados y párrafos.
- Restricción explícita de contenido: no responde, no resume ni añade información; solo limpia y formatea.
- Generación de texto conversacional mediante plantilla de chat (heredada de Qwen2.5-0.5B-Instruct).
- No dispone de tool calling, visión, audio ni modo de razonamiento extendido (etiquetas think) propios; el adaptador está especializado exclusivamente en formateo de dictado.

## Casos de uso

- Aplicación de dictado offline en escritorio: integrado en la app FlowLite (opción "Fully local"), el adaptador recibe la transcripción de un reconocedor como Whisper y devuelve texto listo para pegar en cualquier ventana, todo sin conexión y en hardware de 4 GB de VRAM.
- Notas de reunión a partir de voz: el modelo convierte una transcripción con muletillas y autocorrecciones en actas limpias con listas de acciones, manteniendo el contenido literal del hablante.
- Redacción de correos por voz: la capacidad de interpretar "comma", "period" y "new paragraph" permite dictar correos con puntuación y estructura de párrafos sin tocar el teclado.
- Generación de listas de la compra o tareas: el entrenamiento específico con 71 casos de listas y pasos hace que frases como "I have to buy shampoo toothpaste and batteries" se conviertan en una lista con viñetas correctamente formateada.
- Post-procesado en pipelines de transcripción: puede insertarse como etapa intermedia entre un ASR y un sistema de almacenamiento o indexación, reduciendo el WER formateado del 63,3 % (Qwen2.5-0.5B sin ajustar) al 1,7 % en el conjunto sin listas.
- Asistentes de accesibilidad: personas con movilidad reducida o que dictan por voz pueden obtener texto con formato profesional en tiempo real (latencia p50 de 331 ms en una RTX 3050 Laptop).
- Limpieza de transcripciones de entrevistas o clases: el modelo normaliza números y corrige tartamudeos sin alterar el contenido, lo que facilita la lectura y el análisis posterior.

## Benchmarks y rendimiento

Conjunto de prueba: 132 dictados simulados de textos manuscritos reservados del entrenamiento, 28 de ellos listas o párrafos. Latencia medida en RTX 3050 Laptop GPU (4 GB), `transformers` `generate`, bf16, batch size 1, con prompt-lookup decoding.

| Formateador | WER formateado ↓ | Exact match ↑ | Layout match ↑ | Listas: exact ↑ | Listas: layout ↑ | Latencia p50 |
|---|---|---|---|---|---|---|
| Línea base por reglas (regex) | 23,1 % | 26,5 % | 79,5 % | 0 % | 3,6 % | <1 ms |
| FlowLite v1 (sin entrenamiento en listas) | 12,0 % | 75,0 % | 78,8 % | 0 % | 0 % | 544 ms |
| Este modelo | 4,9 % | 73,5 % | 91,7 % | 57,1 % | 64,3 % | 331 ms |

En un conjunto de prueba anterior sin listas, la misma receta llevó al Qwen2.5-0.5B con prompt (sin ajustar) del 63,3 % al 1,7 % de WER formateado, con un 0,3 % de WER de contenido: el modelo ajustado casi nunca elimina ni inventa palabras. El WER formateado cuenta mayúsculas y puntuación; el layout match mide la proporción de salidas con la estructura de líneas correcta (viñetas, números, líneas en blanco).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en bf16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA fusionado y el contexto de generación, cabe holgadamente en 4 GB de VRAM. No se han publicado cifras para cuantizaciones de 4 u 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor midió latencias en una RTX 3050 Laptop (4 GB). Modelos como RTX 4090, A100 o H100 son innecesarios por tamaño, pero acelerarían la latencia.
- Cabe en GPU de consumo: sí, en RTX 3050 Laptop y superiores; también en GPU integradas con suficiente memoria compartida, aunque no hay datos publicados.
- Opciones de despliegue: `transformers` con `peft` (ejemplo oficial de la model card); la app FlowLite lo descarga automáticamente en modo "Local model". No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: p50 de 331 ms en RTX 3050 Laptop con prompt-lookup decoding (10 tokens), batch size 1, bf16. El autor indica que el prompt-lookup decoding es aproximadamente 2x más rápido que la generación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en formateo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowLite 0.5B (este modelo) | 0.5B + LoRA r=16 | No disponible (entrenado a 512) | WER formateado 4,9 %; layout 91,7 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct sin ajustar | 0.5B | 32K en el modelo base (no confirmado aquí) | WER formateado 63,3 % en el conjunto sin listas | Apache 2.0 | Hugging Face |
| Línea base por reglas (regex) | No aplica | No aplica | WER formateado 23,1 %; layout 79,5 % | No disponible | Implementación propia |
| FlowLite v1 (sin entrenamiento en listas) | 0.5B + LoRA | No disponible | WER formateado 12,0 %; layout 78,8 % | No disponible | Versión anterior del mismo proyecto |

No se dispone de datos de otros modelos de formateo de dictado en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe, por lo que no es adecuado para dictado en castellano sin un nuevo ajuste.
- Los datos de prueba provienen del mismo simulador de dictado que los de entrenamiento, así que las métricas son en distribución; los dictados reales son más ruidosos.
- Fallos conocidos: listas dentro de un mensaje más largo, listas del tipo "remind me to …", dos puntos anunciados ("two things: first …, second …") que no siempre se numeran, y "new paragraph" hablado en cartas.
- No puede corregir palabras que el reconocedor de voz transcribió mal (la model card se corta en ese punto, pero la limitación es explícita).
- Riesgo de alucinación bajo en contenido (0,3 % de WER de contenido en el conjunto sin listas), pero el modelo está restringido a no añadir información; cualquier uso fuera de esa tarea no está validado.
- Requiere el prompt de sistema específico (`system_prompt.txt` del repositorio) y el transcript como mensaje de usuario; usarlo con otra plantilla degrada el resultado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/glitchedvdb/flowlite-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio FlowLite (app, datos, entrenamiento y evaluación): https://github.com/VDB24/FlowLite
- TRL (biblioteca de entrenamiento): https://github.com/huggingface/trl
