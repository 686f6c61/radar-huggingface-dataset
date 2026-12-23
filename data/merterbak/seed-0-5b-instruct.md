# merterbak/Seed-0.5B-Instruct

## Resumen

Seed-0.5B-Instruct es un modelo de lenguaje conversacional de 506 millones de parametros, de arquitectura transformer densa y solo decoder, desarrollado por el usuario merterbak. Se trata del ajuste por instrucciones (SFT + DPO) del modelo base Seed-0.5B, que fue entrenado desde cero con 6.000 millones de tokens en ingles. El modelo resuelve la tarea de generacion de texto conversacional siguiendo instrucciones, con una plantilla de chat aplicada mediante `apply_chat_template`.

Su relevancia es principalmente educativa y experimental: es un ejemplo completo y reproducible de un pipeline de entrenamiento desde cero hasta DPO, documentado en el repositorio GitHub del autor. Con solo 6.000 millones de tokens de preentrenamiento (frente a los 600.000 millones a 36 billones que suelen usar los modelos de su tamano en produccion), su conocimiento factual es muy limitado, por lo que no esta pensado para uso en produccion.

La ficha se publica bajo licencia Apache 2.0, con pesos en formato safetensors y soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa, solo decoder |
| Parametros totales | 506.003.456 (aproximadamente 0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento DPO uso secuencias de hasta 1.024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,0 GB |
| Modelo base | merterbak/Seed-0.5B |
| Libreria | transformers (requiere `trust_remote_code=True`, tag `custom_code`) |

## Arquitectura y entrenamiento

Seed-0.5B-Instruct es un transformer denso solo decoder de 506 millones de parametros. El modelo base Seed-0.5B se entreno desde cero con 6.000 millones de tokens en ingles. El ajuste por instrucciones se realizo en dos etapas con ajuste completo (full finetuning), optimizador AdamW y planificacion coseno del learning rate:

- **SFT**: 150.000 conversaciones en ingles de Smol-SmolTalk, 2.000 de validacion, 2 epocas, 9.376 pasos de optimizador, learning rate pico de 1e-4 y perdida media de entrenamiento de 1,1383. La perdida se calculo unicamente sobre las respuestas del asistente.
- **DPO**: 45.626 pares de preferencia de UltraFeedback Binarized, 1.484 de validacion, 2 epocas, 2.852 pasos de optimizador, learning rate pico de 1e-6, beta de 0,5, secuencias de hasta 1.024 tokens y perdida media de entrenamiento de 0,3785.

No se documentan innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o arquitecturas hibridas. El proyecto destaca por su caracter didactico y reproducible (codigo en GitHub), no por innovaciones de arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles siguiendo instrucciones mediante plantilla de chat.
- Razonamiento basico y respuesta a preguntas sencillas, limitado por el escaso preentrenamiento (6.000 millones de tokens).
- Ajuste de estilo de respuesta mediante SFT y alineacion de preferencias mediante DPO.
- Capacidad multilingue: no disponible; el modelo esta entrenado y destinado exclusivamente al ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- **Educacion e investigacion en entrenamiento de LLM**: el modelo sirve como caso de estudio completo de un pipeline desde cero (preentrenamiento, SFT y DPO) con codigo publico en GitHub; es adecuado para aprender a reproducir cada etapa con presupuesto reducido.
- **Prototipado rapido de interfaces conversacionales**: gracias a su tamano de 0,5B y a su plantilla de chat, puede ejecutarse en una GPU de consumo para validar flujos de conversacion en ingles antes de migrar a un modelo mayor.
- **Pruebas de pipelines de evaluacion**: con 506 millones de parametros y pesos safetensors, es util para validar integraciones con `lm-evaluation-harness`, plantillas de chat y harness de generacion sin consumir recursos significativos.
- **Generacion de texto en entornos con recursos muy limitados**: su huella de memoria reducida permite desplegarlo en dispositivos con poca VRAM para tareas de completado de texto o chat basico en ingles, siempre que no se requiera precision factual.
- **Experimentos de alineacion (DPO)**: al estar documentados los hiperparametros de DPO (beta 0,5, learning rate 1e-6, 45.626 pares), sirve como linea base para comparar tecnicas de alineacion en modelos pequenos.
- **Evaluacion comparativa de modelos pequenos**: sus resultados publicados en PIQA, ARC, HellaSwag e IFEval permiten usarlo como referencia en estudios comparativos de modelos de 0,5B.

## Benchmarks y rendimiento

Resultados 0-shot medidos con `lm-evaluation-harness` y plantillas de chat, comparados con Qwen2.5-0.5B-Instruct:

| Benchmark | Seed-0.5B-Instruct | Qwen2.5-0.5B-Instruct |
|---|---|---|
| PIQA | 63,6 | 67,3 |
| ARC Easy | 39,9 | 42,1 |
| HellaSwag | 36,1 | 48,5 |
| ARC Challenge | 29,7 | 32,1 |
| IFEval | 25,9 | 31,6 |

El modelo queda por debajo de Qwen2.5-0.5B-Instruct en las cinco pruebas, con la mayor diferencia en HellaSwag (12,4 puntos), coherente con su preentrenamiento de solo 6.000 millones de tokens.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 1,0-1,2 GB para los pesos (506 millones de parametros) mas la memoria de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 0,5-0,7 GB; en 4 bits, alrededor de 0,3-0,4 GB.
- **GPU recomendadas**: cualquier GPU con 2 GB o mas de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas (en estas ultimas el cuello de botella sera el lanzamiento de kernels, no la memoria).
- **GPU de consumo**: si, cabe holgadamente en GPUs de consumo como GTX 1660, RTX 2060, RTX 3050 o superiores; tambien es viable en CPU para inferencia lenta.
- **Opciones de despliegue**: transformers con `trust_remote_code=True` (metodo documentado por el autor); no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI, y al no haber variantes GGUF publicadas, llama.cpp/Ollama requeririan conversion previa.
- **Latencia y throughput estimados**: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (referencia) |
|---|---|---|---|---|
| Seed-0.5B-Instruct | 506M | No disponible | Apache 2.0 | PIQA 63,6; HellaSwag 36,1; IFEval 25,9 |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | PIQA 67,3; HellaSwag 48,5; IFEval 31,6 |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun documentacion de HuggingFace) | Apache 2.0 | No disponible en la informacion proporcionada |

Seed-0.5B-Instruct comparte licencia Apache 2.0 con las alternativas, pero queda por detras de Qwen2.5-0.5B-Instruct en todos los benchmarks publicados y no documenta su longitud de contexto. Su principal diferencial es el caracter educativo y reproducible del pipeline de entrenamiento, no el rendimiento.

## Limitaciones y advertencias

- **Conocimiento factual muy limitado**: el modelo base solo vio 6.000 millones de tokens, frente a los 600.000 millones a 36 billones habituales en modelos de su tamano; el autor advierte explicitamente de que puede generar informacion inexacta o imprecisa.
- **Riesgo de alucinacion elevado**: dado el escaso preentrenamiento, no es fiable para tareas que requieran hechos verificables.
- **Solo ingles**: tanto el preentrenamiento como el ajuste se hicieron con datos en ingles; no se garantiza un funcionamiento correcto en otros idiomas.
- **Contexto no documentado**: no se especifica la longitud de contexto soportada; la unica referencia es que DPO uso secuencias de hasta 1.024 tokens.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor indica que el modelo se publica principalmente con fines educativos, de investigacion y experimentales.
- **Codigo personalizado**: requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del repositorio del autor; conviene revisarlo antes de usarlo en produccion.
- **Sin cuantizaciones oficiales ni soporte documentado** en motores de inferencia como vLLM, llama.cpp u Ollama.
- **Adopcion minima**: 0 descargas y 1 like en el momento de la consulta, sin comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/merterbak/Seed-0.5B-Instruct
- Modelo base: https://huggingface.co/merterbak/Seed-0.5B
- GitHub del proyecto: https://github.com/merterbak/llm-from-scratch
- Dataset SFT (Smol-SmolTalk): https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO (UltraFeedback Binarized): https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
