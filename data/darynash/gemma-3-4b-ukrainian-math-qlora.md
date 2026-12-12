# DarynaSh/gemma-3-4b-ukrainian-math-qlora

## Resumen

El modelo `DarynaSh/gemma-3-4b-ukrainian-math-qlora` es un adaptador QLoRA (LoRA cuantizado en 4 bits) entrenado sobre el modelo base `google/gemma-3-4b-it` para resolver problemas de matematicas escolares en ucraniano. Lo desarrolla DarynaSh en el marco de un curso de Inteligencia Artificial de la Universidad Catolica Ucraniana, y su proposito es acercar el razonamiento matematico del Gemma 3 4B instruct al curriculo de primaria ucraniano mediante ajuste supervisado.

El adaptador no modifica los pesos originales de Gemma 3 4B: anade 29.802.496 parametros entrenables (rango 16, alpha 32) que se cargan por encima del modelo base. El entrenamiento se realizo con 1.220 ejemplos de supervision con respuestas canonicas, cuantizacion NF4 con doble cuantizacion y una sola epoca, lo que lo convierte en un experimento academico ligero y reproducible mas que en un modelo de produccion.

Su relevancia es doble: por un lado demuestra el flujo completo de QLoRA sobre Gemma 3 en un idioma de bajos recursos como el ucraniano; por otro, aporta una evaluacion controlada (exact-match canonico sobre 306 problemas) que cuantifica la mejora del ajuste fino frente al modelo base, con y sin estrategia de razonamiento plan-and-solve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (adaptador: 29.802.496 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de google/gemma-3-4b-it) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion; compute dtype torch.bfloat16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible (sujeta a los terminos del modelo Gemma subyacente) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it` (revision 093f9f388b31de276ce2de164bdc2081324b9767), un transformer decoder-only de 4.000 millones de parametros. La capa LoRA usa rango 16, alpha 32 y dropout 0,05, con 29.802.496 parametros entrenables. El modelo base se carga cuantizado en NF4 con doble cuantizacion y se entrena en bfloat16.

El ajuste es de tipo supervisado (SFT) con 1.220 ejemplos de problemas de matematicas escolares ucranianas y completions canonicas de respuesta (answer-only). Se uso una sola epoca, learning rate 1e-4, batch efectivo de 16 y semilla 42. Solo se empleo el subconjunto de entrenamiento original; los ejemplos de validacion y test quedaron excluidos de la actualizacion de parametros. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ucraniano, heredada del modelo base instruct.
- Resolucion de problemas de matematicas escolares ucranianas con respuesta canonica (exact-match).
- Razonamiento paso a paso mediante la estrategia plan-and-solve (segun los resultados de validacion del autor).
- Respuesta directa en modo zero-shot.
- Soporte multilingue limitado al ucraniano en el ambito del ajuste (el modelo base conserva sus capacidades, pero no se documentan).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en el adaptador.

## Casos de uso

- Evaluacion academica de QLoRA: el adaptador sirve como referencia reproducible para comparar el efecto del ajuste fino sobre Gemma 3 4B en un idioma de bajos recursos, con metricas exact-match documentadas.
- Tutor de matematicas escolares en ucraniano: el modelo puede responder a problemas de primaria con formato de respuesta canonico, util en prototipos de asistencia educativa.
- Generacion de ejercicios resueltos: a partir de enunciados en ucraniano, produce la solucion final en el formato esperado, lo que facilita la creacion de bancos de problemas.
- Investigacion en adaptadores PEFT: al ser un adaptador pequeno (0,2 GB) y de bajo coste, permite experimentar con tecnicas de cuantizacion y LoRA sin grandes recursos.
- Pipeline de razonamiento plan-and-solve: integrable en flujos que primero planifican y luego resuelven, donde el autor reporta la mayor precision (93,46% en validacion).
- Base para fine-tuning posterior: puede servir como punto de partida para ampliar el dominio matematico o anadir otros idiomas, dado su bajo numero de parametros entrenables.

## Benchmarks y rendimiento

Resultados de validacion del autor: exact-match canonico sobre 306 problemas.

| Estrategia | Base NF4 | Fine-tuned NF4 |
|---|---:|---:|
| Zero-shot | 66,34% | 78,10% |
| Plan-and-solve | 90,85% | 93,46% |

Referencia adicional: el modelo original en BF16 sin cuantizar con plan-and-solve alcanzo 94,12%.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base cuantizado en NF4 requiere aproximadamente 3-4 GB de VRAM para inferencia, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en GPUs consumer con al menos 8 GB (RTX 3060, 4060, 4070) y en A100/H100 para mayor throughput.
- Cabe en GPU consumer: si, segun el tamano del modelo base cuantizado.
- Opciones de despliegue: PEFT con transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-ukrainian-math-qlora | Adaptador sobre 4B | No disponible | QLoRA matematicas ucraniano | Sujeta a Gemma | Hugging Face |
| google/gemma-3-4b-it | 4B | No disponible | Instruct generalista | Gemma | Hugging Face |
| Alternativas de matematicas en ucraniano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Puede producir calculos incorrectos, malinterpretar el enunciado o devolver la respuesta en un formato numerico no valido.
- Los resultados de validacion no garantizan correccion en problemas no vistos.
- Entrenado con solo 1.220 ejemplos y una epoca, lo que limita la generalizacion.
- Ambito restringido a matematicas escolares ucranianas; no cubre otros dominios ni idiomas de forma documentada.
- La licencia no esta declarada de forma explicita; el uso comercial queda sujeto a los terminos del modelo Gemma subyacente.
- Al ser un adaptador PEFT, requiere cargar el modelo base, lo que anade dependencia y coste de despliegue.
- Riesgo de sesgos heredados del modelo base, no evaluados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/DarynaSh/gemma-3-4b-ukrainian-math-qlora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
