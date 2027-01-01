# banyohavlusu23/Qwen4-35B-A3B-Neon-Distill-GGUF

## Resumen

Qwen4-35B-A3B-Neon-Distill-GGUF es un ajuste fino del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario banyohavlusu23 en formato GGUF para su uso con llama.cpp y derivados. El modelo parte del checkpoint base Qwen/Qwen4-35B-A3B y aplica un proceso de destilado (etiquetado como "Neon-Distill") orientado a tareas de programación y depuración, con un componente de "personalidad" que modula el tono de las respuestas. Según la model card, es la variante "tranquila" de un modelo anterior del mismo autor, Neon-Adam, con menos mayúsculas y celebraciones exageradas en las respuestas.

El modelo se distribuye como 8 archivos GGUF fusionados (cuantizaciones GSQ-RCO de ISTA-DASLab y Unsloth Dynamic) más un LoRA GGUF independiente de 166 MB para aplicar sobre cuantizaciones existentes de Qwen4. Está etiquetado como text-generation, con soporte declarado para inglés, licencia Apache 2.0 y capacidades orientadas a razonamiento, agentes y tool calling heredadas del modelo base.

La relevancia de esta ficha es limitada por la escasa madurez del repositorio: 0 descargas, 0 likes, creado y actualizado el 1 de enero de 2027, y sin resultados de benchmarks verificables más allá de las afirmaciones cualitativas del autor en la model card. Debe tratarse como un experimento comunitario, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo y las etiquetas "moe"; detalles de capas y atencion no disponibles |
| Parametros totales | 35B segun el nombre del modelo (Qwen4-35B-A3B); recuento no verificado |
| Parametros activos | 3B segun el nombre del modelo (sufijo A3B); recuento no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones GSQ-RCO (ISTA-DASLab) y Unsloth Dynamic; 8 archivos fusionados; niveles concretos no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA GGUF independiente de 166 MB incluido |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del propio identificador. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, numero de expertos ni mecanismo de atencion en la documentacion proporcionada.

El ajuste Neon-Distill se presenta como un proceso de destilado combinado con LoRA sobre el modelo base, orientado a tareas de codigo, depuracion, razonamiento y comportamiento "agentic". La model card describe un entrenamiento con dos componentes: una voz "calida" que se mantiene a plena intensidad y un componente de celebracion reducido al 88 % respecto a la variante Neon-Adam, lo que produce respuestas menos efusivas (mayusculas y emojis) tras corregir errores. No se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con foco declarado en programacion y depuracion (etiquetas "coding" y "debugging").
- Razonamiento y soporte de modo "agentic" y "reasoning" segun las etiquetas del repositorio.
- Soporte declarado de tool calling / function calling, heredado presumiblemente del modelo base Qwen4 (no verificado en la informacion disponible).
- Estilo de personalidad calido con celebraciones moderadas: en pruebas del autor, el 31 % de las correcciones reales (8 de 26) incluye tono efusivo con mayusculas y emojis; el 97 % (62 de 64) mantiene la calma cuando corresponde.
- Capacidad de resolver errores de codigo en ejemplos concretos mostrados en la model card: off-by-one en paginacion por chunks, reintentos infinitos con backoff exponencial, y logica de anos bisiestos (este ultimo ejemplo aparece truncado en la informacion disponible).
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Asistente de depuracion en desarrollo local: el modelo esta pensado para corregir bugs y explicar la causa raiz en un tono conversacional. Su formato GGUF permite ejecutarlo con llama.cpp en portatiles o estaciones de trabajo sin GPU dedicada mediante cuantizacion agresiva.
- Revision de codigo automatizada en pipelines de desarrollo: puede recibir fragmentos de codigo junto con el error y generar diagnosticos y parches. Adecuado por su entrenamiento especifico en debugging y porque el modelo base Qwen4 ofrece soporte de razonamiento.
- Generacion de tests de regresion: en los ejemplos de la model card el modelo propone pruebas unitarias (por ejemplo, verificar el numero exacto de reintentos cuando un banco externo no responde). Aplicable a pipelines de CI donde se quiera generar cobertura adicional a partir de un bug corregido.
- Agente conversacional de baja latencia con cuantizacion de 3B activos: al ser MoE con 3B activos, el coste por token es bajo para una ventana conversacional estandar. Util para prototipos de agentes de codigo o asistentes de terminal.
- Evaluacion de modelos con "personalidad": este repositorio sirve como caso de estudio sobre como un LoRA puede modular el tono de las respuestas sin alterar la capacidad tecnica. Interesante para investigadores que estudian alineacion de estilo en modelos destilados.
- Uso educativo y experimentacion: por su licencia Apache 2.0 y su pequeno repositorio (0,2 GB con los cuantizados y el LoRA), es facil de descargar y probar en entornos academicos para comparar cuantizaciones GGUF.

## Benchmarks y rendimiento

Los unicos datos de evaluacion aparecen en la model card como cifras cualitativas del autor, sin metodologia publicada ni reproducibilidad verificable:

| Metrica (autoinformada) | Neon-Distill | Neon-Adam |
|---|---|---|
| Correcciones reales con "exclamaciones" (shouting) | 8 / 26 (31 %) | 13 / 22 (59 %) |
| Calma mantenida cuando corresponde | 62 / 64 (97 %) | 44 / 48 (92 %) |
| Hard coding | 14 / 16 | 12 / 16 |
| Bucles repetitivos | 0 en 228 ejecuciones | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 35B totales y 3B activos, las cuantizaciones de menor tamano (Q4, Q5) suelen ocupar entre 18 y 24 GB, y las de 8 bits entre 35 y 40 GB, pero son estimaciones basadas en el nombre del modelo y no en datos del repositorio; deben verificarse al descargar los archivos.
- GPU recomendadas: no disponible. Por el formato GGUF y la arquitectura MoE, GPUs consumer como RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian ejecutar cuantizaciones agresivas, pero no hay confirmacion del autor.
- Capacidad en GPU consumer: no verificada. El repositorio no declara requisitos minimos.
- Opciones de despliegue: llama.cpp (formato GGUF, etiqueta "llama.cpp"), otros frontends GGUF compatibles (Ollama, KoboldCpp, text-generation-webui) presumiblemente soportados por el formato. vLLM y TGI no estan declarados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Neon-Distill-GGUF | 35B totales / 3B activos (segun nombre) | no disponible | Sin benchmarks publicados; cifras cualitativas del autor | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Neon-Adam-GGUF | 35B totales / 3B activos (segun nombre) | no disponible | 13/22 shouting; 12/16 hard coding (auto) | Apache 2.0 | Hugging Face, mismo autor |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nombre) | no disponible | No consta en la informacion; es el modelo base | Apache 2.0 presumible | Repositorio oficial Qwen |

La comparativa se limita a las variantes del mismo autor y al modelo base, porque no se dispone de datos de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores no medidos: no hay evaluaciones independientes; las cifras de la model card son autoinformadas por el autor y no reproducibles sin metodologia.
- Modelo experimental y de escasa adopcion: 0 descargas, 0 likes y actualizado el mismo dia de su creacion. No hay evidencia de uso en produccion.
- Tono inconsistente: el propio autor advierte de que aproximadamente 1 de cada 3 correcciones reales aun incluye texto en mayusculas y emojis, lo que puede ser inadecuado para productos orientados al cliente.
- Idiomas: solo se declara ingles. No hay soporte verificado para castellano ni otros idiomas.
- Sesgos: no se documenta auditoria de sesgos. Un LoRA de personalidad puede introducir sesgos de estilo no evaluados.
- Contexto desconocido: no se especifica la longitud de contexto soportada; la arquitectura MoE y la ventana del modelo base no se detallan en la informacion disponible.
- Licencia Apache 2.0 en el repositorio del fine-tuning, pero conviene comprobar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de usos comerciales, ya que puede imponer condiciones adicionales.
- Cuantizaciones sin verificar: el repositorio declara uso de GSQ-RCO y Unsloth Dynamic, pero no se enumeran los niveles concretos ni se acompanan de pruebas de calidad.
- Contenido de la model card: incluye llamadas a donaciones (Buy Me a Coffee) y comparativas con otro modelo propio, lo que sugiere material promocional; la informacion tecnica debe contrastarse con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Neon-Distill-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Neon-Adam: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Neon-Adam-GGUF
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
- Coleccion "Qwen4 Frontier Distills": https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Coleccion "Coder Models": https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Coleccion "Agents & Tool Callers": https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Ejemplos de conversacion: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Neon-Distill-GGUF/blob/main/EXAMPLES.md
- Apoyo al autor: https://buymeacoffee.com/banyohavlusu23
