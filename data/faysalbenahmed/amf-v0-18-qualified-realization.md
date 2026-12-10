# faysalbenahmed/AMF-v0.18-Qualified-Realization

## Resumen

AMF v0.18 — Qualified Intelligence Realization es un adaptador LoRA publicado por el desarrollador independiente faysalbenahmed sobre el modelo base mistralai/Mistral-7B-Instruct-v0.3. No se presenta como un ajuste fino convencional, sino como el artefacto central de una campana cientifica de dos generaciones que exploro multiples loci de intervencion (adaptacion LoRA continuada, adaptacion fresca, reutilizacion, canonicalizacion de representacion y cambio de sustrato) hasta cerrar un frontier de investigacion y congelar un ganador exacto.

El objeto cualificado no es el LoRA aislado, sino la realizacion compuesta: Mistral-7B-Instruct-v0.3 fijado a una revision concreta, mas el adaptador historico exacto, mas una transformacion de entrada denominada CANONICALIZE_TO_RECORDS_V1, mas un contrato de prompt/salida de suficiencia de evidencia y un runtime de inferencia. La tesis del autor es que los modelos son sustratos y el producto es la realizacion cualificada.

Es relevante por su enfoque metodologico: preserva ramas negativas y rechazadas, cierra el frontier de investigacion antes de abrir evidencia protegida y emite un veredicto terminal de cualificacion. El adaptador ocupa unos 6,8 MB y el repositorio publico es una proyeccion saneada de la campana canonica, con 13 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; adaptador de 6.839.183 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Revision base fijada | c170c708c41dac9275d15a8fff4eca08d52bab71 |
| Transformacion de entrada | CANONICALIZE_TO_RECORDS_V1 |
| SHA-256 del arbol del adaptador | 36c1f91df36aa00802ea65d721657b5a1af699f23b0beaddf9d95e3afd741145 |
| SHA-256 de pesos del adaptador | 88094b7f6a88586eb5201efa7051f10232602c618d3eb8e34046f18bb16dcb71 |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer decoder-only de Mistral-7B-Instruct-v0.3, sobre el que se aplica un adaptador LoRA de bajo rango gestionado con la libreria PEFT. El adaptador no modifica los pesos base: se adjunta en tiempo de inferencia sobre la revision fijada del modelo base. La innovacion declarada no reside en la arquitectura neuronal, sino en el proceso de cualificacion: una campana de dos generaciones acumulativas que exploro varios loci de intervencion y selecciono la realizacion mediante una secuencia de evidencia declarada (investigacion, cierre del frontier, congelacion del ganador exacto, evaluacion protegida ROB/OOD, puerta pre-final, Fresh Final y autoridad de cualificacion).

El entrenamiento incluyo adaptacion LoRA continuada y adaptacion fresca, ademas de reutilizacion de adaptadores historicos y canonicalizacion de representacion. Una rama de LoRA continuada obtuvo mayor puntuacion absoluta en SEARCH_CONFIRM, pero no cumplio la regla de elegibilidad de continuacion incremental registrada y por tanto no entro en el frontier confirmado por investigacion. La realizacion canonicalizada sobrevivio a la confirmacion fresca. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a un contrato de suficiencia de evidencia y a la transformacion de entrada CANONICALIZE_TO_RECORDS_V1.
- Razonamiento orientado a tareas de mision acotadas, con salida validada contra esquema (100% de validez de esquema reportada en las tres evaluaciones).
- Clasificacion y respuesta estructurada sobre registros canonicalizados.
- Capacidad heredada de instrucciones del modelo base Mistral-7B-Instruct-v0.3.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Evaluacion de metodologias de cualificacion de IA: el repositorio sirve como caso de estudio reproducible de un proceso que separa investigacion, evidencia protegida y veredicto terminal, util para equipos que disenan pipelines de validacion de modelos.
- Clasificacion con contrato de evidencia: el modelo puede usarse en tareas donde la salida debe ajustarse a un esquema y a un criterio de suficiencia de evidencia, gracias a la validez de esquema del 100% reportada en ROB, OOD y Fresh Final.
- Investigacion en adaptacion eficiente: el adaptador de 6,8 MB permite experimentar con LoRA sobre Mistral-7B sin necesidad de almacenar pesos completos, adecuado para laboratorios con recursos limitados.
- Auditoria de procedencia: los hashes SHA-256 de arbol, pesos, canonicalizador y recibos de identidad permiten verificar la integridad de la realizacion en entornos de investigacion reproducible.
- Docencia y divulgacion sobre evaluacion de modelos: la separacion entre frontier de investigacion y evidencia protegida es un ejemplo didactico de diseno experimental con conjuntos de validacion reservados.
- Reproduccion de campanas cientificas: el paquete de mision y el archivo de resultados canonicos con 92 eventos de ledger permiten reconstruir el proceso de seleccion de la realizacion ganadora.
- Prototipado de sistemas de IA especificos de mision: el concepto de realizacion compuesta (modelo base, adaptador, transformacion de entrada y contrato) puede servir de plantilla para despliegues acotados con criterios de aceptacion explicitos.

## Benchmarks y rendimiento

| Evaluacion | Precision parent | Precision cualificada | Ganancia | Macro-F1 cualificado | Esquema valido |
|---|---:|---:|---:|---:|---:|
| ROB | 71,88% | 90,63% | +18,75 pts | 90,63% | 100% |
| OOD | 50,00% | 85,16% | +35,16 pts | 85,05% | 100% |
| Fresh Final | 47,66% | 81,25% | +33,59 pts | 81,18% | 100% |

Cada rol contuvo 128 muestras evaluadas. El autor advierte que estos resultados estan acotados a la mision y no implican fiabilidad universal. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 7B y del runtime empleado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 7B es potencialmente desplegable en GPUs de consumo con cuantizacion, pero no se confirma en la documentacion.
- Opciones de despliegue: el autor menciona un runtime de inferencia de conveniencia que carga el modelo base fijado y adjunta el adaptador; no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMF v0.18 Qualified Realization | 7B base + LoRA de 6,8 MB | no disponible | Adaptador LoRA con proceso de cualificacion y contrato de evidencia | other | Hugging Face, 13 descargas |
| Mistral-7B-Instruct-v0.3 | 7B | no disponible en esta ficha | Modelo base instructivo general | Apache 2.0 (segun el modelo base) | Ampliamente disponible |
| Otros adaptadores LoRA sobre Mistral-7B | 7B base + adaptador | no disponible | Ajuste fino eficiente para tareas especificas | variable | Hugging Face |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados estan acotados a la mision y no implican fiabilidad universal, segun el propio autor.
- El repositorio es una proyeccion publica saneada: no se publican filas protegidas ROB/OOD, filas de Fresh Final, semillas protegidas ni ficheros de prediccion finales.
- El adaptador no es un producto autonomo: requiere el modelo base fijado, la transformacion CANONICALIZE_TO_RECORDS_V1 y el contrato de prompt/salida para reproducir la realizacion cualificada.
- El adapter_config.json conserva una ruta de cache local historica; es necesario cargar explicitamente el modelo base fijado y adjuntar el adaptador.
- La licencia es "other": no se detallan en la informacion disponible las condiciones de uso comercial, por lo que debe consultarse el texto completo de la licencia antes de un despliegue productivo.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni de idioma en la informacion proporcionada.
- El numero de descargas (13) y de likes (0) sugiere una adopcion muy limitada; no hay evidencia de uso en produccion por terceros.
- No se han publicado resultados en benchmarks estandar, lo que dificulta la comparacion con modelos de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faysalbenahmed/AMF-v0.18-Qualified-Realization
- Evidence Explorer: https://huggingface.co/spaces/faysalbenahmed/AMF-v0.18-Evidence-Explorer
- AMF G1 4B Experimental: https://huggingface.co/faysalbenahmed/AMF-G1-4B-Experimental
- Stack Moderne: https://stack-moderne.fr/
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
