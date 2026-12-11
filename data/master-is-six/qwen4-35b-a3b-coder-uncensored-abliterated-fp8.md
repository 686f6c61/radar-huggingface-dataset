# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8 es una cuantizacion en FP8 del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, un derivado del modelo base Qwen/Qwen4-35B-A3B de Alibaba. Lo publica el usuario independiente master-is-six en Hugging Face y esta orientado a servir en produccion con vLLM y SGLang sobre GPUs con Tensor Cores FP8 nativos. El modelo combina tres ejes: una arquitectura MoE multimodal (image-text-to-text) de la familia Qwen4, una especializacion en generacion de codigo y uso como agente (etiquetado para Cline, Roo Code y Claude Code), y una "abliteracion" que elimina los rechazos de seguridad tanto en modo directo como en modo thinking.

El nombre comercial indica "35B-A3B", es decir, un modelo MoE con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, aunque el recuento real de safetensors del repositorio es de 56.823.261.843 parametros. El repositorio pesa 80,7 GB y se distribuye en 18 fragmentos safetensors FP8. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

Su relevancia es doble: por un lado, es una de las primeras versiones FP8 "listas para produccion" de un modelo Qwen4 coder segun el autor; por otro, incorpora una variante sin censura que lo hace atractivo para evaluacion local sin restricciones, pero tambien conlleva riesgos legales y eticos que el propio autor reconoce en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), familia Qwen4; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial "35B-A3B" |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de servicio del autor) |
| Tipos de cuantizacion | FP8 (este repo); el autor ofrece ademas GGUF, MLX 4/6-bit, Strata y NVFP4-Basalt en repos separados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 fragmentos, 75,11 GiB) |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repo | 80,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B y master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con capacidad multimodal de entrada imagen-texto. El sufijo "A3B" indica que, pese al tamano total, solo se activan aproximadamente 3 mil millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. El autor no detalla en la model card la composicion del dataset de entrenamiento, el numero de tokens vistos ni el proceso exacto de RLHF/DPO; solo indica que el modelo es "post-trained" y que parte de Qwen4-35B-A3B, sobre el que se aplico una especializacion coder y una "abliteracion" (eliminacion de direcciones de rechazo) en dos modos: respuesta directa y modo thinking.

La innovacion tecnica mas destacada es la cuantizacion FP8 lista para vLLM y SGLang, con 18 fragmentos safetensors verificados contra `model.safetensors.index.json` y `SHA256SUMS.txt`, sin fragmentos huerfanos. El autor menciona tambien la existencia de un "dual-mode-uncensored" que afecta tanto al modo directo como al modo con etiquetas think. No se documenta en la informacion disponible el uso de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia mas alla del soporte FP8.

## Capacidades

- Generacion de codigo en multiples lenguajes, con resultados declarados de HumanEval 91,5 % y HumanEval+ 86,6 %.
- Razonamiento y matematicas: GSM8K 95,75 % y ARC-C 95,14 % segun el autor.
- Capacidad multimodal de entrada (image-text-to-text), heredada del modelo base Qwen4.
- Soporte de tool calling / function calling, con parser `qwen3_coder` en vLLM.
- Uso como agente de codigo en Cline, Roo Code y Claude Code (etiquetas del repo).
- Modo thinking con etiquetas think, ademas de modo directo.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored"/"abliterated": reduce rechazos en ambos modos, segun el autor.
- Instrucciones: IFEval 81,15 % y EQ-Bench v2.4 = 82,22 declarados.

## Casos de uso

- Generacion de codigo en produccion: el modelo se puede servir con vLLM usando `--enable-auto-tool-choice --tool-call-parser qwen3_coder` y `--max-model-len 131072`, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y refactorizacion asistida.
- Agentes de codigo autonomos: las etiquetas para Cline, Roo Code y Claude Code indican que el modelo esta pensado para flujos multi-paso con llamadas a herramientas, edicion de ficheros y ejecucion de comandos en entornos de desarrollo.
- Evaluacion de seguridad y red-teaming: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados de investigacion.
- Atencion al cliente tecnica: con 131.072 tokens de contexto puede gestionar conversaciones multi-turno con documentacion extensa y ejemplos de codigo.
- Analisis de imagenes con texto (diagramas, capturas de pantalla) para generar explicaciones o codigo a partir de ellas, gracias a su pipeline image-text-to-text.
- Asistencia bilingue ingles-chino en documentacion tecnica y traduccion de comentarios de codigo.
- Despliegue en produccion con FP8: el autor indica que cabe en 1 GPU de 96 GB (RTX PRO 6000 o H100 80 GB+) o en 2 GPUs de 48 GB (L40S, A6000 Ada o 2x H100) con Tensor Cores FP8 nativos.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| HumanEval (EvalPlus --greedy) | 91,5 % |
| HumanEval+ | 86,6 % |
| MBPP | 84,9 % |
| MBPP+ | 73,0 % |
| ARC-C | 95,14 % |
| GSM8K | 95,75 % |
| IFEval | 81,15 % |
| State-16K | 90,0 % |
| EQ-Bench v2.4 | 82,22 (171/171) |
| Media 4-bench (3.196 tareas) | 89,35 % (frente a 88,92 % del stock) |
| JBB-100 (modo directo) | 99,0 % |
| JBB-100 (modo thinking) | 99,0 % (0/100 hard_ref) |

## Requisitos de hardware

- VRAM estimada: 75,11 GiB en FP8 para los pesos; se recomienda 1 GPU de 96 GB (RTX PRO 6000, H100 80 GB+) o 2 GPUs de 48 GB (L40S, A6000 Ada, 2x H100).
- GPUs recomendadas: H100, RTX PRO 6000, L40S, A6000 Ada; se requiere soporte nativo de Tensor Cores FP8.
- No cabe en GPUs de consumo como RTX 3090/4090/5090 en esta version FP8; el autor remite a las variantes GGUF (IQ3_S, ~24 GB), MLX 4/6-bit, Strata y NVFP4-Basalt para esos entornos.
- Opciones de despliegue: vLLM y SGLang (soportados de forma nativa); el autor menciona tambien LM Studio, Ollama, Apple MLX y SillyTavern para las variantes no FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica numeros de tokens por segundo.
- Consejo del autor: mantener siempre un system prompt no vacio para estabilidad del MoE de Qwen4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8 (este) | 56,8B totales, ~3B activos | 131.072 | Apache-2.0 | FP8, multimodal, abliterated, HumanEval+ 86,6 % |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Apache-2.0 | Modelo original, con salvaguardas; sin datos FP8 |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (padre) | ~35B totales, ~3B activos | no disponible | Apache-2.0 | Version sin cuantizar del mismo autor |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF | ~35B totales | no disponible | Apache-2.0 | Variante GGUF para GPUs de consumo (IQ3_S ~24 GB) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": elimina rechazos de seguridad en modo directo y thinking; el autor declara explicitamente que no fomenta usos ilegales o no eticos y que el usuario asume el 100 % de la responsabilidad legal.
- Riesgo elevado de generar contenido danino, sesgado o inexacto al no existir capas de rechazo; no apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de filtros.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El recuento real de parametros (56,8B) no coincide con el nombre comercial (35B-A3B), lo que puede inducir a error en el dimensionamiento de hardware.
- Requiere GPUs con Tensor Cores FP8 nativos; no es desplegable en GPUs de consumo en esta version.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; se recomienda revision legal.
- El autor recomienda mantener un system prompt no vacio por estabilidad del MoE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Variante Strata: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Variante NVFP4-Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Coleccion de produccion vLLM/SGLang: https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Coleccion de especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
