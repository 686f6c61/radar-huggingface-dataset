# guaran-ia/haikuaa-llama3.1-8b-soup

## Resumen

haikuaa-llama3.1-8b-soup es un modelo de lenguaje base para guaraní desarrollado por el proyecto GuaranIA, obtenido a partir de meta-llama/Meta-Llama-3.1-8B mediante preentrenamiento continuado (*continued pretraining*) y ampliación de vocabulario. El modelo es un *model soup*: la media uniforme de los pesos de cuatro modelos entrenados con la misma receta pero con distinto orden de los datos. No está ajustado para instrucciones ni cuenta con *safety tuning*, por lo que su función es continuar texto.

El proyecto aborda la falta de tecnología lingüística para el guaraní, una lengua de bajos recursos. Para ello amplía el tokenizador con 100 tokens nuevos aprendidos de texto en guaraní y entrena de forma selectiva los embeddings de entrada, la capa de salida, los dos primeros y los dos últimos bloques del transformer y la normalización final (aproximadamente el 24 % de los parámetros), dejando congelados los bloques intermedios.

Con 8.031.113.216 parámetros, ventana de contexto de 128 000 tokens heredada de Llama 3.1 y licencia Llama 3.1 Community, el modelo mejora de forma sustancial al Llama 3.1 8B original en tareas en guaraní: la media de MultiWikiQA F1 y Belebele pasa de 34,7 a 58,8 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con vocabulario ampliado en 100 tokens |
| Parametros totales | 8.031.113.216 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1 8B; no se indica en la model card que se haya modificado) |
| Tipos de cuantizacion | no disponible (la model card recomienda cargar en bfloat16, formato con el que se evaluó) |
| Idiomas soportados | gn (guaraní), es (español), en (inglés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama 3.1 8B. Se añadieron 100 tokens nuevos al vocabulario, aprendidos de texto en guaraní, con las filas nuevas de embedding y de salida inicializadas a partir de las piezas que sustituyen. El preentrenamiento continuado fue selectivo: se entrenaron los embeddings de entrada, la capa de salida, los dos primeros y los dos últimos bloques del transformer y la normalización final (en torno al 24 % de los parámetros), mientras que los bloques intermedios permanecieron congelados.

Los datos de entrenamiento suman aproximadamente 39 millones de palabras: un corpus central en guaraní de unos 26 millones de palabras (FineWeb2, HPLT, MADLAD-400, noticias paraguayas, Wikipedia en guaraní, el lado guaraní de corpus paralelos, transcripciones de voz, libros y otros textos), una muestra del 25 % de un conjunto sintético en guaraní (traducciones automáticas, texto generado por gramática y por LLM) y ejemplos extractivos de question answering en español (SQAC, 5 % de las palabras) e inglés (SQuAD, 10 %). El entrenamiento consistió en una época con bloques de 512 tokens, learning rate máximo de 5e-5 con warmup y decaimiento coseno. El modelo final es la media uniforme de cuatro modelos entrenados con esta receta que solo difieren en el orden de los datos.

## Capacidades

- Generación de texto en guaraní, español e inglés como modelo base (continuación de texto, no diálogo instruido).
- Mejora notable en tareas de comprensión lectora y razonamiento en guaraní respecto al Llama 3.1 8B original (MultiWikiQA, Belebele, Global-MMLU-Lite, MGSM, WNLI).
- Capacidad multilingüe limitada a los tres idiomas indicados: guaraní, español e inglés.
- No dispone de ajuste para instrucciones, tool calling, function calling ni uso como agente; al ser un modelo base, estas capacidades no están garantizadas.
- No se documentan capacidades de visión, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Continuación y generación de texto en guaraní: el modelo puede completar frases y párrafos en guaraní gracias al vocabulario ampliado y al preentrenamiento continuado, lo que lo hace adecuado como base para tareas de redacción y generación en esa lengua.
- Punto de partida para ajuste fino (SFT) en guaraní: al ser un modelo base con mejor rendimiento en guaraní que Llama 3.1 8B, sirve como inicialización para entrenar asistentes conversacionales o modelos instruidos en guaraní.
- Traducción y procesamiento de corpus paralelos: el modelo se entrenó con el lado guaraní de corpus paralelos y con textos en español e inglés, por lo que puede emplearse en tareas de traducción y alineación como base a ajustar.
- Evaluación de tecnología lingüística para lenguas de bajos recursos: permite reproducir y comparar métricas en guaraní (MultiWikiQA, Belebele, PIQA, Global-MMLU-Lite, MGSM, WNLI) frente a Llama 3.1 8B.
- Investigación en ampliación de vocabulario y preentrenamiento selectivo: el modelo documenta una receta concreta (100 tokens nuevos, congelación de bloques intermedios, model soup de cuatro ejecuciones) reproducible en otros idiomas de bajos recursos.
- Generación de material didáctico y textos divulgativos en guaraní: con un ajuste posterior o mediante prompting de continuación, puede apoyar la creación de contenidos en guaraní para educación y medios.
- Procesamiento de question answering extractivo multilingüe: el entrenamiento incluyó ejemplos de SQAC (español) y SQuAD (inglés), lo que aporta base para tareas de QA extractivo en esos idiomas.

## Benchmarks y rendimiento

Resultados en porcentaje (mayor es mejor), según la model card:

| Tarea | Este modelo | Meta-Llama-3.1-8B (sin tocar) |
|---|---:|---:|
| Media de MultiWikiQA F1 y Belebele accuracy | 58,8 | 34,7 |
| MultiWikiQA F1 | 55,7 | 30,6 |
| Belebele accuracy | 62,0 | 38,7 |
| gn-PIQA | 59,0 | 59,0 |
| gn-Global-MMLU-Lite | 46,2 | 38,2 |
| gn-MGSM (traducción nueva, aún no pública) | 30,9 | 13,0 |
| gn-WNLI | 42,9 | 40,8 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para los pesos (8 031 113 216 parámetros × 2 bytes), más memoria para el contexto y las activaciones, por lo que se recomienda al menos 24 GB para uso cómodo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto limitado; en GPUs de 16 GB requeriría cuantización, aunque la model card no documenta cuantizaciones probadas.
- Opciones de despliegue: transformers (librería indicada por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en guaraní | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guaran-ia/haikuaa-llama3.1-8b-soup | 8,03 B | 128 000 tokens (heredado de Llama 3.1) | Media MultiWikiQA/Belebele 58,8; gn-MGSM 30,9 | Llama 3.1 Community | Hugging Face |
| meta-llama/Meta-Llama-3.1-8B | 8,03 B | 128 000 tokens | Media MultiWikiQA/Belebele 34,7; gn-MGSM 13,0 | Llama 3.1 Community | Hugging Face |
| Otros modelos específicos para guaraní | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no está ajustado para instrucciones ni para diálogo; no debe esperarse un comportamiento de asistente sin ajuste posterior.
- No tiene *safety tuning*; el autor advierte explícitamente de esta ausencia.
- Riesgo de alucinación inherente a un modelo de 8 B sin ajuste alineado; no se han publicado evaluaciones de factualidad.
- Cobertura lingüística limitada a guaraní, español e inglés; el guaraní es una lengua de bajos recursos y el corpus de entrenamiento (unos 26 millones de palabras centrales) es reducido en comparación con lenguas de altos recursos.
- La ampliación de vocabulario en 100 tokens implica que los tokenizadores de Llama 3.1 originales no son intercambiables: hay que usar el tokenizador del repositorio.
- Restricciones de licencia: Llama 3.1 Community License y la Acceptable Use Policy de Meta; conviene revisar las condiciones para uso comercial y las obligaciones de atribución antes de desplegar en producción.
- El modelo se evaluó en bfloat16; no se documentan resultados con cuantizaciones, por lo que el rendimiento en formatos reducidos no está verificado.
- gn-MGSM se evaluó con una traducción nueva aún no pública, lo que dificulta la reproducción externa de esa métrica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guaran-ia/haikuaa-llama3.1-8b-soup
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B
- Licencia Llama 3.1 Community: LICENSE (referenciado en el repositorio del modelo)
- Acceptable Use Policy de Meta: USE_POLICY.md (referenciado en el repositorio del modelo)
