# Aarjan/Llama-3.2-Nepali-Repaired-Tokenizer-32k

## Resumen

Llama-3.2-Nepali-Repaired-Tokenizer-32k es un tokenizer derivado de Llama 3.2, desarrollado por Aarjan (Naamche Labs), que extiende el vocabulario original para mejorar el tratamiento del nepalí escrito en devanagari. No se distribuyen pesos de modelo: el repositorio contiene unicamente el tokenizer, pensado para acompanar un proceso de preentrenamiento continuado sobre un modelo base como meta-llama/Llama-3.2-1B. La innovacion principal no es la extension de vocabulario en si, sino la reparacion del pre-tokenizer: la regex se modifica para que las marcas combinantes del devanagari (signos vocales, virama, anusvara y similares) permanezcan dentro de las palabras en lugar de fragmentarlas.

El problema que aborda es concreto: en el tokenizer original de Llama 3.x, el texto nepalí consume aproximadamente 2,58 veces mas tokens que su equivalente en ingles segun FLORES-200 devtest. Con este tokenizer, la ratio nepalí/ingles baja a 1,01x, lo que reduce el coste computacional y mejora la eficiencia de contexto para texto nepalí. La extension anade 32.000 merges nepalíes mediante BPE continuado, con nuevos ids a partir de 128256, manteniendo intactos todos los ids originales, incluidos los tokens especiales.

Es relevante ahora porque documenta de forma reproducible un fallo habitual en las extensiones de vocabulario multilingues: los merges nuevos no rinden si el pre-tokenizer sigue partiendo las marcas combinantes. El autor publica codigo, datos y pre-registro, y advierte explicitamente de que, en sus experimentos de preentrenamiento continuado, mantener el vocabulario original siguio siendo mejor en bits por byte sobre nepalí, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (byte-level) con pre-tokenizer regex reparado y 32.000 merges nepalíes anadidos por BPE continuado; clase `PreTrainedTokenizerFast` |
| Parametros totales | no disponible (no se distribuyen pesos; el modelo base asociado es Llama-3.2-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base sobre el que se aplique) |
| Tipos de cuantizacion | no disponible (no aplica al tokenizer) |
| Idiomas soportados | nepalí (ne) e ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | no disponible; se distribuyen ficheros de tokenizer (vocabulario, merges y `tokenizer_config.json`) |
| Tamano del vocabulario | 160.256 ids (128.256 originales + 32.000 nuevos) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El componente es un tokenizer de subpalabras basado en BPE, no una red neuronal. La intervencion tecnica se divide en dos partes. Primero, se repara la regex del pre-tokenizer para que las marcas combinantes del devanagari no se separen de la palabra que las contiene, lo que evita que un mismo caracter se fragmente en unidades sin significado. Segundo, se anaden 32.000 merges nepalíes mediante BPE continuado, asignando nuevos ids a partir de 128256 y preservando sin cambios todos los ids originales, incluidos los tokens especiales.

El autor reporta que los ids de tokens para ingles son identicos a los del tokenizer original en las 1.012 frases del devtest ingles, y que el tokenizer es sin perdida (lossless) sobre el texto nepalí e ingles del devtest. La reparacion deja inalterados los ids de cualquier entrada sin marcas combinantes ni caracteres devanagari (proposicion 1 del paper). Como efecto colateral, el texto en otros sistemas de escritura que emplea marcas combinantes (hindi, thai, arabe vocalizado) se tokeniza de forma distinta. El uso previsto requiere redimensionar los embeddings del modelo a 160.256 filas e inicializar las nuevas filas, por ejemplo con la media de las filas constituyentes de cada token nuevo, y despues continuar el preentrenamiento.

## Capacidades

- Tokenizacion eficiente de nepalí en devanagari, con ratio nepalí/ingles de 1,01x frente a 2,58x del tokenizer original en FLORES-200 devtest.
- Preservacion exacta de los ids de tokens en ingles respecto al tokenizer original de Llama 3.2.
- Preservacion de todos los ids originales, incluidos los tokens especiales, lo que facilita la compatibilidad con modelos y pipelines existentes.
- Tokenizacion sin perdida sobre el texto nepalí e ingles del devtest.
- Reduccion de pasos de decodificacion: menos de la mitad que la extension estandar sobre texto nepalí de referencia y aproximadamente un tercio menos sobre las generaciones de los propios modelos.
- Integracion directa con `transformers` mediante `AutoTokenizer`, con `tokenizer_class` fijado a `PreTrainedTokenizerFast`.
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un tokenizer.

## Casos de uso

- Preentrenamiento continuado de Llama 3.2 para nepalí: se redimensionan los embeddings del modelo base a 160.256 filas, se inicializan las nuevas filas con la media de las filas constituyentes y se continua el entrenamiento con el tokenizer reparado, reduciendo el numero de tokens necesarios para representar el mismo texto.
- Adaptacion de modelos Llama 3.x a dominios con mucho texto devanagari (noticias, administracion publica, documentacion legal) donde la fragmentacion de marcas combinantes degrada la calidad de la tokenizacion y encarece el contexto.
- Investigacion sobre extension de vocabulario: sirve como brazo de comparacion reproducible (arm R2 del paper) frente a extension estandar y frente a mantener el vocabulario original en experimentos de bits por byte.
- Evaluacion de pre-tokenizers multilingues: permite medir el impacto de la reparacion de la regex sobre la fertilidad de tokens en nepalí sin tocar los ids de ingles, util para auditar otros idiomas con marcas combinantes.
- Reduccion de coste de inferencia en texto nepalí: al necesitar menos pasos de decodificacion, disminuye el tiempo de generacion y el consumo de contexto en despliegues con modelos ajustados con este vocabulario.
- Construccion de pipelines bilingues nepalí-ingles: la preservacion de los ids de ingles permite reutilizar herramientas, filtros y datasets existentes sin reindexar el corpus ingles.
- Analisis de fertilidad de tokens en corpus nepalíes: util para estimar presupuestos de entrenamiento y longitud efectiva de contexto antes de lanzar un preentrenamiento continuado.

## Benchmarks y rendimiento

| Metrica (FLORES-200 devtest) | Tokenizer original | Este tokenizer |
|---|---|---|
| Ratio de tokens nepalí/ingles | 2,58x | 1,01x |
| Ids de tokens en ingles identicos al original (1.012 frases) | referencia | identicos |
| Tokenizacion sin perdida (nepalí e ingles) | referencia | si |

Resultados de preentrenamiento continuado reportados por el autor (modelos de 1B y 0,6B, 2 GB de texto, una o dos semillas por brazo):

| Comparacion | Resultado |
|---|---|
| Extension de vocabulario (cualquier tipo) frente a vocabulario original | Peor bits por byte en nepalí retenido para la extension |
| Tokenizer reparado frente a extension estandar, a igualdad de bytes | Peor en nepalí, pero entreno un 26 % menos de pasos |
| Tokenizer reparado frente a extension estandar, a igualdad de pasos (Qwen3, dos semillas) | Mejor por 0,010 bits por byte, tambien con learning rate mas alto |
| Tokenizer reparado frente a extension estandar, a igualdad de pasos (Llama 3.2, dos semillas) | Peor por 0,012 bits por byte |
| Vocabulario original frente a cualquier extension | Mejor en todos los casos |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos: no requiere VRAM por si mismo. El coste de hardware depende del modelo base sobre el que se aplique.
- Para usar el tokenizer solo (tokenizacion y analisis de fertilidad) basta CPU y la libreria `transformers`; el repositorio ocupa 0,0 GB.
- Para preentrenamiento continuado con Llama-3.2-1B redimensionado a 160.256 filas de embedding, se requiere memoria suficiente para el modelo completo, el optimizador y los estados de entrenamiento; el autor no publica cifras concretas de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el modelo base de 1B, el entrenamiento continuado suele requerir GPU de datacenter (A100, H100) o consumer de gama alta con tecnicas de ahorro de memoria; no hay datos especificos del autor.
- Despliegue en inferencia: al ser un tokenizer, se integra en vLLM, TGI, llama.cpp u Ollama solo si el modelo desplegado ha sido entrenado con este vocabulario y embeddings redimensionados; no es un artefacto desplegable por si solo.
- Latencia y throughput: no disponible. El autor solo reporta que necesita menos de la mitad de pasos de decodificacion que la extension estandar sobre texto nepalí de referencia y cerca de un tercio menos sobre las generaciones de los modelos.

## Comparativa con modelos similares

| Criterio | Este tokenizer | Tokenizer original de Llama 3.2 | Extension estandar de vocabulario (referencia del paper) |
|---|---|---|---|
| Tipo | Tokenizer BPE con pre-tokenizer reparado y 32.000 merges nepalíes | Tokenizer BPE de Llama 3.2 | Tokenizer BPE con merges nepalíes sin reparar el pre-tokenizer |
| Ratio nepalí/ingles (FLORES-200 devtest) | 1,01x | 2,58x | no disponible |
| Ids de ingles | Identicos al original | Referencia | Identicos al original |
| Bits por byte en nepalí (preentrenamiento continuado) | Peor que el original; mejor que la extension estandar en Qwen3 a igualdad de pasos, peor en Llama 3.2 | Mejor en todos los casos | Peor que el original |
| Pasos de decodificacion en nepalí | Menos de la mitad que la extension estandar | no disponible | Referencia de comparacion |
| Licencia | Llama 3.2 Community License | Llama 3.2 Community License | no disponible |
| Disponibilidad | Hugging Face (solo tokenizer) | Hugging Face (modelo y tokenizer) | No publicado como artefacto independiente en la informacion disponible |

## Limitaciones y advertencias

- Solo se distribuye el tokenizer, no los pesos del modelo; no es utilizable para generar texto sin un modelo entrenado con el vocabulario extendido.
- En los experimentos del autor, extender el vocabulario de cualquier tipo dio peor bits por byte en nepalí retenido que mantener el vocabulario original; el autor recomienda leer el paper antes de confiar en este tokenizer para un modelo en produccion.
- A igualdad de bytes, el tokenizer reparado rindio peor en nepalí que la extension estandar, aunque entreno un 26 % menos de pasos.
- A igualdad de pasos, los resultados son mixtos: mejor que la extension estandar en Qwen3 (0,010 bits por byte) y peor en Llama 3.2 (0,012 bits por byte), con solo dos semillas por brazo.
- El texto en otros sistemas de escritura con marcas combinantes (hindi, thai, arabe vocalizado) se tokeniza de forma distinta al tokenizer original, lo que puede romper compatibilidad en pipelines multilingues.
- Los experimentos se limitan a modelos de 1B y 0,6B con 2 GB de texto; no hay evidencia publicada a mayor escala.
- Riesgo de sesgos y alucinacion: no aplica directamente al tokenizer, pero el modelo base Llama 3.2 hereda los sesgos y limitaciones de sus datos de entrenamiento.
- Restricciones de licencia: se rige por la Llama 3.2 Community License, con las condiciones de uso, politica de uso aceptable y requisitos de atribucion de Meta Platforms, Inc.; debe revisarse antes de uso comercial.
- `tokenizer_config.json` fija `tokenizer_class` a `PreTrainedTokenizerFast` de forma deliberada; cambiarlo puede romper el comportamiento esperado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aarjan/Llama-3.2-Nepali-Repaired-Tokenizer-32k
- Repositorio de codigo, datos y pre-registro: https://github.com/arjanchaudharyy/nepali-pretokenizer-repair
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Paper (preprint, Chaudhary, Naamche Labs, 2026): *Merge-Based Vocabulary Extension Stalls at the Pre-Tokenizer: An English-Preserving Repair for Nepali, Tested in Continued Pretraining*, referenciado en el repositorio de GitHub
- Licencia Llama 3.2: ficheros LICENSE y USE_POLICY.md incluidos en el repositorio del modelo
