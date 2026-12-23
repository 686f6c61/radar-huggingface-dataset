# Fastumkruk/evenpulse-flash-1b-gguf

## Resumen

EvenPulse-Flash 1B (checkpoint d16p4) es un modelo de lenguaje de tipo Mixture of Experts (MoE) entrenado desde cero por el autor Fastumkruk y publicado en Hugging Face en formato GGUF. Cuenta con 16 capas, 32 expertos con enrutamiento top-4 mas un experto compartido, sesgo de router aprendido y atencion RoPE NEOX. El total de parametros declarado en los metadatos del Hub es de 940.049.688, aproximadamente 940 millones.

Su rasgo diferencial es la honestidad calibrada: el autor afirma que el modelo responde "no lo se" en lugar de confabular, con 27/30 y 23/30 aciertos en dos baterias de 30 preguntas y cero confabulaciones en preguntas trampa sobre entidades inexistentes. Se presenta explicitamente como un artefacto de investigacion para estudiar donde se rompe el escalado de comportamiento en modelos de ~1B, no como un modelo listo para produccion.

La relevancia actual es limitada pero concreta: es un ejemplo reproducible de entrenamiento MoE from-scratch a escala pequena, publicado junto a su historial de entrenamiento completo, y requiere un fork especifico de llama.cpp porque la arquitectura `evenpulse-flash` no existe en llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 16 capas, 32 expertos con top-4 routing + experto compartido, router bias aprendido, RoPE NEOX |
| Parametros totales | 940.049.688 (~940 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso arranca llama-server con `-c 2048`) |
| Tipos de cuantizacion | fp16 (unico fichero publicado, 1.88 GB) |
| Idiomas soportados | no disponible (la model card esta en ingles y ruso, sin declarar idiomas del modelo) |
| Licencia | MIT |
| Formato de pesos | GGUF (`evenpulse-flash-d16p4-fp16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE entrenado from-scratch. La configuracion declarada por el autor es de 16 capas, 32 expertos con enrutamiento top-4 mas un experto compartido, sesgo de router aprendido y atencion RoPE NEOX. El checkpoint publicado corresponde a la iteracion d16p4, que el autor identifica como el checkpoint final de la serie.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Tampoco se detalla el regimen de computo ni el hardware de entrenamiento. El autor si menciona que el artefacto se publica junto a su historial de entrenamiento completo, lo que sugiere que el proceso es reproducible a partir del repositorio del autor, aunque esos datos no aparecen en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` aparece en los metadatos del Hub.
- Calibracion de incertidumbre: el autor reporta que el modelo responde "no lo se" en lugar de inventar, con cero confabulaciones en preguntas sobre entidades inexistentes.
- Razonamiento basico de preguntas y respuestas: 27/30 y 23/30 en dos baterias de 30 preguntas segun el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card esta en ingles y ruso, pero no se declara el soporte de idiomas del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Codigo y matematicas: el autor advierte explicitamente que la aritmetica y algunos hechos "flotan" a esta escala.

## Casos de uso

- Investigacion sobre calibracion y confabulacion: el modelo sirve como sujeto de pruebas para medir tasas de "no lo se" frente a respuestas inventadas en preguntas trampa, comparando con modelos de tamano similar.
- Estudio de escalado de comportamiento en MoE pequenos: permite analizar como se degradan razonamiento, aritmetica y recuperacion de hechos al reducir el modelo a ~940 M de parametros con 32 expertos.
- Reproduccion de entrenamiento from-scratch: util para validar pipelines de entrenamiento MoE a baja escala y comparar decisiones de diseno (top-4, experto compartido, router bias) contra el historial publicado.
- Prototipado de inferencia GGUF con arquitecturas no estandar: sirve para probar el fork de llama.cpp del autor y validar el flujo de conversion a GGUF de una arquitectura MoE propia.
- Base para experimentos de destilacion o fine-tuning: al ser MIT y de ~940 M, puede actuar como punto de partida para experimentos academicos de ajuste con datasets pequenos.
- Demostraciones de honestidad en entornos educativos: util como ejemplo didactico de como un modelo pequeno puede priorizar abstenerse frente a alucinar, en charlas o talleres sobre fiabilidad de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son los reportados por el autor en la model card:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Bateria A (30 preguntas) | 27/30 | Segun el autor, checkpoint d16p4 |
| Bateria B (30 preguntas) | 23/30 | Segun el autor, checkpoint d16p4 |
| Preguntas trampa sobre entidades inexistentes | 0 confabulaciones | Segun el autor |

No se especifica la composicion de las baterias, el metodo de evaluacion ni el prompt utilizado, por lo que estos numeros no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: el unico fichero publicado es fp16 de 1.88 GB, por lo que la inferencia en fp16 requiere aproximadamente 2 GB de VRAM mas el overhead de contexto y del servidor (del orden de 2,5-3 GB en total).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en fp16; tambien cabe en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna (GTX 1650 4 GB en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: unicamente el fork de llama.cpp del autor (`fastumkruk/evenpulse-flash-llama.cpp`), ya que llama.cpp estandar no reconoce la arquitectura `evenpulse-flash`. El ejemplo de la model card usa `llama-server -m evenpulse-flash-d16p4-fp16.gguf --port 8137 -c 2048`. No hay soporte declarado en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de MoE de ~1B de parametros totales, donde alternativas conocidas del ecosistema open source incluyen modelos como OLMoE-1B-7B o Qwen1.5-MoE-A2.7B, pero no se han facilitado cifras de parametros, contexto, rendimiento ni licencia de esas alternativas en esta busqueda, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvenPulse-Flash 1B (d16p4) | ~940 M | no disponible | MIT | GGUF en Hugging Face |
| Alternativas MoE ~1B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala muy reducida: el propio autor advierte que la aritmetica y parte del conocimiento factual "flotan" a esta escala; no es apto para tareas que requieran precision numerica o conocimiento enciclopedico.
- Riesgo de alucinacion: aunque el autor reporta cero confabulaciones en preguntas trampa, no hay evaluacion independiente ni conjuntos de datos publicos que respalden esa cifra; en produccion debe asumirse riesgo de error factual.
- Sesgos conocidos: no disponible; no se ha publicado analisis de sesgos.
- Idiomas: no se declara el conjunto de idiomas soportados, por lo que no debe asumirse multilingue.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor lo describe como artefacto de investigacion, no como modelo de produccion.
- Dependencia de un fork: la arquitectura no es compatible con llama.cpp estandar ni con otros runners habituales; el despliegue depende del mantenimiento del fork del autor.
- Contexto: no se declara la longitud de contexto entrenada; el ejemplo de uso configura 2048 tokens, lo que sugiere un contexto efectivo corto.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con metadatos minimos; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Fastumkruk/evenpulse-flash-1b-gguf
- Fork de llama.cpp del autor: https://github.com/fastumkruk/evenpulse-flash-llama.cpp
- Paper: no disponible
- Blog o demo: no disponible
