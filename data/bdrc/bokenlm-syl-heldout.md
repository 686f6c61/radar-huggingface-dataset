# BDRC/BoKenlm-syl-heldout

## Resumen

BoKenlm-syl-heldout es un modelo de lenguaje n-grama (KenLM) de orden 5 sobre silabas tibetanas, desarrollado por BDRC a partir del corpus abierto BoCorpus (openpecha/BoCorpus). No es un modelo neuronal: es un modelo estadistico de n-gramas que estima la probabilidad de secuencias de silabas mediante suavizado Kneser-Ney modificado, empaquetado en un fichero binario de 160 MB que se carga con memoria mapeada.

Su proposito es servir de referencia evaluable: frente a BoKenlm-syl-wholeskt, que entrena con el corpus completo, esta variante excluye 62 textos (48 de test y 14 de desarrollo) listados en `heldout.tsv`, de modo que el rendimiento puede medirse sobre texto no visto. La tarea principal para la que se diseno es la desambiguacion de homofonos tibetanos (por ejemplo, distinguir བསྟན་པ de བརྟན་པ, que se pronuncian igual) y la correccion ortografica.

Es relevante ahora como componente determinista y ligero dentro de pipelines de edicion critica y normalizacion ortografica tibetana, donde se usa junto a modelos neuronales en herramientas como BoCritic y BoOrtho. El entrenamiento emplea 976 textos, unos 161 millones de silabas y shads, y el modelo solo observa ventanas de hasta cinco silabas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadistico n-grama de orden 5 (KenLM, Kneser-Ney modificado) |
| Parametros totales | No aplica (modelo n-grama; no disponible en numero de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | 5 silabas (orden 5 del n-grama) |
| Tipos de cuantizacion | No aplica; formato binario trie de 8 bits (`build_binary -a 22 -q 8 -b 8 trie`) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | CC0 1.0 (dominio publico) |
| Formato de pesos | `model.binary` (KenLM trie binario, 8 bits; 160 MB) |

## Arquitectura y entrenamiento

El modelo es un n-grama de orden 5 estimado con `lmplz -o 5 --discount_fallback --prune 0 0 1 1 1`, es decir, suavizado Kneser-Ney modificado con eliminacion de secuencias raras de 3, 4 y 5 silabas vistas una sola vez. El texto se tokeniza en silabas y shads separados por espacios; se descartan tsheg, espacios, digitos y otra puntuacion. Las lineas de entrenamiento tienen 1.000 silabas y no respetan fronteras de frase, por lo que la inferencia debe hacerse con `bos=False, eos=False`.

El corpus de entrenamiento son 976 textos de BoCorpus, aproximadamente 161 millones de silabas y shads. Se dejaron fuera los 62 textos de `heldout.tsv` (48 de test, 14 de desarrollo) y la coleccion "Pagen Project". No hay RLHF, DPO ni ajuste por instrucciones: el entrenamiento es puramente probabilista sobre texto sin anotar.

## Capacidades

- Puntuacion de probabilidad (log10) de secuencias de silabas tibetanas con KenLM.
- Desambiguacion de homofonos: elige entre grafias con la misma pronunciacion o pronunciacion cercana usando las cuatro silabas anteriores y posteriores.
- Correccion ortografica por sustitucion de silabas erroneas frecuentes en texto tibetano.
- Clasificacion y ranking de lecturas alternativas en edicion critica (integracion en BoCritic).
- Deteccion de grafias improbables mediante umbrales de puntuacion.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: no es un modelo generativo neuronal.
- Capacidad multilingue limitada a tibetano (codigo `bo`).

## Casos de uso

- Correccion ortografica de homofonos: con 0,1% de silabas correctas modificadas por error repara el 79% de errores de misma pronunciacion (53% en pronunciacion cercana); con 0,5% repara 93% y 78%. Se aplica a transcripciones digitalizadas antes de publicacion.
- Ranking de lecturas en edicion critica: BoCritic lo usa para ordenar las variantes propuestas por editores segun su verosimilitud estadistica en el corpus.
- Validacion de texto antes de entrenar modelos neuronales tibetanos: actua como filtro rapido de grafias anomales en corpus nuevos.
- Deteccion de errores de OCR o de digitacion en colecciones canonicas: puntuaciones muy bajas en secuencias de silabas senalan pasajes candidatos a revision manual.
- Desambiguacion de homofonos en busqueda y recuperacion: reescribir consultas o indexar variantes ortograficas con la grafia mas probable.
- Normalizacion en pipelines de conversion de formatos tibetanos: verificar que la tokenizacion en silabas y shads se mantiene consistente antes de pasar a otros modelos.
- Evaluacion reproducible sobre texto no visto: los 48 textos de test y 14 de desarrollo de `heldout.tsv` permiten medir la calidad de cualquier post-procesador tibetano contra una referencia publica.
- Reconstruccion de texto dañado: recuperar una silaba oculta entre vecinas conocidas (hasta 97,5% de acierto en homofonos en pasajes nuevos).

## Benchmarks y rendimiento

Las cifras publicadas en la model card se refieren a la tarea de recuperar la grafia correcta de una silaba oculta usando las cuatro silabas anteriores y posteriores:

| Metrica | Mismo sonido | Sonido cercano |
|---|---|---|
| Pasajes nuevos, grafia correcta encontrada | 97,5% | 92,8% |
| Todos los pasajes de test | 98,3% | 95,2% |
| Tomar siempre la grafia mas frecuente (pasajes nuevos) | 87,1% | 61,3% |

Rendimiento como corrector ortografico en pasajes nuevos:

| Silabas correctas cambiadas por error | Errores reparados (mismo sonido) | Errores reparados (sonido cercano) |
|---|---|---|
| 0,1% | 79% | 53% |
| 0,25% | 88% | 69% |
| 0,5% | 93% | 78% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K: el modelo no es un LLM generalista.

## Requisitos de hardware

- Inferencia en CPU: el fichero binario es de 160 MB y se carga con memoria mapeada, por lo que puede ejecutarse en cualquier maquina con ~0,2 GB de disco y memoria suficiente para el fichero mapeado.
- VRAM: no requiere GPU; no aplica.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. La biblioteca `kenlm` no tiene backend GPU.
- Cabe en cualquier consumer GPU o incluso en Raspberry Pi, aunque no se aprovecha la GPU.
- Opciones de despliegue: biblioteca Python `kenlm` con `huggingface_hub.hf_hub_download`; el binario tambien puede usarse con las herramientas CLI de KenLM (`query`, `filter`).
- Latencia y throughput: no disponibles en la model card. Al ser un trie binario de orden 5, la evaluacion por secuencia es microsegundos en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Orden / arquitectura | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| BoKenlm-syl-heldout (este) | KenLM 5-grama | 5 silabas | 976 textos, 62 en heldout | CC0 1.0 | Pensado para evaluacion sobre texto no visto |
| BoKenlm-syl-wholeskt | KenLM 5-grama | 5 silabas | Corpus completo BoCorpus | CC0 1.0 | Ve mas texto; no reserva test |
| Modelos neuronales tibetanos (p. ej. usados junto a BoOrtho) | Transformer | No disponible | No disponible | No disponible | Se comparan con KenLM en la correccion de homofonos |

No se dispone de datos de otros modelos n-grama tibetanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: aprende lo habitual en BoCorpus, mayoritariamente texto clasico y religioso; una grafia rara pero correcta puede puntuar menos que una comun.
- El corpus contiene errores ortograficos propios que el modelo ha aprendido.
- Contexto muy corto: ve como maximo cinco silabas a la vez, por lo que no captura dependencias de frase o discurso.
- Las metricas miden recuperacion de la grafia de un texto ya publicado, no la eleccion entre lecturas de distintas ediciones, que no se ha evaluado frente a editores humanos.
- El vocabulario tecnico (por ejemplo, recetas medicas) es donde mas falla.
- Requiere tokenizacion exacta: silabas y shads separados por espacios; tsheg, espacios, digitos y otra puntuacion se eliminan, y la puntuacion debe hacerse con `bos=False, eos=False`.
- No es un modelo generativo: no produce texto, no sigue instrucciones y no soporta tool calling ni agentes.
- Licencia CC0 1.0: permite uso comercial, modificacion y redistribucion sin restricciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BDRC/BoKenlm-syl-heldout
- Modelo hermano con corpus completo: https://huggingface.co/BDRC/BoKenlm-syl-wholeskt
- Dataset de entrenamiento: https://huggingface.co/datasets/openpecha/BoCorpus
- BoCritic (ranking de lecturas en edicion critica): https://github.com/WeBuddhist/BoCritic
- BoOrtho (correccion de homofonos): https://github.com/WeBuddhist/BoOrtho
- bophono (pronunciacion tibetana): https://github.com/buda-base/bophono
