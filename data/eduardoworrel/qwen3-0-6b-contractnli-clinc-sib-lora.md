# eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LoRA

## Resumen

Qwen3-0.6B-ContractNLI-CLINC-SIB-LoRA es un adaptador LoRA multi-tarea desarrollado por el usuario eduardoworrel sobre el modelo base Qwen/Qwen3-0.6B de Alibaba Cloud. El adaptador convierte un modelo de lenguaje generativo pequeno en un clasificador especializado mediante cabezas de puntero (pointer heads) que deciden en un unico paso hacia delante la etiqueta de tres tareas concretas: la relacion entre una hipotesis y un contrato de confidencialidad (ContractNLI), la deteccion de consultas fuera de dominio en un asistente conversacional (CLINC150) y la clasificacion tematica de noticias en ingles y portugues (SIB-200).

El modelo resuelve un problema de eficiencia: en lugar de invocar un LLM grande para decisiones de clasificacion acotadas, utiliza un modelo de 0,6 mil millones de parametros con cabezas entrenadas que emiten una probabilidad y un margen por decision. Esto lo hace adecuado para entornos con recursos limitados, incluidos navegadores mediante la variante ONNX int4 publicada en paralelo.

La relevancia actual radica en su enfoque de "System 1 / System 2": decisiones rapidas tipadas con umbral de margen que permiten escalar a razonamiento mas costoso solo cuando la confianza es baja. El adaptador esta publicado bajo licencia CC BY-SA 4.0 y solo soporta ingles y portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA y cabezas de puntero por tarea |
| Parametros totales | 0,6 mil millones (modelo base) mas adaptador LoRA y cabezas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens para ContractNLI; no especificado para el resto |
| Tipos de cuantizacion | bf16 en este repo; variante ONNX int4 en repo hermano |
| Idiomas soportados | ingles, portugues |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (LoRA via PEFT) y safetensors para cabezas |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-0.6B, un transformer decoder-only. Cada tarea dispone de una cabeza de puntero independiente (cnli, clinc, sib_en, sib_pt) que calcula la probabilidad de cada opcion mediante un producto escalar entre la representacion del token de decision y la representacion del final de cada opcion, normalizado con softmax y dividido por 16. Las opciones estan fijadas literalmente en el prompt (por ejemplo "Entailment", "Contradiction", "Not mentioned" para ContractNLI) y cualquier variacion cambia la entrada que lee la cabeza.

El entrenamiento se realizo durante una sola epoca con semilla 1 en precision bf16 sobre los splits oficiales de ContractNLI, CLINC150 y SIB-200. La receta de cabezas de puntero proviene del proyecto Kev, y la idea de separacion System 1 / System 2 con umbral de margen procede de CT0 (Alias Robotics) y del paper Browser Immune System (arXiv 2611.15302). No se documentan tecnicas de RLHF ni DPO.

## Capacidades

- Clasificacion de relacion contractual: determina si una hipotesis se sigue (Entailment), contradice (Contradiction) o no aparece (Not mentioned) en un NDA de hasta 2.048 tokens.
- Deteccion de consultas fuera de alcance: clasificacion binaria si/no para CLINC150, util para decidir si derivar una consulta a un humano o a otro sistema.
- Clasificacion tematica multilingue: siete categorias (ciencia/tecnologia, viaje, politica, deportes, salud, entretenimiento, geografia) en ingles y portugues.
- Decision tipada con probabilidad y margen en un unico paso hacia delante.
- Soporte de umbral de margen para escalar a razonamiento de System 2 cuando la confianza es baja.
- Despliegue en navegador mediante la variante ONNX int4 con WebGPU a traves de la libreria s1s2.
- No soporta generacion de texto libre, tool calling ni agentes multi-paso; es un clasificador especializado.

## Casos de uso

- Triaje de contratos de confidencialidad: procesar NDAs y verificar si clausulas candidatas aparecen, se contradicen o no se mencionan, con un modelo de 0,6 B ejecutable en CPU o GPU modesta.
- Filtrado previo en asistentes conversacionales: usar la cabeza CLINC150 para decidir si una consulta esta dentro de dominio antes de invocar un LLM mayor, reduciendo coste y latencia.
- Enrutamiento de noticias por tematica: clasificar articulos en ingles o portugues en las siete categorias SIB-200 para alimentar sistemas de recomendacion o agregadores.
- Moderacion y derivacion en atencion al cliente: detectar consultas fuera de alcance y escalar a un agente humano cuando el margen de decision es bajo.
- Inferencia en el navegador: desplegar la variante ONNX int4 para clasificacion local sin enviar datos a un servidor, util en aplicaciones de privacidad sensible.
- Etiquetado asistido de datos: preanotar grandes volumenes de contratos o consultas con probabilidad y margen para revision humana posterior.
- Control de calidad en pipelines documentales: verificar de forma automatizada que las clausulas esperadas estan presentes en un lote de NDAs antes de su firma.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre splits de test oficiales, precision balanceada con bf16, una epoca y semilla 1.

| Conjunto de test | Precision balanceada (%) | Azar (%) | n |
|---|---|---|---|
| CLINC150 fuera de alcance | 81,2 | 50 | 2.000 |
| ContractNLI | 53,6 | 33,3 | 1.190 |
| SIB-200 ingles | 86,6 | 14,3 | 204 |
| SIB-200 portugues | 83,1 | 14,3 | 204 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 1,2-1,5 GB para el modelo base de 0,6 B mas el adaptador y las cabezas; inferior a 1 GB en la variante ONNX int4.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer y en iGPU mediante la variante int4 con WebGPU.
- Opciones de despliegue: transformers con PEFT, ONNX Runtime con WebGPU a traves de la libreria s1s2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-ContractNLI-CLINC-SIB-LoRA | 0,6 B | 2.048 (ContractNLI) | Clasificacion multi-tarea | CC BY-SA 4.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| alias3-web (Alias Robotics) | no disponible | no disponible | Clasificacion web | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- ContractNLI solo cubre NDAs de hasta 2.048 tokens; documentos mas largos quedan fuera del alcance entrenado.
- CLINC150 se plantea como clasificacion binaria dentro/fuera de alcance, no como clasificacion de intenciones completa.
- Las etiquetas de SIB-200 en portugues se proyectan desde el ingles, lo que puede introducir sesgos de traduccion.
- Entrenamiento con una sola semilla y evaluacion unicamente en los splits oficiales; no se midieron otros dominios.
- Las cabezas solo funcionan con las palabras de opcion exactas del entrenamiento; cualquier reformulacion del prompt invalida la decision.
- Riesgo de alucinacion no aplica a la generacion, pero si de calibracion: el margen debe usarse como umbral para derivar a revision humana.
- Licencia CC BY-SA 4.0 con clausula ShareAlike: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial cerrado.
- Solo soporta ingles y portugues; no hay soporte de castellano.
- No es un modelo generativo ni de agentes; no debe usarse para tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-LoRA
- Variante ONNX int4: https://huggingface.co/eduardoworrel/Qwen3-0.6B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Receta de cabezas de puntero (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
