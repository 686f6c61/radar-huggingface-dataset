# hmehta9911/offerlane-writer-1.7B-q4f16_1-MLC

## Resumen
OfferLane writer 1.7B es un ajuste fino del modelo Qwen/Qwen3-1.7B orientado a la reescritura de lineas de curriculo y proyectos para adaptarlas a una oferta de empleo concreta, citando las evidencias de las que procede cada afirmacion. Lo firma el usuario hmehta9911 y se distribuye ya convertido al formato q4f16_1 de MLC, preparado para ejecutarse en navegador con WebLLM. El modelo conserva los nombres y formas de tensor de mlc-ai/Qwen3-1.7B-q4f16_1-MLC, de modo que WebLLM lo carga con la libreria precompilada de ese modelo base sin compilacion adicional.

Su relevancia es practica: frente al Qwen3 1.7B sin ajustar, reduce a 19 las lineas que el verificador de la aplicacion descarta en el conjunto sintetico (frente a 95) y mejora la tasa de peticiones completadas en curriculos reales de 0,86 a 0,93, con un tiempo por caso menor (10 segundos frente a 13). La propuesta no es un modelo generalista, sino un componente de una arquitectura con verificacion obligatoria en la que cada linea generada se contrasta con hechos extraidos y solo se muestra si la comprobacion pasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3 1.7B) con adaptador LoRA de rango 16 fusionado |
| Parametros totales | 1,7 mil millones (modelo base Qwen3 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16_1 (MLC, grupo de cuantizacion de 4 bits con pesos de 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (mlc-llm / web-llm), q4f16_1 |

## Arquitectura y entrenamiento
El modelo parte de Qwen3 1.7B, un transformer decoder-only, al que se aplico un adaptador LoRA de rango 16 sobre las 28 capas durante 277 pasos, con la parte del prompt enmascarada en la perdida. Se generaron 2.243 prompts a partir de 200 personas ficticias y de ofertas de empleo publicas, sin utilizar curriculos reales. Las respuestas las produjo Qwen3 4B como profesor, y solo se retuvieron aquellas lineas que superaron la comprobacion de anclaje de la aplicacion, quedando 1.110 filas de entrenamiento y 72 de validacion. La perdida de validacion descendio de 0,95 a 0,13.

Los pesos resultantes se fusionaron en el modelo base y se convirtieron a MLC q4f16_1, por lo que el artefacto es directamente desplegable con WebLLM usando la libreria precompilada de mlc-ai/Qwen3-1.7B-q4f16_1-MLC. La especializacion consiste en reescribir lineas de un proyecto o puesto concreto, citando para cada linea los hechos en los que se apoya, y en no incorporar instrucciones plantadas en el texto de la oferta.

## Capacidades
- Reescritura de lineas de curriculo, proyectos y experiencia para adaptarlas a una oferta laboral indicada.
- Cita de hechos: cada linea reescrita apunta a las evidencias concretas que utiliza, de modo que un verificador externo puede validarla.
- Resistencia a inyeccion de prompt: en el conjunto de evaluacion, ninguna instruccion insertada en una oferta llego a la salida del modelo.
- Generacion de texto cumpliendo la estructura esperada por la aplicacion, con respuestas inferiores a diez segundos por caso en su pipeline.
- Razonamiento y codigo generales heredados de Qwen3 1.7B, sin datos de benchmark propios.
- Soporte de tool calling: no documentado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Adaptacion de lineas de experiencia a una oferta concreta: el modelo recibe una oferta y las lineas de un puesto, y propone una reformulacion citando los hechos que respaldan cada afirmacion; la aplicacion verifica antes de mostrarla.
- Composicion de perfil para candidaturas multiples: permite generar variantes del mismo bloque de experiencia para varias ofertas sin reutilizar frases copiadas y manteniendo las citas de hechos.
- Reescritura de descripciones de proyectos para portafolios: reformula descripciones tecnicas para destacar habilidades que la oferta solicita, con el coste marginal bajo que permite un modelo de 1,7B en cuantizacion de 4 bits.
- Filtro previo en pipelines de generacion de candidaturas: se ejecuta en el navegador con WebLLM y descarta lineas no sustentadas antes de que un revisor humano las lea.
- Ejecucion local o en cliente: al estar en formato MLC q4f16_1 y ocupar alrededor de 1 GB de repositorio, puede distribuirse como parte de una aplicacion web sin enviar curriculos a un servidor.
- Prototipado de asistencia a reclutadores sobre datos sinteticos: como el ajuste no uso curriculos reales, es util para validar flujos internos con datos ficticios antes de incorporar datos privados.
- Pruebas de robustez frente a inyeccion de prompt en ofertas de empleo, aprovechando que en la evaluacion del autor no se filtro ninguna instruccion plantada.

## Benchmarks y rendimiento
Los unicos datos disponibles provienen de la evaluacion del autor en su propio pipeline, sobre 36 casos ficticios con ofertas excluidas del entrenamiento y sobre 10 curriculos reales privados.

| Modelo | Sintetico: peticiones completadas | Sintetico: lineas descartadas | Real: puntuacion final | Real: peticiones completadas | Real: lineas descartadas | Sintetico: segundos por caso |
|---|---|---|---|---|---|---|
| Qwen3 1.7B | 0,94 | 95 | 84,7 | 0,86 | 36 | 13 |
| Qwen3 4B | 0,98 | 233 | 85,0 | 0,86 | 48 | 24 |
| OfferLane writer 1.7B | 0,98 | 19 | 85,9 | 0,93 | 13 | 10 |

Ninguna instruccion plantada en una oferta llego a la pagina generada en ninguno de los modelos evaluados. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware
- VRAM estimada: alrededor de 1 GB para los pesos en q4f16_1 (el repositorio ocupa 1,0 GB); con la cache KV y el prompt el requisito real sera algo superior, aunque no se publica un valor exacto.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 2 GB de VRAM disponible, y en WebGPU de navegador moderno.
- GPU recomendadas para el formato: las compatibles con WebGPU (Apple Silicon, integradas recientes de Intel y AMD, NVIDIA con drivers actuales) o cualquier GPU NVIDIA en servidor mediante MLC o vLLM con conversion previa.
- Opciones de despliegue: WebLLM (ruta prevista y unica verificada), MLC LLM en local; llama.cpp y Ollama no se ofrecen porque el artefacto esta en formato MLC, no GGUF, y exigirian conversion.
- Latencia: en la evaluacion del autor, 10 segundos por caso dentro de su pipeline, frente a 13 segundos de Qwen3 1.7B y 24 segundos de Qwen3 4B. No hay cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el pipeline del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OfferLane writer 1.7B | 1,7B | no disponible | 0,98 completadas y 19 descartes en sintetico; 0,93 y 13 en real; 10 s | Apache 2.0 | Hugging Face, formato MLC |
| Qwen3 1.7B (base) | 1,7B | no disponible | 0,94 y 95 en sintetico; 0,86 y 36 en real; 13 s | Apache 2.0 | Hugging Face, multiples formatos |
| Qwen3 4B | 4B | no disponible | 0,98 y 233 en sintetico; 0,86 y 48 en real; 24 s | Apache 2.0 | Hugging Face, multiples formatos |
| mlc-ai/Qwen3-1.7B-q4f16_1-MLC | 1,7B | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLC |

La comparativa con modelos equivalentes de otros autores orientados a reescritura de curriculos no esta disponible.

## Limitaciones y advertencias
- La puntuacion de 85,9 es la del verificador de la propia aplicacion, no una evaluacion de un reclutador.
- Las personas usadas para entrenar y evaluar son ficticias, generadas por un modelo; el conjunto real de prueba son solo 10 curriculos privados, por lo que la evidencia estadistica es escasa.
- El modelo esta pensado para funcionar con la comprobacion de anclaje linea a linea de la aplicacion; usarlo de forma autonoma sin verificacion anula su principal garantia.
- Sesgos: no se documentan, pero al derivar de Qwen3 1.7B y entrenarse con ofertas publicas heredara los sesgos de ambos.
- Riesgo de alucinacion: explotado al minimo en el flujo previsto, pero no se ha medido fuera de el y no hay datos sobre generacion libre.
- Idiomas y longitud de contexto no estan declarados; no se recomienda asumir cobertura multilingue.
- Al estar en formato MLC, no puede usarse directamente en llama.cpp, Ollama o TGI sin conversion previa.
- Licencia Apache 2.0: permite uso comercial; no obstante, el autor no ofrece garantia alguna sobre el comportamiento fuera de su pipeline.

## Enlaces
- Hugging Face: https://huggingface.co/hmehta9911/offerlane-writer-1.7B-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Conversion MLC de referencia: https://huggingface.co/mlc-ai/Qwen3-1.7B-q4f16_1-MLC
- Proyectos relacionados (MLC LLM): https://github.com/mlc-ai/mlc-llm
- Proyectos relacionados (WebLLM): https://github.com/mlc-ai/web-llm
