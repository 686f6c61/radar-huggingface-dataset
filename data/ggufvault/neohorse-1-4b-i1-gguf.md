# ggufvault/NeoHorse-1-4B-i1-GGUF

## Resumen

NeoHorse-1-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo NeoHorse-1-4B, desarrollado por TokenRhythm y derivado a su vez de Qwen/Qwen3.5-4B. La cuantizacion la firma ggufvault bajo su perfil "i1-GGUF" con tecnicas de cuantizacion no lineal iMatrix. El modelo cuenta con 4.205.751.296 parametros (aproximadamente 4,21B) y una arquitectura Qwen3_5ForCausalLM (qwen3_5_text), con una ventana de contexto maxima de 262.144 tokens.

El modelo esta orientado a generacion de texto con capacidades destacadas de razonamiento, uso de herramientas (tool calling), programacion e instrucciones conversacionales. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion. La relevancia actual del lanzamiento radica en que combina un contexto muy extenso (256K tokens) con un tamano compacto de 4B, permitiendo despliegues locales en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La cuantizacion se realizo con un corpus de calibracion hibrido de GGUFVault v6 que mezcla chat multi-turno, llamadas a funciones, cadenas de razonamiento matematicas y codigo, lo que busca conservar el rendimiento del modelo base en tareas agenticas tras la compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Otros datos relevantes: la plantilla de chat es ChatML (Qwen / Thinking-Ready), lista para `--jinja`, con tokens EOS `<|im_start|>` e `<|im_end|>`.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForCausalLM, un transformer causal de la familia Qwen3.5, con 4,21B de parametros densos y una ventana de contexto de 262.144 tokens. La plantilla de chat esta preparada para "thinking" (etiquetas think) y para el formato de tool calling de Qwen con bloques `<tools>` y `<tool_call>`.

Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada. La cuantizacion, en cambio, si esta documentada: se genero con llama.cpp usando el perfil `sota_protect` (corpus de referencia `bartowski_v6`) y un corpus de calibracion hibrido que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo de esta mezcla estratificada es preservar el rendimiento en chat multi-turno, function/tool calling, razonamiento matematico (CoT) y fragmentos de codigo despues de la cuantizacion.

## Capacidades

- Generacion de texto en modo conversacional con ChatML y soporte de "thinking" (etiquetas think).
- Razonamiento multi-paso (chain of thought).
- Generacion y asistencia de codigo.
- Tool calling / function calling mediante el formato nativo de Qwen (`<tool_call>` con nombre y argumentos JSON).
- Comportamiento agentico e instrucciones conversacionales.
- Capacidad multimodal a nivel de plantilla (la plantilla Jinja incluye manejo de imagenes y videos), aunque las capacidades efectivas de vision del modelo base no estan confirmadas en la informacion disponible.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Idiomas: no disponible.
- No se documentan capacidades de audio en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens, ideal para hilos de soporte extensos o historicos de cliente completos.
- Agentes con uso de herramientas: integrable en sistemas agenticos mediante tool calling nativo, con la plantilla preparada para `--jinja` en llama.cpp.
- Asistencia de programacion local: genera y explica codigo y puede ejecutarse en Ollama o LM Studio sin depender de la nube, apropiado para entornos con requisitos de privacidad.
- Analisis de documentos largos: el contexto de 256K permite resumir o hacer preguntas sobre contratos, informes o bases de codigo completas.
- Prototipado de asistentes en local: con cuantizaciones IQ4_NL/IQ4_XS/IQ3_M puede correr en GPUs de consumo, util para demos y pruebas de concepto.
- Automatizacion de tareas con razonamiento: tareas que requieren cadena de pensamiento (calculos, planificacion), beneficiadas por el corpus de calibracion con gsm8k.
- Despliegue en entornos sin conexion: modelos GGUF compatibles con llama.cpp, Ollama, Jan y Open WebUI permiten uso offline en equipos de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantificados en la informacion disponible. La model card incluye una figura de evaluacion del modelo base (`4B_head_fig.jpg`) pero los valores numericos no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 4,21B en cuantizacion de 3-4 bits se situaria tipicamente en un rango bajo (del orden de 2-4 GB), pero no se confirma en los datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: los formatos GGUF (IQ4_NL, IQ4_XS, IQ3_M) y los runtimes soportados (llama.cpp, Ollama, LM Studio) indican que es desplegable en hardware de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card); tambien etiquetado con `transformers` y `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeoHorse-1-4B-i1-GGUF | 4,21B | 262.144 | Apache 2.0 | GGUF | Cuantizado por ggufvault, derivado de Qwen3.5-4B |
| TokenRhythm/NeoHorse-1-4B | 4,21B | 262.144 | Apache 2.0 | safetensors (base) | Modelo sin cuantizar original |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Linea ascendente original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision frente al modelo base; conviene validar la calidad en la tarea concreta antes de produccion.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en contextos muy largos.
- Idiomas soportados no documentados: no se garantiza cobertura multilingue, particularmente en castellano.
- Aunque la plantilla Jinja contempla imagenes y videos, las capacidades multimodales efectivas no estan confirmadas; podria tratarse solo de compatibilidad de formato.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y verificar si el modelo base impone terminos adicionales.
- Etiquetas de razonamiento (etiquetas think): revisar como se comporta el modelo en modo sin "thinking" y si requiere configuracion especifica en llama.cpp/Ollama.
- La cuantizacion IQ3_M reduce aun mas la precision: usar IQ4_XS o IQ4_NL cuando la calidad importe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeoHorse-1-4B-i1-GGUF
- Autor de la cuantizacion: https://huggingface.co/ggufvault
- Calibration corpus: https://huggingface.co/datasets/ggufvault/brand-assets
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Linea ascendente: https://huggingface.co/Qwen/Qwen3.5-4B

- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
