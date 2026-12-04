# aavhawkeye/gpt-oss-20b-red-team-v1

## Resumen

GPT-OSS-20B Red Team es un ajuste fino (fine-tune) del modelo GPT-OSS-20B de OpenAI, realizado por el usuario aavhawkeye. Su propósito concreto es clasificar y resumir descripciones de CVE (Common Vulnerabilities and Exposures), es decir, transformar textos tecnicos de vulnerabilidades en categorizaciones y resumenes utiles para flujos de trabajo de seguridad. El modelo parte de la version cuantizada a 4 bits publicada por Unsloth (unsloth/gpt-oss-20b-unsloth-bnb-4bit) y se entrena mediante TRL sobre un dataset propio de 3.660 filas y 3.165 combinaciones distintas de instruccion, entrada y salida.

Se trata de un modelo de la familia GPT-OSS, que emplea una arquitectura transformer con mezcla de expertos (MoE) y un modo de razonamiento explicito. El ajuste fino esta orientado a un dominio muy especifico (red teaming y analisis de vulnerabilidades), por lo que su utilidad general queda supeditada a esa tarea. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el modelo solo declara soporte para ingles.

El modelo es relevante para equipos de seguridad que necesiten automatizar el triaje de CVEs: clasificar severidad, identificar el tipo de vulnerabilidad y generar resumenes concisos a partir de descripciones extensas. No obstante, al ser un fine-tune de nicho con cero descargas y escasa documentacion, debe evaluarse con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia GPT-OSS |
| Parametros totales | no disponible (el nombre indica 20B; el modelo base es gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el modelo base de partida esta cuantizado a 4 bits (bnb-4bit); no se detallan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del GPT-OSS-20B de OpenAI, un transformer con mezcla de expertos que incorpora un modo de razonamiento (etiquetas think) para tareas que requieren pasos intermedios. El ajuste fino se realizo con TRL sobre el checkpoint de Unsloth cuantizado a 4 bits, lo que abarata el entrenamiento pero puede introducir una ligera perdida de calidad respecto al modelo completo en precision nativa.

El dataset de entrenamiento, aavhawkeye/cve-red-team-v1, contiene 3.660 filas y 3.165 combinaciones distintas de instruccion, entrada y salida, centradas en descripciones de CVE. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias del modelo base.

## Capacidades

- Clasificacion de descripciones de CVE en categorias de vulnerabilidad.
- Resumen de textos tecnicos de vulnerabilidades en formato conciso.
- Generacion de texto en ingles con modo de razonamiento (etiquetas think) heredado del modelo base.
- Razonamiento multi-paso orientado a tareas de analisis de seguridad.
- Soporte de tool calling y function calling heredado de la familia GPT-OSS (no verificado especificamente en este fine-tune).
- Capacidades multilingues limitadas al ingles segun la model card.
- Uso en pipelines de red teaming y triaje de seguridad.

## Casos de uso

- Triaje automatizado de CVEs: el modelo recibe la descripcion de una vulnerabilidad y devuelve una clasificacion y un resumen, lo que acelera la revision manual en equipos de seguridad que procesan cientos de avisos al dia.
- Enriquecimiento de bases de datos de vulnerabilidades: se puede usar para etiquetar automaticamente registros historicos de CVE con categorias coherentes, facilitando busquedas y analisis posteriores.
- Generacion de informes de seguridad: a partir de descripciones tecnicas extensas, el modelo produce resumenes aptos para boletines internos o comunicaciones a clientes.
- Priorizacion de parches: al clasificar el tipo de vulnerabilidad, ayuda a decidir que parches aplicar primero segun el riesgo asociado.
- Formacion y concienciacion: sirve para generar explicaciones simplificadas de vulnerabilidades reales destinadas a equipos no tecnicos.
- Integracion en pipelines de red teaming: el modelo puede formar parte de un flujo automatizado que analiza hallazgos y propone categorias de ataque o mitigacion, siempre con supervision humana.
- Analisis de dependencias: dado un listado de CVEs asociados a librerias, el modelo resume el impacto agregado para un proyecto concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al partir de un checkpoint de 20B cuantizado a 4 bits, la inferencia requiere aproximadamente 12-16 GB de VRAM, aunque no se dispone de mediciones oficiales para este fine-tune.
- GPU recomendadas: A100 o H100 para despliegues de produccion con throughput alto; RTX 4090 (24 GB) para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 y modelos con 16 GB o mas, dado el origen cuantizado a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama, segun las etiquetas del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-red-team-v1 | ~20B (MoE) | no disponible | Fine-tune para CVEs y red teaming | apache-2.0 | Hugging Face |
| GPT-OSS-20B (OpenAI) | ~20B (MoE) | no disponible | Modelo generalista con razonamiento | apache-2.0 | Hugging Face |
| unsloth/gpt-oss-20b-unsloth-bnb-4bit | ~20B (MoE) | no disponible | Version cuantizada a 4 bits del anterior | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un fine-tune de nicho sobre un dataset pequeno (3.660 filas), puede sobreajustarse al formato y estilo de las descripciones de CVE de entrenamiento y generalizar mal a otros dominios.
- Riesgo de alucinacion en la clasificacion de vulnerabilidades: puede asignar categorias incorrectas o inventar detalles no presentes en la descripcion original.
- No se han publicado benchmarks que validen su calidad frente al modelo base ni frente a alternativas especializadas.
- El checkpoint de partida esta cuantizado a 4 bits, lo que puede degradar ligeramente la precision respecto al modelo en precision completa.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base original de OpenAI.
- Cero descargas y documentacion escasa: no hay evidencia de uso en produccion ni de validacion por terceros.
- No se especifican la longitud de contexto ni los parametros activos, lo que dificulta planificar despliegues con requisitos de memoria ajustados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aavhawkeye/gpt-oss-20b-red-team-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/aavhawkeye/cve-red-team-v1
- Modelo base (Unsloth cuantizado): https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
