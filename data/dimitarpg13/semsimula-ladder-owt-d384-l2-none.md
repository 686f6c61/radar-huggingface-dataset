# dimitarpg13/semsimula-ladder-owt-d384-l2-none

## Resumen
semsimula-ladder-owt-d384-l2-none es un modelo de lenguaje de investigacion de 2 capas y dimension de modelo 384 (d=384), desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. Pertenece a la segunda generacion del "mecanismo ladder" del proyecto: una familia de cinco modelos entrenados sobre OpenWebText con presupuesto de tokens identico (532.480.000 tokens) que se diferencian entre si por un unico mecanismo, de modo que cada diferencia de perplexidad aísla un componente concreto por construccion.

Este brazo concreto es la variante "no-exchange": elimina por completo el campo de intercambio (exchange field) del modelo Fock-PARFLM. El modelo es una "conservative language model" basada en mecanica lagrangiana, con potencial escalar anisotropo de tipo gaussiano, formulacion en espacio de Fock con registros virtuales y canal inverso, metricas riemannianas (metrica de Jacobi) y sin bloque de atencion ni arquitectura transformer. El entrenamiento se realiza con integracion tipo BAOAB (cfc) y es un estudio pre-registrado de ablacion de mecanismos.

Es relevante ahora por su caracter de control experimental: segun la model card, el modelo queda superado por los modelos de tercera generacion con gradientes vivos (perplexidad 53,12 frente a 66,98), y las lecturas originales de sus diferencias como "coste de la conservatividad" o "coste del mecanismo de Fock" han sido retiradas tras investigar un fenomeno de inanicion de gradientes (gradient starvation).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no transformer, sin bloque de atencion; potencial escalar anisotropo gaussiano, formulacion en espacio de Fock con registros virtuales, canal inverso, metrica de Jacobi (geometria riemanniana) |
| Parametros totales | no disponible (d=384, L=2; el repo ocupa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo se aparta por completo del transformer: no tiene bloque de atencion ni mecanismos de self-attention convencionales. Se formula como un modelo de lenguaje conservativo derivado de mecanica lagrangiana, con un campo de potencial escalar anisotropo de tipo gaussiano y un "exchange field" (campo de intercambio) que, en este brazo, esta desactivado. La arquitectura emplea espacio de Fock, registros virtuales y un canal inverso (reverse channel), junto con una metrica de Jacobi dentro de un tratamiento riemanniano. La integracion temporal se realiza mediante un esquema tipo BAOAB (indicado por las etiquetas cfc y baoab). El diseño se describe como "physics-informed" y "energy-based".

El entrenamiento se llevo a cabo sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos x 32 x 512), identico para todos los brazos del ladder, con el mismo corpus, tokenizador y lotes de validacion. No se indica el uso de RLHF ni DPO; el regimen es de preentrenamiento de modelado de lenguaje. Una innovacion destacable es el propio diseno experimental: todos los modelos de esta generacion se entrenaron con las fuentes de Vφ y ξ "detached", lo que mantiene causal cada fuerza pero impide que el gradiente de la perdida llegue a tokens anteriores a traves de esos canales. Segun la model card, retomar los gradientes vivos cambia sustancialmente los resultados y motivo la investigacion documentada en Gradient_Starvation_Investigation.md.

## Capacidades
- Generacion de texto autoregresiva en ingles (pipeline text-generation).
- Modelado de lenguaje de investigacion para estudios de ablacion de mecanismos.
- Arquitectura sin atencion con formulacion fisica (conservativa, lagrangiana, espacio de Fock).
- No disponible: soporte de tool calling o function calling.
- No disponible: capacidades de agente o razonamiento multi-paso explicitas.
- Multilingue: solo ingles.
- No disponible: vision, audio ni modo de razonamiento tipo thinking.

## Casos de uso
- Reproduccion de experimentos de ablacion: el modelo sirve como control "no-exchange" frente al brazo con campo de intercambio y al brazo solo conservativo, permitiendo medir el efecto aislado de ese mecanismo con presupuesto de tokens identico.
- Investigacion en modelos de lenguaje no transformer: referencia concreta para estudiar arquitecturas sin bloque de atencion basadas en mecanica lagrangiana y espacio de Fock.
- Estudio de inanicion de gradientes: util como caso documentado de entrenamiento con fuentes detached y comparacion con variantes de gradientes vivos de tercera generacion.
- Benchmarking de perplexidad controlado: permite evaluar el impacto de eliminar un unico componente sobre OpenWebText en condiciones fijas.
- Docencia y divulgacion: ejemplo didactico de "conservative language model" y de diseno experimental pre-registrado aplicado a IA.
- Validacion de tecnicas de integracion BAOAB/CFC en entrenamiento de modelos fisico-informados.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| Perplexidad de validacion (OpenWebText, bloque 512) | 66,98 | Media de las tres ultimas evaluaciones de 500 pasos a bloque 512, regimen "settled"; no verificado (verified: false) |

Contexto comparativo del ladder (todas las armas con 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL settled | vs GPT-2 |
|---|---|---|---|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000x |
| Fock-PARFLM con campo de intercambio | el transformer | 63,51 | 1,275x |
| Fock-PARFLM, campo como potencial | parte no conservativa del campo | 80,90 | 1,624x |
| Fock-PARFLM sin campo de intercambio (este modelo) | el campo de intercambio | 66,98 | 1,345x |
| Control solo conservativo (Fock-off) | mecanismo de Fock | 87,93 | 1,765x |

Diferencia medida clave: pasar de campo de intercambio activo a desactivarlo supone +3,47 PPL (+5,5%). La diferencia frente al control solo conservativo (+13,92 PPL) fue en su momento leida como coste del mecanismo de Fock, lectura retirada segun la model card. Con gradientes vivos, la variante equivalente de tercera generacion alcanza PPL 53,12.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con el tamano descrito (d=384, L=2) y un repo de 0,6 GB, es esperable que quepa en GPU de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: presumiblemente si (no confirmado por el autor).
- Opciones de despliegue: PyTorch (libreria declarada); no se indica soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | PPL (OpenWebText, bloque 512) | Licencia | Presupuesto |
|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-none (este) | Fock-PARFLM sin intercambio | 66,98 | CC-BY-4.0 | 532,48 M tokens |
| semsimula-ladder-owt-d384-l2-attention | Fock-PARFLM con intercambio | 63,51 | CC-BY-4.0 | 532,48 M tokens |
| semsimula-ladder-owt-d384-l2-attention-potential | Fock-PARFLM, campo como potencial | 80,90 | CC-BY-4.0 | 532,48 M tokens |
| semsimula-ladder-owt-d384-l2-none-norc | control solo conservativo | 87,93 | CC-BY-4.0 | 532,48 M tokens |
| semsimula-ladder-owt-d384-l2-gpt2-matched | GPT-2 baseline emparejado | 49,81 | no disponible | 532,48 M tokens |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; entrenado solo con OpenWebText en ingles.
- Riesgo de alucinacion: es un modelo pequeno de investigacion (2 capas, d=384) sin alineamiento RLHF/DPO; no apto para uso productivo directo.
- Idioma: solo ingles.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero es un artefacto experimental, no un modelo listo para produccion.
- Generacion superada: la model card declara explicitamente que esta generacion queda superada por la coleccion Gen 3 con gradientes vivos (PPL 53,12 frente a 66,98).
- Convencion detached: el entrenamiento desconecta las fuentes de Vφ y ξ, lo que restringe el flujo de gradiente entre tokens; las conclusiones mecanicistas basadas en sus metricas han sido revisadas.
- Metricas no verificadas: el resultado de perplexidad tiene verified: false.
- Contexto y cuantizaciones no documentados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo con intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo con campo como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Sonda de gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Variante Gen 3 con todos los caminos vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante Gen 3 sin intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante Gen 3 solo conservativa: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota companion sobre gradient starvation: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
