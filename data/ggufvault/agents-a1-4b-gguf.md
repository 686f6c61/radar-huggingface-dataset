# ggufvault/Agents-A1-4B-GGUF

## Resumen
Agents-A1-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Agents-A1-4B, publicado por InternScience y convertido por ggufvault con llama.cpp. El modelo original es un VLM de arquitectura `Qwen3_5ForConditionalGeneration` orientado a tareas agenticas, con vision, soporte de herramientas y un modo de razonamiento (thinking) integrado en su plantilla de chat ChatML.

La relevancia de esta publicacion concreta esta en el empaquetado: ofrece ficheros `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` junto con el proyector multimodal (`mmproj`) para ejecutar el modelo localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Con 4,54B parametros (4.205.751.296 segun los metadatos del Hub), es un tamano viable en GPU de consumo cuando se cuantiza a Q4/Q5.

La licencia Apache 2.0 y la disponibilidad de plantillas de chat con soporte de tool calling lo convierten en una opcion practica para prototipos de agentes con entrada de imagen y texto sin depender de APIs externas. El repositorio ocupa 10,1 GB en total y acumula 933 descargas en los dos primeros dias desde su creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 4,54B segun model card; 4.205.751.296 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants ponderados IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |
| Modelo base | InternScience/Agents-A1-4B |
| Libreria declarada | transformers; ejecutable con llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | ChatML (Qwen / thinking-ready), compatible con `--jinja` |
| Tamano del repositorio | 10,1 GB |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un modelo de lenguaje multimodal que procesa texto e imagenes (y video, segun la plantilla Jinja embebida, que contempla tokens `vision_start`, `image_pad`, `vision_end` y entradas de tipo `video`). Incluye soporte de modo de razonamiento mediante etiquetas think en la plantilla de chat, con la instruccion de sistema por defecto asignando el rol de "deep research assistant" al modelo.

Esta publicacion es exclusivamente una cuantizacion: no se ha entrenado ningun modelo nuevo. La conversion se realizo con llama.cpp mediante K-Quants estaticos y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La mezcla busca cubrir chat multi-turno, function/tool calling, matematicas con cadena de pensamiento y fragmentos de codigo. No se dispone de datos sobre numero de tokens de preentrenamiento, composicion del dataset original ni metodos de alineacion (RLHF/DPO) del modelo base.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline `image-text-to-text`) mediante fichero `mmproj` y tokens de vision dedicados.
- Entrada de video soportada en la plantilla de chat, con tokens `video_pad`.
- Modo de razonamiento (thinking) integrado en la plantilla, activable por el prompt de sistema.
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el mensaje de sistema.
- Orientado a comportamiento agentico y razonamiento multi-paso (segun los tags del autor y el prompt de sistema).
- Generacion de codigo y resolucion de problemas matematicos incluidos en el corpus de calibracion.
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso
- Agentes locales con acceso a herramientas: el formato `<tool_call>` y la plantilla `--jinja` permiten definir funciones en el system prompt y ejecutar bucles de llamada a herramientas en llama.cpp u Ollama, sin salida a la nube.
- Asistente de analisis de documentos con imagenes: recibir capturas de pantalla, facturas o graficos junto con una pregunta en texto y devolver una respuesta combinada, gracias al pipeline `image-text-to-text` y al proyector `mmproj`.
- Automatizacion de escritorio y navegacion: el modelo puede actuar como cerebro de un agente que interpreta capturas de pantalla y decide la siguiente accion, con cuantizacion Q4_K_M o Q5_K_M para caber en una unica GPU de consumo.
- Prototipado rapido en LM Studio o Open WebUI: el repo esta listo para carga directa con plantilla de chat incluida, lo que permite evaluar un VLM agentico en minutos sin configurar un servidor de inferencia.
- Generacion asistida de codigo en local: la inclusion de `python_code_instructions_18k_alpaca` en la calibracion preserva calidad en fragmentos de codigo, util como copiloto offline en entornos sin acceso a red.
- Razonamiento matematico con thinking: activando el modo de razonamiento, es util como asistente de resolucion paso a paso de problemas tipo GSM8K, verificable y auditable en local privado.
- Backend ligero para agentes en CI/CD de pruebas: con 4,54B y GGUF puede levantar un endpoint HTTP compatible con APIs de chat en un runner con GPU, sirviendo como sustituto de bajo coste en tests de integracion de pipelines agenticos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia las "figures" del modelo base (pre-cuantizacion) enlazadas como imagenes del repositorio `InternScience/Agents-A1-4B`, sin valores numericos en el texto. Tampoco se facilitan metricas de la cuantizacion frente al modelo original.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin contar activaciones ni KV cache):
  - Q8_0: aproximadamente 4,5-5 GB
  - Q6_K: aproximadamente 3,7-4,2 GB
  - Q5_K_M: aproximadamente 3,2-3,6 GB
  - Q4_K_M: aproximadamente 2,8-3,1 GB
  - Hay que sumar el `mmproj` para vision (liga aun no especificado en la informacion disponible) y el KV cache segun la longitud de contexto elegida, que no se publica.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 para ejecucion holgada con contexto largo; A10G/L4 (24 GB) y A100/H100 para despliegue concurrente o contextos muy extendidos.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en Q4_K_M y con 8 GB o mas en Q5_K_M/Q6_K; en 8 GB conviene limitar el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible (no se aportan mediciones).
- Repositorio alternativo con cuantizaciones mas agresivas (IQ4_NL, IQ4_XS, IQ3_M) en `ggufvault/Agents-A1-4B-i1-GGUF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Agents-A1-4B (GGUF, este repo) | 4,54B | no disponible | Texto + imagen/video | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) + mmproj |
| InternScience/Agents-A1-4B (original) | 4,54B | no disponible | Texto + imagen/video | Apache 2.0 | Pesos completos para transformers |
| ggufvault/Agents-A1-4B-i1-GGUF | 4,54B | no disponible | Texto + imagen/video | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) |
| Otras alternativas de VLM agentico de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar rendimiento frente a modelos de la misma categoria; la comparativa se limita a variantes del mismo modelo base y su licencia y empaquetado.

## Limitaciones y advertencias
- Alucinacion inherente a modelos de 4-5B: no debe usarse como fuente de verdad sin verificacion externa, especialmente en tareas de investigacion o matematicas.
- Sesgos conocidos: no se documentan en la informacion disponible; el corpus de calibracion es mayoritariamente en ingles, lo que puede degradar la calidad en castellano.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue fuera del ingles.
- Longitud de contexto no disponible: no hay garantia documentada sobre manejo de contextos largos; el KV cache puede consumir VRAM adicional rapidamente.
- La cuantizacion introduce perdida de calidad frente al modelo base; no se ha publicado una evaluacion comparativa de esa perdida. En tareas agenticas con tool calling, los errores de formato son mas probables en Q4_K_M que en Q6_K/Q8_0.
- Para vision, es imprescindible cargar tambien el fichero `mmproj`; sin el, el modelo solo funciona como LLM de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; conservar el fichero LICENSE del repo.
- La plantilla Jinja con `add_vision_id` numera imagenes y videos en el prompt, lo que puede afectar a la reproducibilidad si no se usa exactamente la plantilla embebida en el GGUF.
- El modelo es un artefacto derivado, no auditado en seguridad ni filtrado contra contenido danino en la informacion disponible; aplicar moderacion si se expone a usuarios finales.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Agents-A1-4B-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1-4B
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/Agents-A1-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
