# dimitarpg13/semsimula-ladder-owt-d384-l2-attention

## Resumen

semsimula-ladder-owt-d384-l2-attention es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del proyecto SemSimula. Forma parte de la Generación 2 de una "escalera de mecanismos" (mechanism ladder): cinco modelos entrenados con presupuesto de tokens idéntico que se diferencian en exactamente un mecanismo cada uno, de modo que cada diferencia de perplejidad aísla un componente por construcción. Esta variante concreta elimina el transformer: es un modelo de lenguaje no-transformer y libre de atención, basado en un campo de intercambio (exchange field) dentro de un formalismo de mecánica lagrangiana y espacio de Fock.

El modelo se entrena sobre OpenWebText con d=384 y L=2, y alcanza una perplejidad de validación de 63,51 en bloques de 512 tokens (media de las tres últimas evaluaciones de 500 pasos). Frente al baseline GPT-2 emparejado del mismo estudio (49,81), representa un incremento del 27,5% en perplejidad, lo que cuantifica lo que aporta el transformer y este modelo no tiene. Es relevante ahora como control emparejado para estudiar arquitecturas alternativas y como evidencia metodológica de ablación pre-registrada.

La model card advierte que esta es la Generación 2 de 3 y está superada: todos los modelos de la colección se entrenaron con las fuentes de los canales Vφ y ξ desconectadas del grafo de gradientes, lo que provocó una "inanición de gradiente" en las rutas hacia tokens anteriores. La Generación 3, con gradientes vivos, mejora sustancialmente los resultados (por ejemplo, la variante attention_potential pasa de 80,90 a 61,11), por lo que las lecturas de estas perplejidades como "precio" de un mecanismo han sido retiradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM con campo de intercambio (exchange field); no-transformer, libre de atención (attention-free), basada en potencial escalar y mecánica lagrangiana |
| Parametros totales | no disponible (d=384, L=2; el tamaño del repo es de 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM (Probabilistic Autoregressive Field Language Model, según la nomenclatura del autor) que sustituye el bloque transformer por un campo de intercambio que actúa sobre registros virtuales en un espacio de Fock, con un canal inverso (reverse-channel) que conecta registros con tokens. El modelo se formula como un modelo basado en energía con potencial escalar, de modo que las fuerzas derivadas son causales. Esta variante concreta ("attention") mantiene el campo de intercambio activo y elimina el transformer propiamente dicho; la etiqueta "attention" se refiere a un enrutamiento tipo atención vía ξ, no a atención transformer convencional.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens por brazo (32.500 pasos × 32 de batch × 512 de longitud), mismo corpus, tokenizer y lotes de validación para todos los brazos de la escalera. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición adicional del dataset. La innovación metodológica principal es el diseño pre-registrado: las predicciones de ordenación entre brazos se registraron antes de la ejecución, y cualquier inversión del orden se trata como resultado. La limitación técnica clave es que las fuentes de Vφ y ξ se entrenaron desconectadas del grafo de gradientes (detached), de modo que ningún gradiente de pérdida llegó a un token anterior a través de esos canales; esto motivó la Generación 3 con gradientes vivos.

## Capacidades

- Generación de texto autoregresiva en inglés, con pipeline text-generation.
- Modelo de investigación orientado a ablación de mecanismos, no a uso general.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni razonamiento multi-paso documentado.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Sirve como control emparejado para comparar arquitecturas no-transformer frente a un baseline GPT-2 con idéntico presupuesto de tokens.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo permite medir, con presupuesto de tokens idéntico, cuánta perplejidad se pierde al eliminar el transformer (49,81 → 63,51 en el estudio), útil para decidir si merece la pena explorar alternativas basadas en campos.
- Ablación controlada de mecanismos: al diferir de sus hermanos de escalera en un solo componente, se usa para aislar el efecto del campo de intercambio, del canal inverso y de la conservatividad sin confundir variables.
- Reproducción de estudios pre-registrados: sirve para replicar el protocolo de 532.480.000 tokens y verificar las predicciones de ordenación registradas antes del entrenamiento.
- Estudio de estabilidad de entrenamiento en modelos basados en energía: permite analizar cómo se comporta un potencial escalar con fuerzas causales en un corpus real como OpenWebText.
- Docencia y divulgación sobre mecánica lagrangiana aplicada al aprendizaje automático: el modelo y sus notas acompañantes ilustran el formalismo de espacio de Fock y registros virtuales con un caso concreto y medible.
- Análisis de rutas de gradiente: la comparación con la Generación 3 (gradientes vivos) permite estudiar el fenómeno de inanición de gradiente documentado en el repositorio del autor.
- Baseline para experimentos de eficiencia: al ser libre de atención y de tamaño pequeño (d=384, L=2), puede servir como referencia de bajo coste en pruebas de arquitecturas alternativas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo (brazo de la escalera) | Mecanismo eliminado | PPL validación (bloque 512) | Ratio vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | la arquitectura de referencia | 49,81 | 1,000× |
| semsimula-ladder-owt-d384-l2-attention (este modelo) | el transformer | 63,51 | 1,275× |
| semsimula-ladder-owt-d384-l2-attention-potential | la parte no conservativa del campo de intercambio | 80,90 | 1,624× |
| semsimula-ladder-owt-d384-l2-none | el campo de intercambio | 66,98 | 1,345× |
| semsimula-ladder-owt-d384-l2-none-norc | el mecanismo de Fock (ruta registro-token) | 87,93 | 1,765× |

Diferencias medidas entre brazos: GPT-2 → attention, +13,70 PPL (+27,5%); attention → attention_potential, +17,39 PPL (+27,4%); attention → no-exchange, +3,47 PPL (+5,5%); no-exchange → attention_potential, +13,92 PPL (+20,8%); no-exchange → conservative-only, +20,95 PPL (+31,3%). Todas las cifras corresponden a la convención de fuentes desconectadas de la Generación 2; las lecturas de estas diferencias como "precio" de un mecanismo han sido retiradas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repo (0,6 GB) y la configuración d=384, L=2, es previsible que quepa en GPU de consumo con amplio margen, pero no se publican cifras.
- GPU recomendadas: no disponible; cualquier GPU con suficiente memoria para el checkpoint en precisión completa debería bastar.
- GPU de consumo: probablemente sí (RTX 3060 o superiores), aunque no está confirmado en la información disponible.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que funcione en esos motores sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | no disponible (evaluado a 512) | 63,51 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible (baseline emparejado) | no disponible | 49,81 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible (d=384, L=2) | no disponible | 66,98 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc | no disponible (d=384, L=2) | no disponible | 87,93 | CC-BY-4.0 | Hugging Face |

Las alternativas comparables son los propios brazos de la escalera del mismo autor; no se dispone de comparación con modelos de propósito general de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Modelo superado: la model card indica que esta es la Generación 2 de 3 y se conserva como control emparejado; los modelos actuales son los de la colección Gen 3.
- Convención de gradientes desconectados: las fuentes de Vφ y ξ se entrenaron detached, por lo que ningún gradiente llegó a tokens anteriores por esos canales; las conclusiones sobre el coste de los mecanismos están retiradas.
- Perplejidad elevada: 63,51 frente a 49,81 del baseline GPT-2 emparejado, lo que refleja una calidad de modelado inferior en este corpus y configuración.
- Solo inglés: el idioma declarado es únicamente en.
- Contexto limitado: entrenado y evaluado con bloques de 512 tokens; no se documenta una ventana mayor.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de investigación de 0,6 GB, no debe usarse en producción para tareas factuales.
- Sesgos: no documentados; al entrenarse sobre OpenWebText, hereda los sesgos del corpus de Reddit enlazado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para producción.
- Ecosistema limitado: sin soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) y sin cuantizaciones publicadas.
- Benchmarks no verificados: el resultado de perplejidad está marcado como `verified: false` en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo attention_potential: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda de ruta de gradiente (attention_potential): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo conservative-only: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas sobre inanición de gradiente: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
