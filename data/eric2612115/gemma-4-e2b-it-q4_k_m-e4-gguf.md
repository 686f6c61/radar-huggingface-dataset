# Eric2612115/gemma-4-E2B-it-Q4_K_M-e4-GGUF

## Resumen

Gemma 4 E2B it es un modelo de lenguaje conversacional desarrollado por Google DeepMind, distribuido originalmente en Hugging Face como `google/gemma-4-E2B-it`. Esta ficha describe la variante cuantizada en formato GGUF publicada por el usuario Eric2612115, pensada para ejecución en dispositivos (on-device), concretamente para la aplicación iOS MeKnow, que ejecuta el chat localmente en un iPhone.

Se trata de una conversión a GGUF y cuantización Q4_K_M realizada con llama.cpp, sin entrenamiento ni mezcla adicional de pesos. El archivo pesa 2,72 GB (2.717.296.160 bytes) y conserva únicamente la parte de lenguaje del modelo: las partes de visión y audio de Gemma 4, que en GGUF se distribuyen como archivo `mmproj` independiente, no están incluidas, por lo que este archivo solo procesa texto.

La relevancia de esta variante radica en que reduce el tamaño de un Q4_K_M estándar (unos 3,43 GB, con las dos tablas de embeddings en Q6_K) hasta 2,72 GB al cuantizar también `token_embd` y `per_layer_token_embd` a Q4_K, a cambio de una ligera pérdida de calidad (68,7 % frente a 70,5 % en una prueba interna de lógica del autor, no un benchmark general).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub para los pesos completos del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, con `token_embd` y `per_layer_token_embd` en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (`gemma4-e2b-Q4_K_M-e4.gguf`, SHA-256 `ca2bda0756a55e0bb4e338daf67bbaf401a5a4222e8ae4c0704de0def2988825`) |

## Arquitectura y entrenamiento

Este archivo es una cuantizacion del modelo base `google/gemma-4-E2B-it`, no un modelo entrenado desde cero. Segun indica el autor, los pesos se convirtieron a GGUF y se cuantizaron con llama.cpp y **no se ha entrenado ni fusionado nada nuevo** en el archivo.

La innovacion tecnica de esta variante concreta es la cuantizacion agresiva de las tablas de embeddings: el Q4_K_M convencional mantiene `token_embd` y `per_layer_token_embd` en Q6_K (aproximadamente 3,43 GB en total), mientras que esta version las almacena en Q4_K, lo que ahorra unos 0,7 GB. En una prueba interna de preguntas de logica del autor, el modelo sin entrenamiento puntuo 68,7 % frente al 70,5 % de la variante con embeddings en Q6_K; el propio autor advierte de que se trata de una unica prueba interna y no de un benchmark general. No se dispone de datos sobre la composicion del dataset de entrenamiento ni sobre procesos de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Procesamiento exclusivamente de texto en esta variante: las partes de vision y audio de Gemma 4 requieren el archivo `mmproj` independiente, que no se incluye.
- Compatible con endpoints (tag `endpoints_compatible`).
- Disenado para ejecucion on-device mediante llama.cpp (por ejemplo, `llama-server -m gemma4-e2b-Q4_K_M-e4.gguf`).
- Razonamiento y capacidades de codigo, matematicas o tool calling: no disponibles como datos verificados en la informacion proporcionada; se remite a la model card de Google del modelo base.

## Casos de uso

- Chat local en iOS: es el archivo que la aplicacion MeKnow descarga a un iPhone para ejecutar la conversacion completamente en el dispositivo, sin depender de la nube.
- Asistentes personales on-device: su tamano de 2,72 GB permite integrarlo en aplicaciones moviles o de escritorio con inferencia local via llama.cpp.
- Procesamiento de texto sensible con privacidad: al no salir los datos del dispositivo, resulta adecuado para tareas donde los requisitos de confidencialidad impiden usar APIs externas.
- Prototipado y pruebas de Gemma 4 en hardware modesto: permite evaluar el comportamiento del modelo base antes de invertir en GPU superiores o en versiones de mayor precision.
- Generacion de texto conversacional en entornos sin conectividad: util en escenarios de campo, aviacion o zonas con red limitada.
- Integracion mediante servidor HTTP local: el comando `llama-server` expone el modelo como endpoint, facilitando pruebas de integracion con aplicaciones cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. La unica medicion proporcionada por el autor es una prueba interna de preguntas de logica en la que esta variante obtuvo 68,7 % frente al 70,5 % de la variante Q4_K_M con embeddings en Q6_K; el autor indica explicitamente que no es un benchmark general.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 2,72 GB, por lo que la inferencia completa requiere aproximadamente ese espacio mas la memoria de contexto y las estructuras de llama.cpp; una GPU consumer con 4-6 GB deberia ser suficiente.
- Cabe en GPUs consumer como RTX 3060 (6 GB), RTX 4060, RTX 4090 y similares, asi como en GPUs integradas de Apple (iPhone, Mac con Apple Silicon) gracias al tag `on-device`.
- Despliegue: llama.cpp (la ruta recomendada por el autor, con `llama-server -m gemma4-e2b-Q4_K_M-e4.gguf`) y cualquier runtime compatible con GGUF de Gemma 4 (por ejemplo, Ollama si lo soporta; no confirmado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponibles modelos comparables en la informacion proporcionada. La alternativa mas directa es la variante Q4_K_M estandar del mismo modelo base (embeddings en Q6_K, unos 3,43 GB), con una ligera ventaja de calidad (70,5 % frente a 68,7 % en la prueba interna del autor) a cambio de unos 0,7 GB mas de espacio.

## Limitaciones y advertencias

- Solo texto: sin el archivo `mmproj`, esta variante no procesa vision ni audio, a diferencia del modelo base Gemma 4 completo.
- Perdida de calidad por cuantizacion: la cuantizacion de embeddings a Q4_K reduce la precision; el autor reporta 68,7 % frente a 70,5 % en su prueba interna de logica.
- Riesgo de alucinacion: el propio autor advierte de que las respuestas pueden ser erroneas y deben verificarse en usos importantes.
- Licencia: Apache 2.0 segun la model card; no obstante, se enlaza la licencia especifica de Gemma 4 de Google, que conviene leer para uso comercial.
- El archivo es una modificacion no oficial del modelo de Google; MeKnow es una aplicacion independiente no avalada por Google.
- Idiomas soportados, contexto maximo y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Eric2612115/gemma-4-E2B-it-Q4_K_M-e4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Aplicacion MeKnow: https://meknowai.com
