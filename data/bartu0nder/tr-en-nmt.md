# Bartu0nder/tr-en-nmt

## Resumen

`Bartu0nder/tr-en-nmt` es un modelo de traducción automática neuronal turco-inglés desarrollado por Bartu Önder dentro de un proyecto de investigación que implementa y entrena la arquitectura Transformer desde cero. El repositorio contiene dos variantes en formato CTranslate2 (int8_float16): un modelo `student` destilado de 23,0 millones de parámetros (6 capas de encoder y 2 de decoder) y un modelo `teacher` de 35,6 millones de parámetros (6 capas de encoder y 6 de decoder). El objetivo declarado es el estudio de tokenizadores, destilación, cuantización y serving sobre una tarea de traducción de pequeño tamaño, no la producción.

El modelo resuelve la traducción unidireccional de turco a inglés y se apoya en el corpus de noticias SETimes de WMT16, con 205.109 pares de frases tras la limpieza. Su relevancia es fundamentalmente didáctica: sirve como referencia reproducible de un pipeline completo de NMT (entrenamiento, destilación, conversión a CTranslate2 y evaluación con sacreBLEU) y permite experimentar con inferencia eficiente en CPU.

Se distribuye bajo licencia CC-BY-SA-4.0, coherente con la licencia del compilador del corpus de entrenamiento, y requiere las librerías `ctranslate2`, `sentencepiece` y `huggingface_hub` para su carga. El tamaño total del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (implementación propia desde cero) |
| Parametros totales | 23,0 M (`student`) / 35,6 M (`teacher`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima definida en `bundle.json`, no publicada) |
| Tipos de cuantizacion | int8_float16 (pesos en CTranslate2); en CPU se computa en un tipo soportado próximo a int8_float16 |
| Idiomas soportados | turco (tr) → inglés (en), unidireccional |
| Licencia | CC-BY-SA-4.0 (pesos); código MIT |
| Formato de pesos | CTranslate2 (int8_float16), tokenizador SentencePiece |

## Arquitectura y entrenamiento

Ambos modelos son Transformers encoder-decoder entrenados desde cero dentro del proyecto `tr-en-nmt-lab`. El `teacher` emplea 6 capas de encoder y 6 de decoder (35,6 M de parámetros); el `student` es un modelo destilado con 6 capas de encoder y solo 2 de decoder (23,0 M de parámetros), entrenado sobre las traducciones del `teacher` para las mismas fuentes. El tokenizador es SentencePiece y los pesos se distribuyen ya convertidos a CTranslate2 en int8_float16.

Los datos de entrenamiento provienen de WMT16 turco-inglés (corpus de noticias SETimes), con 205.109 pares de frases tras la limpieza. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación; el proceso es exclusivamente supervisado más destilación. La decodificación se realiza con beam search, con parámetros (`beam_size`, `length_penalty`, `patience`, `max_length`) almacenados en el fichero `bundle.json` de cada directorio. Los resultados reportados proceden de una única semilla de entrenamiento por modelo.

## Capacidades

- Traducción automática unidireccional de turco a inglés, a nivel de frase.
- Inferencia eficiente en CPU y GPU mediante CTranslate2 con pesos int8_float16.
- Decodificación con beam search configurable (beam size, length penalty, patience).
- Destilación de conocimiento: el `student` reproduce el comportamiento del `teacher` con menos parámetros y menor latencia.
- Tokenización SentencePiece integrada, con manejo explícito de tokens especiales (`</s>`, `<pad>`, `<s>`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada estrictamente al par tr-en.

## Casos de uso

- Estudio académico de pipelines NMT: reproducción completa del flujo entrenamiento → destilación → cuantización → evaluación con sacreBLEU, útil en cursos y trabajos de investigación sobre traducción automática.
- Benchmark de serving en CPU: comparar latencia y throughput de CTranslate2 en int8_float16 frente a otros runtimes (ONNX Runtime, PyTorch nativo) usando un modelo pequeño como referencia controlada.
- Experimentos de destilación: analizar la brecha de calidad entre `student` (23,0 M, BLEU 16,57) y `teacher` (35,6 M, BLEU 16,44) para estudiar el equilibrio tamaño/calidad en tareas de traducción.
- Prototipado de interfaces de traducción: integrar el modelo en demos locales o notebooks para validar la experiencia de usuario antes de migrar a un sistema de mayor calidad.
- Evaluación de tokenizadores: comparar vocabularios SentencePiece y su impacto en BLEU/chrF++ sobre newstest2016.
- Docencia sobre cuantización: ilustrar el efecto de int8_float16 en la dependencia del batch (la traducción de una frase puede depender de las demás frases del lote).
- Pruebas de regresión de infraestructura: usar el modelo como carga ligera para validar despliegues de CTranslate2 en clústeres o contenedores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WMT16 newstest2016, configuración tr-en, split test, calculados con sacreBLEU (BLEU con tokenización 13a, chrF++ con word order 2) usando los ficheros CTranslate2 en GPU y beam search con los ajustes de `bundle.json`.

| Modelo | Parametros (M) | Tamano (MB) | BLEU | chrF++ |
|---|---|---|---|---|
| `student` (destilado, 6 enc / 2 dec) | 23,0 | 24 | 16,57 | 42,92 |
| `teacher` (6 enc / 6 dec) | 35,6 | 37 | 16,44 | 44,18 |

No se han publicado en la información disponible resultados comparativos con otros sistemas de traducción tr-en.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB con pesos int8_float16 (24 MB el `student`, 37 MB el `teacher`), más el overhead del runtime de CTranslate2.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo es tan pequeño que el cuello de botella será el lanzamiento de kernels, no la memoria. A100, H100, RTX 4090 o GPUs de gama baja funcionan sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor documenta explícitamente la inferencia en CPU con CTranslate2 en un tipo próximo a int8_float16.
- Opciones de despliegue: CTranslate2 (soporte nativo), con posibilidad de envolverlo en un servicio propio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de la familia Transformer generativa estándar.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (decenas de MB) se espera una latencia muy baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A modo de contexto cualitativo, se puede contrastar con sistemas NMT de mayor escala (por ejemplo, modelos tipo Marian o NLLB), pero sin cifras verificables no se ofrece una tabla comparativa.

| Modelo | Parametros | Contexto | BLEU tr-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Bartu0nder/tr-en-nmt` (`student`) | 23,0 M | no disponible | 16,57 (newstest2016) | CC-BY-SA-4.0 | Hugging Face |
| `Bartu0nder/tr-en-nmt` (`teacher`) | 35,6 M | no disponible | 16,44 (newstest2016) | CC-BY-SA-4.0 | Hugging Face |
| Modelos NMT de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad baja frente a sistemas preentrenados con grandes volúmenes de datos: se producen salidas fluidas pero incorrectas.
- Entrenado únicamente con noticias de una sola fuente (SETimes); el rendimiento en otros dominios probablemente será mucho peor.
- Dirección única turco → inglés; no soporta inglés → turco.
- No admite entradas que superen la longitud máxima del modelo (valor no publicado, definido en `bundle.json`).
- Con pesos int8_float16, la traducción de una frase puede depender de las demás frases del lote, lo que afecta a la reproducibilidad.
- CTranslate2 y el decoder original de PyTorch detienen la búsqueda beam de forma distinta, por lo que las salidas difieren en algunas frases aunque las probabilidades sean las mismas.
- Resultados reportados con una sola semilla de entrenamiento por modelo; no hay estimación de varianza.
- Uso previsto exclusivamente de investigación y demostración; el autor desaconseja su uso donde los errores de traducción importen.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir bajo la misma licencia las obras derivadas; además, la licencia no puede otorgar derechos que los datos originales no conceden (no se encontraron términos para los artículos originales).
- Riesgo de sesgos y alucinaciones inherente a un corpus de noticias limitado y a un modelo de pequeño tamaño; no se documenta evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/tr-en-nmt
- Código, informe y resultados: https://github.com/bartuonder/tr-en-nmt-lab
- Licencia CC-BY-SA-4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Dataset WMT16: https://huggingface.co/datasets/wmt/wmt16
