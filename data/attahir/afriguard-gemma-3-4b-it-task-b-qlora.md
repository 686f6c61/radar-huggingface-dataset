# Attahir/afriguard-gemma-3-4b-it-task-b-qlora

## Resumen

AfriGuard-Gemma-3-4B-IT-Task-B-Class-Weighted es un adaptador LoRA (PEFT) construido sobre el modelo base google/gemma-3-4b-it, desarrollado por el usuario Attahir para la tarea B del shared task AfriGuard. Su funcion es clasificar contenido danino en diez categorias predefinidas a partir de un par formado por un prompt de usuario y la respuesta de un asistente, en diez lenguas africanas: amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.

El adaptador no es un modelo generativo de proposito general, sino un clasificador de texto especializado. Se entrena con LoRA de rango 16 y una funcion de perdida ponderada por clase (class-weighted learning) para mitigar el desequilibrio entre categorias, asignando mayor peso a las clases minoritarias. La longitud maxima de secuencia es de 256 tokens, muy inferior al contexto nativo del modelo base.

Es relevante porque aborda un nicho poco cubierto: la moderacion y evaluacion de seguridad de sistemas conversacionales en lenguas africanas de bajos recursos, donde los modelos multilingues habituales rinden de forma desigual. El repositorio ocupa 0,2 GB y la licencia hereda la de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia de entrenamiento/evaluacion) |
| Tipos de cuantizacion | no disponible en la model card; el adaptador se distribuye en safetensors |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 lenguas africanas) |
| Licencia | gemma (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only instruction-tuned de 4B parametros, sobre el que se aplica un adaptador LoRA con rango r=16, alpha=32 y dropout de 0,05. El entrenamiento usa una unica epoca, learning rate de 2e-4, scheduler coseno, weight decay de 0,01, batch efectivo de 32 (batch 4 con 8 pasos de acumulacion de gradientes) y semilla 42. La tarea se formula como clasificacion de texto en 10 categorias.

La innovacion principal es el uso de class-weighted learning con pesos calculados por frecuencia inversa, w_c = N / (C * n_c), de modo que las categorias infrecuentes reciben mayor contribucion en la perdida. El entrenamiento se realiza sobre el dataset israel/AfriGuard para la tarea B, usando todas las filas de train.csv de cada lengua y evaluando sobre dev.csv. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO adicionales.

## Capacidades

- Clasificacion de texto multilingue en 10 categorias de contenido danino, a partir de pares prompt-respuesta.
- Cobertura de diez lenguas africanas de bajos recursos (am, ha, ig, om, sn, sw, tw, wo, yo, zu).
- Manejo de desequilibrio de clases mediante pesos de perdida ajustados por frecuencia inversa.
- Evaluacion por lengua con metricas weighted F1, macro F1 y accuracy.
- Soporte de inferencia con transformers, peft, accelerate y bitsandbytes segun las dependencias indicadas.
- No dispone de tool calling, capacidad de agente, vision ni modo de razonamiento extendido; es un clasificador, no un asistente conversacional.

## Casos de uso

- Moderacion de contenido en plataformas conversacionales: el adaptador clasifica pares de prompt y respuesta en una de las diez categorias de dano, lo que permite filtrar respuestas de asistentes desplegados en lenguas africanas antes de mostrarlas al usuario.
- Evaluacion de seguridad de sistemas LLM multilingues: se usa como clasificador de referencia para medir la tasa de respuestas daninas de otros modelos en suajili, hausa o yoruba durante pruebas de red teaming.
- Investigacion en clasificacion desbalanceada: sirve como punto de partida reproducible (semilla 42, hiperparametros documentados) para estudiar el efecto del class weighting en lenguas de bajos recursos.
- Auditoria de datasets conversacionales: permite etiquetar automaticamente grandes volumenes de interacciones en lenguas africanas para construir conjuntos de evaluacion de seguridad.
- Filtrado previo en pipelines de anotacion humana: al ser un adaptador ligero de 0,2 GB, puede ejecutarse como primera pasada para priorizar los casos que requieren revision humana en flujos de moderacion.
- Analisis de sesgos por lengua: las metricas por lengua permiten identificar que idiomas presentan peor rendimiento y orientar esfuerzos de recoleccion de datos o reentrenamiento.

## Benchmarks y rendimiento

Resultados de desarrollo publicados en la model card (weighted F1 sobre 120 ejemplos por lengua, 1.200 en total):

| Lengua | Codigo | Ejemplos dev | Weighted F1 |
|---|---|---:|---:|
| Amharico | am | 120 | 0,3663 |
| Hausa | ha | 120 | 0,4738 |
| Igbo | ig | 120 | 0,4047 |
| Oromo | om | 120 | 0,2907 |
| Shona | sn | 120 | 0,3218 |
| Suajili | sw | 120 | 0,3091 |
| Twi | tw | 120 | 0,3351 |
| Wolof | wo | 120 | 0,3485 |
| Yoruba | yo | 120 | 0,3275 |
| Zulu | zu | 120 | 0,3526 |

No se han publicado en la informacion disponible resultados de macro F1, accuracy ni comparaciones con otros sistemas en el shared task.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Gemma 3 4B requiere cargarse completo para la inferencia.
- En fp16, el modelo base necesita aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits (bitsandbytes) baja a unos 3-4 GB, aunque la model card no confirma cuantizaciones probadas.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; tambien en GPUs profesionales A100 o H100 para despliegues de mayor volumen.
- Opciones de despliegue: transformers + peft + accelerate, con bitsandbytes para cuantizacion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput no disponibles en la informacion proporcionada; con secuencias de solo 256 tokens el coste por inferencia es bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-Gemma-3-4B-IT-Task-B | 4B base + LoRA | 256 tokens | Clasificacion de contenido danino en 10 lenguas africanas | gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | 4B | contexto nativo de Gemma 3 | Generacion de proposito general | gemma | Hugging Face |
| Clasificadores multilingues tipo XLM-R base | ~278M | 512 tokens | Clasificacion de texto multilingue | MIT (segun variante) | Hugging Face |

La comparacion directa con otros sistemas del shared task AfriGuard no esta disponible en la informacion proporcionada. Frente a un XLM-R base, este adaptador ofrece menos cobertura de contexto pero parte de un modelo instruction-tuned de mayor capacidad; frente al Gemma 3 4B base, anade la especializacion en clasificacion de seguridad para lenguas africanas.

## Limitaciones y advertencias

- Rendimiento modesto: el weighted F1 maximo por lengua es 0,4738 (hausa) y el minimo 0,2907 (oromo), lo que indica una fiabilidad limitada para decisiones automaticas en produccion.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenado con una sola epoca y sin datos de test publicados; los resultados son de desarrollo y pueden no generalizar.
- No debe sustituir a revisores humanos en decisiones de seguridad de alto impacto, segun la propia model card.
- No es un asistente conversacional ni un modelo generativo de proposito general.
- Riesgo de falsos negativos en expresiones daninas dependientes del contexto o de variantes dialectales no cubiertas.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de un despliegue productivo.
- Sesgos potenciales derivados de la distribucion del dataset AfriGuard y del desequilibrio de clases original, parcialmente mitigado pero no eliminado por el class weighting.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion comunitaria del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-gemma-3-4b-it-task-b-qlora
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
