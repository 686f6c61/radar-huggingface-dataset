# Huggyb/slm-250m-combined-GGUF

## Resumen

SLM 250M combined GGUF es la distribucion cuantizada en formato GGUF del modelo Huggyb/slm-250m, un modelo de lenguaje de 255.108.096 parametros entrenado desde cero (tokenizador incluido) por el autor del repositorio slm-from-scratch. Su objetivo es ofrecer un asistente conversacional pequeno y ejecutable en dispositivo (telefono, CPU de escritorio) mediante llama.cpp y aplicaciones moviles como PocketPal AI o LLM Farm.

El modelo combina en un unico conjunto de pesos varias habilidades: chat general, sumas de dos digitos con traza escrita, conteo de letras en palabras con traza y llamada a una herramienta calculadora. Para ello se hizo preentrenamiento sobre 5.000 millones de tokens de FineWeb-Edu, seguido de SFT sobre smol-smoltalk, DPO sobre UltraFeedback binarizado y GRPO sobre datos sinteticos propios.

Es relevante porque demuestra un pipeline completo de extremo a extremo (tokenizador byte-level BPE de 32.768 tokens, arquitectura estilo Llama, postentrenamiento con RL) en un presupuesto de 255 millones de parametros, con pesos publicados en Apache-2.0 y artefactos de 172 MB a 512 MB listos para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer denso), 20 capas, ancho 1.024, 16 cabezas de atencion y 4 cabezas KV (GQA), SwiGLU (2.752), RoPE (base 10.000), RMSNorm, embeddings atados |
| Parametros totales | 255.108.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16, Q8_0 y Q4_K_M (archivos GGUF publicados) |
| Idiomas soportados | Ingles (en) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint PyTorch original en Huggyb/slm-250m (`checkpoints/m250_combined_grpo_s1.pt`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder de tipo Llama con 20 capas, dimension de modelo 1.024, atencion con 16 cabezas de consulta y 4 cabezas de clave/valor (GQA), activacion SwiGLU con dimension intermedia 2.752, RMSNorm y embeddings atados. La ventana de contexto es de 1.024 tokens y el tokenizador es un byte-level BPE de 32.768 tokens entrenado sobre FineWeb-Edu por el propio proyecto.

El preentrenamiento se realizo sobre 5.000 millones de tokens de FineWeb-Edu. Despues se aplico SFT con smol-smoltalk, DPO con UltraFeedback binarizado y GRPO sobre datos sinteticos propios de suma, llamada a herramienta, deletreo y conteo de letras. El modelo emplea etiquetas think para emitir trazas de razonamiento cuando se le pide "Show your steps". Los archivos GGUF se validaron con llama.cpp b13638: los identificadores de token coinciden con el tokenizador del proyecto sobre 65.191 tokens de retencion y la perplejidad en F16 iguala a la del modelo PyTorch (35,686 sobre 40 ventanas de 1.024 tokens).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento con traza explicita mediante etiquetas think cuando se solicita "Show your steps".
- Sumas de dos digitos con traza paso a paso (exactitud del 98,5% en elementos de test retenidos, media de 3 semillas).
- Conteo de letras en palabras inglesas de un solo token con traza (96,4% completamente correcto en palabras vistas en entrenamiento).
- Llamada a herramienta calculadora: el modelo emite la llamada, pero el bucle de ejecucion debe implementarlo la aplicacion anfitriona.
- Conocimiento factual basico (por ejemplo, capitales como Paris).
- Sin soporte de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Demos educativas de LLM en telefono: con Q8_0 (272 MB) se puede ejecutar en PocketPal AI o LLM Farm con plantilla ChatML y temperatura 0 para mostrar comportamiento entrenado.
- Prototipado de pipelines from-scratch: sirve como referencia reproducible para estudiar el efecto de SFT, DPO y GRPO en un modelo de 255 M de parametros.
- Ensayo de razonamiento encadenado en modelos pequenos: permite comparar respuestas directas frente a respuestas con traza think en tareas acotadas de aritmetica.
- Integracion de tool calling en entornos de escritorio: el modelo emite la llamada a calculadora y el programa anfitrion gestiona la ejecucion; util como ejemplo minimo de function calling.
- Investigacion sobre cuantizacion: los tres ficheros (F16, Q8_0, Q4_K_M) permiten medir la degradacion de perplejidad (de 35,69 a 36,37, un +1,9% con Q4_K_M) en tareas concretas.
- Validacion de infraestructura GGUF: util para comprobar tokenizacion, plantillas y compatibilidad con versiones de llama.cpp en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica | slm-250m combined | Base slm-250m | GPT-2 124M |
|---|---|---|---|
| Perplejidad en FineWeb-Edu retenido (F16) | 35,69 | no disponible | no disponible |
| Perplejidad en FineWeb-Edu retenido (Q8_0) | 35,68 | no disponible | no disponible |
| Perplejidad en FineWeb-Edu retenido (Q4_K_M) | 36,37 | no disponible | no disponible |
| HellaSwag | 34,3% | 35,4% | 31,3% |
| Suma de dos digitos (test retenido) | 98,5% | no disponible | no disponible |
| Conteo de letras (traza y respuesta correctas) | 96,4% | no disponible | no disponible |

Rendimiento medido en la model card sobre CPU de escritorio: aproximadamente 42 tokens/s en F16, 72 tokens/s en Q8_0 y 96 tokens/s en Q4_K_M.

## Requisitos de hardware

- VRAM/peso en disco: 512 MB (F16), 272 MB (Q8_0) y 172 MB (Q4_K_M); el repo completo ocupa 1,0 GB.
- Cabe holgadamente en CPU de escritorio, telefonos y cualquier GPU consumer (RTX 3060 o superior no aporta ventaja apreciable dado el tamano).
- Despliegue recomendado: llama.cpp (`llama-cli`), aplicaciones tipo PocketPal AI o LLM Farm; el modelo es compatible con endpoints.
- Latencia y throughput: ~42 tokens/s en F16, ~72 en Q8_0 y ~96 en Q4_K_M sobre CPU de escritorio (datos del autor).
- Opciones de despliegue alternativas (vLLM, TGI, Ollama) no estan documentadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slm-250m combined GGUF | 255,1 M | 1.024 | HellaSwag 34,3%; suma 2 digitos 98,5% | Apache-2.0 | GGUF y PyTorch en HF |
| smolLM 135M | no disponible | no disponible | no disponible | no disponible | no disponible |
| GPT-2 124M (referencia del autor) | 124 M | 1.024 | HellaSwag 31,3% | MIT (segun el autor, no verificado) | Ampliamente disponible |

La model card unicamente aporta el dato comparativo frente a GPT-2 124M (HellaSwag 31,3% frente a 34,3%) y las metricas del modelo base slm-250m (35,4% en HellaSwag). No hay datos suficientes para comparar con otros SLM populares.

## Limitaciones y advertencias

- Modelo de investigacion pequeno: escribe ingles fluido pero inventa hechos y sigue instrucciones de forma laxa.
- Sin ajuste de seguridad relevante: solo una epoca de DPO sobre UltraFeedback.
- Las habilidades aritmeticas y de conteo de letras son estrechas: funcionan para los formatos entrenados (sumas de dos digitos, palabras inglesas de un token) y no mucho mas alla.
- Ventana de contexto muy corta (1.024 tokens), lo que limita conversaciones largas o documentos extensos.
- Solo ingles; no hay soporte multilingue ni otras modalidades.
- El bucle de llamada a herramientas debe implementarlo la aplicacion: el modelo no ejecuta la calculadora por si mismo.
- No debe usarse en escenarios donde una respuesta erronea tenga consecuencias importantes.
- Aunque los pesos son Apache-2.0, los datos de entrenamiento imponen sus propias licencias (ODC-By 1.0 para FineWeb-Edu, Apache-2.0 para smol-smoltalk, MIT para UltraFeedback), que hay que respetar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Huggyb/slm-250m-combined-GGUF
- Modelo base PyTorch: https://huggingface.co/Huggyb/slm-250m
- Repositorio GitHub del proyecto: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper: anunciado como en preparacion (sin enlace en la model card)
