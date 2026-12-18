# ggufvault/gemma-4-E4B-it-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E4B-it`, publicada por el usuario `ggufvault`. El modelo base pertenece a la familia Gemma 4 de Google y esta disenado para tareas de imagen-texto-a-texto (`image-text-to-text`), con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 8.000 millones de parametros segun la model card (7.518.069.290 parametros en los metadatos del Hub). El repositorio ofrece cuantizaciones estaticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con `llama.cpp`, junto con el proyector multimodal `mmproj` necesario para el procesamiento de imagenes.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de ~8B en hardware local mediante `llama.cpp`, Ollama, LM Studio, Jan u Open WebUI, sin depender de APIs externas. La cuantizacion se ha calibrado con un corpus hibrido (`bartowski_v6`) que combina chat multi-turno, tool calling, razonamiento matematico y codigo, lo que busca preservar el rendimiento en esos dominios tras la compresion. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, imagen-texto) |
| Parametros totales | ~8,00B (7.518.069.290 en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); IQ4_NL, IQ4_XS, IQ3_M en repo separado `i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, de la familia Gemma 4 de Google, con arquitectura declarada `Gemma4ForConditionalGeneration`. Se trata de un modelo multimodal que acepta entradas de imagen y texto y produce texto (`image-text-to-text`, etiquetado tambien como `any-to-any`). El repositorio no detalla la arquitectura interna (atencion, capas, mecanismos de vision) ni los datos de entrenamiento originales de Google; esa informacion corresponde al modelo base y no esta incluida en la model card de esta cuantizacion.

La cuantizacion se realizo con `llama.cpp` mediante K-quants estaticos y un proyector multimodal `mmproj`. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). El objetivo declarado es una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo. La plantilla de chat es `Gemma 4 Turn Format`, copiada del modelo base, con tokens de parada `<turn|>` y `<eos>`, y lista para `--jinja`. Los valores por defecto de muestreo son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (plantilla Gemma 4 Turn Format).
- Procesamiento de imagenes: pipeline `image-text-to-text` con soporte `mmproj` para vision.
- Tool calling / function calling: la plantilla Jinja incluye formateo de parametros, tipos, enums y arrays para definiciones de herramientas.
- Razonamiento y matematicas: el corpus de calibracion incluye GSM8K y contenido de chain-of-thought.
- Generacion de codigo: calibrado con instrucciones de codigo Python.
- Capacidades de agente y razonamiento multi-paso: la plantilla menciona "fixed tool-calling loops" y "thinking content-ordering", lo que sugiere soporte de bucles de herramientas y modo de razonamiento (etiquetas think).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Otras capacidades especiales (audio, etc.): no disponible.

## Casos de uso

- Asistente local multimodal: ejecutar el modelo en un portatil o estacion de trabajo con Ollama o LM Studio para responder preguntas sobre imagenes (capturas, diagramas, fotos) sin enviar datos a la nube.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets) mediante function calling, aprovechando la plantilla de herramientas incluida.
- Generacion de codigo en produccion: integrar el modelo en pipelines de CI/CD o asistentes de IDE para autocompletado y explicacion de codigo, ya que la calibracion incluye instrucciones de codigo Python.
- Razonamiento matematico asistido: resolver problemas paso a paso con modo de razonamiento (etiquetas think) para tutoria educativa o verificacion de calculos.
- Agentes autonomos ligeros: construir agentes que encadenen llamadas a herramientas (busqueda, calculadora, APIs) gracias al soporte de bucles de tool calling en la plantilla.
- Analisis de documentos con imagenes: extraer informacion de facturas, formularios o graficos escaneados y devolver texto estructurado, usando el `mmproj` para vision.
- Prototipado de investigacion: evaluar comportamiento multimodal y de tool calling en local con cuantizaciones Q4_K_M/Q5_K_M antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye el tag `eval-results`, pero no se proporcionan tablas ni cifras concretas (MMLU, HumanEval, GSM8K, etc.) en el contenido disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 27,8 GB en total (todas las cuantizaciones). Para un modelo de ~8B, las cuantizaciones Q4_K_M suelen situarse en torno a 4-5 GB y Q8_0 en torno a 8-9 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); runtime `llama.cpp | Ollama | LM Studio`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan en la model card).
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de ~8B, cabe esperar alucinaciones, especialmente tras cuantizacion agresiva (Q4_K_M).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card no detalla condiciones adicionales; conviene verificar la licencia del modelo base `google/gemma-4-E4B-it` antes de uso comercial.
- Caveats para produccion: las cuantizaciones K-quant introducen perdida de precision frente al modelo original; la calibracion se hizo con ~20.480 tokens, lo que puede afectar a dominios no representados en el corpus. La plantilla de chat debe respetarse (tokens `<turn|>` y `<eos>`, formato Gemma 4 Turn Format) para evitar degradacion. El repositorio incluye `mmproj` separado, necesario para vision; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E4B
- Cuantizaciones iMatrix (repo separado): https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
