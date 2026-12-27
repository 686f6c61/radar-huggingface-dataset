# doooodaaaahhhh/UrduBot-Adapters

## Resumen

UrduBot-Adapters es un repositorio de adaptadores LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-0.5B, desarrollado por Abdullah Farooq y Huzaifa Ali Satti y publicado bajo el usuario de Hugging Face doooodaaaahhhh. Contiene cinco checkpoints LoRA de comparacion (v6_direct, v5, v4, v3_cpt y v3_direct) que corresponden a distintas variantes del estudio UrduBot, orientado a traduccion bilingue urdu-ingles y generacion de texto en esos dos idiomas.

El modelo resuelve el problema de adaptar un modelo base de 0,5 mil millones de parametros al dominio urdu-ingles mediante ajuste fino eficiente en parametros, sin necesidad de reentrenar el modelo completo. Su relevancia actual es metodologica: documenta sistematicamente el efecto de distintas estrategias (pretrenamiento continuo y fases supervisadas) sobre la calidad de traduccion, con evaluacion exploratoria en chrF++ y puntuacion de juez.

Se trata de adaptadores de un solo uso: el autor indica que debe cargarse un unico adaptador a la vez sobre el mismo modelo base. El tamano del repositorio es de 0,4 GB y los pesos se distribuyen en formato safetensors compatibles con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2 (Qwen2.5-0.5B) |
| Parametros totales | No disponibles para los adaptadores; modelo base Qwen2.5-0.5B con 0,49 mil millones de parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors (precisión float32 segun el ejemplo de la model card) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); el modelo base se carga en safetensors |

## Arquitectura y entrenamiento

Los adaptadores emplean LoRA sobre Qwen2.5-0.5B, un transformer denso de tipo decoder-only con atencion causal. El repositorio agrupa cinco variantes que documentan distintas combinaciones de entrenamiento: v3_direct (primera fase supervisada), v3_cpt (pretrenamiento continuo corto mas primera fase supervisada), v4 (pretrenamiento continuo corto mas dos fases supervisadas), v5 (pretrenamiento continuo completo con mezcla de instrucciones alternativa) y v6_direct (dos fases supervisadas sin pretrenamiento continuo).

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero indica que la evaluacion se ha realizado sobre 100 frases de NTREX por direccion para las metricas chrF++ de noticias (EN a UR y UR a EN) y sobre 60 prompts bilingues para la puntuacion de juez sobre 4. Las versiones empleadas en el ejemplo de ejecucion son torch 2.8.0, transformers 4.56.2, peft 0.17.1 y accelerate 1.10.1.

## Capacidades

- Generacion de texto en urdu e ingles con formato de chat (etiquetas `im_start`/`im_end`).
- Traduccion bilingue en ambas direcciones: ingles a urdu y urdu a ingles.
- Ajuste ligero de parametros (LoRA) sobre el modelo base Qwen2.5-0.5B, lo que reduce los requisitos de almacenamiento y de computo respecto al ajuste completo.
- Evaluacion comparativa entre variantes de entrenamiento para seleccionar el adaptador mas adecuado segun la direccion de traduccion o el grader de juez.
- Soporte de inferencia en un unico turno con generacion determinista (`do_sample=False`) y control de penalizacion de repeticion.
- No se documentan capacidades de tool calling, agentes, vision o audio en la informacion disponible.

## Casos de uso

- Traduccion ingles-urdu en entornos de bajo recurso: el modelo permite generar traducciones de noticias o textos cortos con un coste computacional reducido, al ejecutarse sobre un modelo base de 0,5 mil millones de parametros.
- Traduccion urdu-ingles para extraccion de informacion: la variante v5 obtiene el mejor chrF++ en esa direccion (33,06), lo que la hace util para normalizar textos en urdu antes de aplicar analisis posterior.
- Evaluacion comparativa de estrategias de ajuste fino: el repositorio permite reproducir el experimento sobre cinco variantes y medir el impacto del pretrenamiento continuo frente al ajuste directo en una tarea concreta.
- Docencia e investigacion en adaptadores PEFT: el repositorio es un ejemplo reproducible de uso de LoRA sobre Qwen2.5-0.5B con scripts de carga y generacion proporcionados.
- Prototipos de asistentes de traduccion en comunidades de habla urdu, con revision humana obligatoria dado el riesgo de errores en cifras y negaciones documentado en la model card.
- Integracion en pipelines de generacion de texto multilingue con requisitos de memoria bajos, gracias a la combinacion de un modelo base pequeno y adaptadores intercambiables.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (exploratorios, segun el autor):

| Subcarpeta | Entrenamiento | Noticias EN a UR (chrF++) | Noticias UR a EN (chrF++) | Juez / 4 |
|---|---|---:|---:|---:|
| v6_direct | Dos fases supervisadas sin pretrenamiento continuo | 24,12 | 29,30 | 2,40 |
| v5 | Pretrenamiento continuo completo y mezcla de instrucciones alternativa | 21,19 | 33,06 | 2,08 |
| v4 | Pretrenamiento continuo corto y dos fases supervisadas | 23,82 | 32,42 | 2,42 |
| v3_cpt | Pretrenamiento continuo corto y primera fase supervisada | 22,72 | 27,47 | 2,20 |
| v3_direct | Solo primera fase supervisada | 21,62 | 26,34 | 2,13 |

Las puntuaciones chrF++ se han medido sobre 100 frases de NTREX por direccion; la puntuacion de juez sobre 60 prompts bilingues. El autor califica estos resultados como exploratorios. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,5 mil millones de parametros en float32, se estima del orden de 2-3 GB para los pesos mas la sobrecarga de activaciones; los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien es viable en CPU, aunque con mayor latencia.
- Compatibilidad con GPU consumer: si, cabe en GPUs como GTX 1650 (4 GB), RTX 3050, RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: la model card documenta carga via Transformers con PEFT y accelerate; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Se indican referencias cualitativas:

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UrduBot-Adapters | Adaptadores sobre Qwen2.5-0.5B (0,5B) | No disponible | chrF++ 21,19-33,06 en noticias; juez 2,08-2,42 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos Qwen2.5-0.5B sin ajustar | 0,49B | Heredado del base | No disponible en esta ficha | Segun modelo base | Hugging Face |
| Modelos de traduccion especificos para urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card advierte de que los modelos pueden cambiar divisas y nombres propios, manejar mal la negacion y producir hechos incorrectos: se recomienda revision humana de las traducciones.
- Los experimentos cubren unicamente peticiones de un solo turno; no hay evidencia documentada de rendimiento en conversaciones multi-turno.
- Las puntuaciones de evaluacion son automatizadas y calificadas como exploratorias por el autor.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial de los adaptadores ni del modelo base; habria que verificarla antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente al modelo base de 0,5B, que no se mitiga con el ajuste LoRA.
- Solo se soportan urdu e ingles; no se documenta cobertura de otros idiomas.
- El repositorio debe cargarse con un unico adaptador a la vez; no esta disenado para combinar varias subcarpetas simultaneamente.
- La popularidad del modelo es nula en el momento de la ficha (0 descargas, 0 likes), lo que limita la evidencia comunitaria de uso en produccion.
- No hay informacion sobre sesgos documentados mas alla del aviso general de revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/doooodaaaahhhh/UrduBot-Adapters
- Adaptador final V6 (release separada): https://huggingface.co/doooodaaaahhhh/UrduBot-V6
- Demo comparativa en vivo: https://huggingface.co/spaces/doooodaaaahhhh/UrduBot-Lab
- Codigo: https://github.com/Abdullah-Farooq-5/UrduBot
- Informe tecnico (PDF): https://github.com/Abdullah-Farooq-5/UrduBot/blob/main/report/UrduBot.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
