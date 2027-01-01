# ggufvault/granite-4.1-3b-base-GGUF

## Resumen

`ggufvault/granite-4.1-3b-base-GGUF` es la version cuantizada en formato GGUF del modelo base `ibm-granite/granite-4.1-3b-base`, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.400 millones de parametros (3,402.836.480 segun los metadatos del Hub) orientado a generacion de texto, derivado de la familia Granite 4.1 de IBM y redistribuido bajo licencia Apache 2.0.

El repositorio ofrece conversiones estaticas K-Quant generadas con llama.cpp en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La ventana de contexto declarada es de 131.072 tokens (128K), lo que permite procesar documentos extensos en hardware de consumo con las cuantizaciones mas agresivas.

Su relevancia practica radica en combinar un tamano de 3,4B (manejable en GPU de consumo) con una ventana de 128K y licencia permisiva, lo que lo convierte en una opcion atractiva para inferencia on-premise, prototipado rapido y pipelines de generacion de texto sin dependencia de API externas. Conviene senalar que el modelo base subyacente es una variante *base* (sin instrucciones), por lo que su comportamiento esperado es de continuacion de texto, no de asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 3.402.836.480 (~3,40B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

Tamano del repositorio: 11,2 GB. Tamano de cada fichero GGUF: Q8_0 (3,62 GB), Q6_K (2,87 GB), Q5_K_M (2,52 GB), Q4_K_M (2,18 GB). Descargas acumuladas: 886; likes: 2 (datos en la fecha de consulta).

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es `GraniteForCausalLM`, es decir, un transformer decoder-only propio de la familia Granite. El repositorio no aporta detalles especificos sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (MHA/GQA) ni tecnica de posicionamiento; estos datos pertenecen a la model card del modelo base `ibm-granite/granite-4.1-3b-base`, que no se incluye en la informacion disponible.

En cuanto al proceso de cuantizacion, el repositorio indica que las conversiones K-Quant se generaron mediante llama.cpp con el corpus de calibracion `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composicion del dataset de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de estratificar conversacion multi-turno, tool calling, razonamiento matematico estilo chain-of-thought y fragmentos de codigo. No se dispone de informacion sobre uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre el volumen de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (el modelo base no es de instrucciones).
- Base para fine-tuning en tareas de lenguaje: razonamiento, codigo y matematicas, segun la composicion del corpus de calibracion.
- Ventana de contexto larga de 128K tokens apta para documentos extensos y tareas de retrieval con contexto ensanchado.
- Ejecucion local con llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI; compatibilidad declarada con `endpoints_compatible`.
- Soporte de Flash Attention y offload total de capas en GPU (`-ngl`,`-fa auto`) en los runtime compatibles.
- Tool calling / function calling: no confirmado en la informacion disponible (la model card menciona "Tool" en el corpus de calibracion, no como capacidad del modelo).
- Capacidades de thinking mode, vision o audio: no disponibles.
- Idiomas soportados: no disponible; la etiqueta `language` aparece en los tags, pero sin listado.

## Casos de uso

- Generacion de texto local en estaciones de trabajo sin GPU dedicada: con Q4_K_M (2,18 GB) o Q5_K_M (2,52 GB) el modelo cabe en CPU con RAM moderada, adecuado para prototipado y pruebas de prompting sin coste de API.
- Fine-tuning ligero sobre tareas de dominio: al ser un modelo base bajo Apache 2.0, puede servir como punto de partida para adaptar a dominios especificos (legal, tecnico, salud) mediante LoRA o SFT, con la ventaja de que el checkpoint cuantizado permite generar datos sinteticos en local.
- Procesamiento de documentos largos: la ventana de 128K permite resumir, extraer informacion o anotar contratos, informes o transcripciones extensas dentro de un flujo on-premise con llama.cpp u Ollama.
- Generacion asistida de codigo y continuacion de contexto tecnico: aprovechando su entrenamiento en corpus con codigo (python_code_instructions, OpenHermes), puede usarse para autocompletado o tareas de transformacion de codigo en pipelines internos.
- Razonamiento matematico en entornos educativos o de investigacion: el modelo base con calibracion en gsm8k puede utilizarse para generar soluciones razonadas paso a paso y servir como baseline en experimentos de comparacion.
- Despliegue en entornos air-gapped: al distribuirse como GGUF y bajo licencia permisiva, se puede ejecutar en maquinas aisladas (Ollama + llama-server) sin conexion externa, criterio habitual en administraciones y entornos regulados.
- Experimentacion con cuantizacion y evaluacion de calidad: la disponibilidad de cuatro niveles (Q8_0 a Q4_K_M) y de una variante separada con iQuants (`i1-GGUF`) permite estudiar la degradacion de precision y medir el equilibrio tamano-calidad en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones numericas frente a otros modelos. Solo se indica de forma cualitativa la retencion esperada por cuantizacion (Q8_0 "practicamente indistinguible de BF16", Q6_K "near-perfect reasoning & coding retention", etc.), extremo que no equivale a una medicion publicada.

## Requisitos de hardware

- VRAM/RAM minima estimada segun el propio repositorio: Q8_0 ~4,4 GB; Q6_K ~3,5 GB; Q5_K_M ~3,1 GB; Q4_K_M ~2,8 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por tamano del modelo caben en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 16-24 GB, A10G 24 GB, L4 24 GB o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 4-6 GB de VRAM libre (con Q4_K_M o Q5_K_M) permitiendo offload total.
- Opciones de despliegue: llama.cpp (CLI y `llama-server` con API OpenAI), Ollama (`ollama run hf.co/ggufvault/granite-4.1-3b-base-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp, Open WebUI, llama-swap.
- Latencia y throughput: no disponibles; dependen del hardware y del nivel de cuantizacion. La model card sugiere `-ngl 99 -fa auto` y ventanas de hasta 32K en sus ejemplos de servidor.
- Consumo de RAM adicional para contexto KV: relevante cuando se activan ventanas de 128K completas; la model card recomienda 16K-32K en los ejemplos de servidor para equilibrio memoria/rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-3b-base-GGUF (este) | 3,40B | 128K | Apache 2.0 | GGUF K-Quants | Variante *base*, cuantizada por tercero, 4 niveles disponibles |
| ibm-granite/granite-4.1-3b-base | 3,40B | 128K | Apache 2.0 | safetensors | Modelo original de referencia; sin cuantizar |
| ggufvault/granite-4.1-3b-base-i1-GGUF | 3,40B | 128K | Apache 2.0 | GGUF iQuants (IQ4_NL, IQ4_XS, IQ3_M...) | Misma base, cuantizaciones ponderadas con iMatrix |
| No disponible | — | — | — | — | No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada |

No se dispone de benchmarks publicados que permitan comparar el rendimiento cuantitativo de este modelo frente a alternativas de 3B-4B (como Llama 3.2 3B, Phi-3.5-mini o Qwen2.5 3B) dentro de la informacion suministrada.

## Limitaciones y advertencias

- Es una variante *base* del modelo original, sin fine-tuning de instrucciones: no se debe esperar comportamiento de asistente conversacional ni cumplimiento fiable de instrucciones directas.
- Riesgo de alucinacion alto, como en cualquier modelo de 3B sin alineacion; en tareas factuales o de codigo de produccion se requiere validacion humana o post-procesado.
- Sesgos conocidos: no disponibles en la informacion; se heredan los del modelo base `ibm-granite/granite-4.1-3b-base`, cuya model card no se incluye.
- Idiomas soportados: no disponibles. No asumir multilingue sin verificacion previa.
- Contexto: la ventana de 128K puede degradar el rendimiento efectivo y disparar el uso de memoria KV; los ejemplos del repositorio usan 16K-32K como valores practicos.
- Cuantizacion de terceros: la conversion y calibracion las realiza ggufvault, no IBM; la calidad puede diferir de la del modelo original y de otras conversiones.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y conservacion de avisos, sin restricciones adicionales declaradas.
- Advertencia practica: las etiquetas de chat (system, user, assistant) o el formato de prompt no se documentan en este repositorio; si se usa el modelo en un pipeline conversacional, debe consultarse el modelo base para el prompt template correcto.
- La model card aparece truncada en la informacion suministrada (seccion "One-Click Configs" incompleta), lo que puede afectar la reproducibilidad de las configuraciones recomendadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Repositorio con iQuants: https://huggingface.co/ggufvault/granite-4.1-3b-base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M (recomendado): https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF/resolve/main/granite-4.1-3b-base-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/granite-4.1-3b-base-GGUF/resolve/main/granite-4.1-3b-base-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/bartowski
- OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Python Code Instructions 18k Alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
