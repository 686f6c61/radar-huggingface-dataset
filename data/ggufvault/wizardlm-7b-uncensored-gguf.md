# ggufvault/WizardLM-7B-Uncensored-GGUF

## Resumen

WizardLM-7B-Uncensored-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, publicada por el usuario ggufvault en Hugging Face. Se trata de una conversion estática mediante K-Quants de llama.cpp, pensada para ejecutar un modelo de lenguaje de 7.000 millones de parametros en hardware local con Ollama, llama.cpp, LM Studio, Jan o KoboldCpp. El modelo base es un ajuste fino "uncensored" derivado de la familia WizardLM, orientado a instrucciones abiertas sin las restricciones de rechazo tipicas de los modelos alineados.

La relevancia de esta ficha radica en que permite desplegar un LLM de 7B en una GPU de consumo o incluso en CPU, con archivos que van de 4,18 GB (Q4_K_M) a 7,16 GB (Q8_0). Sin embargo, el contexto maximo es de solo 2.048 tokens, lo que lo limita a tareas de ventana corta, y la licencia es "other" sin condiciones detalladas en la informacion disponible. El repositorio tiene 1.652 descargas y 0 likes, y su ultima actualizacion fue el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~6,74 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos de llama.cpp); variantes iMatrix iQuant disponibles en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (tambien etiquetado como pytorch/transformers en metadatos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM: un transformer decoder-only con atencion causal estandar, propio de la familia LLaMA-1 de 7B. Los pesos fueron cuantizados desde QuixiAI/WizardLM-7B-Uncensored a traves de llama.cpp con el metodo de K-Quants estaticos, generando cuatro niveles de precision (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El repo ocupa 21,8 GB en total.

El autor indica que la calibracion se realizo con el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). El modelo base se asocia al dataset ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered, lo que sugiere un ajuste fino de instrucciones sin filtrado. No se dispone de informacion sobre numero total de tokens de entrenamiento, uso de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no declarados).
- Razonamiento y seguimiento de instrucciones multietapa heredado de WizardLM.
- Generacion de codigo y resolucion de problemas matematicos basicos, reforzada por la mezcla de calibracion (GSM8K y Python code instructions).
- Conversacion multi-turno dentro de una ventana de 2K tokens.
- Comportamiento "uncensored": menor tasa de rechazos en prompts sensibles, sin garantias de seguridad.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Compatible con endpoints estilo OpenAI mediante llama-server y Ollama.

## Casos de uso

- Asistente de escritura creativa sin filtros: el modelo puede generar narrativa, dialogos y escenas con tematicas adultas o controvertidas gracias a su ajuste "uncensored", adecuado para autores que necesitan borradores sin rechazos.
- Prototipado de chatbots locales en una sola GPU de consumo: con Q4_K_M (4,18 GB) cabe en RTX 3060/4060 y permite iterar rapidamente en diseno de prompts.
- Generacion de codigo en scripts de desarrollo: la calibracion incluye instrucciones de Python, y el modelo puede integrarse en editores via llama.cpp u Ollama para autocompletado y explicaciones.
- Resolucion de problemas matematicos de nivel escolar: la inclusion de GSM8K en la calibracion favorece el razonamiento aritmetico de pocos pasos dentro de 2K tokens.
- Experimentacion academica con modelos "uncensored": investigadores que estudian alineacion, sesgos o comportamiento de modelos sin filtro pueden ejecutarlo offline sin dependencias de API.
- Despliegue en entornos sin internet o con requisitos de privacidad: al ser GGUF local, los datos no salen del equipo, util para prototipos internos o pruebas de concepto.
- Generacion de datos sinteticos en lotes: el modelo puede producir textos de entrenamiento o evaluacion en pipelines automatizados con llama-server expuesto como API OpenAI-compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas; solo referencia los corpus de calibracion y el tamaño de los archivos.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion (segun el autor): Q8_0 ~8,8 GB, Q6_K ~6,8 GB, Q5_K_M ~6,0 GB, Q4_K_M ~5,1 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q8_0 con holgura; RTX 3070/4060 Ti (8-16 GB) para Q5_K_M o Q6_K; RTX 3060/4060 (8-12 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, todas las cuantizaciones caben en GPUs de 8 GB o mas; Q4_K_M puede ejecutarse incluso en CPU con RAM suficiente (~5-6 GB).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda activar offload completo (-ngl 99) y Flash Attention cuando el hardware lo soporte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-GGUF (este) | 6,74 B | 2.048 | sin benchmarks publicados | other | GGUF en HF (1.652 descargas) |
| QuixiAI/WizardLM-7B-Uncensored (base) | 7 B | no disponible | no disponible | other | pesos completos en HF |
| WizardLM-7B original (Microsoft) | 7 B | 2.048 | no disponible en esta ficha | no disponible | HF |
| Otras cuantizaciones GGUF de 7B "uncensored" | ~7 B | variable | no disponible | variable | HF |

La comparativa se limita a los datos disponibles; no se dispone de metricas cuantitativas para confrontar el rendimiento del modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (2.048 tokens): inadecuado para documentos largos, RAG extenso o conversaciones prolongadas sin truncado.
- Al ser "uncensored", puede producir contenido ofensivo, ilegal o peligroso; no debe exponerse a usuarios sin moderacion adicional.
- Riesgo de alucinacion propio de un modelo de 7B sin benchmarks verificables; el repo no aporta evaluaciones independientes.
- Licencia "other" sin terminos visibles: es necesario revisar el repo del modelo base QuixiAI/WizardLM-7B-Uncensored antes de uso comercial.
- Idiomas soportados no declarados; el dataset de instrucciones y la calibracion son predominantemente en ingles.
- No se documenta soporte de tool calling ni modo de razonamiento dedicado; no asumir capacidades agenticas.
- La cuantizacion de calibracion usa datos de chat, codigo y matematicas, pero no garantiza calidad uniforme en otros dominios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Variantes iMatrix iQuant: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de instrucciones: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF/resolve/main/WizardLM-7B-Uncensored-Q4_K_M.gguf
