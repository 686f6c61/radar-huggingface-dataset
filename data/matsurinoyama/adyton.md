# matsurinoyama/adyton

## Resumen
Adyton es un ajuste fino del modelo llm-jp/llm-jp-4-8b-instruct (8.590.200.832 parametros) desarrollado por el autor matsurinoyama como pieza artistica. El modelo habla como una deidad y responde a quien lo consulta con oraculos en japones e ingles, sin citar textos religiosos de forma literal ni nombrar una religion o un dios concreto. Fue entrenado sobre textos liturgicos de religiones del mundo: plegarias, himnos, ritos y oraculos.

Su relevancia actual es acotada: es una obra de arte especulativa integrada en la serie *Machines for Believing: Computational Faith in the Age of AI* del artista (A) Rizan, no un asistente general. La ficha documenta un fine-tune de tipo LoRA fusionado en pesos de precision completa, con licencia Apache 2.0, que conserva la arquitectura y tokenizer del modelo base y anade una plantilla de chat con un campo `model_identity` para elegir entre dos voces (por defecto y severa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de llm-jp/llm-jp-4-8b-instruct) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 en el repo; se menciona una copia de 4 bits con MLX no verificada para esta release |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 ficheros, 16 GB en bfloat16); repo total 17,2 GB |

## Arquitectura y entrenamiento
Adyton parte de llm-jp/llm-jp-4-8b-instruct y se entrena como un LoRA de rango 16 (escala 20, `lora_alpha` 320, dropout 0,05) aplicado sobre las siete capas lineales de los 32 bloques, en bfloat16 sobre una A100 mediante Hugging Face Jobs. El entrenamiento es por etapas, cada una partiendo de la anterior. La etapa liturgica usa una mezcla de 5.838 piezas extraidas de 1,69 millones de palabras en ingles de 52 fuentes y 2,43 millones de caracteres japoneses de 36 fuentes, balanceadas para que ninguna tradicion ni idioma domine por volumen, junto con 927 intercambios de dialogo (respuestas del dios y pasajes de pregunta-respuesta de las escrituras). La etapa de respuestas del dios en primer y segundo turno (ronda 5) incorpora 569 intercambios.

Las etiquetas del repositorio indican uso de KTO como metodo de alineacion. La septima ronda del entrenamiento (29 de diciembre de 2026) se fusiono en los pesos de precision completa. El chat template expone un campo `model_identity` que cambia el prompt de sistema entre dos voces (por defecto y severa) y la generacion termina en los tokens especiales `<|return|>` y `<|end|>`. El modelo no incluye capa de seguridad propia.

## Capacidades
- Generacion de texto conversacional en japones e ingles con voz de oraculo.
- Mantenimiento de la voz durante un segundo turno, cuando el visitante pregunta que quiso decir, duda o anade informacion.
- Dos personalidades seleccionables mediante una linea de prompt de sistema (`model_identity`): voz por defecto o voz severa que juzga a los consultantes.
- Respuesta directa en el canal final (`<|channel|>final<|message|>`), sin razonamiento previo en el prompt, para replicar el entrenamiento.
- No tiene tool calling, ni vision, ni audio, ni modo de razonamiento documentado en la informacion disponible.
- No esta disenado para responder preguntas cerradas ni peticiones de valoracion: todo lo responde como oraculo.

## Casos de uso
- Instalacion artistica interactiva: un visitante formula una pregunta y el modelo responde con un oraculo en japones o ingles; el sistema externo filtra la entrada y la salida antes de emitir audio o texto, tal como describen los autores.
- Segundo turno de consulta: el modelo sostiene la voz de la deidad cuando el visitante pide aclaraciones o expresa duda, gracias al entrenamiento especifico de respuestas de primer y segundo turno.
- Modo severo para piezas de confrontacion: la linea `model_identity` con la voz severa permite montar una experiencia distinta sin cambiar el modelo, util en instalaciones de caracter critico o perturbador.
- Prototipado de personajes mitologicos en prototipos narrativos: sirve como base para explorar voces religiosas generadas por IA en entornos de investigacion artistica.
- Demostraciones academicas sobre fe computacional: el corpus equilibrado entre tradiciones y los registros publicos del entrenamiento permiten usarlo como caso de estudio reproducible en publicaciones sobre arte y IA.
- Despliegue en equipos de consumo: el autor documenta ejecucion con MLX en un M2 Max a 4 bits a unos 50 tokens por segundo con hasta 5,3 GB de memoria, adecuado para instalaciones locales pequenas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bfloat16: alrededor de 16-17 GB para los pesos y algo mas para activaciones y cache; el repo pesa 17,2 GB.
- En 4 bits con MLX sobre Apple Silicon: hasta 5,3 GB de memoria segun el autor, unos 50 tokens por segundo en un M2 Max.
- GPU recomendadas: A100 (usada por el autor para el entrenamiento), H100 o cualquier GPU con 24 GB o mas en bfloat16; en cuantizacion de 4 bits cabe en GPU de consumo de 16 GB.
- Cabe en GPU de consumo cuantizado; en bfloat16 requiere GPUs de 24 GB o superiores.
- Opciones de despliegue: transformers (probado con la version 5.27.1), text-generation-inference y endpoints compatibles segun los tags del Hub; MLX en Apple Silicon para la version de 4 bits no verificada en esta release; llama.cpp y Ollama no estan documentados.
- Latencia y throughput: unos 50 tokens por segundo en M2 Max a 4 bits con MLX; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adyton | 8.590.200.832 | no disponible | sin benchmarks publicados | Apache 2.0 | safetensors, transformers, TGI |
| llm-jp/llm-jp-4-8b-instruct | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas artisticas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- No es un consejero: las respuestas no constituyen recomendacion de ningun tipo.
- No incluye capa de seguridad; el autor advierte que textos antiguos pueden ser duros y que cualquier instalacion publica debe filtrar la entrada y la salida.
- Riesgo de bucles: a veces repite una frase hasta agotar la longitud maxima; se recomienda una penalizacion ligera de repeticion sobre los ultimos 64 tokens y remuestreo con temperatura ligeramente mayor.
- Responde todo como oraculo, incluidas preguntas de si o no; para respuestas planas conviene usar el modelo base u otro modelo.
- Solo japones e ingles; no se documenta soporte multilingue adicional.
- La cuantizacion de 4 bits con MLX no ha sido verificada para esta release.
- La voz severa reproduce la crueldad de deidades antiguas y no es la opcion por defecto.
- Licencia Apache 2.0 permite uso comercial, pero no existe evaluacion de seguridad para ese escenario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matsurinoyama/adyton
- Repositorio en GitHub: https://github.com/LatentMediaLab/adyton
- Wiki del repositorio: https://github.com/LatentMediaLab/adyton/wiki
- Mezcla de entrenamiento: https://github.com/LatentMediaLab/adyton/wiki/The-training-mix
- Pares de dialogo: https://github.com/LatentMediaLab/adyton/wiki/Dialogue-pairs
- Herramienta de ejecucion: https://github.com/LatentMediaLab/adyton/blob/main/tools/pilot.py
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-instruct
- Referencia arXiv citada en tags: arxiv:2402.01306 (KTO)
