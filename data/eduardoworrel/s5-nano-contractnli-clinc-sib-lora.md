# eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-LoRA

## Resumen

S5-nano ContractNLI + CLINC150 + SIB-200 specialist es un adaptador LoRA multi-tarea construido sobre el modelo base maritaca-ai/S5-nano, desarrollado por el usuario eduardoworrel. El adaptador anade cabezas de tipo pointer (una por tarea) que permiten resolver tres tareas de clasificacion en un unico forward pass: la deteccion de implicacion en contratos de confidencialidad (ContractNLI), la clasificacion de consultas dentro o fuera de dominio (CLINC150) y la clasificacion tematica de noticias (SIB-200) en ingles y portugues.

La propuesta tecnica es un patron "System 1 / System 2": cada cabeza produce una decision tipada con una probabilidad y un margen de confianza, de modo que el sistema puede responder de forma instantanea cuando el margen es alto y derivar a un razonamiento mas costoso cuando es bajo. Esto lo hace adecuado para entornos con requisitos de latencia estrictos, como la inferencia en navegador mediante ONNX int4 y WebGPU.

El modelo es relevante por su enfoque de bajo coste computacional: en lugar de generar texto libre, cada tarea se resuelve con una comparacion entre el estado oculto de un token de decision y los estados de los tokens de opcion. El repositorio ocupa 0,2 GB y esta pensado como complemento del modelo base, no como sustituto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base S5-nano) con adaptador LoRA y cabezas pointer por tarea |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,2 GB; el modelo base no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens para ContractNLI; no disponible para el resto de tareas |
| Tipos de cuantizacion | bf16 para entrenamiento e inferencia de referencia; int4 (ONNX) en el modelo hermano para navegador |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador LoRA y cabezas); ONNX int4 en el repositorio hermano |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo causal maritaca-ai/S5-nano mediante PEFT. Cada tarea dispone de una cabeza pointer independiente (cnli, clinc, sib_en, sib_pt) que calcula la probabilidad de cada opcion como un softmax sobre el producto escalar entre el estado oculto de un token de decision y los estados de los tokens de fin de opcion, dividido por un factor de escala de 16. La decision se completa en un solo forward pass, sin generacion autoregresiva.

El entrenamiento se realizo durante una epoca con semilla 1 en bf16. Los datos combinan ContractNLI (Koreeda y Manning, 2021), CLINC150 (Larson et al., 2019) y SIB-200 (Adelani et al., 2024). Las palabras de opcion estan fijadas exactamente: "Entailment", "Contradiction", "Not mentioned" para ContractNLI; "Yes", "No" para CLINC150; y las siete etiquetas tematicas en ingles y portugues para SIB-200. Cualquier variacion en esas palabras cambia el prompt que lee la cabeza y rompe el funcionamiento. El campo `lab.options` del manifiesto de cada tarea lista las opciones validas.

## Capacidades

- Clasificacion de implicacion en contratos de confidencialidad (NDA): determina si una hipotesis se deduce, se contradice o no se menciona en el texto.
- Deteccion de consultas fuera de alcance (out-of-scope) en asistentes conversacionales, en formato binario si/no.
- Clasificacion tematica de noticias en ingles y portugues en siete categorias: ciencia/tecnologia, viajes, politica, deportes, salud, entretenimiento y geografia.
- Salida tipada con probabilidad y margen de confianza por decision, lo que permite politicas de derivacion.
- Patron System 1 / System 2: respuesta inmediata cuando el margen es alto y razonamiento adicional bajo demanda.
- Inferencia en navegador mediante el modelo ONNX int4 y WebGPU de la libreria s1s2.
- No soporta tool calling, function calling, generacion de texto libre ni capacidades multimodales.

## Casos de uso

- Revision automatizada de NDAs: el modelo clasifica cada clausula de un contrato de confidencialidad frente a una hipotesis predefinida y devuelve implicacion, contradiccion o ausencia de mencion, con la probabilidad asociada para priorizar la revision humana.
- Filtrado de consultas en asistentes virtuales: CLINC150 en modo binario permite descartar consultas fuera de dominio antes de invocarlas contra un LLM mayor, reduciendo coste y latencia en produccion.
- Enrutamiento tematico de noticias: SIB-200 en ingles y portugues clasifica articulos en siete categorias para alimentar sistemas de recomendacion o agregadores, con una sola pasada por articulo.
- Analisis de riesgo contractual en pipelines juridicos: el margen de confianza permite marcar automaticamente las clausulas dudosas y derivar solo esas al revisor humano.
- Moderacion y triaje en navegador: gracias al modelo ONNX int4 con WebGPU, la clasificacion se ejecuta en el cliente sin enviar texto a servidores, util para aplicaciones con requisitos de privacidad.
- Investigacion en arquitecturas System 1 / System 2: el par de repositorios (LoRA y ONNX) sirve como referencia reproducible para estudiar decisiones tipadas con margen en modelos pequenos.
- Clasificacion multilingue ligera en portugues: el modelo cubre la variante portuguesa de SIB-200, util para medios lusofonos con presupuesto computacional limitado.

## Benchmarks y rendimiento

Resultados sobre las particiones de test oficiales, balanced accuracy de la cabeza de cada tarea, en bf16 (1 epoca, semilla 1):

| Conjunto de test | Balanced accuracy (%) | Azar (%) |
|---|---|---|
| CLINC150 out-of-scope, n = 2.000 | 94,3 | 50,0 |
| ContractNLI, n = 1.190 | 78,5 | 33,3 |
| SIB-200 ingles, n = 204 | 90,1 | 14,3 |
| SIB-200 portugues, n = 204 | 88,6 | 14,3 |

No se han publicado resultados de latencia ni throughput en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA y las cabezas suman 0,2 GB; el peso real depende del modelo base S5-nano, cuyo tamano no se detalla en la informacion disponible.
- En bf16, la inferencia requiere cargar el modelo base completo mas el adaptador fusionado con `merge_and_unload()`.
- La variante ONNX int4 del repositorio hermano esta disenada para ejecutarse en navegador con WebGPU, lo que reduce los requisitos a GPU integradas o dedicadas de consumo.
- Despliegue posible con transformers y PEFT en Python; la variante ONNX se ejecuta mediante la libreria s1s2.
- No se dispone de datos de VRAM exacta, GPU recomendadas, latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores multi-tarea con cabezas pointer sobre modelos pequenos) ni sus especificaciones.

## Limitaciones y advertencias

- ContractNLI solo cubre NDAs de hasta 2.048 tokens; documentos mas largos quedan fuera del alcance entrenado.
- CLINC150 se formula como clasificacion binaria dentro/fuera de dominio, no como clasificacion de las 150 intenciones originales.
- Las etiquetas portuguesas de SIB-200 se proyectan desde el ingles, lo que puede introducir sesgos de traduccion.
- El entrenamiento uso una unica semilla y una sola epoca; no se midieron otros dominios ni se reporta varianza entre semillas.
- Las palabras de opcion estan fijadas literalmente; cualquier cambio en el prompt invalida las cabezas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion: la probabilidad y el margen deben validarse en el dominio de despliegue.
- La licencia CC BY-SA 4.0 impone ShareAlike: los trabajos derivados deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial cerrado.
- El modelo base es Apache-2.0, pero la licencia final del adaptador queda sujeta a la ShareAlike por el uso de SIB-200.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-LoRA
- Modelo hermano ONNX int4 para navegador: https://huggingface.co/eduardoworrel/S5-nano-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Dataset ContractNLI: https://stanfordnlp.github.io/contract-nli/
- Dataset CLINC150: https://github.com/clinc/oos-eval
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Receta de entrenamiento y cabeza pointer (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
