# ETME-TECH/EliasAI-Micro-v3.1

## Resumen
EliasAI-Micro-v3.1 es un modelo de lenguaje de tipo conversacional y de razonamiento en aleman, desarrollado por Elias Rickert (ETME TECH), que se presenta como un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B-Base. Con aproximadamente 1.006 millones de parametros totales (0.8B nominales), el modelo esta disenado para ejecutarse en entornos de recursos muy limitados: portatiles, telefonos moviles, Raspberry Pi 5 o Apple Silicon, con una velocidad declarada de mas de 240 tokens por segundo en GPU de escritorio.

El modelo resuelve el problema de disponer de un asistente conversacional en aleman con capacidad de razonamiento breve (modo "thinking" mediante etiquetas think) en hardware de gama baja o edge. Emplea una arquitectura transformer heredada de Qwen3.5, con un contexto de 4096 tokens segun los ejemplos de despliegue proporcionados, y se distribuye tanto en formato safetensors (BF16) como en cuantizaciones GGUF (Q8_0, Q4_K_M y una variante ARM Q4_0).

Su relevancia actual radica en que demuestra que un ajuste fino pequeno y bien curado (10.570 dialogos en aleman) puede producir un comportamiento conversacional natural, con gestion de memoria a corto plazo en conversaciones de 12 a 20 turnos, sin necesidad de infraestructura de GPU de datacenter. La licencia Apache 2.0 facilita su adopcion comercial y su integracion en productos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.006.672.704 (0.8B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (segun configuracion de despliegue de la model card) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M, GGUF Q4_0 (ARM) |
| Idiomas soportados | Aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 1.88 GB), GGUF (Q8_0 1.01 GB, Q4_K_M 646.3 MB, ARM Q4_0 614.6 MB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer denso de aproximadamente 0.8B parametros. El ajuste se realizo mediante LoRA nativo en BF16 con rango `r=32` y `alpha=64`, incorporando NEFTune con `alpha=5.0` para mejorar la robustez del ajuste fino. Ademas, se aplico un cabezal EOS (`<|im_end|>`) calibrado de forma convexa, orientado a garantizar una parada limpia de la generacion y a evitar continuaciones espurias.

Los datos de entrenamiento consisten en 10.570 dialogos curados en aleman, de los cuales 603 son conversaciones de memoria a largo plazo con entre 12 y 20 turnos. El autor reporta un benchmark interno de 14/14 pruebas superadas, con `val_loss` de 1.6871 y un 100% de generacion limpia de etiquetas think y parada EOS. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la descripcion de dialogos curados.

## Capacidades
- Generacion de texto conversacional en aleman con tono natural, directo y sin formulas rigidas de asistente.
- Razonamiento breve previo a la respuesta mediante etiquetas think, con pensamiento en aleman.
- Memoria conversacional a corto y medio plazo, entrenada especificamente con dialogos de 12 a 20 turnos.
- Aritmetica basica y calculo mental sencillo (por ejemplo, sumas de un digito).
- Conversacion multi-turno con cambio natural de tema y gestion de estados emocionales basicos.
- Funcionamiento tanto con como sin system prompt.
- Soporte de despliegue via llama.cpp y llama-server, con parametros de muestreo recomendados (temperatura 0.55, top-p 0.90, repeat-penalty 1.06).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso
- Asistente conversacional en aleman para dispositivos edge: el modelo cabe en 615 MB en cuantizacion ARM Q4_0 y puede ejecutarse en un Raspberry Pi 5, lo que permite integrar un chatbot local en dispositivos sin conexion a la nube.
- Atencion al cliente de bajo coste en aleman: con 4096 tokens de contexto y capacidad de mantener conversaciones de hasta 20 turnos, es adecuado para flujos de soporte sencillos donde la latencia y el coste por inferencia son criticos.
- Prototipado rapido de productos conversacionales: al ser Apache 2.0 y ejecutable en portatil, permite validar ideas de producto en aleman sin invertir en infraestructura GPU.
- Aplicaciones de acompanamiento emocional basico: los ejemplos de la model card muestran respuestas empaticas y sin presion ante estados de animo negativos, utiles en asistentes de bienestar de baja complejidad.
- Educacion y tutoria basica en aleman: puede resolver operaciones aritmeticas simples y mantener dialogos de refuerzo, adecuado para herramientas educativas ligeras.
- Integracion en pipelines de CI/CD para pruebas de modelos: su tamano reducido y su velocidad (mas de 240 tokens/s) lo hacen util como modelo de referencia en tests automatizados de generacion de texto en aleman.
- Despliegue en moviles Android y Apple Silicon: la variante ARM Q4_0 esta optimizada para estas plataformas, permitiendo asistentes offline en aplicaciones moviles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta un benchmark interno de 14/14 pruebas superadas, con `val_loss` de 1.6871 y un 100% de generacion limpia de etiquetas think y parada EOS, ademas de una velocidad de aproximadamente 240-250 tokens por segundo en GPU de escritorio con cuantizacion Q8_0.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1.1-1.3 GB en Q8_0, 0.7-0.9 GB en Q4_K_M y 0.7-0.8 GB en ARM Q4_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp / llama-server (documentado), y previsiblemente Ollama y otras herramientas compatibles con GGUF; no se documenta vLLM ni TGI.
- Latencia y throughput estimados: aproximadamente 240-250 tokens/s en GPU de escritorio con Q8_0, segun el autor; en Raspberry Pi 5 y moviles el rendimiento sera inferior pero funcional.
- Almacenamiento: 4.4 GB para el repositorio completo; cada archivo individual ocupa entre 615 MB y 1.88 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EliasAI-Micro-v3.1 | 1.006M (0.8B) | 4096 | Aleman | Apache 2.0 | safetensors, GGUF |
| Qwen3.5-0.8B-Base | 0.8B | no disponible | Multilingue | no disponible | safetensors |
| No disponible | - | - | - | - | - |

No se dispone de informacion sobre benchmarks comparativos con otros modelos de la misma categoria en la documentacion proporcionada. El modelo base Qwen3.5-0.8B-Base es la referencia natural, pero no se detallan sus especificaciones completas ni su licencia en la informacion disponible.

## Limitaciones y advertencias
- El modelo solo soporta aleman; no se documenta capacidad multilingue, por lo que su uso en castellano u otros idiomas producira resultados deficientes.
- El contexto esta limitado a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas mas alla de los 20 turnos entrenados.
- Riesgo de alucinacion inherente a un modelo de 0.8B: el conocimiento factual es limitado y puede inventar datos, especialmente en temas especializados.
- El modo de razonamiento mediante etiquetas think es breve y superficial; no debe emplearse para tareas de razonamiento complejo, matematicas avanzadas o codigo.
- No se documenta soporte de tool calling, function calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.
- El benchmark interno de 14/14 es autoevaluado por el autor y no constituye una validacion independiente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-0.8B-Base puede tener sus propias condiciones que conviene verificar.
- El tono conversacional entrenado (informal, con muletillas) puede no ser adecuado para contextos profesionales o formales sin un system prompt que lo module.
- La fecha de creacion indicada (2026-12-06) y el reducido numero de descargas y likes sugieren un modelo muy reciente y con escasa validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ETME-TECH/EliasAI-Micro-v3.1
- Sitio del autor (ETME TECH): https://etme.tech
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
