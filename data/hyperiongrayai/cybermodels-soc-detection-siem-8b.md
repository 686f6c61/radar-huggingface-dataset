# HyperionGrayAI/cybermodels-soc-detection-siem-8b

## Resumen

HyperionGrayAI/cybermodels-soc-detection-siem-8b es un adaptador LoRA (PEFT) de rango 8 sobre el modelo base Qwen/Qwen3-8B, especializado en ingenieria de deteccion defensiva: reglas Sigma y YARA, telemetria (Sysmon, ETW, auditd, Zeek), correlacion en SIEM y reduccion de fatiga de alertas en centros de operaciones de seguridad (SOC). Lo publica HyperionGrayAI bajo licencia Apache 2.0 y esta orientado exclusivamente a conocimiento tecnico de seguridad defensiva e ingenieria de sistemas, en ingles.

El adaptador se entrena con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. Se distribuye junto a un indice offline SQLite FTS5 de referencia (`references.sqlite`), resultados de evaluacion held-out y un LoRA GGUF v3 nativo para `llama.cpp`.

Su relevancia actual radica en que propone un flujo de trabajo de deteccion asistida por LLM con recuperacion documental (RAG) integrada, evaluada de forma reproducible y con artefactos de procedencia, algo poco habitual en adaptadores de nicho de ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; se incluye LoRA GGUF v3 para `llama.cpp` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, `adapter.gguf` (GGUF v3 LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA de rango 8 aplicado sobre Qwen/Qwen3-8B, con adaptacion dispersa en la capa `lm_head`. El entrenamiento emplea una variante de MeZO (zeroth-order optimization) denominada "GPUless native averaged MeZO" combinada con "pTPU VNNI", segun la model card. El autor declara que no existe fuga de pasajes entre los splits de entrenamiento y evaluacion held-out.

Se acompanan artefactos de trazabilidad: `release.json` con procedencia, `eval/scores.json` con los resultados exactos de evaluacion y un indice SQLite FTS5 (`references.sqlite`) fijado para recuperacion offline. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva.
- Redaccion y ajuste de reglas Sigma y YARA.
- Diseno de pipelines de telemetria: Sysmon, ETW, auditd y Zeek.
- Correlacion de eventos y reglas en SIEM.
- Estrategias de reduccion de fatiga de alertas en SOC.
- Integracion con recuperacion documental mediante el indice FTS5 incluido (patron RAG).
- Razonamiento multi-paso y soporte de function calling heredados del modelo base Qwen3-8B (no verificado especificamente para el adaptador).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Ingenieria de deteccion en SOC: generar y revisar reglas Sigma a partir de descripciones de tecnicas de ataque, apoyandose en el indice FTS5 para citar fuentes internas y reducir alucinaciones.
- Creacion de firmas YARA: redactar reglas de deteccion de malware o artefactos sospechosos con sintaxis correcta y justificacion tecnica.
- Diseno de pipelines de telemetria: proponer configuraciones de Sysmon, auditd o Zeek y explicar que eventos capturar para cada caso de deteccion.
- Correlacion en SIEM: traducir consultas y logicas de correlacion entre plataformas, con recuperacion de documentacion de referencia.
- Reduccion de fatiga de alertas: analizar reglas existentes y proponer umbrales, agrupaciones o supresiones justificadas.
- Asistente interno de documentacion de seguridad: responder consultas tecnicas del equipo con citas extraidas del indice SQLite incluido.
- Formacion de analistas junior: explicar conceptos de deteccion y telemetria con respuestas ancladas en referencias.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2236 | 40,43 % | 40,03 % | 3,527 | 3,511 |
| Con recuperacion FTS5 (`test-rag`) | 2957 | 89,01 % | 89,79 % | 0,812 | 0,769 |

Observacion: en modo cerrado el adaptador no mejora al base en Top-1 (40,03 % frente a 40,43 %), aunque si reduce ligeramente la NLL. La mejora relevante aparece con recuperacion FTS5 (+0,78 puntos de Top-1 y NLL de 0,769 frente a 0,812). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador LoRA es de rango 8 y el repositorio ocupa 0,0 GB, por lo que el requisito real vendra determinado por el modelo base Qwen3-8B.
- GPU recomendadas: no disponibles para el adaptador; para el base Qwen3-8B se requiere hardware capaz de servir un modelo de 8B (el autor no especifica GPU concretas).
- GPU de consumo: no confirmado en la informacion disponible; el entrenamiento se declara "GPUless" mediante MeZO, pero la inferencia depende del modelo base.
- Opciones de despliegue: `llama.cpp` mediante el LoRA GGUF v3 incluido (`adapter.gguf`); PEFT/Transformers cargando `adapter_model.safetensors` sobre Qwen/Qwen3-8B. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-soc-detection-siem-8b | LoRA rango 8 sobre Qwen3-8B | No disponible | Deteccion defensiva, SIEM, Sigma/YARA | Apache 2.0 | Hugging Face (63 descargas) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |
| Otros adaptadores de ciberseguridad de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en evaluacion cerrada (Top-1 40,03 % frente a 40,43 %); su valor depende del uso conjunto con el indice FTS5 de recuperacion.
- Ambito estrictamente defensivo segun el autor; no esta disenado ni validado para usos ofensivos.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion en reglas Sigma/YARA y en referencias tecnicas si se usa sin recuperacion; conviene validar toda regla generada antes de desplegarla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B impone sus propios terminos que deben revisarse.
- Repositorio con 63 descargas y 0 likes: ecosistema de validacion muy limitado; no hay evidencia de uso en produccion.
- Longitud de contexto, cuantizaciones y requisitos de hardware no documentados en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-soc-detection-siem-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
