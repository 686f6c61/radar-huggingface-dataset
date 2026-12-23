# Brutusresmi/qwen35-2b-turkish-econ-summary-GGUF

## Resumen

`Brutusresmi/qwen35-2b-turkish-econ-summary-GGUF` es un modelo derivado de Qwen3.5-2B afinado con LoRA para resumir noticias economicas en turco en una o dos frases. Lo publica el usuario Brutusresmi como proyecto de aprendizaje, con pesos cuantizados a 4 bits en formato GGUF (Q4_K_M) para ejecucion local en un portatil.

El problema que aborda es acotado: generar resumenes breves, neutrales y centrados en la informacion de articulos de economia en turco, un dominio y un idioma con pocos modelos especializados disponibles. La relevancia practica esta en que demuestra un flujo completo de afinado eficiente (LoRA con Unsloth en una T4 gratuita de Colab, en unos 10 minutos) y despliegue en llama.cpp/Ollama con un unico fichero de 1,2 GB.

El entrenamiento se hizo sobre 405 articulos de economia en turco filtrados del dataset HTV-News, con 45 articulos de validacion. El modelo base es Qwen/Qwen3.5-2B y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el adaptador LoRA representa el 0,49 % de los parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de llama-server; el maximo del modelo base no se indica |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se afina con LoRA de rango 16 y alpha 16 aplicado a las proyecciones q/k/v/o y gate/up/down, lo que supone el 0,49 % de los parametros. El entrenamiento se realizo con Unsloth en una GPU T4 gratuita de Colab durante aproximadamente 10 minutos, con 2 epocas, tasa de aprendizaje 2e-4 y batch efectivo de 8. Posteriormente el adaptador se fusiono a 16 bits, se convirtio con `convert_hf_to_gguf.py` de llama.cpp y se cuantizo con `llama-quantize` en Q4_K_M.

Los datos consisten en 405 articulos de economia en turco (mas 45 de validacion) filtrados del dataset HTV-News mediante palabras clave del titulo, eliminando duplicados, ruido de sucesos y celebridades, y resumenes que eran copia de la primera frase. No se menciona uso de RLHF ni DPO. El modelo es solo texto: el codificador de vision del modelo base no se incluye. El autor indica que el prompt de entrenamiento usa las etiquetas think desactivadas (`enable_thinking: false`).

## Capacidades

- Generacion de texto en turco orientada a resumen extractivo y ligeramente abstractivo.
- Resumen de articulos de economia en 1-2 frases (media de 25,1 palabras en la evaluacion).
- Instrucciones por chat con system prompt especifico de editor economico.
- Modo de razonamiento desactivable mediante `enable_thinking: false` en llama.cpp.
- No incluye capacidades de vision (el codificador visual del base no se ha conservado).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- Capacidad multilingue limitada al turco; no se reporta rendimiento en otros idiomas.

## Casos de uso

- Resumen diario de prensa economica turca: el modelo recibe el cuerpo de cada noticia y devuelve una o dos frases para boletines o alertas internas, aprovechando su formato de salida entrenado (25 palabras de media).
- Clasificacion y triaje de noticias en un pipeline editorial: al reducir cada articulo a un resumen corto se facilita el etiquetado posterior y la priorizacion por relevancia.
- Prototipado local en portatil: con 1,2 GB en Q4_K_M se puede ejecutar via Ollama o llama.cpp sin GPU dedicada para experimentar con resumenes en turco.
- Generacion de titulares y entradillas: el modelo produce resumenes neutrales y centrados en informacion, utiles como borrador para editores humanos.
- Investigacion sobre afinado eficiente: sirve como referencia reproducible (codigo y mediciones en el repositorio del autor) para LoRA de bajo coste sobre modelos de 2B en un dominio concreto.
- Filtrado previo en sistemas de monitorizacion de mercados: resumir comunicados o noticias antes de pasarlos a un analista o a otro modelo de mayor tamano reduce el volumen de texto a procesar.
- Evaluacion de tecnicas de cuantizacion: el par base/afinado en Q4_K_M permite medir la perdida de calidad por cuantizacion en una tarea de resumen con ROUGE.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 50 articulos reservados:

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L | Longitud media |
|---|---|---|---|---|
| Qwen3.5-2B base | 0.221 | 0.099 | 0.178 | 58,4 palabras |
| Este modelo (Q4_K_M, llama.cpp) | 0.324 | 0.181 | 0.288 | 25,1 palabras |

Los resumenes de referencia tienen una media de aproximadamente 25 palabras. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2-1,5 GB con Q4_K_M (tamano del fichero de pesos 1,2 GB), mas el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; el autor lo disena para ejecutarse en un portatil.
- Opciones de despliegue: Ollama (`ollama run hf.co/Brutusresmi/qwen35-2b-turkish-econ-summary-GGUF`), llama.cpp (`llama-server -hf ... -c 4096 --chat-template-kwargs '{"enable_thinking":false}'`).
- Latencia y throughput estimados: no disponible (no se publican mediciones de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-2B + LoRA turco) | No disponible (base 2B, LoRA 0,49 %) | 4096 en el ejemplo de ejecucion | Resumen de noticias economicas en turco | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | No disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Modelos de resumen en turco de proposito general | No disponible | No disponible | Resumen generico | Variable | No disponible |

No se dispone de datos comparativos de otros modelos especializados en resumen economico en turco en la informacion proporcionada. Frente al base, el afinado mejora ROUGE-L de 0,178 a 0,288 y ajusta la longitud media de 58,4 a 25,1 palabras, acercandose a la referencia de ~25 palabras.

## Limitaciones y advertencias

- No es fiable para hechos: el autor advierte de que puede convertir una condicion en un hecho ("si el indice supera 11.900" pasa a "tras alcanzar 11.900") o intercambiar detalles. No debe usarse sin revision humana, especialmente en informacion financiera.
- Sesgo de fuente: entrenado con una sola cabecera (HTV-News), por lo que puede reflejar su estilo y encuadre.
- Evaluacion reducida: 50 articulos y metrica de solapamiento de palabras (ROUGE), que no mide exactitud factual.
- Solo texto: no incluye el codificador de vision del modelo base.
- Idioma: entrenado unicamente en turco; el rendimiento en otros idiomas no esta documentado.
- Datos de entrenamiento: usados con fines de investigacion y aprendizaje segun la ficha del dataset; no se redistribuyen en el repositorio.
- Licencia: Apache 2.0, permisiva para uso comercial, pero las limitaciones de fiabilidad factual desaconsejan su uso autonomo en produccion.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Brutusresmi/qwen35-2b-turkish-econ-summary-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset HTV-News: https://huggingface.co/datasets/nihalzk/HTV-News
- Repositorio del autor (codigo y mediciones): https://github.com/Brutusofficial/local-llm-lab
