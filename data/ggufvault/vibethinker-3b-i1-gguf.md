# ggufvault/VibeThinker-3B-i1-GGUF

## Resumen

VibeThinker-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, publicada por el usuario ggufvault bajo la edicion i1-GGUF con calibracion mediante iMatrix. Se trata de un modelo de 3.085.938.688 parametros (3,09 B) con arquitectura Qwen2ForCausalLM, derivado a su vez de Qwen/Qwen2.5-Coder-3B, y orientado a tareas de razonamiento matematico, generacion de codigo, GPQA e instrucciones conversacionales en ingles.

El modelo resuelve el problema de ejecutar un LLM de razonamiento en hardware modesto: al ofrecer cuantizaciones compactas no lineales (IQ4_NL, IQ4_XS e IQ3_M) con proteccion de tensores de salida y embedding en Q8_0, permite desplegar un modelo de 3 B con ventana de contexto de 131.072 tokens en GPU de consumo o incluso en CPU mediante llama.cpp, Ollama, LM Studio o Jan.

Es relevante ahora porque el ecosistema de modelos pequenos con capacidades de razonamiento y tool calling se ha convertido en la opcion por defecto para despliegues locales y privados, y esta edicion concreta facilita la integracion en flujos de trabajo existentes gracias a su plantilla ChatML compatible con `--jinja`. El repositorio acumula 3.179 descargas y se actualizo el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0 en tensores de salida y embedding |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible la variante sin cuantizar en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Qwen2ForCausalLM, con 3,09 B de parametros densos y una ventana maxima de 131.072 tokens. El linaje del modelo es WeiboAI/VibeThinker-3B, que a su vez parte de Qwen/Qwen2.5-Coder-3B, lo que explica su especializacion en codigo y razonamiento matematico. La plantilla de chat es ChatML, copiada de WeiboAI/VibeThinker-3B (2.426 caracteres) y lista para usarse con `--jinja`, con tokens de parada `<|im_end|>` y `<|im_start|>`.

Esta publicacion concreta no es un reentrenamiento, sino una cuantizacion realizada con llama.cpp siguiendo un perfil `sota_protect` de proteccion de tensores y una calibracion con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML y modo multi-turno.
- Razonamiento matematico y resolucion de problemas tipo chain-of-thought (el modelo esta etiquetado con `math` y `gpqa`).
- Generacion y explicacion de codigo, heredada del linaje Qwen2.5-Coder-3B.
- Seguimiento de instrucciones (`instruction-following`) y conversacion general.
- Soporte de tool calling y function calling mediante bloques XML `<tools>`, `<tool_call>` y `<tool_response>` definidos en la plantilla Jinja2 embebida.
- Capacidad de razonamiento multi-paso y uso como agente en pipelines con llamadas a herramientas.
- Ventana de contexto larga de 128K tokens, util para documentos extensos o historiales de conversacion largos.
- Capacidades multimodales (vision, audio): no disponibles segun la informacion del repositorio.

## Casos de uso

- Asistente de programacion local: el modelo puede autocompletar y explicar codigo en un IDE o en un pipeline de revision, aprovechando su linaje Qwen2.5-Coder y su capacidad de tool calling para consultar documentacion o ejecutar funciones.
- Agente de automatizacion con herramientas: la plantilla ChatML incluye soporte nativo de `<tool_call>` y `<tool_response>`, lo que permite construir agentes que invocan APIs o funciones externas en varios pasos.
- Tutoria matematica y resolucion de problemas: su orientacion a `math` y `gsm8k` lo hace adecuado para generar soluciones paso a paso en entornos educativos o de validacion interna.
- Analisis de documentos largos: con 131.072 tokens de contexto, puede procesar informes, contratos o bases de codigo completas en una sola pasada sin trocear el texto.
- Despliegue en portatil o estacion de trabajo sin GPU dedicada: al estar en GGUF con cuantizaciones IQ3_M e IQ4_XS, puede ejecutarse en CPU con llama.cpp o en GPU de consumo mediante Ollama o LM Studio.
- Prototipado rapido de chatbots privados: sirve como backend local en Open WebUI, Jan o LM Studio para asistentes internos donde no se permite enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: al ofrecer tres niveles (IQ3_M, IQ4_XS, IQ4_NL) del mismo modelo, permite medir el compromiso entre calidad y memoria en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona los tags `gpqa`, `math`, `code` y `reasoning`, y describe el proceso de calibracion con `gsm8k` y `python_code_instructions_18k_alpaca`, pero no aporta metricas numericas ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para IQ3_M, 2-2,5 GB para IQ4_XS e IQ4_NL, y en torno a 3,5-4 GB si se usa la variante Q8_0 de los tensores protegidos en un contexto corto; el tamano total del repositorio (5,3 GB) incluye todas las variantes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; en entornos de servidor puede ejecutarse en A100, H100 o L40S, aunque el modelo es pequeno y no los aprovecha al maximo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (RTX 3050/3060/4060/4090), y tambien en CPU con llama.cpp si se acepta mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repositorio tambien indica compatibilidad con transformers y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/VibeThinker-3B-i1-GGUF | 3,09 B | 131.072 | en | MIT | GGUF | Hugging Face (3.179 descargas) |
| ggufvault/VibeThinker-3B-GGUF | 3,09 B | 131.072 | en | MIT | GGUF (K-Quants Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| WeiboAI/VibeThinker-3B | 3,09 B | 131.072 | en | MIT | safetensors | Hugging Face |
| Qwen/Qwen2.5-Coder-3B | 3,09 B | 32.768 (segun el modelo base documentado; no confirmado en esta ficha) | en y otros | Apache 2.0 | safetensors | Hugging Face |

La comparativa principal es con el propio modelo base sin cuantizar (WeiboAI/VibeThinker-3B) y con la variante de K-Quants estandar del mismo autor (ggufvault/VibeThinker-3B-GGUF). El modelo original Qwen2.5-Coder-3B aparece como ascendente del linaje, segun la propia model card.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado exclusivamente como ingles (`en`); su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad del modelo.
- Riesgo de alucinacion: los modelos de 3 B con razonamiento presentan mayor tendencia a errores en tareas de codigo y matematicas cuando la cuantizacion es agresiva; la variante IQ3_M es la mas expuesta a perdida de calidad.
- Cuantizacion no lineal: las variantes IQ* pueden degradar determinados comportamientos frente a safetensors o a K-Quants de mayor precision; se recomienda validar en el caso de uso concreto.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantias; conviene revisar la documentacion del modelo base WeiboAI/VibeThinker-3B y del ascendente Qwen2.5-Coder-3B por si existieran requisitos adicionales de atribucion.
- Contexto largo: aunque la ventana es de 131.072 tokens, no hay datos sobre el rendimiento real en tareas de recuperacion de informacion a esa longitud.
- Produccion: la model card no documenta benchmarks, latencias ni pruebas de robustez, por lo que cualquier despliegue productivo deberia incluir una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Variante K-Quants estandar: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Linaje ascendente: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Pagina del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset de calibracion: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
