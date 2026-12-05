# BeardedMonster/gemma-3-1b-translate-best

## Resumen

gemma-3-1b-translate-best es un modelo de traduccion automatica ingles-africano desarrollado por BeardedMonster (bajo la marca Aletheia AI) a partir de google/gemma-3-1b-it. Se trata de un ajuste fino mediante SFT seguido de aprendizaje por refuerzo con GRPO sobre la arquitectura Gemma 3 de aproximadamente 1.000 millones de parametros, con el objetivo de cubrir la traduccion de ingles a un conjunto amplio de lenguas africanas, un nicho tradicionalmente desatendido por los modelos comerciales.

El modelo traduce exclusivamente desde el ingles y hacia 125 etiquetas de idioma, de las cuales 105 cuentan con datos de SFT y las otras 20 carecen de ellos, por lo que su salida en esos idiomas no es utilizable. La relevancia actual radica en que ofrece cobertura de decenas de lenguas africanas de bajos recursos con un modelo de tan solo 1B de parametros, desplegable en hardware modesto, y con resultados publicados en FLORES+ devtest (chrF++ 35,28; spBLEU 14,03; AfriCOMET 0,681), NTREX-128 (40,05) y MAFAND-MT (44,21).

La licencia permite uso comercial con atribucion obligatoria al autor y esta sujeta adicionalmente a los Terminos de Uso de Gemma 3 de Google. El modelo se distribuye en formato safetensors para transformers y es compatible con vLLM y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante gemma3_text) |
| Parametros totales | 999.885.952 (aproximadamente 1,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa max_model_len=4096 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles como origen; 125 etiquetas de destino africanas (105 con datos de SFT), entre ellas yoruba, hausa, igbo, pidgin, suajili, zulu, xhosa, afrikaans, amharico, somali, wolof, bambara, fulfulde, etc. |
| Licencia | other: uso comercial libre con atribucion obligatoria ("Translation models by Aletheia AI") y sujeta a los Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1,0B de parametros. Sobre esa base se aplico primero un ajuste supervisado (SFT) con pares de traduccion ingles-lengua africana para 105 de las 125 etiquetas de idioma, y posteriormente un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization), una variante de RLHF/RL que optimiza directamente una recompensa de traduccion sin necesidad de un modelo de recompensa separado. Los tags del repositorio confirman explicitamente el uso de GRPO y reinforcement-learning.

Una innovacion practica del diseno es el formato de salida: el modelo emite primero una etiqueta de idioma de un solo token (por ejemplo `<yor>`, `<hau>`) seguida de la traduccion. Estas etiquetas son tokens ordinarios, no especiales, por lo que sobreviven a skip_special_tokens=True y deben eliminarse con una expresion regular. El prompt debe incluir el nombre del idioma en ingles (por ejemplo "Yoruba"), no el codigo ISO, y el autor recomienda decodificacion greedy (do_sample=False o temperature=0) con max_new_tokens=256 para frases cortas y 768 para los benchmarks. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Traduccion unidireccional ingles a lengua africana, con 105 idiomas de destino efectivamente entrenados.
- Formato de salida estructurado: etiqueta de idioma de un token seguida de la traduccion.
- Generacion de texto breve y parrafos cortos; el autor recomienda dividir documentos largos en frases.
- Compatibilidad con decodificacion greedy y con penalizacion de frecuencia en vLLM para mitigar bucles de repeticion en entradas largas.
- Soporte de plantilla de chat propia de Gemma 3 (`<start_of_turn>` / `<end_of_turn>`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al par ingles-africano; no se documenta traduccion inversa ni entre lenguas africanas.

## Casos de uso

- Localizacion de interfaces y contenidos digitales: traduccion de cadenas de UI, correos y avisos desde el ingles a decenas de lenguas africanas con un unico modelo de 1B, lo que simplifica el pipeline frente a mantener un modelo por idioma.
- Atencion al cliente en mercados africanos: generacion de respuestas y mensajes de soporte en yoruba, hausa, igbo o suajili a partir de textos fuente en ingles, con despliegue en vLLM para servir peticiones en lote.
- Traduccion de documentacion tecnica y materiales educativos: division del documento en frases y traduccion secuencial con decodificacion greedy, adecuada para corpus de referencia y guias de formacion.
- Procesamiento por lotes de corpus multilingues: el ejemplo de vLLM del autor traduce una misma frase a cinco idiomas en un solo batch, lo que encaja en tareas de aumento de datos o creacion de datasets paralelos.
- Investigacion en lenguas de bajos recursos: punto de partida para evaluaciones comparativas (FLORES+, NTREX-128, MAFAND-MT) y para experimentos de ajuste fino adicional sobre una base ya entrenada con GRPO.
- Despliegue en hardware modesto: al tratarse de un modelo de 1B en bfloat16 (aproximadamente 2 GB de pesos), puede ejecutarse en una unica GPU consumer para traduccion de frases en tiempo casi interactivo.
- Traduccion de comunicaciones sanitarias o administrativas: mensajes cortos en lenguas como amharico, somali o wolof para campanas de informacion, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Cobertura |
|---|---|---|---|
| FLORES+ devtest | chrF++ | 35,28 | 54 idiomas |
| FLORES+ devtest | spBLEU | 14,03 | 54 idiomas |
| FLORES+ devtest | AfriCOMET | 0,681 | 40 idiomas |
| NTREX-128 | chrF++ | 40,05 | 24 idiomas |
| MAFAND-MT | chrF++ | 44,21 | 15 idiomas |

Resultados por idioma en FLORES+ devtest (chrF++, greedy): hausa 50,16; igbo 41,92; yoruba 31,97. Pidgin alcanza 51,52 en MAFAND. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para los pesos en bfloat16, mas memoria para el contexto y el cache KV; en la practica cabe en GPUs con 8 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060/4090) para inferencia interactiva; A100 o H100 solo necesarias para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (>= 4.56), vLLM (`vllm serve BeardedMonster/gemma-3-1b-translate-best --max-model-len 4096`) y text-generation-inference (tag text-generation-inference en el repositorio); endpoints compatibles con la API de OpenAI a traves de vLLM.
- Latencia y throughput: no se han publicado cifras concretas; el tamano de 1B y la decodificacion greedy sugieren latencias bajas por frase, pero no hay datos medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-translate-best | 1,0B | no disponible (ejemplo con 4096) | Traduccion EN a 105 lenguas africanas | Uso comercial con atribucion + terminos Gemma | Hugging Face, vLLM, TGI |
| google/gemma-3-1b-it (base) | 1,0B | no disponible | Modelo generalista multilingue | Gemma Terms of Use | Hugging Face |
| NLLB-200 (Meta) | 600M-54B | 512 tokens | Traduccion multilingue (200 idiomas) | CC-BY-NC (no comercial en la variante distribuida) | Hugging Face |

La comparativa con alternativas especializadas en lenguas africanas (por ejemplo, modelos de la familia AfroXLMR o NLLB ajustados) no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Traduccion solo en direccion ingles a lengua africana; no soporta traduccion inversa ni entre lenguas africanas.
- 20 de las 125 etiquetas carecen de datos de SFT, por lo que su salida es inutilizable segun el propio autor.
- Rendimiento desigual por idioma: yoruba obtiene chrF++ 31,97 frente a hausa 50,16, lo que refleja diferencias de recursos y calidad.
- Riesgo de bucles de repeticion en entradas largas; el autor recomienda frequency_penalty=0.1 en vLLM y dividir documentos en frases.
- Riesgo de alucinacion y de traduccion parcial en textos largos o dominios especializados; se recomienda revision humana en contextos criticos.
- El prompt debe usar el nombre del idioma en ingles, no el codigo ISO; un uso incorrecto degrada la salida.
- Licencia con atribucion obligatoria ("Translation models by Aletheia AI") y sujeta a los Gemma Terms of Use y Prohibited Use Policy; el uso comercial esta permitido pero condicionado.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- No hay datos publicados sobre cuantizaciones GGUF ni sobre rendimiento en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-1b-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Paper de referencia citado por el autor: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
