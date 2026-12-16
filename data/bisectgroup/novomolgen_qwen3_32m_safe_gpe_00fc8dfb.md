# bisectgroup/NovoMolGen_qwen3_32m_safe_gpe_00fc8dfb

## Resumen

NovoMolGen_qwen3_32m_safe_gpe_00fc8dfb es un checkpoint de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 32,26 millones de parámetros totales y un ancho de modelo (`d_model`) de 384, está especializado en generación de moléculas y modelado de lenguaje químico (representaciones tipo SMILES), no en conversación general.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que permite escalar hiperparámetros entre anchos de modelo. Para este checkpoint concreto, el multiplicador de logits es `384 / 384 = 1`, por lo que no requiere corrección de temperatura efectiva, aunque el autor recomienda cargarlo siempre mediante `load_novomolgen` para mantener la coherencia con el resto de la familia.

Su relevancia radica en ser un modelo pequeño (32M) y de licencia Apache 2.0, adecuado para experimentación en generación molecular, cribado de compuestos y pipelines de química computacional en entornos con recursos limitados. El sufijo `safe_gpe` del identificador sugiere una variante con filtrado de seguridad y entrenamiento con GPE (Global Proxy Error), aunque la model card no detalla estos componentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 32.260.992 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/INT8 no publicadas) |
| Idiomas soportados | no disponible (dominio químico, no multilingüe general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (`d_model`) | 384 |
| Multiplicador muP de logits | 384 / 384 = 1 |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración decoder-only, con `d_model = 384` y 32,26M de parámetros. Se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre modelos de distinto ancho. El readout aplica `logits = raw_logits * (384.0 / d_model)`; en este checkpoint el factor es 1, pero el autor advierte que no se debe muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador en anchos distintos, y recomienda usar `load_novomolgen`, que instala el hook de escalado automáticamente.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El sufijo `safe_gpe` del identificador apunta a una variante con filtrado de seguridad y posiblemente entrenamiento con GPE, pero no hay documentación pública al respecto. El dominio declarado en las etiquetas es química y generación molecular, lo que indica un entrenamiento especializado en representaciones moleculares (probablemente SMILES) más que en texto general.

## Capacidades

- Generación de texto en el dominio químico: producción de representaciones moleculares (SMILES u equivalentes) condicionadas a un prompt.
- Modelado de lenguaje especializado: puntuación y continuación de secuencias químicas.
- Generación molecular condicionada: el sufijo `safe_gpe` sugiere capacidad de generar moléculas con restricciones de seguridad, aunque no está documentado.
- Compatibilidad con `transformers` y text-generation-inference (TGI) según las etiquetas del Hub.
- No hay evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el modelo está orientado a un dominio técnico y no se declaran idiomas.

## Casos de uso

- Generación de moléculas candidatas en cribado virtual: el modelo puede muestrear SMILES plausibles a partir de un prompt, sirviendo como generador previo a filtros de docking o propiedades ADMET en pipelines de descubrimiento temprano.
- Aumento de datos para química computacional: generar variantes moleculares sintéticas para entrenar modelos predictivos de propiedades con datasets ampliados.
- Prototipado de modelos químicos en recursos limitados: con 32M de parámetros cabe en GPU de consumo, lo que permite experimentar con generación molecular sin infraestructura de gran escala.
- Investigación en parameterización muP: el checkpoint es un caso de estudio para validar transferencia de hiperparámetros entre anchos de modelo en dominios científicos.
- Filtrado de seguridad molecular: si el sufijo `safe_gpe` implica un entrenamiento orientado a evitar moléculas peligrosas, podría usarse como componente en pipelines de generación con restricciones de seguridad.
- Integración en servicios de text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como microservicio de generación molecular dentro de una plataforma química interna.
- Evaluación comparativa de modelos pequeños especializados: sirve como baseline de 32M frente a modelos químicos mayores en tareas de validez y diversidad molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 65 MB para pesos (32,26M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB en GPU.
- VRAM estimada en cuantización INT8: aproximadamente 33 MB de pesos; en INT4, unos 17 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas. También cabe en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en placas integradas.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI) según las etiquetas, y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles; por el tamaño, se espera latencia de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_safe_gpe_00fc8dfb | 32,26M | no disponible | Química / generación molecular | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3 base (variantes pequeñas) | variable | no disponible | Texto general | Apache 2.0 (según variante) | Hugging Face |
| Modelos químicos tipo ChemGPT / MolGPT | no disponible en esta ficha | no disponible | Química / SMILES | variable | Hugging Face / GitHub |

No se dispone de datos de benchmarks ni de comparativas publicadas para este checkpoint concreto; la comparación se limita a parámetros, dominio y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo de dominio químico, puede reflejar sesgos de los datasets moleculares de entrenamiento (sobrerrepresentación de ciertas familias de compuestos).
- Riesgo de alucinación: alto en el sentido de generar SMILES sintácticamente inválidos o moléculas químicamente inestables; se requiere validación con herramientas como RDKit antes de uso real.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo no está orientado a texto general ni multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no hay restricciones adicionales declaradas.
- Caveat crítico de producción: no muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP de logits (`384 / d_model`); en este checkpoint es 1, pero en otros anchos de la familia no. Usar `load_novomolgen`.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación externa ni de uso en producción.
- No hay documentación sobre el componente `safe_gpe` ni sobre el proceso de filtrado de seguridad; no asumir garantías de seguridad molecular sin verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_gpe_00fc8dfb
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
