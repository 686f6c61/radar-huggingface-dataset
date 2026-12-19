# litert-community/Qwen3.5-4B-3D-Coder

## Resumen

Qwen3.5-4B-3D-Coder es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B desarrollado por CCORE, orientado a la generacion de codigo y, en particular, a la creacion de escenas 3D interactivas en Three.js: a partir de una descripcion textual, el modelo escribe un unico archivo HTML autocontenido. La version aqui documentada es la conversion de ese modelo a LiteRT-LM (`.litertlm`) realizada por la comunidad litert-community, pensada para ejecucion on-device y en el edge con la libreria `litert-lm` de Google AI Edge.

El modelo hereda la arquitectura hibrida de Qwen3.5-4B: 32 capas de decodificador que alternan tres capas Gated DeltaNet (atencion lineal) por cada capa de atencion completa, con tamano oculto 2560, 16 cabezas de consulta y 4 cabezas KV de 256 dimensiones en las capas de atencion completa, y un vocabulario ligado de 248.320 entradas. El repositorio distribuye cuatro archivos `.litertlm` cuantizados en int4 mixto con cache KV de 16.384 o 32.768 tokens, en variantes de CPU y de GPU compuesta.

Su relevancia radica en que permite ejecutar un modelo de 4B especializado en codigo Three.js directamente en moviles Android y en equipos Apple Silicon, sin depender de servidores externos, con pesos de aproximadamente 2,7 GB por archivo y licencia Apache-2.0. No es un lanzamiento oficial de Qwen, sino un fine-tune de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 32 capas de decodificador, patron de 3 capas Gated DeltaNet (atencion lineal) por cada capa de atencion completa |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 o 32.768 tokens segun archivo (cache KV `ekv16384` / `ekv32768`) |
| Tipos de cuantizacion | int4 mixto (`mixed_int4`) en los cuatro archivos `.litertlm` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); tamano de repo 21,8 GB en total, 2,7 GB por archivo individual |
| Tamano oculto | 2560 |
| Cabezas de atencion | 16 cabezas de consulta, 4 cabezas KV de 256 dimensiones (en capas de atencion completa) |
| Vocabulario | 248.320 entradas, ligado (tied) |
| Vision | No convertida: solo decodificador de texto (texto entra, texto sale) |
| Modo thinking | Desactivado (`supports_thinking: false`) |

## Arquitectura y entrenamiento

La arquitectura proviene de Qwen3.5-4B: un transformer hibrido que combina capas Gated DeltaNet (una forma de atencion lineal con estado recurrente) con capas de atencion completa en una proporcion de tres a una. Este diseno reduce el coste computacional y de memoria de la cache KV en secuencias largas respecto a un transformer puramente de atencion completa, lo que resulta clave para su despliegue en dispositivos moviles con memoria limitada.

Segun el informe tecnico del modelo base de CCORE, el ajuste consistio en un fine-tuning completo de los parametros del lenguaje con el codificador de vision congelado, seguido de una etapa breve de LoRA, sobre el dataset `ccore/ThreeJS-3D-Scenes`: 3.933 escenas de entrenamiento, cada una compuesta por un prompt, una traza de razonamiento completa y el archivo HTML de respuesta completo, con 213 escenas de validacion excluidas de la actualizacion de pesos. La conversion a LiteRT-LM se realizo con `litert-torch` (commit 115a1360 con el parche de Qwen3.5 de `hf-to-litertlm`) para LiteRT-LM 0.19.0; los dos archivos de GPU requieren LiteRT-LM 0.20.0 o superior. La plantilla siempre inserta las etiquetas think vacias tras el apertura del asistente, de modo que el modelo no genera razonamiento aunque se active `enable_thinking`.

## Capacidades

- Generacion de codigo especializada en escenas 3D interactivas con Three.js: produce un unico archivo HTML autocontenido a partir de una descripcion textual.
- Generacion de texto general y respuestas conversacionales (heredadas del modelo base Qwen3.5-4B).
- Soporte de tool calling / function calling: los metadatos LLM incluyen `tool_call_config` y `supports_function_calling: true` desde el 2026-11-03, de modo que LiteRT-LM 0.19.0 devuelve las llamadas como llamadas a herramientas y no como texto.
- Edicion y retitulado de archivos de escena existentes: en una prueba con un archivo de 1.108 lineas y 25.500 tokens de prompt mas respuesta, devolvio el archivo cambiando solo el titulo.
- Ejecucion on-device en Android (GPU) y en macOS con Apple Silicon (CPU y GPU via WebGPU), con archivos especificos para cada backend.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la model card).
- Modo thinking: no disponible; el modelo siempre responde sin razonamiento explicito.
- Vision: no incluida en esta conversion (solo decodificador de texto).

## Casos de uso

- Generacion de escenas 3D en el navegador sin servidor: a partir de una descripcion textual, el modelo produce un archivo HTML con Three.js que el usuario abre directamente en el navegador; es adecuado porque la salida es autocontenida y el modelo esta afinado especificamente sobre 3.933 escenas de ese tipo.
- Prototipado rapido de visualizaciones 3D en movil: con el archivo de GPU de 16K en Android (probado en Pixel 11 Pro con 16 GB y en Snapdragon Galaxy S26 con 12 GB), se pueden generar escenas sencillas como un cubo giratorio sin conexion a red.
- Asistente de codigo Three.js integrado en un IDE o editor local en macOS: usando el archivo de 32K en GPU via WebGPU con `litert-lm==0.20.1`, el modelo puede editar archivos de escena existentes (retitulado, cambios puntuales) manteniendo contexto de hasta 32K tokens.
- Automatizacion de pipelines de generacion de contenido 3D en el edge: para lotes de descripciones que deban convertirse en demos HTML sin enviar datos a la nube, el modelo cabe en 2,7 GB de pesos y funciona en CPU de Apple M4 Max a 14,8 tok/s.
- Educacion y formacion en programacion grafica: el modelo puede explicar y generar ejemplos de Three.js en un dispositivo local, util en entornos con conectividad limitada o requisitos de privacidad.
- Agente con tool calling en LiteRT-LM: gracias a `supports_function_calling: true`, puede integrarse en un flujo de agente que decida llamar a herramientas (por ejemplo, guardar el HTML generado o ejecutar validaciones) devolviendo llamadas estructuradas.
- Evaluacion comparativa de modelos on-device: sirve como referencia para medir latencia y calidad de generacion de codigo en moviles frente a otros modelos LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de decodificacion | 14,8 tok/s | Mac Studio (Apple M4 Max), CPU, archivo de 16K, `litert-lm` 0.19.0, prefill de 1.024 tokens y 256 tokens generados (2026-11-02) |
| Scene check (10 escenas) | 5 de 10 aprobadas | Mac, `litert-lm` 0.20.1, archivo de 16K y archivo de GPU de 16K |
| Tool calling | 3 de 3 prompts devueltos como llamadas | Mac CPU, `litert-lm` 0.19.0, greedy, proceso nuevo por prompt |
| Longitud de respuesta en escenas | Hasta 12.230 tokens | 5 de 10 respuestas de escena en Mac superaron 8.192 tokens |
| Edicion de archivo largo | 1.108 lineas, 25.500 tokens prompt+respuesta | Mac GPU, archivo de 32K, `litert-lm` 0.20.1 |

## Requisitos de hardware

- VRAM / memoria: cada archivo `.litertlm` ocupa aproximadamente 2,7 GB (2.711 MB el de 16K CPU, 2.768 MB el de 32K CPU, 2.692 MB el de 16K GPU, 2.713 MB el de 32K GPU). A esto hay que sumar la cache KV segun la longitud configurada.
- GPU recomendadas: no hay GPU de escritorio probadas en la informacion disponible; el despliegue documentado es en Apple Silicon (Mac Studio M4 Max) y en GPU de moviles Android.
- Dispositivos probados: Pixel 11 Pro (16 GB) con `max_num_tokens` 16.384 en el archivo de GPU de 16K; Snapdragon Galaxy S26 (12 GB) con `max_num_tokens` 8.192 (a 16.384 la memoria disponible bajaba de 1 GB y el test se detuvo). No se ha probado en iPhone.
- En consumer GPU de escritorio: no disponible.
- Opciones de despliegue: LiteRT-LM 0.19.0 o superior (0.20.0+ para los archivos de GPU), paquete Python `litert-lm` (Python 3.10 o superior; el backend GPU en macOS es WebGPU), CLI en C++ de LiteRT-LM v0.20.2 en Android, y la API Python con `backend=litert_lm.Backend.GPU()`.
- Latencia y throughput: 14,8 tok/s en decodificacion sobre CPU de Apple M4 Max con el archivo de 16K. En el Snapdragon Galaxy S26 con 8.192 tokens, una escena completa no termino dentro del limite fijo de 10 minutos del CLI.
- Nota de memoria: en el Galaxy S26 con 8.192 tokens, prompt y respuesta completa deben caber en esa ventana; 5 de las 10 respuestas de escena en Mac necesitaron mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/Qwen3.5-4B-3D-Coder (este) | 4B | 16K o 32K segun archivo | LiteRT-LM (`.litertlm`), on-device | Apache-2.0 | Fine-tune de CCORE para Three.js; solo texto; thinking desactivado |
| ccore/Qwen3.5-4B-3D-Coder | 4B | No disponible | Pesos originales (no LiteRT-LM) | Apache-2.0 | Modelo base del que deriva esta conversion; incluye vision en el original |
| Qwen/Qwen3.5-4B | 4B | No disponible | Pesos originales | No disponible | Modelo base oficial de Qwen; proposito general, sin especializacion en Three.js |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision no se ha convertido, por lo que el modelo no puede procesar imagenes aunque el modelo base original si la incluya.
- Modo thinking desactivado: la plantilla inserta etiquetas think vacias y `enable_thinking` no tiene efecto; no genera trazas de razonamiento.
- Ventana de contexto efectiva limitada en moviles: en el Galaxy S26 con 12 GB hay que bajar a 8.192 tokens, y 5 de 10 respuestas de escena en Mac superaron esa longitud (hasta 12.230 tokens), por lo que escenas complejas pueden truncarse o no completarse.
- Rendimiento de calidad moderado: en el scene check de 10 escenas, tanto el archivo de 16K como el de GPU de 16K aprobaron 5 de 10.
- No probado en iPhone ni en GPU de escritorio; el soporte en esos entornos es desconocido.
- Es un fine-tune de terceros, no un lanzamiento oficial de Qwen; el comportamiento puede diferir del modelo base.
- Riesgo de alucinacion en codigo generado: como cualquier modelo de codigo, puede producir APIs de Three.js inexistentes o escenas que no renderizan; conviene validar el HTML generado.
- Sesgos conocidos: no disponible (no se documentan en la model card).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y aviso de licencia; no obstante, el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales no detalladas aqui.
- Dependencia de version de runtime: los archivos de GPU requieren LiteRT-LM 0.20.0 o superior; los de CPU funcionan en 0.19.x. El backend GPU en macOS es WebGPU.
- En Android, el CLI de LiteRT-LM v0.20.2 tiene un limite fijo de 10 minutos por ejecucion, lo que puede cortar generaciones largas.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder
- Modelo base de CCORE: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base oficial de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Informe tecnico: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/blob/main/Qwen3.5-4B-3D-Coder_Technical_Report.pdf
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Configuracion Qwen3.5 en LiteRT-LM v0.19.0: https://github.com/google-ai-edge/LiteRT-LM/blob/v0.19.0/models/qwen3_5/LlmMetadataProto.pbtext
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
