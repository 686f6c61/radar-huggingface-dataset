# Eccarter/smaller-language-model-rpg-functiongemma-270m

## Resumen

SmallerLanguageModelRPG FunctionGemma 270M es un derivado especializado de `google/functiongemma-270m-it` creado por el usuario Eccarter para el proyecto SmallerLanguageModelRPG. Su tarea concreta es traducir ordenes de jugador de un RPG en solitario a un esquema fijo de funciones declaradas por el juego, actuando como un enrutador de intenciones (function calling) y no como un modelo de dialogo general.

El modelo parte de la arquitectura Gemma 3 de 270 millones de parametros, pero el autor ha recortado el vocabulario del embedding y de la LM head de 262.144 a 47.522 tokens y ha cuantizado las proyecciones del transformer a INT4, exportando todo como un paquete ONNX q4f16 optimizado para WebGPU y consumible desde Transformers.js. El embedding y la LM head atados permanecen en FP16. El resultado es un paquete de unos 0,2 GB pensado para ejecutarse en navegador.

Su relevancia radica en que demuestra un flujo completo de especializacion y compresion agresiva de un modelo de function calling pequeno para ejecucion local en cliente web, con trazabilidad de hashes y artefactos de exportacion. No obstante, el propio autor advierte que la ejecucion en navegador no esta validada todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (gemma3_text), 18 capas con GroupQueryAttention: 5 capas con atencion deslizante de 512 tokens y 1 capa de atencion completa por grupo |
| Parametros totales | 270 millones (modelo base); el recorte de vocabulario reduce el total efectivo, aunque el autor no publica la cifra exacta |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de atencion deslizante en la mayoria de capas; el autor no declara una ventana maxima global distinta |
| Tipos de cuantizacion | INT4 en 126 proyecciones MatMulNBits (`com.microsoft.MatMulNBits`) y FP16 en embedding/LM head atados y en la cache KV; exportacion q4f16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use, con las restricciones de uso de Gemma Prohibited Use Policy |
| Formato de pesos | ONNX q4f16 con datos externos (`onnx/model_q4f16.onnx` + `onnx/model_q4f16.onnx_data`), paquete Transformers.js para WebGPU |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/functiongemma-270m-it`: un transformer con 18 capas de GroupQueryAttention, cache KV en FP16 y una combinacion de atencion deslizante de 512 tokens (cinco capas) seguida de una capa de atencion completa. Sobre esa base, el autor aplica dos transformaciones principales: poda del vocabulario de 262.144 a 47.522 tokens (afectando al embedding y a la LM head atados, con forma `[47522, 640]`) y cuantizacion INT4 de las proyecciones del transformer mediante el operador `MatMulNBits` de ONNX Runtime.

El ajuste fino se realizo para la tarea de traducir ordenes de jugador a un esquema fijo de funciones del juego. El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La generacion por defecto es decodificacion greedy determinista (`do_sample: false`), sin valores por defecto de muestreo. La exportacion se construyo con el script `build_gemma.py` de Xenova/Hugging Face (gist con revision fijada y hash verificado) y sigue como referencia el notebook de conversion de Gemma 3 270M a ONNX del cookbook oficial de Google. Todos los hashes de ficheros y del checkpoint de poda estan registrados en `export_report.json` y `MANIFEST.json`.

## Capacidades

- Enrutamiento de ordenes de jugador a un conjunto fijo de funciones declaradas por el juego (function calling restringido al esquema del RPG).
- Generacion de texto corta y estructurada orientada a la seleccion de funcion, no a dialogo abierto.
- Salida determinista por defecto (greedy), adecuada para validacion estricta contra esquema.
- Soporte de plantilla de chat (`chat_template.jinja`) para conversaciones de un solo turno o multi-turno corto.
- Ejecucion prevista en navegador mediante Transformers.js y ONNX Runtime Web con WebGPU (no validada).
- Capacidades multilingues: no disponibles.
- No dispone de vision, audio, modo de razonamiento explicito ni tool calling generico fuera del esquema del juego.

## Casos de uso

- Enrutador de comandos en un RPG en solitario: el modelo recibe la orden en lenguaje natural del jugador y devuelve la funcion del juego correspondiente (mover, atacar, usar objeto, hablar con PNJ), que la aplicacion valida contra el esquema antes de modificar el estado.
- Ejecucion local en navegador para juegos web: al estar exportado como ONNX q4f16 para WebGPU y ocupar unos 0,2 GB, puede cargarse en un cliente web sin backend, siempre que el entorno WebGPU exponga `shader-f16`.
- Prototipado de interfaces de juego por voz o texto: integrado en un pipeline que transcribe la orden y la pasa al modelo para obtener la llamada a funcion, reduciendo la logica de parseo manual.
- Validacion de esquemas en pipelines de CI: el caracter determinista de la decodificacion greedy permite ejecutar pruebas de regresion sobre un conjunto fijo de ordenes y comprobar que el modelo sigue emitiendo llamadas validas tras cambios en el esquema.
- Filtrado y normalizacion de entradas de jugador: el modelo puede clasificar ordenes ambiguas en la funcion mas probable y marcar como invalidas las que no encajan en ninguna, antes de pasar al motor del juego.
- Demostracion tecnica de compresion de modelos: sirve como referencia reproducible (hashes, scripts, informe de exportacion) para equipos que quieran podar vocabulario y cuantizar a INT4 un modelo de function calling pequeno para despliegue en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la model card no reclama precision cuantizada completa en dev/validacion, rendimiento en telefonos objetivo ni exito en tiempo de ejecucion de navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete pesa unos 0,2 GB en disco (0,15 GB de `model_q4f16.onnx_data` mas el grafo ONNX); en memoria, el modelo cuantizado a INT4 con embedding FP16 de `[47522, 640]` ocupa del orden de cientos de MB, aunque el autor no publica una cifra medida.
- GPU recomendadas: el autor no publica recomendaciones; el destino declarado es WebGPU en navegador, con requisito de `shader-f16`. En su prueba con una GPU NVIDIA Ampere, el adaptador solo se expuso con flags Vulkan explicitos y no exponia `shader-f16`, por lo que no pudo cargar el modelo.
- Cabe en GPU de consumo: si, por tamano; en practica depende de que el runtime WebGPU exponga `shader-f16`. No hay datos de ejecucion validada en GPU de consumo.
- Opciones de despliegue: Transformers.js 4.3.2 con ONNX Runtime Web 1.31.1 sobre WebGPU (probado sin exito en el entorno del autor); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no reclama rendimiento en telefonos objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmallerLanguageModelRPG FunctionGemma 270M (este) | 270M (base), vocabulario podado a 47.522 | 512 tokens en atencion deslizante | Function calling para RPG, ONNX q4f16 WebGPU | Gemma Terms + Prohibited Use Policy | Hugging Face, 0 descargas, 0 likes |
| google/functiongemma-270m-it | 270M | no disponible en la informacion | Function calling generico, ajustado por instrucciones | Gemma Terms | Modelo base en Hugging Face |
| Gemma 3 270M (google/gemma-3-270m) | 270M | no disponible en la informacion | Modelo de proposito general | Gemma Terms | Hugging Face |

La comparativa se limita al linaje Gemma 3 270M porque la informacion proporcionada no incluye otros modelos de la misma categoria. Frente al modelo base, este derivado reduce el vocabulario a 47.522 tokens (frente a 262.144), cuantiza a INT4 y empaqueta para WebGPU, a cambio de perder generalidad y de no tener validada la ejecucion en navegador.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de dialogo general; solo debe usarse para elegir entre las funciones de orden declaradas por el juego.
- Las salidas deben validarse contra el esquema antes de modificar el estado del juego; el autor lo exige explicitamente.
- La cuantizacion puede alterar salidas y niveles de confianza; los umbrales de la aplicacion deben calibrarse sobre datos de validacion permitidos.
- Ejecucion en navegador no validada: la prueba con Chrome 158.0.8127.107, Transformers.js 4.3.2 y ONNX Runtime Web 1.31.1 no pudo cargar ni generar el modelo por falta de `shader-f16` en el adaptador WebGPU disponible; el registro esta en `BROWSER_SMOKE_REPORT.json`.
- No se reclama precision cuantizada completa en dev/validacion ni rendimiento en telefonos objetivo.
- Idiomas soportados no disponibles; no hay garantia de comportamiento multilingue.
- Licencia Gemma: el uso y la redistribucion estan sujetos a `GEMMA_TERMS.md` y a las restricciones de `PROHIBITED_USE_POLICY.md`; es obligatorio revisarlas antes de uso comercial.
- Es un derivado independiente no certificado, patrocinado ni respaldado por Google; Gemma es marca de Google LLC.
- El script de construccion del grafo (`build_gemma.py`) se obtiene y verifica por hash durante la exportacion, pero no se redistribuye porque su gist no tiene licencia explicita de redistribucion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eccarter/smaller-language-model-rpg-functiongemma-270m
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://gemma.ai/resources/terms.md.txt
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use.md.txt
- Script de construccion del grafo (Xenova): https://gist.githubusercontent.com/xenova/a219dbf3c7da7edd5dbb05f92410d7bd/raw/45f4c5a5227c1123efebe1e36d060672ee685a8e/build_gemma.py
- Notebook de conversion de Gemma 3 270M a ONNX (cookbook de Google): https://github.com/google-gemma/cookbook/blob/972f59662aaf1858b00691cff058e939944afbab/.archive/Demos/Emoji-Gemma-on-Web/resources/Convert_Gemma_3_270M_to_ONNX.ipynb
