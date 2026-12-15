# HAttORi/DialoGPT-Medium-zerotwo

## Resumen

DialoGPT-Medium Zero Two es un ajuste fino (fine-tuning) de `microsoft/DialoGPT-medium` realizado por el usuario HAttORi, orientado a generar respuestas conversacionales imitando el estilo del personaje Zero Two de la serie de anime *Darling in the Franxx*. El modelo parte de la arquitectura GPT-2 de 24 capas y 345 millones de parámetros, y se ha entrenado con modelado de lenguaje causal sobre un corpus de diálogo extraído del guion de la serie.

El proyecto nace como una iniciativa personal para alimentar un bot de Discord en 2021, y se publica en Hugging Face bajo licencia MIT. Su relevancia es limitada fuera de ese nicho: no es un modelo de propósito general, sino un ejemplo de ajuste fino de bajo coste sobre un dominio muy estrecho. Resulta útil como caso de estudio de fine-tuning conversacional con Transformers y como base para experimentos de personajes o roleplay, pero no como motor de chat generalista.

La ficha se basa únicamente en la información pública disponible en Hugging Face y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 24 capas |
| Parametros totales | 345 millones (modelo base DialoGPT-medium) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (DialoGPT-medium base usa 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors segun el repositorio de Transformers (tamano del repo: 2.9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-2 de `microsoft/DialoGPT-medium`: un transformer decoder-only con 24 capas y 345 millones de parámetros, diseñado originalmente por Microsoft para diálogo multi-turno. Sobre esa base, HAttORi aplicó un ajuste fino con el objetivo de modelado de lenguaje causal sobre diálogos multi-turno, usando Hugging Face Transformers 4.9.2 y PyTorch.

Los datos de entrenamiento provienen de un dataset propio publicado en Kaggle con el guion de *Darling in the Franxx* (216 episodios según la fuente), en formato CSV con columnas `name` y `line`. Las líneas de Zero Two se usan como respuestas y las líneas inmediatamente anteriores como contexto. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El autor reporta una perplejidad de evaluación de 1.42, valor anómalamente bajo que atribuye al tamaño reducido del corpus y al sobreajuste al guion de la serie.

## Capacidades

- Generación de texto conversacional en inglés, en estilo del personaje Zero Two.
- Diálogo multi-turno limitado, heredado de la naturaleza de DialoGPT.
- Respuestas en personaje para roleplay o bots temáticos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Bot de Discord o chat temático de anime: el modelo responde en el estilo de Zero Two y puede integrarse en un bot conversacional para comunidades de fans, aprovechando que el autor lo diseñó originalmente para ese fin.
- Roleplay y experiencias interactivas: adecuado para demos de personajes en aplicaciones de entretenimiento donde el dominio cerrado del guion es una ventaja, no una limitación.
- Estudio de fine-tuning conversacional: sirve como ejemplo reproducible de ajuste fino de DialoGPT con un dataset pequeño en formato CSV, útil para quien quiera replicar el flujo con Transformers 4.9.2.
- Generación de fan fiction asistida: puede producir líneas coherentes con el tono de la serie para borradores o guiones alternativos, siempre que el usuario acepte la estrechez temática.
- Benchmark educativo de perplejidad y sobreajuste: el valor reportado de 1.42 permite ilustrar en clases o tutoriales cómo un corpus pequeño produce métricas engañosamente buenas.
- Prototipado rápido de chatbots con licencia permisiva: al ser MIT y de 345M parámetros, puede desplegarse en entornos de desarrollo con recursos modestos para validar pipelines de inferencia antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico reportado por el autor es una perplejidad de evaluación de 1.42, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1.4 GB de pesos más overhead, aproximadamente 2-3 GB en total.
- VRAM estimada en fp16: alrededor de 700 MB de pesos, factible en GPUs consumer de gama media.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100); el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: Transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAttORi/DialoGPT-Medium-zerotwo | 345M | No disponible (base: 1024) | Chat en personaje (Zero Two) | MIT | Hugging Face |
| microsoft/DialoGPT-medium | 345M | 1024 tokens | Chat generalista en inglés | MIT | Hugging Face |
| microsoft/DialoGPT-small | 117M | 1024 tokens | Chat generalista en inglés | MIT | Hugging Face |
| microsoft/DialoGPT-large | 762M | 1024 tokens | Chat generalista en inglés | MIT | Hugging Face |

El modelo de HAttORi se distingue de la familia DialoGPT original únicamente por el ajuste fino al guion de la serie; en parámetros, contexto y licencia coincide con DialoGPT-medium, pero su dominio es mucho más estrecho.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado con el guion de una sola serie, su vocabulario y temas son muy limitados y falla en conversación general.
- Sobreajuste: la perplejidad de 1.42 indica memorización del corpus; puede repetir líneas literales del guion o responder de forma incoherente a preguntas fuera de contexto.
- Riesgo de alucinación: alto fuera del dominio de la serie, ya que el modelo no tiene conocimiento general fiable.
- Sin filtrado de seguridad adicional más allá del que aporta el modelo base; no apto para producción sin capas de moderación.
- Idioma: únicamente inglés; no se garantiza comportamiento en castellano.
- Restricciones legales: el guion pertenece a sus titulares de derechos; el autor lo describe como proyecto personal no comercial, aunque la licencia declarada sea MIT. Conviene revisar el uso comercial con cautela.
- No hay documentación sobre cuantizaciones, contexto efectivo tras el fine-tuning ni evaluación comparativa con métricas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HAttORi/DialoGPT-Medium-zerotwo
- Modelo base: https://huggingface.co/microsoft/DialoGPT-medium
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/thidaz/draling-in-the-franxx-216-script
