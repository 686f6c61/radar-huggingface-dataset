# ggufvault/MiniCPM-V-4.7-1B-i1-GGUF

## Resumen
MiniCPM-V-4.7-1B-i1-GGUF es una cuantizacion GGUF del modelo multimodal MiniCPM-V-4.7-1B de OpenBMB, publicada por el usuario ggufvault. El modelo original es un modelo pequeno de vision y lenguaje (image-text-to-text) disenado para ejecucion en dispositivo, y esta variante lo hace consumible por llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante pesos cuantizados IQ4_NL, IQ4_XS e IQ3_M.

La diferencia de esta edicion "i1-GGUF" frente a una cuantizacion convencional es que utiliza imatrix (matrices de importancia) generadas con un corpus de calibracion estratificado que mezcla chat multi-turno, llamadas a funciones, codigo y razonamiento matematico. El objetivo es preservar mejor la calidad de los tensores sensibles del proyecto multimodal (mmproj) con cuantizaciones agresivas de 3 y 4 bits.

Es relevante ahora porque permite llevar un modelo multimodal conversacional de aproximadamente 1.55B de parametros a hardware de consumo, con plantilla ChatML compatible con tool calling y un perfil de cuantizacion orientado a vision. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_7ForConditionalGeneration (transformer multimodal, vision + lenguaje) |
| Parametros totales | 1.55B (metadatos del Hub: 1.006.209.856) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con imatrix); la variante estandar ofrece Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la torre de vision |

## Arquitectura y entrenamiento
La arquitectura declarada es `MiniCPMV4_7ForConditionalGeneration`, un modelo transformer multimodal que combina una torre de vision (proyectada mediante un modulo mmproj) con un decodificador de lenguaje. La model card no detalla la composicion interna de la torre de vision ni el numero de capas o la dimension del modelo.

En cuanto al entrenamiento, la informacion disponible corresponde unicamente al proceso de cuantizacion, no al entrenamiento del modelo base. La cuantizacion emplea matrices de importancia (imatrix) generadas con el corpus `bartowski_v6`, descrito como una mezcla hibrida de chat, tool calling, codigo y chain-of-thought. La composicion citada incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantizacion es "tensor-protected" (`vlm_mmproj_sota`), orientado a proteger los tensores del proyecto multimodal. No se informa de RLHF, DPO ni datos de preentrenamiento del modelo base.

## Capacidades
- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes mediante la torre de vision y el proyecto mmproj.
- Soporte de texto estructurado en formato ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Tool calling / function calling, con formato `<tool_call>` documentado en la model card.
- Plantilla Jinja2 embebida en el GGUF (`tokenizer.chat_template`), lista para `--jinja`.
- Modo "thinking-ready" segun la plantilla ChatML descrita.
- Ejecucion local en dispositivo (etiqueta "On-Device Model", lightweight).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de video: la plantilla menciona el token `<|video_pad|>`, pero no se detallan capacidades de video del modelo.

## Casos de uso
- Asistente visual en dispositivo: desplegar el modelo con Ollama o llama.cpp en un portatil o mini-PC para describir imagenes, responder preguntas sobre capturas de pantalla y mantener conversaciones multi-turno sin conexion a la nube.
- Accesibilidad: integrar el modelo en una aplicacion que lea imagenes y describa su contenido a personas con discapacidad visual, aprovechando el tamano reducido para ejecucion local con baja latencia.
- Procesamiento de documentos con imagen: extraer informacion de facturas, recibos o formularios escaneados en un pipeline local, combinando la entrada de imagen con prompts de texto estructurado.
- Clasificacion y moderacion de imagenes en el borde: usar el modelo para etiquetar o filtrar imagenes en dispositivos con recursos limitados, con cuantizaciones IQ3_M o IQ4_XS que reducen el consumo de memoria.
- Agente con herramientas: aprovechar el soporte de `<tool_call>` en formato ChatML para construir agentes que analicen una imagen y luego invoquen funciones externas (por ejemplo, consultar una base de datos o enviar una peticion a una API).
- Prototipado rapido de aplicaciones multimodales: entorno de desarrollo con LM Studio o Jan para iterar sobre prompts y plantillas ChatML antes de integrar el modelo en produccion.
- Enriquecimiento de catalogos: generar descripciones y metadatos textuales de productos a partir de fotografias en un flujo por lotes sin depender de servicios externos.

## Benchmarks y rendimiento
La model card de esta cuantizacion no publica resultados numericos de benchmarks propios; unicamente enlaza dos graficas de rendimiento del modelo base (rendimiento frente a tiempo de inferencia y comparativa completa en modo Instruct) desde el repositorio OpenBMB/MiniCPM-o, sin cifras tabuladas en el texto.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 1.55B de parametros, las cuantizaciones IQ3_M e IQ4_XS ocupan del orden de 1 a 1.5 GB de pesos, a lo que se suma el proyecto de vision mmproj; el tamano total del repositorio es de 2.5 GB. No se proporcionan cifras exactas de VRAM por archivo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: por el tamano de los pesos, si; la model card no enumera GPU concretas. No se dispone de datos especificos para confirmar modelos como RTX 4090 o similares.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponibles. La model card enlaza graficas de rendimiento del modelo base, sin valores numericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-i1-GGUF (esta edicion) | 1.55B | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Hugging Face (ggufvault) |
| MiniCPM-V-4.7-1B-GGUF (cuantizacion estandar) | 1.55B | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face (ggufvault) |
| openbmb/MiniCPM-V-4.7-1B (modelo base) | 1.55B | No disponible | Apache 2.0 | Pesos originales | Hugging Face (OpenBMB) |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo entre estas variantes ni con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como cuantizacion de 3 y 4 bits, la cuantizacion puede degradar la precision respecto a los pesos originales, especialmente en IQ3_M.
- Limitaciones de contexto o idioma: no se indica la longitud de contexto maxima ni la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openbmb/MiniCPM-V-4.7-1B` por si existen terminos adicionales.
- Caveat de produccion: esta es una cuantizacion de terceros (ggufvault), no oficial de OpenBMB; la calidad debe validarse en la tarea concreta antes de desplegar.
- La plantilla ChatML lanza excepciones si los mensajes de sistema contienen imagenes o videos, por lo que las entradas visuales deben ir en mensajes de usuario.
- No se han publicado benchmarks especificos de esta cuantizacion que permitan cuantificar la perdida de calidad frente al modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM-V-4.7-1B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Cuantizacion estandar K-Quants: https://huggingface.co/ggufvault/MiniCPM-V-4.7-1B-GGUF
- Perfil de autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB/MiniCPM-o (graficas de rendimiento): https://github.com/OpenBMB/MiniCPM-o
- Grafica de rendimiento frente a tiempo de inferencia: https://raw.githubusercontent.com/OpenBMB/MiniCPM-o/main/assets/minicpmv4.7/performance_efficiency_frontier.png
- Grafica de rendimiento comparativo 1B Instruct: https://raw.githubusercontent.com/OpenBMB/MiniCPM-o/main/assets/minicpmv4.7/overall_performance_1b_instruct.png
