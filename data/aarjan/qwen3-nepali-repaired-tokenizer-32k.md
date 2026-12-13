# Aarjan/Qwen3-Nepali-Repaired-Tokenizer-32k

## Resumen

Qwen3-Nepali-Repaired-Tokenizer-32k es un tokenizer para la familia Qwen3, publicado por Aarjan (Naamche Labs), que extiende el vocabulario original con 32.000 merges en nepalí y repara la regex de pre-tokenización para que las marcas combinantes del devanagari (signos vocálicos, virama, anusvara, etc.) permanezcan dentro de las palabras. No se distribuyen pesos de modelo: el repositorio contiene únicamente el tokenizer, y su uso requiere redimensionar las embeddings del modelo base Qwen/Qwen3-1.7B-Base a 183.669 filas e inicializar las nuevas filas antes de continuar el preentrenamiento.

El problema que aborda es concreto: el tokenizer original de Qwen3 fragmenta el nepalí de forma ineficiente, con una ratio de tokens nepalí/inglés de 4,42x en FLORES-200 devtest, que este tokenizer reduce a 1,01x. La innovación clave es que la reparación preserva exactamente los ids de tokens del inglés (idénticos en las 1.012 frases del devtest inglés) y es lossless sobre el texto nepalí e inglés de evaluación, algo que las extensiones de vocabulario convencionales no garantizan.

Es relevante porque documenta, con experimentos de preentrenamiento continuado a pequeña escala, que la extensión de vocabulario basada en merges se atasca en el pre-tokenizer, y propone una reparación que mantiene el comportamiento del inglés. Aun así, el propio autor advierte que en sus experimentos mantener el vocabulario original siguió siendo la mejor opción en bits por byte sobre nepalí retenido, por lo que debe leerse el paper antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (byte-level) con pre-tokenizer regex reparado; pensado para modelos transformer Qwen3 |
| Parametros totales | No aplica (solo tokenizer; el modelo base Qwen3-1.7B-Base tiene 1,7 mil millones) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al tokenizer; depende del modelo base Qwen3-1.7B-Base (no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No aplica (tokenizer) |
| Idiomas soportados | Nepalí (ne) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros de tokenizer de Hugging Face (tokenizer.json, tokenizer_config.json); sin pesos de modelo |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario de Qwen3 y aplica dos cambios: (1) reparación de la regex de pre-tokenización para que las marcas combinantes del devanagari no se separen de la palabra a la que pertenecen, y (2) extensión del vocabulario con 32.000 merges nepalíes añadidos mediante BPE continuado. Los nuevos ids comienzan en 151669 y todos los ids originales, incluidos los tokens especiales, permanecen inalterados. El resultado es un vocabulario de 183.669 entradas.

La inicialización recomendada de las nuevas filas de embedding es la media de las filas constituyentes de cada nuevo token (implementada en `box/init_model.py` del repositorio del proyecto), seguida de preentrenamiento continuado. `tokenizer_config.json` fija `tokenizer_class` a `PreTrainedTokenizerFast` de forma deliberada: clases específicas como `Qwen2Tokenizer` reconstruyen el pre-tokenizer a partir de un patrón hard-coded y desharían la reparación de forma silenciosa. El trabajo se describe en el preprint de Chaudhary (Naamche Labs, 2026), con código, datos y pre-registro en el repositorio de GitHub enlazado.

## Capacidades

- Tokenización eficiente de nepalí: reduce la ratio de tokens nepalí/inglés de 4,42x a 1,01x en FLORES-200 devtest.
- Preservación exacta del inglés: los ids de tokens ingleses son idénticos al tokenizer original en las 1.012 frases del devtest inglés.
- Tokenización lossless sobre el texto nepalí e inglés de evaluación.
- Invariancia para entradas sin marcas combinantes ni caracteres devanagari: sus ids no cambian (Proposición 1 del paper).
- Compatibilidad con la familia Qwen3 mediante redimensionado de embeddings y preentrenamiento continuado.
- Menos pasos de decodificación: menos de la mitad que la extensión estándar sobre texto nepalí de referencia y aproximadamente un tercio menos sobre las generaciones de los propios modelos.
- No incluye capacidades de generación, tool calling, agentes ni visión: es exclusivamente un tokenizer.

## Casos de uso

- Preentrenamiento continuado de Qwen3 en nepalí: redimensionar las embeddings del modelo base a 183.669 filas, inicializar las nuevas filas con la media de sus constituyentes y continuar el entrenamiento con este tokenizer para mejorar la eficiencia de tokenización del nepalí.
- Reducción de coste de inferencia en nepalí: al pasar de 4,42x a 1,01x tokens por unidad de texto, se reduce el número de tokens procesados y, con ello, el coste computacional en pipelines de generación en nepalí.
- Sistemas bilingües nepalí-inglés: la preservación exacta de los ids ingleses permite reutilizar infraestructura y prompts en inglés sin cambios, añadiendo solo el soporte nepalí.
- Investigación en extensión de vocabulario: sirve como artefacto reproducible (arm R2 del paper) para estudiar el efecto del pre-tokenizer en la calidad de la extensión de vocabulario.
- Evaluación de tokenizers: útil para comparar ratios de compresión y pasos de decodificación entre tokenizers en corpus nepalíes antes de comprometerse con un pipeline de entrenamiento.
- Despliegue de modelos Qwen3 adaptados a nepalí: integrable en flujos de Hugging Face `transformers` mediante `AutoTokenizer`, con la precaución de no cambiar `tokenizer_class`.

## Benchmarks y rendimiento

| Metrica | Tokenizer original | Este tokenizer |
|---|---|---|
| Ratio tokens nepalí/inglés (FLORES-200 devtest) | 4,42x | 1,01x |
| Ids ingleses idénticos (1.012 frases devtest) | Referencia | Idénticos |
| Lossless en devtest nepalí e inglés | No disponible | Sí |

Resultados de preentrenamiento continuado citados en la model card (bits por byte sobre nepalí retenido, experimentos pequeños con modelos de 1B y 0,6B, 2 GB de texto):

| Comparación | Resultado |
|---|---|
| Extensión de vocabulario (cualquier tipo) frente a vocabulario original | Peor bits por byte que mantener el vocabulario original |
| Este tokenizer frente a extensión estándar, a igualdad de bytes | Peor en nepalí, pero entrenó un 26 % menos de pasos |
| Este tokenizer frente a extensión estándar, igual número de pasos (dos semillas) en Qwen3 | Mejor por 0,010 bits por byte (también con learning rate más alto) |
| Este tokenizer frente a extensión estándar, igual número de pasos (dos semillas) en Llama 3.2 | Peor por 0,012 bits por byte |
| Pasos de decodificación frente a extensión estándar | Menos de la mitad en texto nepalí de referencia; aproximadamente un tercio menos en generaciones propias |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No aplica VRAM para el tokenizer en sí: el repositorio ocupa 0,0 GB y solo contiene ficheros de tokenizer.
- Para el modelo base Qwen3-1.7B-Base tras el redimensionado de embeddings a 183.669 filas, la VRAM depende del modelo y de la cuantización elegida; no se proporcionan cifras en la información disponible.
- GPU recomendadas: no disponibles para este artefacto; para el modelo base de 1,7B, una GPU consumer con suficiente VRAM para el modelo cuantizado sería suficiente, pero no se aportan datos concretos.
- Opciones de despliegue: integración vía `transformers` con `AutoTokenizer.from_pretrained("Aarjan/Qwen3-Nepali-Repaired-Tokenizer-32k")`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este tokenizer.
- Latencia y throughput: no disponibles; indirectamente, la reducción de pasos de decodificación (menos de la mitad en texto de referencia) sugiere menor latencia en generación nepalí, pero no se aportan medidas absolutas.

## Comparativa con modelos similares

| Aspecto | Este tokenizer | Tokenizer original de Qwen3 | Extensiones de vocabulario estándar |
|---|---|---|---|
| Tipo | Tokenizer BPE reparado + 32k merges nepalíes | Tokenizer BPE de Qwen3 | Tokenizer BPE con merges añadidos sin reparar pre-tokenizer |
| Ratio tokens nepalí/inglés | 1,01x | 4,42x | No disponible |
| Preservación de ids ingleses | Exacta en devtest | Referencia | No garantizada |
| Pasos de decodificación en nepalí | Menos de la mitad que extensión estándar | No disponible | Referencia |
| Licencia | Apache-2.0 | Apache-2.0 | Variable |
| Pesos de modelo incluidos | No | Sí (modelo base) | No |

## Limitaciones y advertencias

- Solo se distribuye el tokenizer, no los pesos del modelo; requiere redimensionar embeddings e inicializar las nuevas filas antes de continuar el preentrenamiento.
- En los experimentos del paper, mantener el vocabulario original dio mejores bits por byte sobre nepalí retenido que cualquier extensión de vocabulario, incluida esta.
- A igualdad de bytes, este tokenizer fue peor que la extensión estándar en nepalí, aunque entrenó un 26 % menos de pasos; a igualdad de pasos, superó a la extensión estándar en Qwen3 (0,010 bits por byte) pero quedó por detrás en Llama 3.2 (0,012).
- Los experimentos son pequeños (modelos de 1B y 0,6B, 2 GB de texto, una o dos semillas por brazo); el autor recomienda leer el paper antes de usarlo en un modelo de producción.
- El texto en otros alfabetos con marcas combinantes (hindi, tailandés, árabe vocalizado) se tokeniza de forma distinta al tokenizer original.
- No se debe cambiar `tokenizer_class` en `tokenizer_config.json`: hacerlo deshace la reparación de forma silenciosa.
- No hay datos publicados de benchmarks estándar ni de sesgos o alucinación para este artefacto.
- Licencia Apache-2.0, la misma que el tokenizer base de Qwen3; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Aarjan/Qwen3-Nepali-Repaired-Tokenizer-32k
- Repositorio del proyecto (código, datos y pre-registro): https://github.com/arjanchaudharyy/nepali-pretokenizer-repair
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
