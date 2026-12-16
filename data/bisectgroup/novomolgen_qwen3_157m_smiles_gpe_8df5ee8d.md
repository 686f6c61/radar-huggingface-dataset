# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_8df5ee8d

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) orientado a la generación de moléculas representadas en notación SMILES. Lo publica el grupo bisectgroup en Hugging Face bajo licencia Apache 2.0 y está pensado como modelo base ("pretrained checkpoint") para tareas de química computacional y diseño molecular generativo.

Con 158.906.112 parámetros totales y un tamaño de repositorio de 0,6 GB, es un modelo compacto, adecuado para inferencia en GPU de consumo y para fine-tuning específico en dominios químicos. Su rasgo técnico más destacable es que se entrena bajo parametrización muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 0,5` en este checkpoint de `d_model = 768`) para obtener temperaturas de muestreo correctas.

No es un asistente conversacional generalista: su propósito es modelar la distribución de secuencias SMILES válidas y servir de punto de partida para generación y optimización de moléculas. La información pública disponible es escasa (sin model card extendida ni benchmarks), por lo que varios datos técnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 158.906.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No disponible (dominio químico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3, con `d_model = 768` en este checkpoint y un total de 158,9 millones de parámetros. Está entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo. Como consecuencia, los logits en la salida deben escalarse por `384 / d_model` (0,5 en este checkpoint) antes del muestreo; de lo contrario, la temperatura efectiva es incorrecta. El autor recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP, en lugar de usar directamente `AutoModelForCausalLM`.

El entrenamiento se orienta a modelado de lenguaje químico sobre secuencias SMILES, con el identificador `smiles_gpe_8df5ee8d` que sugiere un dataset o configuración específica de preentrenamiento. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado adicionales.

## Capacidades

- Generación de texto en el dominio químico, concretamente secuencias SMILES que representan moléculas.
- Modelado de lenguaje causal autoregresivo apto para muestreo, completado y fine-tuning.
- Capacidad de servir como modelo base para tareas de diseño molecular generativo.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (el dominio es notación química, no lenguaje natural).

## Casos de uso

- Generación de librerías de moléculas candidatas: muestrear secuencias SMILES a partir del modelo preentrenado para construir librerías virtuales que alimenten cribados virtuales y docking molecular, aprovechando que el modelo ha aprendido la sintaxis y distribución de SMILES válidos.
- Fine-tuning para diseño de fármacos: usar el checkpoint como inicialización y ajustar con datos de moléculas activas frente a un target concreto, reduciendo el coste de entrenar un modelo químico desde cero gracias a sus 158,9M de parámetros.
- Optimización molecular guiada: aplicar fine-tuning o decodificación restringida para sesgar la generación hacia propiedades deseadas (logP, solubilidad, toxicidad) en pipelines de química medicinal.
- Predicción de completado de fragmentos: dado un fragmento SMILES parcial, completar la estructura molecular, útil en tareas de scaffold hopping y extensión de esqueletos.
- Preentrenamiento de modelos de representación química: servir de base para tareas downstream como clasificación de actividad, regresión de propiedades o generación condicionada.
- Prototipado en investigación académica: al ser un modelo pequeño (0,6 GB) y con licencia Apache 2.0, permite experimentar en entornos con recursos limitados y publicar resultados sin restricciones de licencia.
- Integración en pipelines de descubrimiento in silico: desplegado vía text-generation-inference o endpoints de Hugging Face para generar y filtrar moléculas de forma automatizada en flujos de trabajo de química computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB en precisión completa (fp32/fp16) para los 158,9M de parámetros; alrededor de 0,3-0,5 GB si se cuantiza a 8 bits o 4 bits (cuantización no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference, endpoints de Hugging Face. No se documenta compatibilidad con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el modelo pertenece a la categoría de modelos de lenguaje químico de tamaño pequeño (sub-200M de parámetros) orientados a generación de SMILES, pero no se han encontrado datos de benchmarks ni comparativas oficiales que permitan establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m | 158,9M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requisito crítico de muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura `384 / d_model` (0,5 en este checkpoint); de lo contrario, la temperatura efectiva de muestreo es incorrecta y la calidad de la generación se degrada. Es obligatorio cargar mediante `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset químico específico (`smiles_gpe_8df5ee8d`), puede reflejar sesgos de la composición de dicho dataset (sobrerrepresentación de ciertas familias moleculares, sesgo hacia moléculas similares a las de entrenamiento).
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir secuencias sintácticamente inválidas o moléculas químicamente inestables; se recomienda validación con herramientas de química computacional (RDKit, etc.) antes de su uso en producción.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo no está diseñado para lenguaje natural multilingüe, sino para notación SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el uso del modelo en aplicaciones farmacéuticas o de química regulada debe evaluarse con las validaciones pertinentes.
- Caveat para producción: la falta de benchmarks publicados y de documentación sobre el dataset de entrenamiento limita la evaluación de su rendimiento real; se recomienda validación empírica en el dominio de aplicación antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_8df5ee8d
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
