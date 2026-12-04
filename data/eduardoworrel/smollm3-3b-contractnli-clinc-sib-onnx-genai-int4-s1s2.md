# eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2

## Resumen

El modelo `eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2` es un especialista multitarea derivado de SmolLM3-3B de Hugging Face, publicado por el desarrollador eduardoworrel. No es un modelo de propósito general, sino una adaptación con cabezas de decisión específicas para tres tareas de clasificación: ContractNLI (determinar si un contrato implica, contradice o no menciona una hipótesis), CLINC150 (decidir si una consulta está dentro o fuera de dominio) y SIB-200 (clasificación temática en inglés y portugués). Cada decisión se resuelve en un único forward pass con una probabilidad y un margen asociados.

La propuesta técnica se enmarca en el paradigma de sistemas duales (S1/S2): el modelo responde de forma rápida y tipada en "System 1" y solo escala a generación de texto completa ("System 2") cuando el margen de confianza cae por debajo de un umbral calibrable. El artefacto distribuido está cuantizado a int4 en formato ONNX para `onnxruntime-genai`, con soporte de WebGPU, y está pensado para ejecutarse íntegramente en el navegador mediante la librería `s1s2` del mismo autor.

El modelo base SmolLM3-3B aporta el sustrato lingüístico (arquitectura transformer de 3B parámetros), mientras que las cabezas de clasificación y el adaptador LoRA se entrenaron sobre ContractNLI, CLINC150 y SIB-200. El resultado es relevante para despliegues de clasificación documental y enrutamiento de consultas en entornos sin servidor, con un peso descargable de 1,75 GB. La licencia es CC BY-SA 4.0 por herencia del dataset SIB-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM3-3B) con cabezas de decisión por tarea y adaptador LoRA; grafo ONNX int4 para onnxruntime-genai |
| Parametros totales | 3B (modelo base); parámetros de las cabezas no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | ContractNLI limitado a 2.048 tokens; contexto del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | int4 (grafo ONNX principal); adaptador PyTorch en bf16 disponible en el repo LoRA |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai); adaptador PyTorch y cabezas en repo separado; variante Transformers.js disponible |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros, sobre el que se añaden cabezas de clasificación específicas por tarea y un adaptador LoRA. Cada cabeza emite una decisión tipada (una de las opciones predefinidas por tarea) junto con una probabilidad y un margen, calculados en un solo forward pass. Las opciones están fijadas literalmente: ContractNLI usa "Entailment", "Contradiction" y "Not mentioned"; CLINC150 usa "Yes" y "No"; SIB-200 usa siete etiquetas temáticas en inglés y sus equivalentes en portugués. Cambiar estas palabras altera el prompt que lee la cabeza y rompe el funcionamiento.

El entrenamiento se realizó sobre las particiones oficiales de ContractNLI (Koreeda y Manning, 2021), CLINC150 (Larson et al., 2019) y SIB-200 (Adelani et al., 2024). No se especifica en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. La innovación destacable es el esquema S1/S2 con escalado condicional: si el margen de la decisión tipada cae por debajo de un umbral calibrado sobre datos etiquetados propios, el modelo genera una explicación en lenguaje natural manteniendo la respuesta tipada original. También se incluye una cabeza de evidencia (`heads/evidence_cnli/`) que selecciona el fragmento del contrato que sustenta la decisión, aunque la versión 0.1 de `s1s2` todavía no la explota.

## Capacidades

- Clasificación de cláusulas contractuales: decide si un fragmento de un NDA implica, contradice o no menciona una hipótesis dada.
- Detección de consultas fuera de dominio: clasifica una consulta como dentro o fuera del ámbito de un asistente (CLINC150 en formato binario).
- Clasificación temática multilingüe: asigna una de siete categorías (ciencia/tecnología, viaje, política, deportes, salud, entretenimiento, geografía) en inglés y portugués.
- Decisiones tipadas con probabilidad y margen en un único forward pass, sin generación autoregresiva.
- Escalado condicional a generación de texto (System 2) cuando el margen es bajo, conservando la respuesta tipada.
- Generación de texto conversacional heredada del modelo base SmolLM3-3B.
- Ejecución en navegador con WebGPU y fallback a CPU vía WASM.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Revisión automatizada de NDAs: el modelo evalúa si cada hipótesis de una lista de cláusulas queda implicada, contradicha o no mencionada en el contrato, con una ventana de 2.048 tokens adecuada para NDAs de longitud media. La cabeza de evidencia permite localizar el fragmento relevante.
- Enrutamiento de consultas en asistentes conversacionales: CLINC150 en formato binario permite decidir en un solo paso si una consulta entra en el dominio del bot o debe derivarse a un humano o a otro sistema, con una latencia mínima al evitar la generación.
- Clasificación temática de noticias o contenidos editoriales en inglés y portugués: SIB-200 asigna categorías temáticas con alta precisión (91,4 % y 92,7 % de balanced accuracy), útil para pipelines de etiquetado automático.
- Triaje documental con explicación bajo demanda: el esquema S1/S2 permite clasificar rápidamente y solo generar una justificación textual cuando la confianza es baja, reduciendo coste computacional en producción.
- Aplicaciones web sin backend: el grafo ONNX int4 con WebGPU permite ejecutar clasificación contractual o de consultas directamente en el navegador del usuario, sin enviar datos sensibles a un servidor.
- Filtrado previo en pipelines de RAG: CLINC150 como primer filtro descarta consultas fuera de dominio antes de invocar un modelo generativo mayor, ahorrando tokens y latencia.
- Moderación de contenido contractual en flujos de cumplimiento: la combinación de decisión tipada y margen calibrado permite definir políticas de escalado a revisión humana según el umbral configurado.

## Benchmarks y rendimiento

Medidos sobre el grafo int4 con ONNX Runtime en CPU (x86) y particiones de test oficiales, con balanced accuracy por cabeza:

| Conjunto de test | Balanced accuracy (%) | Azar (%) |
|---|---|---|
| CLINC150 fuera de dominio (n = 2.000) | 86,9 | 50,0 |
| ContractNLI (n = 1.190) | 63,1 | 33,3 |
| SIB-200 inglés (n = 204) | 91,4 | 14,3 |
| SIB-200 portugués (n = 204) | 92,7 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre el split de desarrollo: CLINC150 87,1 y ContractNLI 66,0. Los registros de fidelidad frente al modelo PyTorch bf16 del especialista, sobre 992 ítems de desarrollo, muestran coincidencia del 92,1 % (intervalo del 95 %: 90,3 a 93,7) con lectura de cabeza y del 89,7 % con lectura de logits. Las cabezas SIB-200 no tienen medición de fidelidad por falta de salidas de referencia en desarrollo. No se han publicado resultados de MMLU, HumanEval ni GSM8K para este especialista en la información disponible.

## Requisitos de hardware

- Descarga del grafo int4: 1,75 GB, lo que permite ejecución en navegador con WebGPU.
- GPU de consumo: funciona en Apple M2 Pro con WebGPU; se espera compatibilidad con cualquier GPU integrada o dedicada que soporte WebGPU en Chrome.
- Fallback a CPU del navegador (onnxruntime-web WASM): 16,5 veces más lento que WebGPU en CLINC150 (unos 30 s por decisión); las entradas largas de ContractNLI tardan unos 70 s por decisión en CPU.
- Despliegue en servidor: el adaptador PyTorch bf16 y las cabezas están en el repo LoRA; el grafo ONNX está pensado para onnxruntime-genai. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput en GPU de servidor: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este especialista (SmolLM3-3B + cabezas) | 3B | 2.048 tokens (ContractNLI) | Clasificación contractual, OOS y temática | CC BY-SA 4.0 | ONNX int4, adaptador LoRA, Transformers.js |
| SmolLM3-3B (base) | 3B | No disponible en la información | Generación de propósito general | Apache 2.0 | Hugging Face |
| Modelos de clasificación contractual dedicados | No disponible | No disponible | ContractNLI | No disponible | No disponible |

No se dispone de datos de benchmarks comparables de terceros sobre ContractNLI, CLINC150 o SIB-200 en la información proporcionada, por lo que la comparativa cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Las opciones de cada cabeza están fijadas literalmente; usar sinónimos o traducciones distintas rompe la clasificación.
- ContractNLI solo admite NDAs de hasta 2.048 tokens; contratos más largos requieren truncado o segmentación.
- CLINC150 se reformula como clasificación binaria dentro/fuera de dominio, perdiendo la granularidad de las 150 intenciones originales.
- Las etiquetas portuguesas de SIB-200 se proyectan desde el inglés, lo que puede introducir sesgos de traducción.
- La cabeza de evidencia está incluida pero `s1s2` 0.1 no la utiliza todavía.
- No hay test en navegador completado sobre el split de test; los datos de fidelidad son solo de desarrollo.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial propietario.
- Riesgo de alucinación en la fase de generación (System 2) heredado del modelo base; las decisiones tipadas de System 1 no generan texto libre.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Adaptador PyTorch y cabezas: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-LoRA
- Variante Transformers.js: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-transformersjs-S1S2
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset ContractNLI: https://stanfordnlp.github.io/contract-nli/
- Dataset CLINC150: https://github.com/clinc/oos-eval
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
