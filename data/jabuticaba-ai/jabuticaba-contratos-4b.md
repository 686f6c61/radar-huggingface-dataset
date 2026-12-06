# jabuticaba-ai/jabuticaba-contratos-4b

## Resumen

Jabuticaba Contracts 4B es un especialista multitarea construido sobre el modelo base S5-nano de Maritaca AI. Lo desarrolla el usuario jabuticaba-ai y resuelve tres tareas de clasificación y decisión sobre texto: la detección de implicación en contratos de confidencialidad (ContractNLI, con las categorías de implicación, contradicción y no mención), la clasificación de consultas dentro o fuera de dominio (CLINC150, planteada como decisión binaria) y la clasificación temática en inglés y portugués (SIB-200). Cada tarea se resuelve con una cabeza dedicada en un único pase hacia delante, devolviendo una opción tipada junto con una probabilidad y un margen de confianza.

El modelo se distribuye como grafo ONNX cuantizado a int4 para ejecutarse con onnxruntime-genai sobre WebGPU, lo que permite inferencia en el navegador. Su interés actual radica en la combinación de dos ideas: por un lado, la separación entre un "sistema 1" rápido (decisión en un pase, con cabeza de decisión) y un "sistema 2" bajo demanda (generación de texto para explicar o escalar decisiones de bajo margen); por otro, el despliegue de un especialista de clasificación en el cliente sin depender de servidores. El paquete pesa 2,44 GB y solo funciona en WebGPU, ya que las capas GatedDeltaNet del modelo base no tienen kernel para CPU.

La relevancia práctica está en el nicho: análisis de contratos, enrutado de consultas y etiquetado temático multilingüe con un modelo pequeño que cabe en el navegador. No es un modelo de propósito general, sino un conjunto de cabezas especializadas con un contrato de uso estricto (palabras de opción fijas, prompts concretos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GatedDeltaNet (base S5-nano), con cabezas de clasificación por tarea |
| Parametros totales | no disponible (el nombre comercial indica 4B; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 2.048 tokens para ContractNLI; no disponible para el resto de tareas |
| Tipos de cuantizacion | int4 (ONNX) |
| Idiomas soportados | inglés y portugués |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (onnxruntime-genai); adaptador PyTorch y cabezas en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de S5-nano de Maritaca AI, un transformer híbrido que incorpora capas GatedDeltaNet (una variante de atención lineal con estado recurrente). Sobre esa base se añaden cabezas de decisión independientes, una por tarea, entrenadas con un adaptador LoRA publicado por separado (eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-LoRA). Cada cabeza lee el prompt con las palabras de opción exactas con las que fue entrenada y emite una distribución sobre las opciones, de la que se extraen la elección, la probabilidad y el margen.

Los datos de entrenamiento son los conjuntos oficiales de las tres tareas: ContractNLI (Koreeda y Manning, 2021; CC BY 4.0), CLINC150 (Larson et al., 2019; CC BY 3.0) y SIB-200 (Adelani et al., 2024; CC BY-SA 4.0). No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO; el entrenamiento parece ser supervisado sobre las cabezas. La innovación destacable es el esquema de doble sistema: una pasada de decisión (sistema 1) y, solo cuando el margen cae por debajo de un umbral calibrado sobre datos propios, una pasada generativa (sistema 2) que explica o revisa la decisión conservando la respuesta tipada. También se publica una cabeza de evidencia (evidence_cnli) que selecciona el fragmento del contrato que sustenta la decisión, aunque la librería s1s2 0.1 todavía no la explota.

## Capacidades

- Clasificación de implicación en contratos de confidencialidad (ContractNLI): decide si una hipótesis se implica, se contradice o no se menciona en el contrato.
- Detección de consultas fuera de dominio (CLINC150) en formato binario dentro/fuera de alcance.
- Clasificación temática en inglés y portugués (SIB-200) con siete categorías por idioma.
- Decisión tipada en un único pase hacia delante con probabilidad y margen asociados.
- Escalado condicional a generación de texto (sistema 2) cuando el margen es bajo.
- Generación de explicaciones breves de la decisión (hasta 64 tokens nuevos en el ejemplo de la model card).
- Ejecución en navegador mediante WebGPU con la librería s1s2.
- No soporta tool calling ni razonamiento multi-paso general; sus capacidades están acotadas a las tres tareas y a la generación de explicaciones.

## Casos de uso

- Revisión de acuerdos de confidencialidad: dado un NDA de hasta 2.048 tokens y una hipótesis concreta, el modelo devuelve si el contrato la implica, la contradice o no la menciona, con una probabilidad que permite priorizar la revisión humana.
- Enrutado de consultas en atención al cliente: CLINC150 en modo binario permite descartar consultas fuera de alcance antes de enviarlas a un agente o a un modelo mayor, reduciendo coste y latencia.
- Etiquetado temático de contenidos en inglés y portugués: SIB-200 asigna una de siete categorías por idioma, útil para organizar corpus, moderar foros o clasificar titulares.
- Procesamiento en el cliente sin servidor: al ejecutarse en WebGPU, permite clasificar contratos o consultas directamente en el navegador del usuario, lo que evita enviar texto sensible a un backend.
- Triaje con escalado selectivo: usando el umbral de margen calibrado sobre datos propios, solo las decisiones dudosas pasan al sistema 2 generativo, lo que abarata el coste por documento.
- Extracción de evidencia contractual: la cabeza de evidencia (aunque aún no integrada en s1s2 0.1) está pensada para localizar el fragmento del contrato que sustenta cada decisión, útil en herramientas de revisión legal asistida.
- Filtrado previo en pipelines de datos: clasificación rápida de consultas y temas para depurar conjuntos de entrenamiento o enrutar documentos a modelos especializados.

## Benchmarks y rendimiento

Resultados medidos sobre una build ONNX int4 con ONNX Runtime CUDA en una A40, con las particiones de test oficiales y exactitud balanceada por cabeza. No están registrados como este grafo WebGPU exacto.

| Conjunto de test | Exactitud balanceada (%) | Azar (%) |
|---|---|---|
| CLINC150 fuera de alcance, n = 2.000 | 93,7 | 50 |
| ContractNLI, n = 1.190 | 78,1 | 33,3 |
| SIB-200 inglés, n = 204 | 90,7 | 14,3 |
| SIB-200 portugués, n = 204 | 90,8 | 14,3 |

En navegador (Chrome, WebGPU, Apple M2 Pro) sobre la partición de desarrollo: CLINC150 93,1 y ContractNLI 77,1. Los registros de fidelidad comparan 992 ítems de desarrollo (442 de ContractNLI y 550 de CLINC150) frente al modelo PyTorch bf16 del especialista: la decisión coincide en el 97,3 % de los ítems con la lectura de cabeza (intervalo del 95 %: 96,1 a 98,1) y en el 95,3 % con la lectura de logits. Las cabezas SIB-200 no se midieron por falta de salidas de referencia en desarrollo.

## Requisitos de hardware

- Descarga de 2,44 GB para el grafo ONNX int4; el repositorio completo ocupa 2,5 GB.
- Inferencia exclusivamente en WebGPU: no hay kernel de CPU para las capas GatedDeltaNet, por lo que no funciona en entornos sin WebGPU.
- Probado en Chrome con WebGPU sobre Apple M2 Pro; no se especifican requisitos mínimos de GPU de escritorio ni de VRAM.
- Para el adaptador PyTorch y las cabezas (repositorio aparte) se requiere una GPU con soporte CUDA; los benchmarks se midieron en una A40.
- Opciones de despliegue: librería s1s2 en el navegador (paquete @s1s2/web) y onnxruntime-genai; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, el modelo se distingue de clasificadores BERT convencionales por su formato ONNX int4 para WebGPU y por el esquema de doble sistema con escalado generativo; frente a modelos de propósito general de tamaño similar, su alcance es mucho más estrecho (tres tareas con palabras de opción fijas).

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Jabuticaba Contracts 4B | no disponible (nombre indica 4B) | 2.048 (ContractNLI) | CC BY-SA 4.0 | ONNX int4, WebGPU |
| S5-nano (base) | no disponible | no disponible | Apache-2.0 | PyTorch, ONNX |
| Alternativas de clasificación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El grafo int4 de onnxruntime-genai solo funciona en WebGPU; no hay kernel de CPU para las capas GatedDeltaNet.
- ContractNLI solo admite NDA de hasta 2.048 tokens.
- CLINC150 está planteado como decisión binaria dentro/fuera de alcance, no como clasificación de intenciones.
- Las etiquetas portuguesas de SIB-200 se proyectan desde el inglés, lo que puede introducir sesgos de traducción.
- Las cabezas solo funcionan con las palabras de opción exactas del entrenamiento; cualquier otra palabra cambia el prompt y rompe la decisión.
- La cabeza de evidencia se incluye en heads/evidence_cnli/ pero s1s2 0.1 no la utiliza todavía.
- No se han medido las cabezas SIB-200 en fidelidad por falta de salidas de referencia en desarrollo.
- No hay resultados de benchmarks publicados para este grafo WebGPU exacto; los datos de la tabla proceden de una build CUDA distinta.
- Licencia CC BY-SA 4.0 con cláusula ShareAlike: obliga a compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la distribución.
- Riesgo de alucinación en la fase generativa (sistema 2) cuando explica decisiones; la respuesta tipada se conserva, pero el texto explicativo debe revisarse.
- El modelo no es de propósito general: no soporta tool calling, agentes ni razonamiento multi-paso fuera de las tareas entrenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-contratos-4b
- Publicación alternativa: https://huggingface.co/eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Adaptador PyTorch y cabezas: https://huggingface.co/eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-LoRA
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Pointer head y receta de entrenamiento (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
