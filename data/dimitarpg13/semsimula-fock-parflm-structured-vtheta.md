# dimitarpg13/semsimula-fock-parflm-structured-vtheta

## Resumen

`semsimula-fock-parflm-structured-vtheta` es un modelo de lenguaje de investigacion desarrollado por dimitarpg13 dentro del framework Semantic Simulation (SemSimula). No es un transformer: es un modelo de lenguaje conservativo basado en un potencial escalar lagrangiano, con espacio de Fock para registros virtuales, geometria riemanniana y un mecanismo de atencion implicito mediante rutado disperso. La variante SQ3 sustituye el potencial escalar MLP \(V_\theta\) por una mezcla de K=8 pozos cuadraticos diagonales, lo que permite gradientes analiticos, centros atractores explicitos e interpretabilidad directa de parametros.

El modelo se entrena sobre TinyStories (dataset de cuentos infantiles en ingles) y tiene 18.194.420 parametros totales, con un checkpoint de 0,4 GB en el repositorio. Su relevancia es fundamentalmente de investigacion: explora si un modelo sin bloques de atencion, con dinamica fisica conservativa y registros de Fock, puede igualar razonablemente a arquitecturas basadas en transformer en tareas de generacion de texto acotadas.

La model card documenta una auditoria de fuga causal (causal leak) en el canal inverso de Fock, corregida en este checkpoint con `prefix_causal_registers=True`. El coste de la correccion es de +0,54 PPL respecto a la version con fuga (10,90 frente a 10,36), y el modelo final alcanza 10,90 PPL en validacion de TinyStories.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM (modelo de lenguaje conservativo no-transformer, sin bloques de atencion; potencial escalar lagrangiano, espacio de Fock, registros virtuales, geometria riemanniana) |
| Parametros totales | 18.194.420 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint, repo de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura FockMultiXiPARFLM es un modelo de lenguaje conservativo que modela la generacion de tokens como un sistema dinamico con potencial escalar \(V_\theta\) y potencial de pares \(V_\phi\). En lugar de bloques de atencion, emplea un mecanismo de registros virtuales en espacio de Fock (16 registros con disciplina de pila LIFO), un canal inverso y rutado disperso. La variante SQ3 sustituye el MLP de \(V_\theta\) por una mezcla de K=8 pozos cuadraticos diagonales, lo que produce gradientes analiticos para \(V_\theta\) (sin necesidad de `torch.autograd.grad` de segundo orden), centros atractores \(\mu_k(\xi)\) legibles directamente de los parametros y un paisaje de potencial mas comprimido (media 0,017, rango 16,0).

El entrenamiento se realiza sobre el dataset TinyStories (`roneneldan/TinyStories`), en ingles. La model card documenta 16.000 pasos de entrenamiento en la comparativa de la correccion de fuga causal. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO. La innovacion tecnica principal es el mecanismo de registros de Fock con `prefix_causal_registers=True`, que garantiza causalidad estricta: la sonda de perturbacion futura cambia los logits pasados en exactamente 0,0 en float64 en los pasos 8.000 y 16.000. El coste de la correccion frente a la version con fuga es de +0,54 PPL (10,90 frente a 10,36).

## Capacidades

- Generacion de texto en ingles, orientada a dominios narrativos simples (cuentos infantiles de TinyStories).
- Modelado de lenguaje autorregresivo con causalidad estricta verificada.
- Potencial escalar interpretable: los centros atractores de la mezcla de K=8 pozos cuadraticos son legibles directamente de los parametros.
- Gradientes analiticos para \(V_\theta\), lo que reduce el grafo de computo de segundo orden.
- Mecanismo de registros de Fock con disciplina LIFO y canal inverso sin fuga causal.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion en arquitecturas no-transformer: el modelo sirve como banco de pruebas para evaluar si la dinamica conservativa y los registros de Fock pueden sustituir a la atencion en tareas de generacion de texto acotadas.
- Estudio de interpretabilidad de modelos de lenguaje: al exponer los centros atractores \(\mu_k(\xi)\) directamente en los parametros, permite analizar que "conceptos" captura el potencial escalar sin extraccion por gradiente.
- Generacion de cuentos infantiles sinteticos en ingles: entrenado sobre TinyStories, puede generar narrativas cortas y coherentes dentro del dominio del dataset.
- Validacion de causalidad en modelos generativos: el checkpoint sirve como referencia de implementacion de sondas de perturbacion futura (future-perturbation probe) y verificacion bit-exacta de causalidad.
- Experimentos de compresion de paisaje de potencial: permite comparar el paisaje de \(V_\theta\) de SQ3 (media 0,017) frente a variantes MLP y PARFLM para estudiar el "Fock paradox".
- Docencia y divulgacion sobre modelos de energia y mecanica lagrangiana aplicada a NLP: la arquitectura es explicita y trazable, adecuada para ilustrar conceptos de fisica en modelos de lenguaje.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Notas |
|---|---|---|---|
| Validation Perplexity (SQ3 K=8) | 10,90 | TinyStories (validation) | Resultado declarado por el autor, `verified: false` |

La model card reporta ademas, como referencia comparativa interna del autor (no como benchmark oficial verificado): 9,70 PPL del baseline MLP honesto (brecha de 1,20 PPL / 12,4 %), 10,36 PPL de la version con fuga causal reentrenada en condiciones identicas, y una penalizacion de +0,54 PPL por la correccion de causalidad. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 18,19 M de parametros, el checkpoint en float32 ocupa aproximadamente 73 MB y el repositorio completo 0,4 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la model card indica `library_name: pytorch`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. El despliegue esperado es mediante carga directa del checkpoint en PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (TinyStories val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-structured-vtheta (SQ3) | 18.194.420 | no disponible | 10,90 | CC-BY-4.0 | Hugging Face |
| semsimula-fock-parflm (MLP baseline, segun model card) | no disponible | no disponible | 9,70 (honesto) | no disponible | Hugging Face (dimitarpg13) |
| Variante PARFLM (segun model card) | no disponible | no disponible | brecha de 0,17 PPL frente al baseline | no disponible | no disponible |

La comparativa se limita a las variantes de la familia SPLM citadas en la propia model card. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con TinyStories, el modelo hereda el sesgo y la distribucion de ese dataset.
- Riesgo de alucinacion: no evaluado; el modelo esta entrenado en un dominio muy acotado (cuentos infantiles) y no se ha validado en tareas abiertas.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no obstante, es un modelo de investigacion sin garantias de produccion.
- Caveat importante: la model card documenta que la version original tenia una fuga causal en el canal inverso de Fock; este checkpoint es la version corregida (`prefix_causal_registers=True`), con una penalizacion de +0,54 PPL frente a la version con fuga. Cualquier comparacion con resultados previos debe tener en cuenta este cambio.
- El resultado de perplexity (10,90) esta marcado como `verified: false` en el model-index.
- La model card corrige un error previo en el recuento de parametros (17.407.980 reportado anteriormente frente a 18.194.420 real); conviene usar la cifra corregida.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales; no es adecuado para esos casos de uso.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Modelo hermano (Fock-PARFLM v2.1): https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Auditoria de fuga causal: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Verificacion de la correccion (repo del modelo): causal_leak_fix_verification.md
- Framework Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
