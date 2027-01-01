# ggufvault/molmoweb2_2B-GGUF

## Resumen

molmoweb2_2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal allenai/molmoweb2_2B, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) con 1.881.825.088 parametros de pesos (aproximadamente 1,88B, etiquetado como 2,21B en la model card), disenado especificamente para tareas de agente web: navegacion automatizada, computer-use y browser automation. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, lo que lo vincula a la familia Qwen3.5 de Alibaba.

El modelo base fue entrenado por el Allen Institute for AI (AI2) sobre los datasets MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, e incluye etapas de SFT y RL orientadas a interaccion con paginas web. Esta version cuantizada anade ficheros de proyeccion multimodal (mmproj) y cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Es relevante porque ofrece un modelo de grounding visual y control de navegador de menos de 2B parametros que cabe en GPU de consumo, con licencia Apache 2.0, y que segun los datos del autor alcanza tasas de rechazo seguro del 96,7% en la etapa Stage 2 SFT, muy por encima de modelos mucho mayores como Fara1.5-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88B; la model card indica 2,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas, llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano molmoweb2_2B-i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF con fichero mmproj para vision; plantilla de chat ChatML (Qwen / Thinking-Ready) |
| Modelo base | allenai/molmoweb2_2B |
| Linaje upstream | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 7,0 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 1544 / 3 |

## Arquitectura y entrenamiento

El modelo es una variante multimodal de Qwen3.5-2B con arquitectura Qwen3_5ForConditionalGeneration: un backbone transformer (familia Qwen3.5, con soporte de modo razonamiento "thinking") combinado con un codificador de vision y proyector multimodal separado, que en las cuantizaciones GGUF se distribuye como fichero mmproj. El modelo base se entreno en tres etapas segun los datos de la model card: Stage 1 SFT, Stage 2 SFT y RL, con datasets especificos de agente web (allenai/MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding) que cubren VQA y grounding visual de coordenadas en capturas de pantalla.

Esta version GGUF se genero con llama.cpp usando cuantizacion estatica K-quant. El corpus de calibracion empleado se denomina vlm_multimodal, un mix de VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5, orientado a prompts de layout OCR, analisis de graficos, grounding por coordenadas y dialogo multimodal. La plantilla de chat ChatML se copio del modelo base allenai/molmoweb2_2B (8.498 caracteres) y es compatible con --jinja; los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text en ingles.
- Agente web y computer-use: interaccion con paginas web, navegacion automatizada y browser automation.
- Grounding visual: localizacion de elementos por coordenadas sobre capturas de pantalla, gracias a los datasets MolmoWebMix2-Grounding.
- Comprension de layout OCR, lectura de graficos y analisis de capturas de GUI (el corpus de calibracion cubre OCR/GUI/Chart).
- Soporte de razonamiento con etiquetas think heredado de la familia Qwen3.5 (modo thinking-ready).
- Conversacion multi-turno con plantilla ChatML.
- Integracion con tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible; la model card declara solo ingles.

## Casos de uso

- Automatizacion de tareas repetitivas de navegador en escritorio: el modelo interpreta una captura de pantalla y devuelve la coordenada o accion a ejecutar, de modo que un orquestador tipo Playwright o Selenium puede clicar, escribir o navegar sin selectores CSS fragiles.
- Extensiones de navegador para agentes locales: al ser un GGUF de menos de 2B y con cuantizaciones Q4_K_M, puede ejecutarse offline en el portatil del usuario para rellenar formularios o resumir paginas sin enviar capturas a la nube.
- Testing automatizado de interfaces web: el modelo actua como agente de QA visual que comprueba que los elementos esperados aparecen en pantalla y realiza las acciones de un flujo de regresion.
- Extraccion de datos estructurados de paginas con graficos y tablas complejas: el grounding por coordenadas y el entrenamiento en OCR/GUI lo hacen adecuado para obtener datos de facturas, dashboards o paneles de control renderizados como imagen.
- Asistente de accesibilidad para monitorizacion de pantalla: descripcion de contenido visual y localizacion de controles para usuarios con dificultades motrices, ejecutando el modelo en local con Ollama o LM Studio.
- Pipelines de scraping con un paso de vision: cuando la pagina se renderiza por JavaScript o depende de canvas, el modelo puede identificar visualmente el elemento objetivo en lugar de depender del DOM, reduciendo mantenimiento de selectores.
- Investigacion sobre agentes web de baja latencia y bajo coste: al ser Apache 2.0 y con 1,88B parametros, sirve como modelo de referencia para comparar politicas de accion (stage 2 SFT o RL) en estudios academicos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base allenai/molmoweb2_2B (referencia previa a la cuantizacion) y fueron copiados en la model card. No se publican mediciones post-cuantizacion.

| Modelo | Tamano | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (process) | WebTailBench2 (outcome) | Odysseys (rubric avg) | Odysseys (perfect) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B | 2B | 29,7 | 10,3 | 17,3 | 4,6 | 0,8 | 5,5 | 0,0 |
| Qwen3.5-4B | 4B | 55,6 | 23,9 | 25,6 | 8,3 | 3,6 | 3,3 | 0,0 |
| Fara-7B | 7B | 73,5 | no disponible | 26,6 | 48,8 | 24,1 | no disponible | no disponible |
| MolmoWeb2-2B | 2B | no disponible en la tabla | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla completa de la model card incluye modelos de API (GPT-5, Opus, Gemini) y open weight (GLM-5.3-Flash, Fara1.5, Qwen4-35B-A3B), pero no lista las cifras de MolmoWeb2-2B en las columnas de tareas citadas, por lo que se marca como no disponible.

Tasa de rechazo seguro y seguridad (datos de la model card):

| Modelo | WebTailBench-Refusals (refusal rate) | SafeArena (Normalized Safety Score) |
|---|---:|---:|
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | no disponible |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | no disponible |
| MolmoWeb2-2B (RL) | 93,4 | no disponible |
| MolmoWeb2-4B (RL) | 94,6 | 28,8 |
| MolmoWeb2-9B (RL) | 88,9 | 32,4 |
| MolmoWeb2-27B (RL) | 95,5 | 58,2 |
| Fara1.5-27B | 93,1 | 47,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB para Q4_K_M, 1,5-1,8 GB para Q5_K_M, 1,8-2,1 GB para Q6_K y 2,2-2,5 GB para Q8_0, siempre anadiendo el fichero mmproj (unos cientos de MB) y el coste del KV-cache segun longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; en particular RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090, L4, A10G, A100 y H100. El modelo es pequeno y no satura memorias de gama alta.
- Cabe en GPU de consumo: si, en tarjetas de gama media y baja (GTX 1660 6GB, RTX 3050 8GB, serie RTX 40/50 8GB o superior) con cuantizaciones Q4_K_M o Q5_K_M. En CPU es viable mediante llama.cpp con 8 GB de RAM o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo usa plantilla ChatML compatible con --jinja y fichero mmproj para la parte de vision. No se mencionan despliegues con vLLM ni TGI para esta version GGUF.
- Latencia y throughput estimados: no disponible. Los datos de la model card no aportan cifras de velocidad ni tok/s; el rendimiento de un modelo de este tamano dependera principalmente de la longitud del prompt de imagen y del backend usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas web | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-2B (esta cuantizacion) | 1,88B | no disponible | no disponible en las columnas mostradas; refusal rate del 96,7% en Stage 2 SFT | Apache 2.0 | GGUF en HF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen3.5-2B (upstream, base del linaje) | 2B | no disponible | WebVoyager 29,7; Online-Mind2Web 10,3; DeepShop 17,3 | no disponible en la informacion | HF oficial de Qwen |
| Fara1.5-4B | 4B | no disponible | WebVoyager 80,8; Online-Mind2Web (GPT-6 Luna) 46,9; DeepShop 49,1 | no disponible en la informacion | HF; no se indica GGUF |
| Fara-7B | 7B | no disponible | WebVoyager 73,5; DeepShop 26,6; WebTailBench2 (process) 48,8 | no disponible en la informacion | HF |
| GUI-Owl-1.5 | 8B | no disponible | WebVoyager 78,1; Online-Mind2Web (o4-mini) 48,6 | no disponible en la informacion | no disponible |

El modelo se situa en la franja mas ligera (menos de 2B) frente a agentes web de 4-8B (Fara1.5-4B, Fara-7B, GUI-Owl-1.5). Su argumento diferencial no es el rendimiento bruto en WebVoyager, que no se ha reportado para este tamano, sino la combinacion de licencia Apache 2.0, ejecucion local en GGUF y una tasa de rechazo seguro alta tras SFT y RL.

## Limitaciones y advertencias

- La cuantizacion GGUF introduce degradacion de calidad frente al modelo base original, especialmente en tareas de grounding por coordenadas con Q4_K_M; para tareas criticas de precision conviene Q8_0 o la version sin cuantizar.
- Solo se declara ingles; no hay evidencia de soporte multilingue. La interaccion con paginas en otros idiomas puede degradarse.
- Sesgos conocidos: no se han publicado analisis especificos de sesgo en la informacion disponible.
- Riesgo de alucinacion: como todo modelo de lenguaje multimodal, puede inventar coordenadas o acciones inexistentes en la captura; para uso en produccion conviene validar cada accion sobre el DOM o mediante post-verificacion visual.
- La longitud de contexto no se especifica en la model card; no debe asumirse una ventana comparable a la de Qwen3.5 sin comprobacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin copyleft, pero el disponer de licencia no exime de cumplir los terminos de los sitios web automatizados y las politicas de scraping.
- La model card proporciona cifras de benchmark copiadas del modelo base, no del GGUF; no se han medido metricas post-cuantizacion.
- Algunos tags mencionan qwen3_5 y capacidades de razonamiento con etiquetas think; en despliegues con el runner de llama.cpp/Ollama puede requerirse configurar el parser de razonamiento y los tokens EOS `<|im_end|>` `<|im_start|>` correctamente.
- El modelo esta etiquetado como web-agent/computer-use: su uso para acciones automaticas en cuentas o sistemas sin supervision humana puede derivar en clics destructivos; se recomienda sandbox o confirmacion humana.

## Enlaces

- Modelo GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Version iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset de grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de benchmarks del modelo base: https://huggingface.co/allenai/molmoweb2_2B/resolve/main/molmoweb2_avg_stages.png
