# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a3aa4588

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado por bisectgroup para la generación de moléculas representadas en notación SMILES, con un enfoque "atomwise". Se trata de un checkpoint de 31,9 millones de parámetros construido sobre la arquitectura Qwen3 (transformer causal decoder-only) y distribuido en formato safetensors compatible con la librería `transformers`.

El modelo está entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este checkpoint concreto (`d_model = 384`), el multiplicador de lectura muP es exactamente 1 (`logit_mult = 384 / 384`), por lo que no requiere corrección de temperatura en la salida, aunque el autor recomienda cargarlo siempre mediante su utilidad `load_novomolgen` para mantener la compatibilidad con otros checkpoints de la familia.

Es relevante como pieza base de un pipeline de generación molecular: un modelo pequeño, de licencia Apache 2.0 y entrenado específicamente en dominio químico, adecuado para fine-tuning posterior, generación condicionada de moléculas y experimentos de química generativa en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parametros totales | 31.928.064 (aproximadamente 32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (dominio: notación SMILES / química) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 en configuración causal decoder-only, con `d_model = 384` y 31,9 millones de parámetros totales. El preentrenamiento se realiza en notación SMILES con un esquema "atomwise", lo que implica que la tokenización y la supervisión están orientadas a la generación token a token de átomos y enlaces de la molécula.

La innovación técnica destacable es el uso de maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, la escala de los logits de salida depende de la anchura del modelo (`logits = raw_logits * (384.0 / d_model)`), de modo que los hiperparámetros de entrenamiento (learning rate, inicialización) transfieren entre anchuras. Para este checkpoint `d_model = 384`, por lo que `logit_mult = 1` y la inferencia directa con `AutoModelForCausalLM` produce logits con la escala correcta; no obstante, el autor advierte de que no se debe muestrear directamente sin aplicar el multiplicador muP en checkpoints con `d_model != 384`, y recomienda usar `load_novomolgen`, que instala el hook de escalado automáticamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto en dominio químico: producción de cadenas SMILES válidas correspondientes a moléculas.
- Generación molecular atomwise: construcción secuencial de átomos y enlaces.
- Modelo base preentrenado: pensado como punto de partida para fine-tuning en tareas específicas de química generativa.
- Compatibilidad con el ecosistema `transformers` (carga estándar vía `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM`, con la salvedad del escalado muP).
- Compatibilidad con text-generation-inference y endpoints compatibles (según los tags del repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el dominio es SMILES, no lenguaje natural).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de bibliotecas moleculares: muestrear un gran número de SMILES candidatos a partir del modelo base para cribado virtual y filtrado posterior por propiedades (Lipinski, QED, etc.). Su tamaño de 32 M permite generar millones de moléculas en GPU consumer.
- Fine-tuning para generación condicionada: ajustar el checkpoint con datos etiquetados (por ejemplo, moléculas con alta afinidad o baja toxicidad) para tareas de diseño molecular dirigido, aprovechando que es un modelo base pequeño y de licencia permisiva.
- Exploración de espacio químico: usar la distribución aprendida por el modelo para analizar qué regiones del espacio SMILES son más probables y detectar sesgos del dataset de preentrenamiento.
- Prototipado rápido en investigación: validar pipelines de química generativa (tokenización atomwise, decodificación, validación con RDKit) en entornos con una sola GPU o incluso CPU, antes de escalar a modelos mayores.
- Generación de datos sintéticos para entrenamiento: producir moléculas sintéticas que sirvan como datos aumentados para entrenar clasificadores de propiedades o modelos de predicción de actividad.
- Integración en servicios de inferencia: desplegar el modelo mediante text-generation-inference o endpoints compatibles con la API de Hugging Face para experimentos reproducibles de generación molecular.
- Estudio de escalado muP: al ser un checkpoint con `d_model = 384` y `logit_mult = 1`, sirve como referencia para validar implementaciones de muP frente a checkpoints de mayor anchura de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64 MB en FP16/BF16 para los pesos (31,9 M de parámetros), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; el modelo no requiere A100, H100 ni RTX 4090. Una RTX 3060, T4 o incluso una GPU integrada es suficiente para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (carga estándar con `load_novomolgen` para el hook muP), text-generation-inference (tag `text-generation-inference` en el repo), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible; al tratarse de un modelo de 32 M, se espera latencia muy baja (milisegundos por secuencia corta en GPU), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 32m (este) | 31,9 M | no disponible | SMILES / química | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generación molecular (p. ej. modelos tipo ChemGPT, MolGPT) | no disponible | no disponible | SMILES / química | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas (parámetros, contexto, benchmarks o licencia de modelos comparables). La comparativa se limita a señalar que este checkpoint es un modelo base pequeño (32 M) de licencia Apache 2.0 dentro de la familia NovoMolGen.

## Limitaciones y advertencias

- Escalado muP obligatorio en checkpoints de otra anchura: aunque en este checkpoint `logit_mult = 1`, el autor advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP en checkpoints con `d_model != 384`; se recomienda cargar siempre vía `load_novomolgen`.
- Riesgo de generar SMILES inválidos: como modelo generativo de secuencias, puede producir cadenas que no correspondan a moléculas químicamente válidas; es necesario validar con RDKit u otra herramienta antes de usar las salidas.
- Sesgos del dataset de preentrenamiento: no se documenta la composición del dataset, por lo que se desconocen sesgos hacia ciertas clases de moléculas o regiones del espacio químico.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita el diseño de tareas que requieran condicionamiento largo (por ejemplo, prompts con muchas propiedades o historial extenso).
- Idiomas: el modelo está orientado a notación SMILES, no a lenguaje natural; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y atribución.
- Modelo base sin alineación documentada: no hay información sobre RLHF/DPO ni sobre filtrado de seguridad; no debe usarse como sistema autónomo sin validación química y de seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y poco validado por la comunidad, lo que implica menor evidencia empírica de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a3aa4588
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
