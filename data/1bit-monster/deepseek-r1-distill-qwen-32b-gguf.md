# 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-32B-GGUF

## Resumen

Este repositorio aloja una cuantizacion GGUF en formato Q4_K_M del modelo DeepSeek-R1-Distill-Qwen-32B, un modelo de razonamiento de 32 763 876 352 parametros (32,76 B) obtenido por DeepSeek destilando capacidades de R1 sobre la base de Qwen 32B. La cuantizacion no es propia: el autor, 1bit-MONSTER, re-hospeda los bytes sin modificar de bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF en la revision 1dc8cf9ffa5dd333057ea1b09ccf4772d8726dec, con el objetivo de servir el archivo desde su motor de inferencia (1bit engine) sobre GPU AMD Strix Halo.

La relevancia practica es acotada: se trata de un espejo de una cuantizacion de terceros, con mediciones de rendimiento publicadas sobre hardware concreto y una advertencia explicita de calidad. El propio autor indica que el archivo Q4_K_M mide un 91,4 % de coincidencia en top-1 (KLD medio de 0,0514) frente al modelo en BF16, por debajo del 95 % que fijan como umbral para una cuantizacion que consideren apta, y recomienda usar Q8_0 o superior si se prioriza calidad.

Para quien necesite el modelo en produccion, la referencia real es el modelo base de DeepSeek o la cuantizacion original de bartowski; este repositorio resulta util sobre todo como fuente de mediciones y como punto de entrada al flujo del motor 1bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 32B, destilacion de razonamiento de DeepSeek-R1); sin detalle adicional en la informacion disponible |
| Parametros totales | 32 763 876 352 (32,76 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M en este repositorio (un unico archivo); el autor recomienda Q8_0 o mayor para uso de calidad |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF (safetensors como formato del modelo base en BF16) |

## Arquitectura y entrenamiento

El modelo subyacente, deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, es un modelo de razonamiento de aproximadamente 32,76 B de parametros con arquitectura transformer densa basada en Qwen 32B, destilado a partir de DeepSeek-R1 con datos de razonamiento. La model card de este repositorio no aporta detalles sobre el proceso de destilacion, el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de etapas de RLHF o DPO: esa informacion no esta disponible en los metadatos proporcionados.

El elemento tecnico especifico de este repositorio es la cuantizacion: Q4_K_M generada por bartowski con el esquema de cuantizacion de llama.cpp, que emplea una precision mixta (bloques K-quant de 4 bits para la mayoria de tensores con tensores seleccionados en mayor precision). El autor cita el uso de imatrix en las etiquetas del repositorio. Las mediciones de calidad reportadas se hicieron en CPU sobre 16 ventanas de 512 tokens de wikitext-2, comparando la distribucion de logits del GGUF frente al BF16 del modelo base.

## Capacidades

- Generacion de texto ofensiva/instructiva y razonamiento paso a paso derivado de DeepSeek-R1; la model card no detalla el modo de razonamiento ni menciona etiquetas think de forma explicita.
- Razonamiento matemático y de codigo, presumiblemente heredado del modelo destilado de R1 (no cuantificado en la informacion disponible).
- Conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no indicados).
- Vision y audio: no disponibles; el modelo es solo texto.
- Despliegue local en GPU AMD Strix Halo mediante el motor 1bit (ruta HRX GPU).

## Casos de uso

- Razonamiento matemático asistido en entornos de analisis: el modelo destilado de R1 esta orientado a resolver problemas paso a paso; la cuantizacion Q4_K_M permite ejecutarlo en hardware de 20 GB de VRAM o sistemas con memoria unificada.
- Generacion de codigo en pipelines de desarrollo local: con 32,76 B de parametros, el modelo puede generar funciones completas y explicar su logica en un entorno sin salida a la nube, usando llama.cpp o el motor 1bit.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mediciones de KLD y coincidencia top-1 frente a BF16, lo que lo hace util como referencia para decidir entre Q4_K_M y Q8_0 en un despliegue propio.
- Inferencia en hardware AMD Strix Halo con memoria unificada: con 19,9 GB de repositorio y un archivo Q4_K_M, cabe en la plataforma Ryzen AI MAX+ 395 (Radeon 8060S, 128 GB de memoria unificada tipicamente), donde el autor reporta pp512 de 237 tok/s y tg128 de 9,3 tok/s en el backend Vulkan (ya retirado).
- Prototipado de asistentes de documentacion tecnica: la ventana de contexto del modelo base soporta documentos largos, aunque en esta ficha la longitud exacta no esta disponible; util para resumir y responder preguntas sobre manuales sin infraestructura en la nube.
- Investigacion sobre destilacion de razonamiento: el binario cuantizado permite reproducir experimentos de prompting y evaluacion de cadenas de pensamiento en una GPU consumer o en una APU sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Si hay metricas de calidad de cuantizacion y de throughput reportadas por el autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 91,4 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD medio frente a BF16 | 0,0514 | igual que la fila anterior |
| Umbral de calidad del autor | 95 % top-1 | requisito para considerar apta una cuantizacion anunciada |
| pp512 | 237 tok/s | Strix Halo, backend Vulkan (retirado), medicion de 2026-09 |
| tg128 | 9,3 tok/s | Strix Halo, backend Vulkan (retirado), medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada para el archivo Q4_K_M: en torno a 20-22 GB si se carga completo con su contexto; el repositorio ocupa 19,9 GB. Con KV cache y contexto largo la cifra crece segun la ventana configurada.
- GPU recomendadas: A100 40 GB, H100, RTX 6000 Ada, RTX 4090 (24 GB, ajustado pero viable con contextos cortos) y L40S.
- Cabe en GPU consumer: si en RTX 4090 (24 GB) con contexto moderado; en RTX 3090 de 24 GB con las mismas condiciones. En GPUs de 16 GB no cabe sin descarga parcial a RAM o un quant de menor bit.
- Sistemas de memoria unificada: el autor lo ejecuta en AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S, XDNA 2 NPU), donde cabe sin comprometer la RAM del sistema.
- Opciones de despliegue: llama.cpp (origen del GGUF), el motor 1bit (`1bit serve -m ... --device hrx`), Ollama u otros frontales basados en GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: 237 tok/s de prompt processing y 9,3 tok/s de generacion en Strix Halo con Vulkan (backend retirado); las cifras con la ruta HRX actual estan pendientes de re-medicion segun el autor. En A100/H100 se esperan cifras sustancialmente mayores, pero no hay datos publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B-GGUF (1bit-MONSTER, este repo) | 32,76 B | no disponible | MIT | GGUF Q4_K_M, 19,9 GB | Espejo de bartowski; 91,4 % top-1 frente a BF16 |
| bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF | 32,76 B | no disponible | MIT | GGUF (varios quants) | Fuente original de los bytes re-hospedados |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32,76 B | no disponible | MIT | safetensors BF16 | Modelo base de referencia en plena precision |
| DeepSeek-R1-Distill-Qwen-14B | aproximadamente 14 B | no disponible | MIT | safetensors, GGUF | Alternativa menor para GPUs de 12-16 GB |

## Limitaciones y advertencias

- Calidad de cuantizacion: el autor advierte de que este Q4_K_M esta por debajo de su umbral de 95 % de coincidencia top-1 (mide 91,4 %), por lo que recomienda Q8_0 o superior si la calidad prima sobre el tamano.
- Datos ausentes: la model card no documenta longitud de contexto, idiomas, dataset de entrenamiento, procesos de alineacion ni rendimiento en benchmarks; todo ello debe consultarse en el repositorio del modelo base de DeepSeek.
- Riesgo de alucinacion: los modelos de razonamiento destilados pueden producir cadenas de pensamiento plausibles pero incorrectas en tareas de matemáticas o código complejos; no hay evaluaciones en esta ficha que lo cuantifiquen.
- La licencia MIT del modelo base permite uso comercial y modificacion con atribucion; el repositorio re-hospedado conserva esa licencia, pero conviene verificar la aplicabilidad del esquema de cuantizacion de terceros (bartowski) en el producto final.
- Ejecucion en produccion: el motor 1bit citado es un proyecto de terceros con backend Vulkan retirado recientemente y cifras HRX aun por medir; para produccion conviene usar llama.cpp o vLLM con el formato adecuado y revalidar el rendimiento en el hardware objetivo.
- Sesgos: al no haber informacion sobre el dataset de entrenamiento del modelo base, los sesgos linguisticos y culturales no pueden caracterizarse desde esta ficha.
- Tamano de contexto reducido en cuantizaciones: al cargar un GGUF en memoria unificada, el contexto real disponible puede limitarse si la KV cache compite por la misma RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Repositorio del motor 1bit (Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
