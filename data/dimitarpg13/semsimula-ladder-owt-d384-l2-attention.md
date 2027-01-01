# dimitarpg13/semsimula-ladder-owt-d384-l2-attention

## Resumen
`semsimula-ladder-owt-d384-l2-attention` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula (Fock-PARFLM). No es un transformer: se trata de un modelo de campo de intercambio con formulación lagrangiana y mecánica hamiltoniana, entrenado sobre OpenWebText con una ventana de entrenamiento (block) de 512 tokens y dimensión oculta d=384 con L=2 capas.

Forma parte de la Generación 2 de una "escalera" (ladder) de ablación de mecanismos: cinco modelos entrenados con exactamente el mismo presupuesto de tokens (532.480.000 tokens), mismo corpus y mismo tokenizador, donde cada uno elimina un único componente respecto al anterior. Esta variante concreta ("arm attention") elimina el bloque de atención transformer convencional y lo sustituye por un campo de intercambio ("exchange field") con rutas de atención ξ, manteniendo activo el mecanismo Fock y el canal inverso (reverse channel).

Su relevancia es principalmente de investigación: es un brazo de control emparejado para medir el coste empírico de sustituir la arquitectura transformer por un esquema físico-informado, no un modelo destinado a producción. El autor advierte explícitamente que esta generación está superada por la Generación 3 y que la convención de "fuentes desconectadas" (detached) invalidaba algunas lecturas de los resultados como coste de un mecanismo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer: Fock-PARFLM con campo de intercambio (exchange field) activado, formulación lagrangiana conservativa con potencial escalar; sin bloque de atención transformer |
| Parametros totales | no disponible (dimensión oculta d=384, L=2 capas; recuento exacto no publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (block de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión de entrenamiento, no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 0,6 GB; no se indican safetensors) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Fock-PARFLM, una arquitectura de "conservative language model" basada en mecánica lagrangiana y un modelo de energía con potencial escalar Vφ y campo de intercambio ξ, además de un mecanismo Fock con registros virtuales y un canal inverso (reverse-channel). En esta variante ("arm 'attention'") se elimina el transformer clásico y la atención se enruta a través del campo de intercambio ξ. Para cada fuerza, las fuentes de Vφ y ξ se mantuvieron desconectadas (detached) durante el entrenamiento, lo que conserva la causalidad de cada fuerza pero impide que el gradiente de la pérdida llegue a tokens anteriores a través de esos canales.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con un presupuesto idéntico para todos los brazos de la escalera: 32.500 pasos × 32 × 512 = 532.480.000 tokens. La metodología es de estudio pre-registrado ("pre-registered") con presupuesto de tokens emparejado ("matched-token-budget"), de modo que las diferencias de perplejidad aíslan mecanismos y no presupuestos. El autor documenta que la convención de fuentes desconectadas starvaba de gradiente a estos canales y que, al reactivar los gradientes en la Generación 3, las perplejidades mejoran sustancialmente (por ejemplo, el brazo `no-exchange` pasa de 66,98 a 53,12), lo que retira las lecturas previas de las diferencias como "coste del mecanismo Fock" o "coste de la conservatividad".

## Capacidades
- Generación de texto autorregresiva sobre inglés, entrenada sobre OpenWebText (texto web).
- Modelado de lenguaje de tipo energy-based / physics-informed con formulación de espacio de Fock.
- Capacidad experimental de ablación: sirve como brazo de control para estudiar el efecto de eliminar la atención transformer y comparar con el resto de la escalera.
- No se documenta soporte de tool calling ni function calling.
- No se documenta uso como agente, razonamiento multi-paso, modo de pensamiento (thinking), visión, audio ni búsqueda.
- Capacidades multilingües: no disponibles; solo inglés.
- No se documentan capacidades de código, matemáticas ni instrucciones seguidas (no es un modelo afinado por RLHF/DPO según la información disponible).

## Casos de uso
- Investigación sobre arquitecturas no transformer: el modelo se puede usar como punto de comparación empírica frente a un baseline GPT-2 emparejado (mismo presupuesto de tokens, mismo corpus y tokenizador) para medir el coste de prescindir de la atención estándar en perplejidad (49,81 → 63,51).
- Estudios de ablación de mecanismos físicos: compara directamente con los brazos `attention_potential`, `no-exchange` y `none-norc` para aislar el efecto del campo de intercambio, la conservatividad y el mecanismo Fock, todos con el mismo presupuesto de entrenamiento.
- Análisis de gradientes y estabilidad de entrenamiento: reproduce la investigación de "gradient starvation" del autor, estudiando cómo la convención detached afecta al aprendizaje de fuerzas causales.
- Evaluación de modelos de energía en PNL: permite probar formulaciones lagrangianas/energéticas como alternativa a la modelización basada en probabilidad softmax estándar.
- Benchmarking reproductible: con 512.480.000 tokens de entrenamiento y validación sobre OpenWebText, es adecuado como objetivo de referencia para validar implementaciones de la misma arquitectura.
- Docencia y divulgación técnica: sirve para ilustrar en un blog o curso cómo se diseña un estudio de ablación pre-registrado con presupuesto de tokens emparejado y qué conclusiones (y correcciones) se derivan de él.
- No se recomienda para aplicaciones de producción (atención al cliente, generación de código, agentes) por su escala experimental, ausencia de ajuste por instrucciones y rendimiento inferior al baseline transformer.

## Benchmarks y rendimiento
Datos declarados por el autor (métricas no verificadas por terceros) en `model-index`:

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (block 512, settled; media de las tres últimas evaluaciones cada 500 pasos) | 63,51 |

Comparativa dentro de la escalera (Generación 2, mismas 532.480.000 tokens de entrenamiento):

| Brazo | Mecanismo eliminado | Perplejidad (settled) | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000× |
| Este modelo (`attention`, campo de intercambio activado) | el transformer | 63,51 | 1,275× |
| `attention_potential` (campo de intercambio como potencial) | parte no conservativa del campo de intercambio | 80,90 | 1,624× |
| `no-exchange` (sin campo de intercambio) | el campo de intercambio | 66,98 | 1,345× |
| `none-norc` (control solo conservativo, Fock desactivado) | mecanismo Fock (ruta registro-token) | 87,93 | 1,765× |

Diferencias clave: el salto GPT-2 baseline → este modelo es de +13,70 PPL (+27,5%); este modelo → `attention_potential` de +17,39 PPL (+27,4%); este modelo → `no-exchange` de +3,47 PPL (+5,5%); `no-exchange` → `attention_potential` de +13,92 PPL (+20,8%); `no-exchange` → `none-norc` de +20,95 PPL (+31,3%). El autor retira las interpretaciones anteriores de algunas de estas brechas tras descubrir la desconexión de gradientes (en Generación 3, `no-exchange` baja a 53,12 y `none-norc` a 57,76, con gradientes activos).

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; por el tamaño del repositorio (0,6 GB) y la configuración d=384, L=2, se trata de un modelo pequeño, pero no se publica el recuento de parámetros ni cifras de memoria medidas.
- GPU recomendadas: no disponibles; no se indica hardware de entrenamiento ni de inferencia.
- ¿Cabe en GPU consumer? Sí, por escala (modelo pequeño y contexto máximo de 512 tokens), si bien no se publican requisitos oficiales.
- Opciones de despliegue: librería `pytorch` (carga directa); no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF/safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT (block 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `semsimula-ladder-owt-d384-l2-attention` (este) | no disponible (d=384, L=2) | 512 | 63,51 | CC-BY-4.0 | PyTorch, HF |
| `semsimula-ladder-owt-d384-l2-gpt2-matched` | no disponible | 512 | 49,81 | no disponible en esta ficha | PyTorch, HF (baseline emparejado) |
| `semsimula-ladder-owt-d384-l2-attention-potential` | no disponible | 512 | 80,90 (Generación 2) | CC-BY-4.0 (misma colección) | PyTorch, HF |
| `semsimula-ladder-owt-d384-l2-none` | no disponible | 512 | 66,98 (Generación 2) | CC-BY-4.0 (misma colección) | PyTorch, HF |
| `semsimula-ladder-owt-d384-l2-none-norc` | no disponible | 512 | 87,93 (Generación 2) | CC-BY-4.0 (misma colección) | PyTorch, HF |

## Limitaciones y advertencias
- **Modelo superado**: la propia model card indica que la Generación 2 queda obsoleta y se conserva como control emparejado; los modelos actuales están en la colección de Generación 3 ("live gradients").
- **Convención de gradientes**: el entrenamiento con fuentes desconectadas impide el flujo de gradiente hacia tokens anteriores a través de Vφ y ξ; las perplejidades de esta generación no miden el coste real del mecanismo Fock ni de la conservatividad.
- **Rendimiento**: la perplejidad (63,51) es un 27,5% peor que el GPT-2 emparejado (49,81), por lo que no es competitivo como modelo de lenguaje general.
- **Alcance limitado**: solo inglés, ventana de 512 tokens y entrenamiento de un único corpus (OpenWebText); no hay ajuste por instrucciones ni por preferencias (sin RLHF/DPO documentado).
- **Riesgo de alucinación**: no se reporta evaluación de fidelidad factual ni de sesgos; un modelo pequeño entrenado sobre texto web sin alineación debe tratarse como no fiable para uso informativo.
- **Licencia**: CC-BY-4.0 permite uso comercial con atribución, pero no se ha realizado ninguna evaluación de seguridad ni de idoneidad para producción.
- **Advertencia de reproducibilidad**: los valores de benchmark llevan `verified: false` en el `model-index`; son mediciones del autor.
- **Etiquetas `think`**: la model card no las menciona; no hay modo de razonamiento documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda de ruta de gradiente (`attention_potential`, rglive): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Generación 3 con gradientes vivos (`attention_potential`): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo `no-exchange`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Generación 3 con gradientes vivos (`none`): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Control solo conservativo (`none-norc`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Generación 3 con gradientes vivos (`none-norc`): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Generación 3 (Semantic Simulation, CF C BAOAB live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota companion sobre "gradient starvation": https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper SemSimula: https://github.com/dimitarpg13/semsimula-paper
