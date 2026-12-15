# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_9d096844

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal desarrollado por bisectgroup, especializado en generación de moléculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 con 158,24 millones de parámetros totales y una dimensión de modelo (`d_model`) de 768, y se distribuye en formato safetensors bajo licencia Apache 2.0. Su propósito es servir como base para tareas de diseño molecular generativo, como generación de novo, optimización de propiedades o exploración de espacio químico.

El checkpoint se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse con `logit_mult = 384 / d_model = 0,5` para esta variante. Este detalle es crítico: usar `AutoModelForCausalLM` directamente sin aplicar el multiplicador produce logits con temperatura efectiva incorrecta. El modelo se etiqueta con el sufijo `smiles_atomwise`, lo que indica que el entrenamiento se realizó a nivel de átomo en la representación SMILES.

La relevancia actual radica en que los modelos de lenguaje químico permiten generar y filtrar moléculas candidatas en pipelines de descubrimiento de fármacos y materiales, y esta variante ofrece una arquitectura moderna (Qwen3) con un tamaño compacto (157M) adecuado para inferencia en GPU de consumo y para fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3, entrenado con muP (d_base = 384) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Multiplicador de logits (muP) | 0,5 (384 / 768) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con 158,24 millones de parámetros y `d_model = 768`. Se entrena bajo maximal-update parameterization (muP) con anchura base 384, una técnica de parametrización que permite transferir hiperparámetros óptimos entre anchuras de modelo y que, en este caso, exige escalar los logits por `384 / d_model` en la lectura. La variante `smiles_atomwise` sugiere que la tokenización y el entrenamiento operan a nivel de átomo sobre cadenas SMILES, en lugar de a nivel de subcadena o carácter.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del corpus químico, ni sobre si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El checkpoint se distribuye como modelo preentrenado base, no como modelo instruido.

## Capacidades

- Generación de texto en el dominio químico: producción de cadenas SMILES válidas para moléculas.
- Generación de novo de moléculas y exploración del espacio químico.
- Modelado de lenguaje causal sobre representaciones atomwise de SMILES.
- Compatible con la librería `transformers` y con text-generation-inference (TGI) y endpoints compatibles.
- Carga mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado de logits muP.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no aplica ni está documentado (modelo de dominio químico).

## Casos de uso

- Generación de novo de moléculas candidatas: muestrear SMILES válidos desde el modelo preentrenado para proponer estructuras en fases tempranas de descubrimiento de fármacos o materiales, aprovechando su entrenamiento atomwise sobre representaciones SMILES.
- Fine-tuning para optimización de propiedades: usar el checkpoint como base y ajustarlo con datos etiquetados (logP, solubilidad, toxicidad) para dirigir la generación hacia regiones del espacio químico con propiedades objetivo.
- Filtrado y priorización en pipelines virtuales: integrar el modelo como generador en un pipeline que combine generación con cribado computacional (docking, QSAR) para reducir el número de candidatos a sintetizar.
- Aumento de datos químicos: generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, controlando la diversidad mediante temperatura de muestreo.
- Exploración de análogos estructurales: condicionar la generación con prefijos SMILES parciales para producir análogos de una molécula de referencia, útil en estudios de relación estructura-actividad.
- Prototipado en GPU de consumo: por su tamaño de 157M parámetros, puede desplegarse en una única GPU consumer para experimentación académica o pruebas de concepto en generación molecular.
- Integración en servicios de generación: al ser compatible con TGI y endpoints, puede exponerse como API de generación de SMILES dentro de una plataforma interna de diseño molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6-0,8 GB para los pesos (158M parámetros), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,3-0,4 GB de pesos; en 4 bits, aproximadamente 0,15-0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, siendo las consumer las más adecuadas por el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida, aunque no recomendado).
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (TGI) y endpoints compatibles; no se documenta soporte específico de llama.cpp u Ollama, aunque al ser safetensors podría convertirse.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 157M parámetros, la latencia por token en GPU consumer debería ser baja, pero no hay cifras publicadas.
- Nota crítica: no usar `AutoModelForCausalLM` directamente sin aplicar `logit_mult = 0,5`, o la temperatura efectiva será incorrecta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise | 158,24M | no disponible | Quimico (SMILES) | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimico comparables | no disponible | no disponible | Quimico | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada; no se han documentado alternativas concretas de la misma categoría (modelos de lenguaje químico de tamaño similar) en los datos disponibles.

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de logits muP (`logit_mult = 0,5`) al cargar; usar `AutoModelForCausalLM` sin el hook de `load_novomolgen` produce logits con temperatura efectiva incorrecta.
- Es un modelo preentrenado base, no instruido: no sigue instrucciones ni mantiene conversaciones; su uso previsto es generación y fine-tuning.
- Riesgo de generar SMILES inválidos o moléculas químicamente inestables; se recomienda validación con RDKit u otras herramientas antes de su uso en pipelines reales.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un corpus químico no especificado, puede reflejar sesgos de la distribución de datos de entrenamiento (sobrerrepresentación de ciertas clases de moléculas).
- Limitaciones de contexto e idioma: no disponibles; el modelo no está orientado a lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveat para producción: el repo ocupa 7,0 GB pese a los 158M parámetros, lo que sugiere que puede incluir artefactos adicionales (checkpoints, optimizador o datos auxiliares); conviene revisar el contenido antes de desplegar.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de generación molecular debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_9d096844
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
