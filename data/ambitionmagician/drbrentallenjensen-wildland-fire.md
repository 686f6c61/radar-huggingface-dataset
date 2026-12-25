# ambitionmagician/drbrentallenjensen-wildland-fire

## Resumen
Wildland Fire Specialist es un modelo de lenguaje compacto de 3.075 millones de parametros derivado de HuggingFaceTB/SmolLM3-3B-Base, especializado en comportamiento del fuego forestal. Lo publica ambitionmagician, atribuido en la model card al investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research), como adaptacion afinada y fusionada en los pesos base, distribuida en formato GGUF con cuantizacion Q4_K_M de unos 1.9 GB.

Resuelve un nicho muy concreto: consultas educativas sobre el triangulo del fuego (combustible, meteorologia y topografia), propagacion, incendios de copa, spotting, dominio de la pluma, tecnicas de supresion, organizacion de incidentes y reglas de seguridad. Su propuesta es ejecutarse completamente en local con llama.cpp u Ollama en hardware convencional, sin nube ni cuenta, lo que resulta relevante para formacion de campo y estudio en entornos con conectividad limitada.

El modelo solo declara soporte de ingles y presenta un recibo de evaluacion propio: F1 de 0.2151 en la base frente a 0.3165 tras el ajuste (delta de +0.1014) sobre un examen sintetico sellado de Wildland Fire. Se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia SmolLM3-3B (no se detalla la variante interna en la informacion disponible) |
| Parametros totales | 3.075.098.624 (3,075 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM3-3B-Base y aplica un ajuste fino con un adaptador especializado en fuego forestal que posteriormente se fusiona en los pesos base. Despues se convierte a GGUF con cuantizacion Q4_K_M. La model card no detalla la arquitectura interna de SmolLM3 (atencion, atencion lineal, capas), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

El entrenamiento especializado declara datos sinteticos variados de preguntas y respuestas, no plantillas repetitivas, orientados a un unico tema. Como validacion se construyo un examen sellado y congelado antes del entrenamiento; sobre el conjunto de evaluacion se reporta una subida de F1 de 0.2151 a 0.3165 (delta de +0.1014 en F1 de conjunto de tokens), por encima del umbral de +0.05 fijado para considerar el ajuste exitoso.

## Capacidades
- Generacion de texto en ingles orientada a dominio forestal y de incendios.
- Prediccion del comportamiento del fuego en la tarde a partir de la humedad de los combustibles.
- Explicacion de fenomenos avanzados: incendio de copa, spotting y dominio de la pluma.
- Descripcion del ciclo de un incidente, desde la ataque inicial hasta el mando unificado.
- Conceptos de supresion, lineas de control, contrafuegos y quemas controladas.
- Reglas de seguridad y conceptos de zona segura.
- Formato de preguntas y respuestas en modo conversacional (pipeline text-generation).
- Ejecucion completamente offline en hardware ordinario.
- No se anuncia soporte de tool calling, function calling, agentes, vision, audio, modos de razonamiento con etiquetas think ni capacidades multilingues adicionales al ingles.

## Casos de uso
- Formacion de personal forestal: el modelo puede usarse como asistente de estudio en campo, respondiendo a preguntas sobre el triangulo del fuego y dejando lugar a consultas en ingles mediante llama.cpp u Ollama sin conexion a internet.
- Simulacion de escenarios de incidente: preguntas encadenadas sobre un incidente hipotetico, desde deteccion hasta mando unificado, para practicar la toma de decisiones en formacion.
- Apoyo a instructores: generacion de preguntas y explicaciones sobre crown fire, spotting y plume dominance para preparar material de clase.
- Herramienta de repaso en zonas con conectividad limitada: con 1.9 GB en GGUF Q4_K_M puede cargarse en un portatil sin GPU dedicada y usarse sin nube, lo que encaja en despliegues de campo.
- Prototipos de chatbots tematicos: punto de partida para asistentes educativos sobre incendios forestales, ampliables con capacidad de tool calling si se construye una capa superior.
- Analisis de humedad de combustibles: consultas para interpretar resultados numericos de humedad y traducirlos en descripciones cualitativas de comportamiento esperado, como apoyo a la discusion, no como decision operativa.
- Generacion de glosarios y notas: creacion de resumenes y explicaciones sobre terminologia de supresion, backfires y burnouts para un publico en formacion.

## Benchmarks y rendimiento
Unica metrica publicada por el autor, sobre su examen sintetico sellado de Wildland Fire (F1 de conjunto de tokens):

| Metrica | Base (SmolLM3-3B-Base) | Ajustado (Wildland Fire Specialist) | Delta |
|---|---|---|---|
| F1 sobre examen Wildland Fire | 0.2151 | 0.3165 | +0.1014 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte que el delta prueba aprendizaje sobre la distribucion sintetica, no dominio real de la materia.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantizacion Q4_K_M de 1.9 GB, mas el espacio de contexto variable.
- GPU recomendadas: no se especifican en la informacion disponible; para modelos de 3B en Q4_K_M son adecuadas GPUs consumer de gama media como RTX 3060 o superiores, aunque no hay mediciones publicadas.
- Compatibilidad con GPU consumer: cabe con holgura en GPUs consumer actuales de 6 GB o mas y en determinados modelos integrados o portatiles; tambien es viable en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-wildland-fire`), llama.cpp y cualquier runner compatible con GGUF. El repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles.
- Hardware de referencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Wildland Fire Specialist | 3.075 M | no disponible | Fuego forestal (ingles) | Apache-2.0 | GGUF Q4_K_M | Hugging Face + Ollama |
| SmolLM3-3B-Base | 3.075 M | no disponible | Generalista base | no disponible en esta ficha | safetensors | Hugging Face |
| SmolLM2-1.7B | ~1.7 B | no disponible en esta ficha | Generalista | no disponible en esta ficha | safetensors, GGUF | Hugging Face |

No se han identificado en la informacion disponible otros modelos especializados en incendios forestales con los que comparar rendimiento.

## Limitaciones y advertencias
- Sesgos: no se documentan; al tratarse de un ajuste sobre datos sinteticos en ingles, puede reflejar sesgos de la base y del dataset generado.
- Riesgo de alucinacion: la propia model card advierte que el modelo es fluido y puede equivocarse; cualquier dato critico debe verificarse contra fuentes primarias.
- Uso operativo: se declara como material educativo y de estudio; la lucha contra incendios forestales exige formacion de agencia, cualificaciones y mando de incidentes, y nunca debe desplegarse por cuenta propia.
- Idioma: solo ingles; sin capacidades multilingues declaradas.
- Contexto: la longitud de contexto no se publica, lo que limita la planificacion de aplicaciones con documentos largos.
- Evaluacion: la metrica F1 de 0.3165 es baja en terminos absolutos y se ha medido sobre una distribucion sintetica propia, no sobre datos reales.
- Licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; se recomienda revisar las condiciones de comparticion.
- Repositorio muy reciente y sin traccion (0 descargas, 0 likes en el momento de la consulta), por lo que no existe validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-wildland-fire
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-wildland-fire
- Kit del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
