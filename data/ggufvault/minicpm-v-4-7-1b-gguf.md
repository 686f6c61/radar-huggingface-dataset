# ggufvault/MiniCPM-V-4.7-1B-GGUF

## Resumen
MiniCPM-V-4.7-1B-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiniCPM-V-4.7-1B, desarrollado originalmente por OpenBMB y convertido a llama.cpp por el usuario ggufvault. Se trata de un modelo de 1,55B de parametros (1.006.209.856 segun los metadatos del Hub) disenado para tareas de image-text-to-text, es decir, comprension y generacion de texto condicionada por imagenes, orientado a despliegue local en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo vision-lenguaje ligero en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. Incluye cuantizaciones estaticas K-quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal (mmproj), lo que facilita la integracion en pipelines locales sin necesidad de GPU de gama alta.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial y modificaciones, y emplea una plantilla de chat ChatML compatible con herramientas y con modo de razonamiento (etiquetas think). El repositorio ocupa 4,5 GB en total e incluye los pesos cuantizados y el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_7ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 1,55B (1.006.209.856 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quants); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para el proyector multimodal |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura MiniCPMV4_7ForConditionalGeneration, una variante multimodal de tipo transformer que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto y generar texto. Incluye un proyector multimodal (mmproj) que mapea las representaciones visuales al espacio del modelo de lenguaje. La plantilla de chat es ChatML con soporte para razonamiento (etiquetas think) y para llamadas a herramientas mediante bloques tool_call.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el uso de RLHF/DPO en el modelo base. La cuantizacion GGUF se genero con llama.cpp usando un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, que combina chat multi-turno, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus de calibracion afecta a la calidad de las cuantizaciones, no al entrenamiento del modelo base.

## Capacidades
- Generacion de texto condicionada por imagenes (image-text-to-text) y conversacion multimodal.
- Soporte de tool calling / function calling mediante el formato tool_call en la plantilla ChatML.
- Soporte de modo de razonamiento (etiquetas think), segun la plantilla "Thinking-Ready".
- Procesamiento de multiples elementos multimodales en el contenido del mensaje: imagenes (image_pad) y videos (video_pad) segun la plantilla Jinja2.
- Conversacion multi-turno con roles system, user y assistant.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints (tag endpoints_compatible) y con el pipeline image-text-to-text.

## Casos de uso
- Asistente visual en dispositivo local: el modelo puede analizar imagenes enviadas por el usuario y responder preguntas sobre su contenido, ejecutandose en llama.cpp u Ollama en equipos sin GPU dedicada gracias a sus cuantizaciones Q4_K_M y Q5_K_M.
- Accesibilidad para personas con discapacidad visual: descripcion de imagenes y lectura de texto presente en fotografias en tiempo real sobre hardware de consumo, con baja huella de memoria.
- Clasificacion y extraccion de informacion de documentos: procesar capturas o escaneos para extraer campos clave y responder consultas en un flujo conversacional.
- Automatizacion de soporte con imagenes: atencion al cliente donde el usuario adjunta capturas de pantalla o fotos de productos y el modelo responde con contexto, aprovechando el soporte de tool calling para consultar sistemas externos.
- Prototipado de agentes multimodales: desarrollo de agentes que combinan vision y llamadas a funciones (tool_call) para tareas de automatizacion en entornos de pruebas.
- Integracion en LM Studio, Jan u Open WebUI: despliegue rapido como backend conversacional multimodal para uso personal o de equipo en local.
- Analisis de video a nivel de fotogramas: la plantilla soporta video_pad, permitiendo experimentar con comprension de clips cortos en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card enlaza dos figuras del modelo base (openbmb/MiniCPM-V-4.7-1B): una grafica de rendimiento frente a tiempo de inferencia ("performance_efficiency_frontier.png") y una comparativa completa en modo Instruct ("overall_performance_1b_instruct.png"), pero no se proporcionan valores numericos textuales en el repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantizacion; el repositorio completo ocupa 4,5 GB, por lo que cada archivo individual sera menor. Para un modelo de ~1,55B, las cuantizaciones Q4_K_M y Q5_K_M deberian caber en el rango de aproximadamente 1-2 GB de memoria, aunque no se proporcionan cifras exactas por archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo esta pensado para ejecucion en CPU y GPU de gama media/consumo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamano del modelo (no se detallan modelos concretos).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos suficientes de modelos comparables en la informacion proporcionada para elaborar una comparativa con cifras (parametros, contexto, rendimiento). La unica referencia disponible es el propio modelo base openbmb/MiniCPM-V-4.7-1B, del que este repositorio es una version cuantizada en GGUF con licencia Apache 2.0.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/MiniCPM-V-4.7-1B-GGUF | 1,55B | no disponible | apache-2.0 | GGUF (llama.cpp) |
| openbmb/MiniCPM-V-4.7-1B (base) | 1,55B | no disponible | apache-2.0 | Pesos originales en HF |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos generativos de este tamano; no se aportan evaluaciones especificas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM-V-4.7-1B y de los componentes de vision.
- Caveats para produccion: al ser una cuantizacion GGUF, puede haber perdida de calidad frente al modelo base; la calibracion se hizo con un corpus mixto (chat, tool, codigo, CoT) que puede no representar todos los dominios. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion comunitaria es nula.
- La plantilla de chat requiere --jinja en llama.cpp para funcionar correctamente; la gestion de imagenes y videos en mensajes de sistema no esta permitida por la plantilla.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM-V-4.7-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/MiniCPM-V-4.7-1B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM-o (figuras de rendimiento): https://github.com/OpenBMB/MiniCPM-o
