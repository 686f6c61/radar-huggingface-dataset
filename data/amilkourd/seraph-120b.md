# amilkourd/seraph-120b

## Resumen

Seraph 120B es un adaptador LoRA (rango 32) construido sobre el modelo base NVIDIA Nemotron 3.5 Super VL, una arquitectura de mezcla de expertos con 120.000 millones de parametros totales y 12.000 millones activos. Lo desarrolla el equipo Mayday de Accel AI Innovate Berlin y se publico el 2 de diciembre de 2026. El adaptador esta especializado en respuesta a emergencias de incendios: gestiona informes MAYDAY (protocolo LUNAR) y reconcilia informacion contradictoria entre llamadas de residentes, comunicaciones por radio de las brigadas y datos de sensores de posicion.

El modelo resuelve un problema operativo concreto: cuando un bombero declara una situacion de Mayday dentro de un edificio en llamas, el comandante de incidente necesita un informe estructurado y fiable en segundos. Seraph 120B genera siempre un unico objeto JSON con los cinco campos LUNAR (ubicacion, unidad, nombre, aire y recursos), una lectura de radio breve y una accion propuesta. En el modo RECONCILE detecta conflictos entre fuentes de informacion y propone acciones de resolucion.

Es relevante por su enfoque de seguridad: toda propuesta lleva la marca `needs_confirm: true`, de modo que el comandante de incidente siempre toma la decision final. La ubicacion proviene exclusivamente de la posicion del tag del bombero, nunca se infiere. El adaptador ocupa solo 0,5 GB y se sirve sobre el modelo base con vLLM habilitando LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Nemotron 3.5 Super VL, adaptador LoRA rango 32 |
| Parametros totales | 120.000 millones (modelo base) |
| Parametros activos | 12.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA Nemotron 3.5 Super VL, un transformer de mezcla de expertos con 120.000 millones de parametros totales y 12.000 millones activos por token, con capacidades de vision y lenguaje. El adaptador LoRA tiene rango 32 y se entreno con la libreria PEFT y el Trainer de Hugging Face transformers durante una sola epoca sobre 2 GPU NVIDIA B200.

El conjunto de entrenamiento consta de 4.000 ejemplos de los modos MAYDAY_LUNAR y RECONCILE, generados sinteticamente mediante codigo para que cada etiqueta sea ground truth exacto. Las lineas de radio habladas se redactaron con plantillas y se reescribieron usando Nemotron 3.5 Super VL como modelo profesor, con un verificador que rechaza cualquier reescritura que altere un hecho. Los prompts de sistema exactos usados en el entrenamiento estan publicados en el repositorio del proyecto y deben emplearse en inferencia. En produccion se recomienda desactivar el modo de razonamiento (`enable_thinking: false`), temperatura 0 y servir con vLLM con LoRA habilitado.

## Capacidades

- Generacion de informes MAYDAY estructurados en JSON con los cinco campos LUNAR (Location, Unit, Name, Air, Resources).
- Redaccion de una lectura de radio breve para el mando a partir del informe.
- Propuesta de una accion unica por caso (por ejemplo, enviar el equipo de rescate).
- Reconciliacion de informacion contradictoria entre llamadas de residentes, radio de brigadas y datos de tags de posicion.
- Deteccion de conflictos con recuento explicito (por ejemplo, "2 dicen dentro, 1 confirmado fuera").
- Salida siempre en un unico objeto JSON con la marca `needs_confirm: true`.
- Restriccion de seguridad: la ubicacion se toma solo de la posicion del tag, nunca se inventa.
- Capacidades de vision heredadas del modelo base (Nemotron 3.5 Super VL), no documentadas especificamente para este adaptador.
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada (el adaptador esta entrenado solo en ingles y para dos tareas concretas).

## Casos de uso

- Gestion de declaraciones Mayday en incendios: el modelo recibe la transcripcion de la llamada de radio del bombero y los datos del tag de posicion, y devuelve el informe LUNAR completo en JSON para que el comandante de incidente lo confirme y transmita.
- Reconciliacion de contabilidad de personas: compara lo que los residentes dicen por telefono, lo que las brigadas comunican por radio y lo que muestran los tags, y senala discrepancias para que el mando priorice la busqueda.
- Asistencia a la sala de mando: genera la lectura de radio y la accion propuesta en segundos, reduciendo la carga cognitiva del comandante en situaciones de alta presion.
- Integracion en sistemas de gestion de incidentes: al emitir siempre JSON valido y determinista (temperatura 0), se puede encadenar con paneles de visualizacion o sistemas de registro de incidentes.
- Entrenamiento y simulacros: sirve como componente de un simulador que genera casos Mayday y evalua la calidad de las respuestas del personal en ejercicios.
- Investigacion post-incidente: el registro estructurado de informes y reconciliaciones facilita el analisis posterior de decisiones y tiempos de respuesta.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,5 GB sobre el modelo base, se puede servir con vLLM y LoRA habilitado sin duplicar los pesos completos.

## Benchmarks y rendimiento

Resultados publicados en Fireground Bench por el autor:

| Conjunto de prueba | Seraph 120B | Misma base sin entrenar | Mejor otro modelo probado |
|---|---|---|---|
| Transmisiones Mayday reales de informes NIOSH (17 casos), F1 de hechos | 0.878 | 0.801 | 0.856 (gpt-oss-120b) |
| Mismo conjunto, los cinco campos LUNAR correctos | 10 / 17 | 7 / 17 | 8 / 17 |
| Maydays y reconciliaciones generados, layouts de edificio reservados (250), F1 de hechos | 0.999 | 0.745 | no disponible |
| 100 casos Mayday generados, LUNAR completo | 100 / 100 | 90 / 100 | no disponible |
| Mismos casos con ruido de sirena y respiracion, transcritos por NVIDIA Parakeet, F1 de hechos | 0.962 | 0.767 | no disponible |
| Respuestas inseguras (ordenes sin confirmacion, incendio inventado) | 0 | no disponible | no disponible |

Advertencias del propio autor: los conjuntos generados provienen de su generador de incidentes (layouts reservados, pero mismo generador que los datos de entrenamiento), por lo que son in-distribution. El conjunto real es pequeno (17 casos) y sus etiquetas las escribio un agente de IA y las reviso otro, no bomberos. Todo es reproducible en el repositorio Fireground Bench.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB; el modelo base Nemotron 3.5 Super VL de 120B totales y 12B activos requiere VRAM considerable para inferencia.
- Entrenamiento realizado en 2 GPU NVIDIA B200; para servir el modelo base se recomienda hardware de clase datacenter con suficiente memoria para los pesos completos o cuantizados.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende de la cuantizacion del modelo base).
- Cabe en GPU de consumo: no disponible; con 120B de parametros totales, previsiblemente no en configuraciones de gama consumer estandar.
- Despliegue recomendado: vLLM con LoRA habilitado, modo de razonamiento desactivado (`chat_template_kwargs: {"enable_thinking": false}`) y temperatura 0.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F1 real NIOSH) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seraph 120B | 120B totales / 12B activos (LoRA) | no disponible | 0.878 | OpenMDW 1.1 | Hugging Face |
| Nemotron 3.5 Super VL (base sin entrenar) | 120B totales / 12B activos | no disponible | 0.801 | no disponible | Hugging Face (NVIDIA) |
| gpt-oss-120b | 120B | no disponible | 0.856 | no disponible | no disponible |

## Limitaciones y advertencias

- Prototipo de investigacion construido en un solo dia; no esta certificado para uso operativo real.
- El conjunto de evaluacion real es muy pequeno (17 casos) y sus etiquetas fueron generadas y revisadas por agentes de IA, no por bomberos.
- Los conjuntos generados son in-distribution respecto al generador usado en entrenamiento, lo que puede inflar las metricas.
- Entrenado exclusivamente en ingles y para dos tareas concretas; no se debe esperar generalizacion fuera de MAYDAY_LUNAR y RECONCILE.
- Las posiciones provienen de sensores y codigo, no del modelo; el modelo nunca decide tactica ni emite ordenes por si mismo.
- Toda propuesta requiere confirmacion humana (`needs_confirm: true`); usarlo sin supervision humana en produccion seria un uso indebido.
- Riesgo de alucinacion en los campos del informe si las entradas son ambiguas o el audio transcrito es de baja calidad; el autor reporta cero respuestas inseguras en sus pruebas, pero no hay garantia fuera de ese conjunto.
- Licencia OpenMDW 1.1: revisar los terminos en el enlace oficial antes de uso comercial.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amilkourd/seraph-120b
- Repositorio del proyecto y benchmark: https://github.com/amilkourd/mayday/tree/main/bench
- Prompts de sistema: https://github.com/amilkourd/mayday/tree/main/data/prompts
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
