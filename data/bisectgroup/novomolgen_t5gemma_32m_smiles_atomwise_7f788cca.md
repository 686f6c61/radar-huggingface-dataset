# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_7f788cca

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia T5Gemma, desarrollado por bisectgroup, orientado a la generación de moléculas representadas en formato SMILES con tokenización atomwise. Con 30,8 millones de parámetros y una anchura de modelo (`d_model`) de 384, se trata de un modelo compacto de tipo encoder-decoder (text2text-generation) pensado para tareas de diseño molecular y química computacional.

El checkpoint se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que la escala de lectura de logits debe aplicarse mediante el multiplicador `logit_mult = 384 / d_model` (en este caso igual a 1). El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la librería `transformers`.

Su relevancia radica en ser un modelo especializado y ligero para generación molecular, lo que permite desplegarlo en hardware modesto y experimentar con fine-tuning en dominios químicos específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 30.829.056 (~30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NovoMolGen se basa en la arquitectura T5Gemma, un transformer encoder-decoder derivado de la familia Gemma adaptado al paradigma T5. El checkpoint tiene una anchura de modelo `d_model = 384` y 30,8 millones de parámetros totales. La tokenización es atomwise sobre representaciones SMILES, lo que significa que la unidad de tokenización se corresponde con átomos y elementos estructurales de la molécula en lugar de caracteres o subpalabras genéricas.

El entrenamiento se realiza bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, de modo que la escala de lectura de logits es `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint concreto, `d_model = 384`, el multiplicador es 1. La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits sería incorrecta; se recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de moléculas en formato SMILES con tokenización atomwise.
- Modelo de dominio específico para química computacional y diseño molecular.
- Arquitectura encoder-decoder apta para tareas de traducción/secuencia a secuencia (text2text-generation).
- Compatible con la librería `transformers` y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no documentadas (el dominio es SMILES, no lenguaje natural).

## Casos de uso

- Generación de moléculas candidatas: el modelo puede producir representaciones SMILES de moléculas nuevas a partir de una condición o prefijo, útil en pipelines de descubrimiento de fármacos donde se necesita generar y filtrar candidatos rápidamente.
- Fine-tuning para química medicinal: al ser un modelo compacto de 30,8 M de parámetros, es viable reentrenarlo sobre conjuntos de moléculas de un dominio concreto (por ejemplo, inhibidores de una diana) en una sola GPU.
- Aumento de datos en química computacional: generación de moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Experimentación con parametrización muP: el checkpoint sirve como referencia para estudiar el escalado de modelos químicos bajo muP con `d_base = 384`.
- Prototipado en entornos con recursos limitados: su tamaño permite ejecutar inferencia en GPU de consumo y en CPU, adecuado para pruebas de concepto y validación de ideas antes de escalar a modelos mayores.
- Integración en pipelines de generación condicionada: al ser encoder-decoder, puede adaptarse a tareas de secuencia a secuencia como transformación de representaciones moleculares o completado de estructuras parciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~30,8 M de parámetros, en precisión completa (fp32) ocuparía aproximadamente 123 MB de pesos; en fp16/bf16, unos 62 MB. La VRAM total dependerá del tamaño de lote y de la longitud de secuencia, pero es inferior a 1 GB en configuraciones típicas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPU de consumo como RTX 3060, RTX 4090, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo y en CPU; es un modelo muy ligero.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen`), y potencialmente `llama.cpp` u otras herramientas si se convierte a GGUF, aunque no se documenta soporte oficial. Endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, existen modelos de lenguaje químico de tamaño similar (decenas de millones de parámetros) orientados a SMILES, pero no se aportan datos concretos para comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- La model card advierte de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`); hacerlo produce una temperatura efectiva incorrecta en anchuras distintas de 384. Cargar siempre mediante `load_novomolgen`.
- Modelo de dominio muy específico (SMILES atomwise); no es un modelo de propósito general y no debe usarse para tareas de lenguaje natural.
- Riesgo de alucinación molecular: como modelo generativo, puede producir SMILES sintácticamente inválidos o estructuras químicamente inestables; se recomienda validación con herramientas de quimioinformática (por ejemplo, RDKit) antes de su uso.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos químicos, puede reflejar sesgos de la distribución del dataset de entrenamiento.
- Limitaciones de contexto e idioma no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia.
- Para producción, es imprescindible aplicar el hook de escalado muP y validar las salidas químicamente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_7f788cca
