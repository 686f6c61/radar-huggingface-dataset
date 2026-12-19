# Indexnusrefather/Nyx-RP-9B-V2-Preview

## Resumen

Nyx-RP-9B-V2-Preview es un ajuste fino (LoRA) de tipo roleplay y razonamiento sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario Indexnusrefather bajo el nombre interno DSV-4.1 · RP-CoT. El objetivo declarado es el roleplay de formato largo, la consistencia de personaje y la generacion de prosa creativa con un modo de razonamiento previo a la escritura (chain-of-thought en personaje), entrenado sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT con datos generados por un modelo profesor DeepSeek V4.1 1017.

El adaptador se entrenó con el optimizador Muon sobre aproximadamente 100 millones de tokens en una sola epoca, con filas de dataset deliberadamente alargadas en lugar de un mayor numero de filas. Se distribuye como adaptador PEFT LoRA listo para fusionar con el base y para conversion a GGUF, con archivos LoRA separados que permiten ajustar la escala de aplicacion (1.0, 0.9-0.85, 0.8-0.7 y 0.6 o inferior).

Es relevante porque propone un enfoque poco comun en finetunes de roleplay: integrar tokens de razonamiento concisos y en personaje antes de la prosa, en lugar de entrenar solo sobre respuestas finales. El autor lo marca explicitamente como una version Preview que requiere retroalimentacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B nominales segun el nombre del modelo y el base Qwen3.5-9B; el recuento de parametros del adaptador no esta disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (builds de Unsloth para el base Qwen3.5-9B); el autor recomienda UD-Q3-K-XL como mejor relacion calidad/tamano |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT), GGUF (via merge y conversion) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parametros. El adaptador se entrena con el optimizador Muon y se distribuye en formato fusionable, de modo que puede integrarse en el modelo base y convertirse a GGUF usando los builds de Unsloth del base Qwen3.5-9B.

El entrenamiento se realizo sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT, con datos generados por un modelo profesor DeepSeek V4.1 1017 que incluyen tokens de razonamiento. La filosofia del dataset, segun el autor, fue priorizar la longitud de cada fila (contexto largo por muestra) en lugar de aumentar el numero de filas o usar un profesor mas costoso. Se procesaron mas de 100 millones de tokens en una sola epoca. El entrenamiento se llevo a cabo en un equipo domestico con una unica GPU RTX 5070 Ti.

La innovacion tecnica destacada es la herencia de un chain-of-thought conciso y en personaje, que trata el roleplay como una tarea de razonamiento previo a la prosa. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto creativo y prosa de formato largo orientada a roleplay.
- Razonamiento previo a la respuesta (chain-of-thought en personaje) heredado del modelo profesor.
- Consistencia de personaje y voz narrativa en conversaciones multi-turno.
- Escritura creativa en ingles.
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso fuera del roleplay: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Roleplay conversacional de formato largo: el modelo esta entrenado especificamente para mantener voz de personaje y coherencia narrativa en sesiones extensas, con razonamiento previo a la prosa que reduce las respuestas fuera de personaje.
- Generacion de ficcion interactiva y novelas por entregas: la filosofia de entrenamiento con filas largas favorece la continuidad narrativa en pasajes extensos y el mantenimiento de tramas a lo largo de varios turnos.
- Asistentes de escritura creativa: puede usarse como motor de borradores de dialogo y escenas con estilo consistente, ajustando la escala del LoRA (1.0 para maxima intensidad estilistica, 0.6 o menos para respuestas mas neutras).
- Prototipado de personajes para videojuegos narrativos: el adaptador puede fusionarse en el base y desplegarse con llama.cpp u Ollama en GGUF para integrarlo en motores de dialogo con presupuesto de VRAM reducido (UD-Q3-K-XL).
- Evaluacion de tecnicas de razonamiento en personaje: el modelo sirve como banco de pruebas para investigar como afecta el chain-of-thought conciso a la calidad de la prosa y a la consistencia de personaje.
- Generacion de datos sinteticos de roleplay: al heredar el estilo de razonamiento del profesor, puede emplearse para producir trazas de razonamiento y respuestas en personaje que alimenten otros finetunes.
- Despliegue en equipos de consumo: al ser un adaptador sobre un base de 9B cuantizable a GGUF, es viable en GPU consumer con cuantizaciones de 3 a 4 bits, aunque la calidad en Q3 depende del build UD de Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia del base Qwen3.5-9B en GGUF, la cuantizacion UD-Q3-K-XL (recomendada por el autor) reduce el peso a un rango de 3 bits por parametro, lo que permite inferencia en GPU consumer de 8-12 GB; cuantizaciones de 4 bits requieren aproximadamente 6-7 GB de pesos mas overhead de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una RTX 5070 Ti, lo que indica que el adaptador es entrenable en GPU consumer de gama alta.
- Cabe en GPU consumer: si, mediante GGUF cuantizado (Q3/Q4) del base fusionado con el LoRA.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama via GGUF, y despliegue con adaptadores LoRA PEFT sobre el base. vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-9B-V2-Preview | 9B (base Qwen3.5-9B) + LoRA | no disponible | Roleplay con chain-of-thought en personaje | apache-2.0 | Hugging Face, adaptador LoRA y GGUF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Otros finetunes de roleplay sobre Qwen 9B | 9B | no disponible | Roleplay y escritura creativa | variable | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la categoria generica de finetunes de roleplay.

## Limitaciones y advertencias

- Version Preview: el autor la describe como un lanzamiento temprano que requiere retroalimentacion y experimentacion; no es un modelo validado para produccion.
- Solo ingles: el modelo no declara soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; en tareas fuera del roleplay el comportamiento no esta caracterizado.
- Sesgos conocidos: no disponible.
- Intensidad del LoRA: a escala 1.0 el efecto puede ser demasiado intenso; el autor recomienda bajar a 0.9-0.85 o 0.8-0.7 para "aterrizar" el modelo, lo que implica probar escalas antes de fijar una configuracion.
- Licencia apache-2.0: permite uso comercial, pero la licencia del modelo base Qwen3.5-9B debe verificarse por separado antes de desplegar en produccion.
- Longitud de contexto: no disponible; aunque el entrenamiento priorizo filas largas, no se documenta la ventana efectiva soportada.
- Recuento de parametros sin verificar: el tamano de 9B proviene del nombre y del base, no de un recuento verificado del adaptador.
- Dataset y profesor: los datos provienen de un modelo profesor (DeepSeek V4.1 1017) cuyas condiciones de uso pueden afectar a la distribucion del dataset derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-V2-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Builds GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
