# ggufvault/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo denso IFM/K2-Horizon-7B, publicada por el usuario ggufvault el 15 de diciembre de 2026. La cuantizacion se ha generado con llama.cpp mediante el metodo estatico K-Quant y esta pensada para ejecucion local en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

El modelo original emplea la arquitectura propietaria `K2HorizonForCausalLM` (tipo `k2_horizon`), declarada como densa, con 8.999.178.240 parametros en los metadatos del Hub (el autor la etiqueta como "7B" pero el recuento real ronda los 9.000 millones) y una ventana de contexto maxima de 524.288 tokens. Su relevancia practica reside en esa combinacion poco habitual de tamano moderado y contexto de 512K, empaquetada en cuantizaciones K-Quant de 8 a 4 bits bajo licencia Apache 2.0.

El modelo esta etiquetado como solo ingles (`en`) y orientado a generacion de texto conversacional con soporte de tool calling, segun la plantilla Jinja de chat incluida en los propios archivos `.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (tipo `k2_horizon`), densa |
| Parametros totales | 8.999.178.240 (~9,00B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp); el autor publica aparte iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en otro repositorio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 30,9 GB con multiples variantes) |

## Arquitectura y entrenamiento

La model card del cuantizador describe el modelo subyacente como `K2HorizonForCausalLM`, identificador de arquitectura `k2_horizon`, marcado explicitamente como `dense`. Se trata, por tanto, de un transformer denso (no MoE) con token EOS `<|ifm|endoftext|>` y una plantilla de chat Jinja2 extensa (52.156 caracteres) copiada del modelo base, que contempla presentacion de herramientas en JSON/XML/Markdown y formatos de llamada a herramientas `json`, `xml` y `xml_typed`, con resolucion de referencias `$ref` dentro de los esquemas de herramientas. Esa plantilla apunta a un entrenamiento orientado a function calling y a razonamiento multi-paso.

El cuantizador no detalla el dataset del entrenamiento original; los metadatos del Hub y de la model card referencian `IFM/K2-Horizon-Pretrain-Data` y `IFM/K2-Horizon-Midtrain-Data` como conjuntos de datos declarados por el autor. No hay informacion disponible en la documentacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, fases de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base. Si se documenta el proceso de cuantizacion: corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought) construido con `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con plantilla de chat Jinja2 embebida en el GGUF (`--jinja`).
- Tool calling / function calling: la plantilla soporta formatos de llamada `json`, `xml` y `xml_typed`, presentacion de herramientas `json`, `xml` o `markdown`, y resolucion de esquemas con `$ref` y `$defs`.
- Razonamiento encadenado (chain-of-thought): el corpus de calibracion incluye `openai/gsm8k`, lo que indica cobertura de matematicas graduadas escolares.
- Generacion de codigo: el corpus de calibracion incluye `python_code_instructions_18k_alpaca`, lo que indica cobertura de instrucciones de programacion en Python.
- Ventana de contexto de 524.288 tokens, adecuada para documentos largos, repositorios de codigo o historiales extensos.
- No se declaran capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.
- Multilingue: no; el modelo esta etiquetado unicamente como ingles.

## Casos de uso

- Atencion al cliente automatizada en ingles: con una ventana de 524.288 tokens, el modelo puede mantener historiales de conversacion muy largos o inyectar bases de conocimiento completas sin trocear, lo que reduce perdidas de contexto en soporte multi-turno.
- Agentes locales con tool calling: la plantilla Jinja cubre formatos de llamada `json`, `xml` y `xml_typed`, de modo que el modelo puede integrarse en bucles de agente sobre llama.cpp u Ollama invocando funciones definidas por esquema.
- Asistentes de codigo en estaciones de trabajo sin GPU de datacenter: las variantes Q4_K_M y Q5_K_M de un modelo de 9B caben en GPU de consumo, permitiendo autocompletado y refactorizacion asistida sin enviar codigo a la nube.
- Analisis de documentos legales o tecnicos largos: el contexto de 512K permite resumir, extraer clausulas o responder preguntas sobre contratos y manuales extensos en una sola pasada, con el limite de trabajar solo en ingles.
- Resolucion de problemas matematicos paso a paso: el ajuste de calibracion incluye `openai/gsm8k`, por lo que el modelo es util como tutor o verificador de ejercicios elementales de aritmetica.
- Prototipado academico y evaluacion de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo base, permite medir la degradacion de calidad frente a tamano de archivo en entornos reproducibles con llama.cpp.
- Despliegue en aplicaciones de escritorio (LM Studio, Jan, Open WebUI): el formato GGUF y la disponibilidad de plantilla de chat embebida permiten cargar el modelo directamente en estas herramientas sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador solo documenta el corpus de calibracion (`bartowski_v6`) y sus parametros (`--chunks 40`, `--chunk 512`), sin cifras de MMLU, HumanEval, GSM8K ni comparativas frente al modelo base o a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (9,00B parametros): aproximadamente 10 GB en Q8_0, unos 7,5 GB en Q6_K, unos 6,5 GB en Q5_K_M y unos 5,5 GB en Q4_K_M, sin contar la cache KV; con el contexto maximo de 524.288 tokens la cache KV crecera de forma proporcional y puede dominar el consumo, por lo que conviene reducir `--ctx-size` al caso de uso real.
- GPU recomendadas: A100 40/80 GB o H100 para el contexto completo de 512K; RTX 4090 (24 GB) para Q8_0/Q6_K con contextos moderados; RTX 3090/4080 (16-24 GB) para Q5_K_M y Q4_K_M.
- GPU de consumo: las variantes Q4_K_M y Q5_K_M cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) siempre que se limite el contexto; en 8 GB conviene Q4_K_M con contexto por debajo de 16K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la propia model card. No se documenta soporte en vLLM ni TGI para esta cuantizacion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-7B-GGUF (ggufvault, cuantizado) | 9,00B densos | 524.288 tokens | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (Q8_0, Q6_K, Q5_K_M, Q4_K_M); iQuants en repositorio aparte |
| IFM/K2-Horizon-7B (modelo base) | 9,00B densos | 524.288 tokens | Sin benchmarks publicados | Apache 2.0 | Pesos originales en Hugging Face |
| K2-Horizon-7B-i1-GGUF (ggufvault) | 9,00B densos | 524.288 tokens | Sin benchmarks publicados | Apache 2.0 | Variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos densos de ~7-9B en GGUF | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan comparar capacidades frente a alternativas; la unica diferenciacion verificable es el contexto de 524.288 tokens y la licencia Apache 2.0.

## Limitaciones y advertencias

- Idiomas: el modelo esta etiquetado exclusivamente como ingles; no hay evidencia de calidad en castellano u otros idiomas.
- Alucinacion: al no haber benchmarks publicados ni datos de alineacion (RLHF/DPO) en la documentacion disponible, no puede acotarse el riesgo de alucinacion; conviene evaluarlo internamente antes de uso en produccion.
- Sesgos: no se documenta analisis de sesgos en la informacion proporcionada.
- Penalizacion por cuantizacion: los archivos Q4_K_M y Q5_K_M introducen perdida de precision no medida; para tareas sensibles a exactitud (matematicas o codigo) deberia validarse la variante Q8_0 como referencia.
- Contexto: aunque se declara una ventana de 524.288 tokens, no hay evidencia publicada de calidad efectiva a esa longitud (por ejemplo, evaluaciones tipo "needle in a haystack"). El consumo de cache KV a 512K puede hacer inviable el contexto completo en hardware de consumo.
- Codigo personalizado: el repositorio marca `custom_code`, de modo que cargar el modelo original en `transformers` exige `trust_remote_code=True`; no se detalla la implementacion de la arquitectura `k2_horizon`.
- Licencia: Apache 2.0 no impone restricciones de uso comercial, pero el titular del modelo base debe conservarse en los avisos; verificar el repositorio original por si existen terminos adicionales no recogidos en esta ficha.
- Cuantizador: los archivos los publica un tercero (ggufvault) y no el autor original (IFM); aunque la calibracion se documenta, no se aportan metricas que confirmen equivalencia con el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de preentrenamiento declarado: IFM/K2-Horizon-Pretrain-Data (referenciado en los metadatos del repositorio)
- Dataset de midtraining declarado: IFM/K2-Horizon-Midtrain-Data (referenciado en los metadatos del repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
