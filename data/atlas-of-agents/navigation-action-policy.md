# atlas-of-agents/navigation-action-policy

## Resumen

`atlas-of-agents/navigation-action-policy` es un modelo de clasificación tabular publicado por el colectivo atlas-of-agents. No es una red neuronal ni un transformer: se trata de un arbol de decision supervisado serializado como JSON portable, entrenado sobre 640 ejemplos sinteticos generados con semilla fija 1729. Su tarea es predecir una accion de movimiento (norte, sur, este u oeste) a partir de coordenadas relativas a un objetivo y de indicadores de bloqueo en cada direccion, dentro de un dominio de navegacion en rejilla de juguete.

El modelo resuelve un problema deliberadamente acotado: aprender una politica de accion en un entorno simulado simplificado. El autor lo describe explicitamente como "not a general planner", es decir, no es un planificador general ni un sistema de navegacion real. Su interes practico es mas bien pedagogico y de prototipado: demuestra un flujo completo de generacion de datos sinteticos, entrenamiento ligero y despliegue sin dependencias de terceros.

La relevancia actual es limitada y muy especifica. Encaja en contextos donde se necesita un clasificador determinista, reproducible y de coste practicamente nulo (solo requiere Python 3, sin red ni librerias externas), o como pieza de ejemplo dentro de un catalogo de agentes. No debe confundirse con un modelo de lenguaje: no genera texto, no razona y no admite prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision supervisado (parametros serializados en JSON) |
| Parametros totales | No disponible (no es un modelo neuronal; no se reporta numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 6 caracteristicas) |
| Tipos de cuantizacion | No aplica (JSON portable, sin pesos en coma flotante cuantizables) |
| Idiomas soportados | Ingles (etiquetas y documentacion; la entrada es numerica y categorica) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

Caracteristicas de entrada documentadas: `goal_dx`, `goal_dy`, `north_blocked`, `east_blocked`, `south_blocked`, `west_blocked`.

## Arquitectura y entrenamiento

La arquitectura es un arbol de decision supervisado clasico, no un transformer ni un modelo hibrido. Los parametros ajustados se serializan como JSON portable, lo que permite cargar el modelo con Python 3 estandar sin red ni dependencias de terceros. El autor indica explicitamente que no es compatible con los pipelines automaticos de Transformers.

El entrenamiento se realizo sobre 640 ejemplos generados sinteticamente con semilla fija 1729, muestreando aleatoriamente rangos de entrada y aplicando reglas de dominio simplificadas. El conjunto de datos de entrenamiento se publica como `atlas-of-agents/navigation-action-policy-data`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con la naturaleza del modelo. La innovacion tecnica destacable es la portabilidad extrema: inferencia determinista con un unico fichero JSON y sin infraestructura.

## Capacidades

- Clasificacion tabular: predice una accion de movimiento (por ejemplo, `south`) a partir de seis caracteristicas numericas y binarias.
- Razonamiento espacial basico en rejilla: interpreta desplazamientos relativos al objetivo (`goal_dx`, `goal_dy`) y direcciones bloqueadas.
- Inferencia determinista y reproducible: mismos datos de entrada producen siempre la misma salida.
- Despliegue sin dependencias: solo requiere Python 3, sin red ni librerias externas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el autor lo describe como "not a general planner").
- Capacidades multilingues: no (solo ingles en etiquetas y documentacion).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de politicas de navegacion en entornos de juguete: sirve para validar rapidamente un bucle percepcion-accion en simuladores de rejilla antes de invertir en un modelo mas complejo, gracias a su inferencia inmediata y sin dependencias.
- Docencia y demostracion de pipelines de IA: permite ilustrar el ciclo completo (generacion de datos sinteticos, entrenamiento, evaluacion con conjunto de test y despliegue) con un artefacto JSON minimo y reproducible por semilla.
- Pruebas de integracion en sistemas de agentes: puede actuar como policy stub determinista para verificar el cableado de un orquestador de agentes sin coste de GPU ni latencia de red.
- Generacion de datos sinteticos como referencia: el dataset asociado (`navigation-action-policy-data`) y la semilla fija permiten reproducir experimentos y comparar contra otras politicas en el mismo dominio.
- Clasificacion de bajo coste en entornos embebidos o sin red: al requerir solo Python 3 y un fichero JSON, puede ejecutarse en dispositivos restringidos donde no cabe un runtime de inferencia neuronal.
- Baseline para comparativas: sirve como referencia trivial contra la que medir modelos mas complejos en la misma tarea de navegacion en rejilla, dado su accuracy documentado de 0,9625 en el dominio sintetico.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,9625 | Test held-out de 160 ejemplos del mismo dominio ilustrativo |
| Ejemplos de test | 160 | Excluidos del entrenamiento |
| Ejemplos de entrenamiento | 640 | Semilla 1729 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor advierte que estas metricas no constituyen evidencia de generalizacion al mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (no requiere GPU).
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier hardware consumer: si, incluidos dispositivos de bajos recursos, siempre que dispongan de Python 3.
- Opciones de despliegue: ejecucion directa con Python 3 mediante la clase `Model` del modulo `inference`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint de transformer.
- Latencia y throughput estimados: no disponibles de forma oficial; al tratarse de un arbol de decision serializado en JSON, la latencia por prediccion es del orden de microsegundos en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares de navegacion en rejilla publicados como JSON portable). Las alternativas habituales serian arboles de decision genericos (scikit-learn) o reglas heuristicas escritas a mano, pero no se dispone de datos de rendimiento comparables en este dominio.

## Limitaciones y advertencias

- El autor lo describe explicitamente como "not a general planner": no planifica, no razona multi-paso y no generaliza fuera del dominio de juguete.
- Entrenado con datos sinteticos generados por muestreo aleatorio con semilla y reglas simplificadas, no con mediciones reales.
- El accuracy de 0,9625 procede de un test del mismo dominio ilustrativo y no es evidencia de generalizacion al mundo real.
- Entradas fuera de los rangos o temas documentados pueden producir predicciones poco fiables.
- El autor desaconseja su uso para decisiones consecuenciales sin validacion independiente.
- Sesgos conocidos: no documentados; al ser un arbol determinista sobre datos sinteticos, hereda los sesgos de las reglas de generacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir predicciones incorrectas fuera de distribucion.
- Limitaciones de idioma: solo ingles en etiquetas y documentacion; la entrada es numerica y categorica.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- No es compatible con pipelines automaticos de Transformers ni con runtimes de inferencia neuronal estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlas-of-agents/navigation-action-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/atlas-of-agents/navigation-action-policy-data
- Perfil del autor: https://huggingface.co/atlas-of-agents
