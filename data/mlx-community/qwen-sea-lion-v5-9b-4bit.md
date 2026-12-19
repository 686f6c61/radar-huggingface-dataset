# mlx-community/Qwen-SEA-LION-v5-9B-4bit

## Resumen

Qwen-SEA-LION-v5-9B-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal aisingapore/Qwen-SEA-LION-v5-9B, desarrollado por AI Singapore. La conversion la ha realizado la comunidad (usuario ridloabelian) y se distribuye desde la organizacion mlx-community, orientada a inferencia local en Apple Silicon (chips M1-M4).

El modelo subyacente emplea la arquitectura Qwen3.5-9B, con 9.000 millones de parametros y una ventana de contexto de 262.144 tokens, y esta especializado en idiomas del sudeste asiatico (indonesio, malayo, filipino, birmano, tamil, tailandes y vietnamita, ademas de ingles y chino). Su pipeline es image-text-to-text, por lo que admite entrada de imagen y texto.

La relevancia de esta variante radica en que reduce el peso en disco a unos 5,54 GB en safetensors mediante cuantizacion afina de 4 bits con group_size=64, lo que permite ejecutar un modelo multimodal de 9B y contexto largo en equipos Apple con memoria unificada, manteniendo la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (transformer multimodal, segun model card) |
| Parametros totales | 9B (indicado en el nombre y la model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K, segun model card) |
| Tipos de cuantizacion | 4-bit affine MLX, group_size=64 |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); ~5,54 GB en disco |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano del repo | 6,0 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo upstream sigue la arquitectura Qwen3.5-9B, un transformer multimodal con soporte de entrada de imagen y texto y una ventana de contexto de 262.144 tokens. Esta variante concreta no reentrena el modelo: aplica una cuantizacion afina de 4 bits en el formato MLX de Apple, con group_size=64, generada mediante la herramienta mlx-vlm.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo upstream. La conversion incluye ficheros de verificacion (checksums.sha256 y mlx_smoke_test.txt) para comprobar la integridad de los pesos cuantizados.

## Capacidades

- Generacion de texto conversacional en ingles, chino y siete idiomas del sudeste asiatico (indonesio, malayo, filipino, birmano, tamil, tailandes y vietnamita).
- Procesamiento multimodal image-text-to-text: admite imagenes como entrada junto con texto.
- Ventana de contexto de 262K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Razonamiento y respuesta a preguntas en el dominio de economia digital y temas regionales del sudeste asiatico (segun el smoke test incluido).
- Ejecucion local en Apple Silicon mediante MLX y mlx-vlm.
- No se indica en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento dedicado.

## Casos de uso

- Atencion al cliente en indonesio, malayo o filipino: el modelo puede gestionar conversaciones multi-turno con hasta 262K tokens de contexto, lo que permite mantener el historial completo de una sesion larga sin truncar.
- Analisis de imagenes con texto en mercados del sudeste asiatico: al ser image-text-to-text, sirve para describir productos, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellos en idiomas locales.
- Procesamiento de documentos extensos en local: con 262K de contexto y 5,54 GB de pesos, es viable resumir o extraer informacion de informes largos en un Mac con memoria unificada, sin enviar datos a la nube.
- Prototipado y desarrollo en Apple Silicon: la integracion con mlx-vlm permite lanzar inferencias con un solo comando, util para pruebas de concepto de asistentes multilingues en equipos M1-M4.
- Educacion y soporte regional: generacion de explicaciones y material divulgativo en idiomas del sudeste asiatico, aprovechando el ajuste del modelo upstream a esas lenguas.
- Investigacion sobre cuantizacion y edge AI: el repositorio incluye checksums y un smoke test, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantizacion 4-bit MLX en un modelo multimodal de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan ~5,54 GB en disco en 4-bit; en inferencia hay que sumar la cache KV para contexto largo (hasta 262K tokens), que puede crecer de forma significativa con secuencias extensas.
- GPU recomendadas: disenado para Apple Silicon (M1, M2, M3, M4) con memoria unificada; no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Macs con al menos 16 GB de memoria unificada para contexto moderado; para contexto muy largo se recomienda 32 GB o mas.
- Opciones de despliegue: mlx-vlm (libreria oficial de inferencia MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-9B-4bit (esta ficha) | 9B (no verificado) | 262K | Si (image-text-to-text) | MIT | MLX 4-bit, Apple Silicon |
| aisingapore/Qwen-SEA-LION-v5-9B (upstream) | 9B (no verificado) | 262K | Si | MIT | Pesos completos, sin cuantizar |
| Modelos Qwen3.5-9B genericos | 9B (no verificado) | no disponible | no disponible | no disponible | no disponible |

El modelo upstream es la referencia directa; esta variante sacrifica precision numerica (4-bit) a cambio de reducir el peso a ~5,54 GB y habilitar inferencia local en Apple Silicon. No se dispone de datos de benchmarks para comparar el rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- La cuantizacion 4-bit con group_size=64 introduce perdida de precision respecto al modelo upstream; el impacto exacto en calidad no esta cuantificado en la informacion disponible.
- El smoke test incluido muestra una respuesta incompleta en la generacion de ejemplo (el texto se corta antes de la respuesta final), lo que sugiere que conviene validar la calidad de salida en los casos de uso propios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo generativo, puede producir afirmaciones incorrectas.
- Cobertura de idiomas limitada a los nueve idiomas listados; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos y capacidades pertenecen a AI Singapore; esta variante es una contribucion comunitaria no oficial.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPU NVIDIA ni a entornos Linux sin MLX, lo que limita su uso en produccion fuera del ecosistema Apple.
- El contexto de 262K tokens requiere memoria adicional para la cache KV; en equipos con poca memoria unificada habra que limitar la longitud de las secuencias.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen-SEA-LION-v5-9B-4bit
- Modelo base upstream: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B
- Perfil del contribuidor: https://huggingface.co/ridloabelian
- Coleccion de cuantizaciones edge: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization
