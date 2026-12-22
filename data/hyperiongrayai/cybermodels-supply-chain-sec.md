# HyperionGrayAI/cybermodels-supply-chain-sec

## Resumen

HyperionGrayAI/cybermodels-supply-chain-sec (v0.4) es un adaptador LoRA de tipo PEFT orientado a seguridad defensiva, especializado en seguridad de la cadena de suministro de software (SBOM, SLSA y endurecimiento de CI/CD). Lo desarrolla HyperionGrayAI sobre el modelo base `Qwen/Qwen3-Coder-Next` y se publica bajo licencia Apache 2.0. El adaptador se entrenó con una técnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", con una adaptación dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación.

El modelo se distribuye como adaptador PEFT (`adapter_model.safetensors` y `adapter_config.json`) junto con un índice de referencia SQLite FTS5 offline, un fichero de puntuaciones de evaluación y metadatos de procedencia. El repositorio ocupa 0.0 GB y el modelo base no se incluye. La ficha se centra en el comportamiento del adaptador sobre el modelo base; no se dispone de datos de arquitectura ni de tamaño del modelo base en la información proporcionada.

Su relevancia radica en el enfoque de evaluación: el autor publica resultados held-out con y sin recuperación FTS5, lo que permite valorar el efecto real del adaptador frente al modelo base en tareas de conocimiento técnico de seguridad defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `Qwen/Qwen3-Coder-Next`; rango 8 con adaptación dispersa de `lm_head` |
| Parametros totales | No disponible (solo se publica el adaptador LoRA, no los pesos del modelo base) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se indican cuantizaciones del base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptación dispersa sobre la cabeza `lm_head`, entrenado mediante una variante de MeZO (optimización zeroth-order) que el autor describe como "GPUless native averaged MeZO + pTPU VNNI". No se proporcionan detalles sobre el número de pasos, el tamaño del dataset de entrenamiento, la composición de los datos ni si se aplicó RLHF o DPO. El autor indica que el entrenamiento se realizó sin fuga de pasajes entre las particiones de entrenamiento y de evaluación.

El alcance temático es estrictamente defensivo: procedencia SLSA, firma sin clave con Sigstore/Cosign, SBOM en formato CycloneDX/SPDX, mitigación de dependency confusion y endurecimiento de runners de CI. El repositorio incluye un índice SQLite FTS5 offline (`references.sqlite`) que actúa como base de recuperación para el modo RAG evaluado.

## Capacidades

- Generación de texto en inglés sobre conocimiento técnico de seguridad defensiva y cadena de suministro de software.
- Respuesta a preguntas sobre SLSA, Sigstore/Cosign, SBOM (CycloneDX y SPDX), dependency confusion y endurecimiento de CI/CD.
- Modo de recuperación aumentada (RAG) con índice FTS5 local, evaluado por el autor en la condición `test-rag`.
- Integración como adaptador PEFT sobre `Qwen/Qwen3-Coder-Next` (requiere cargar el modelo base y el adaptador).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Auditoría de pipelines de CI/CD: el adaptador puede responder consultas sobre configuración de runners endurecidos y buenas prácticas de SLSA, apoyándose en el índice FTS5 para citar referencias concretas.
- Revisión de procedencia de artefactos: ayuda a interpretar atestaciones SLSA y a verificar firmas con Sigstore/Cosign en flujos de release.
- Generación y validación de SBOM: asiste en la creación de ficheros CycloneDX o SPDX y en la detección de componentes sin trazabilidad.
- Mitigación de dependency confusion: sugiere controles de resolución de paquetes y políticas de registro para entornos de desarrollo.
- Formación técnica interna: sirve como asistente de consulta para equipos de plataforma que necesitan respuestas rápidas sobre seguridad de la cadena de suministro.
- Base para un asistente RAG corporativo: el índice SQLite FTS5 incluido puede desplegarse offline junto al adaptador para responder con recuperación local sin dependencias externas.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (sin fuga de pasajes entre entrenamiento y evaluación):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2331 | 41.23% | 40.28% | 3.088 | 3.131 |
| Con recuperacion FTS5 (`test-rag`) | 3073 | 87.76% | 88.71% | 0.622 | 0.586 |

En la condición sin recuperación, el adaptador rinde ligeramente por debajo del modelo base (40.28% frente a 41.23% de Top-1; NLL 3.131 frente a 3.088). Con recuperación FTS5, el adaptador mejora al base (88.71% frente a 87.76% de Top-1; NLL 0.586 frente a 0.622). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base `Qwen/Qwen3-Coder-Next`, cuyos parámetros y cuantizaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga como adaptador PEFT sobre el modelo base (por ejemplo, con la librería `peft` y `transformers`); el autor menciona entrenamiento "GPUless" con pTPU VNNI, pero no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se compara internamente contra su propio modelo base (`Qwen/Qwen3-Coder-Next`) en la tabla de benchmarks anterior; no hay datos de terceros para una comparativa externa.

## Limitaciones y advertencias

- El adaptador solo cubre seguridad defensiva y cadena de suministro de software; fuera de ese dominio su comportamiento no está evaluado.
- En la condición sin recuperación (`test-closed`) el adaptador no supera al modelo base, por lo que su uso aislado sin RAG no aporta mejora medible en los datos publicados.
- Idioma limitado a inglés (`en`); no se documenta soporte multilingüe.
- Riesgo de alucinación no cuantificado; el autor no publica tasas de error factual fuera del conjunto held-out.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base `Qwen/Qwen3-Coder-Next`, cuya licencia debe verificarse por separado.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlo aparte.
- El índice de referencia es SQLite FTS5 local; su cobertura y actualización dependen del autor.
- No se documentan sesgos conocidos ni restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-supply-chain-sec
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Resultado de búsqueda web no relacionado con el modelo (Veda, Gate Learn): https://www.gate.com/learn/articles/veda-the-first-native-yield-layer/4537
