# azemel/Qwen3.5-0.8B-CoreML-4bit

## Resumen

Qwen3.5-0.8B-CoreML-4bit es una conversion no oficial a Core ML del modelo de texto Qwen/Qwen3.5-0.8B, realizada por el usuario azemel y publicada en Hugging Face. Su objetivo es ejecutar un modelo de lenguaje de 0,8 mil millones de parametros directamente en dispositivos Apple (iPhone, iPad y Mac con Apple Silicon) mediante el framework Core ML, sin depender de servidores externos. El paquete resultante ocupa 584 MB, frente a los 1438 MB que ocuparia el modelo original en float16.

La conversion emplea cuantizacion GPTQ de 4 y 8 bits con grupos de 64 pesos y escalas independientes por grupo, calibrada sobre libros de dominio publico en ingles, ruso y polaco. Solo se incluye la parte de texto del modelo: se excluyen la entrada de imagen y la cabeza de prediccion multi-token. El estado interno (convolucion, recurrencia y claves/valores) se mantiene en estados de Core ML con una ventana maxima de 2048 tokens compartidos entre prompt y respuesta.

Es relevante porque demuestra que un modelo conversacional de ultima generacion puede empaquetarse para inferencia 100 % local en Apple Silicon con perdida de fidelidad medida y acotada (divergencia KL entre 0,022 y 0,032 segun idioma). Requiere iOS 18 o macOS 15 o superior y no esta afiliado ni respaldado por el equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle en la informacion (el modelo base es Qwen3.5-0.8B; la model card menciona convolucion, estados recurrentes y atencion lineal, lo que sugiere arquitectura hibrida) |
| Parametros totales | 0,8 mil millones (0.8B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | GPTQ 4 bits y 8 bits, grupos de 64 con escala propia; pesos pequenos en float16 |
| Idiomas soportados | Ingles, polaco, ruso (calibracion y evaluacion); otros idiomas no verificados |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); tamano del repo 0.6 GB |

Detalle de precisiones por modulo: `gate_proj`, `up_proj`, `q/k/v/o_proj` de atencion e `in_proj_qkv` en 4 bits; `down_proj`, `out_proj` de atencion lineal e `in_proj_z` en 8 bits; tabla de tokens (compartida entrada/salida) en 8 bits; normas, convoluciones, `in_proj_a` e `in_proj_b` en float16.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura completa del modelo base Qwen/Qwen3.5-0.8B. La descripcion de los estados de Core ML indica que el modelo emplea atencion lineal con convolucion y estado recurrente ademas de estados clave-valor convencionales, y que la tabla de tokens se comparte entre entrada y salida. La cabecera de prediccion multi-token ha sido eliminada en esta conversion, por lo que solo realiza prediccion del siguiente token, un token por llamada.

El proceso de cuantizacion sigue GPTQ (arxiv:2210.17323) aplicado por grupos de 64 parametros, con calibracion sobre libros de dominio publico en ingles, ruso y polaco. La evaluacion de fidelidad frente al original en float32, sobre 570 a 590 tokens por idioma no usados en la calibracion, arroja las siguientes cifras de divergencia KL y coincidencia del token mas probable:

| Idioma | Divergencia KL | Mismo token mas probable |
|---|---:|---:|
| Ingles | 0,022 | 90 % |
| Ruso | 0,026 | 91 % |
| Polaco | 0,032 | 88 % |

Como referencia, redondear todos los modulos a 4 bits con los mismos grupos daba divergencias de 0,175, 0,260 y 0,347 respectivamente. La medicion se hizo en PyTorch sobre los pesos comprimidos y se verifico sobre el paquete Core ML final con un texto mas corto. No se informa de RLHF, DPO ni composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto en modo conversacional, un token por llamada, usando la plantilla de chat original de Qwen y las etiquetas think (la model card recomienda `enable_thinking=False` para respuestas cortas).
- Gestion de conversaciones multi-turno mediante objetos de estado de Core ML; cada conversacion debe crear su propio estado.
- Prompts de hasta 2048 tokens sumando instrucciones y respuesta.
- Multilingue limitado: el modelo y su evaluacion cubren ingles, ruso y polaco; el resto de idiomas no ha sido comprobado.
- Inferencia completamente local en Apple Silicon con CPU y GPU (computeUnits `.cpuAndGPU`).
- No incluye vision: la parte de imagen del modelo base ha sido eliminada en esta conversion.
- No incluye prediccion multi-token.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Asistentes conversacionales sin conexion en iPhone o iPad: el modelo funciona dentro de la app con Core ML y estados de conversacion, util para apps que no pueden enviar datos a un servidor.
- Correccion y borradores de texto en aplicaciones de notas o correo para macOS: al ocupar 584 MB y ejecutarse en CPU o GPU con unos 32-36 ms por token, encaja en utilidades de escritorio con requisitos de privacidad.
- Procesamiento de documentos personales en local: resumen de textos de hasta aproximadamente 2048 tokens sin salir del dispositivo.
- Traduccion o generacion asistida en ingles, ruso y polaco dentro de apps multilingues, con la advertencia de que estos son los tres idiomas calibrados.
- Prototipos de investigacion sobre cuantizacion en Apple: el paquete incluye metricas de divergencia KL frente al original, utiles para estudiar el impacto de GPTQ en modelos de menos de mil millones de parametros.
- Chat embebido en Mac para entornos de desarrollo aislados: inferencia determinista y sin red, viable en equipos M1 Pro o superiores segun la medicion del autor.
- Evaluacion de plantillas de chat y decodificacion en Swift: el ejemplo incluido permite integrar la generacion token a token en un bucle de decodificacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion cuantitativa son las pruebas de fidelidad frente al modelo original:

| Metrica | Ingles | Ruso | Polaco |
|---|---:|---:|---:|
| Divergencia KL (4/8 bits mixtos) | 0,022 | 0,026 | 0,032 |
| Coincidencia del token mas probable | 90 % | 91 % | 88 % |
| Divergencia KL con redondeo uniforme a 4 bits | 0,175 | 0,260 | 0,347 |

Rendimiento medido por el autor en un Mac con M1 Pro: aproximadamente 32 ms por token en CPU y 36 ms en GPU, tanto leyendo el prompt como generando. No se han medido latencia ni velocidad en iPhone ni en el Neural Engine.

## Requisitos de hardware

- Almacenamiento: paquete de 584 MB (el original en float16 ocupa 1438 MB).
- RAM/VRAM: no cuantificada en la informacion disponible; corresponde a un modelo de 0,8B con pesos de 4/8 bits y estados de hasta 2048 tokens.
- Sistemas soportados: iOS 18 o macOS 15 y posteriores.
- GPU recomendadas: Apple Silicon (se midio en M1 Pro); el ejemplo de integracion usa `.cpuAndGPU`.
- Compatibilidad con consumer GPU de otros fabricantes: no aplica, el formato es Core ML.
- Despliegue: Core ML en Swift (carga con `MLModel.load`, compilacion previa con `MLModel.compileModel`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entrada: `token` (forma 1,1, int32) y `position` (forma 1, int32, desde 0). Salida: `logits` (forma 1, 248320, float16), es decir, vocabulario de 248320 entradas.
- Latencia medida: 32 ms/token en CPU y 36 ms/token en GPU sobre M1 Pro; el Neural Engine no se ha probado.
- Generacion: se debe pasar la secuencia token a token hasta `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-CoreML-4bit (este) | 0,8B | 2048 | Core ML 4/8 bits, Apple | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | No disponible en la informacion | PyTorch, float32/float16, multiplataforma | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de ~0,8B en Core ML | No disponible | No disponible | Core ML | No disponible | No disponible |

El original conserva capacidades ausentes en la conversion (entrada de imagen y cabeza multi-token) y puede ejecutarse en hardware no Apple; esta version sacrifica esas capacidades a cambio de 584 MB y ejecucion nativa en Core ML.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por el equipo de Qwen; la calidad del empaquetado corre a cargo del autor.
- Alucinacion: la propia model card advierte de que un modelo de este tamano comete errores factuales y gramaticales, especialmente en polaco.
- Contexto limitado a 2048 tokens compartidos entre prompt y respuesta, lo que restringe conversaciones largas y documentos extensos.
- Idiomas evaluados solo en ingles, ruso y polaco; otros idiomas no se han verificado y podrian degradarse.
- Sin soporte de vision ni prediccion multi-token respecto al original.
- El Neural Engine y la ejecucion en iPhone no estan medidos; solo hay datos en Mac con M1 Pro.
- Solo funciona en iOS 18 / macOS 15 o posterior; no es portable a Linux ni Windows.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero la propiedad intelectual del original sigue siendo de sus autores.
- El modelo genera un token por llamada, por lo que la gestion del bucle de decodificacion, de los estados y de la plantilla de chat recae en la aplicacion cliente.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes): sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azemel/Qwen3.5-0.8B-CoreML-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
