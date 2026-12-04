# mradermacher/PocketRoute-Tiny-v2-GGUF

## Resumen

PocketRoute-Tiny-v2-GGUF es la versión cuantizada en formato GGUF del modelo PocketRoute-Tiny-v2, desarrollado originalmente por el usuario pcteja y cuantizado por mradermacher. Se trata de un modelo extremadamente compacto, con 4.386.823 parámetros totales, diseñado específicamente para la clasificación de intenciones (intent classification) y la clasificación selectiva (selective classification) en inglés. Su propósito es actuar como un enrutador ligero que determine la intención de una consulta de usuario dentro de un sistema mayor, con un coste computacional mínimo.

El modelo se ha entrenado mediante destilación de conocimiento (knowledge distillation) a partir de un modelo mayor, y se ha afinado sobre el dataset CLINC OOS (clinc/clinc_oos), un corpus de referencia para clasificación de intenciones con consultas fuera de dominio. Esta combinación lo hace especialmente adecuado para despliegues locales en CPU, donde la latencia y el consumo de memoria son críticos.

La relevancia de esta ficha radica en que las versiones GGUF permiten ejecutar el modelo con llama.cpp y herramientas compatibles en hardware muy modesto, incluyendo entornos sin GPU. El repositorio ocupa aproximadamente 0,1 GB y ofrece múltiples niveles de cuantización, desde Q2_K hasta f16, lo que facilita su integración en pipelines de enrutamiento de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer para clasificación de intenciones; detalles no especificados en la model card) |
| Parametros totales | 4.386.823 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna del modelo base. Por los tags y el pipeline declarado (feature-extraction, intent-classification, selective-classification) y por el dataset de entrenamiento (clinc/clinc_oos), se trata de un modelo transformer compacto orientado a la clasificación de secuencias, no a la generación de texto libre. El tamaño de 4,39 millones de parámetros sitúa al modelo en la categoría de modelos minúsculos, pensados para inferencia en CPU.

El entrenamiento se realizó mediante destilación de conocimiento desde un modelo mayor, según indica el tag knowledge-distillation. El corpus de ajuste es CLINC OOS, un conjunto de datos de referencia para clasificación de intenciones que incluye tanto consultas dentro de dominio como consultas fuera de dominio, lo que habilita la capacidad de clasificación selectiva (es decir, detectar cuándo una consulta no pertenece a ninguna intención conocida). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de intenciones en inglés: asigna una consulta de usuario a una de las intenciones predefinidas del dataset CLINC OOS.
- Clasificación selectiva: puede identificar consultas fuera de dominio (out-of-scope) y abstenerse de asignar una intención conocida.
- Extracción de características (feature-extraction): el pipeline declarado permite obtener representaciones vectoriales del texto.
- Inferencia local en CPU: el formato GGUF y el reducido tamaño permiten ejecución sin GPU.
- Compatibilidad con endpoints: la model card incluye el tag endpoints_compatible.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales, según la información disponible.

## Casos de uso

- Enrutamiento de consultas en asistentes conversacionales: el modelo clasifica la intención de cada mensaje del usuario y lo dirige al módulo o servicio correspondiente (soporte técnico, facturación, información general), con latencia mínima al ejecutarse en CPU.
- Detección de consultas fuera de dominio en chatbots: gracias a su entrenamiento con CLINC OOS, puede marcar consultas que no encajan en ninguna intención conocida y derivarlas a un humano o a un fallback, reduciendo respuestas erróneas.
- Prefiltrado en pipelines de NLU: se puede usar como primera etapa para descartar o etiquetar consultas antes de invocar modelos mayores más costosos, ahorrando cómputo en producción.
- Clasificación de tickets de soporte: integrado en un sistema de gestión de incidencias, asigna cada ticket a una categoría de intención para su enrutamiento automático al equipo adecuado.
- Despliegue en dispositivos edge o entornos sin GPU: al caber en cuantizaciones de ~0,1 GB y ejecutarse en CPU, es viable en servidores modestos, contenedores ligeros o dispositivos con recursos limitados.
- Enrutamiento en sistemas de agentes: como componente de selección de herramienta o flujo, clasifica la petición del usuario para decidir qué agente o función invocar dentro de una arquitectura multi-agente.
- Experimentación e investigación en destilación: sirve como caso de estudio de un modelo destilado minúsculo para tareas de clasificación, útil para comparar técnicas de compresión y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el consumo de memoria es inferior a 0,1 GB en la mayoría de cuantizaciones (Q2_K a Q8_0 ocupan ~0,1 GB según la tabla del repositorio).
- GPU recomendadas: no aplica; cualquier GPU con soporte para llama.cpp puede ejecutarlo, pero el modelo está pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el modelo base en safetensors ocupa unos pocos megabytes.
- Opciones de despliegue: llama.cpp, Ollama (previa importación del GGUF), y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (4,39 M de parámetros) se espera latencia de milisegundos en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Está especializado en clasificación de intenciones sobre el esquema de CLINC OOS; su utilidad fuera de ese conjunto de intenciones es limitada.
- No es un modelo generativo: no produce texto libre ni respuestas conversacionales.
- La model card no detalla la arquitectura, el contexto máximo ni los datos exactos de entrenamiento, lo que dificulta evaluar su robustez en dominios distintos.
- Riesgo de degradación ante consultas ambiguas o fuera de la distribución del dataset de entrenamiento; la clasificación selectiva mitiga parcialmente este riesgo, pero no lo elimina.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar las condiciones del modelo base (pcteja/PocketRoute-Tiny-v2) y del dataset CLINC OOS para confirmar compatibilidad.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en producción debe validarse con datos propios.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/mradermacher/PocketRoute-Tiny-v2-GGUF)
- [Modelo base pcteja/PocketRoute-Tiny-v2](https://huggingface.co/pcteja/PocketRoute-Tiny-v2)
- [Página de overview de cuantizaciones de mradermacher](https://hf.tst.eu/model#PocketRoute-Tiny-v2-GGUF)
- [Dataset CLINC OOS](https://huggingface.co/datasets/clinc/clinc_oos)
- [FAQ y solicitudes de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [README de referencia de TheBloke sobre uso de GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Notas de Artefact2 sobre cuantización](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
