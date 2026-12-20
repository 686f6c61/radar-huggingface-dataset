# dimitarpg13/semsimula-ladder-owt-d384-l2-attention

## Resumen
semsimula-ladder-owt-d384-l2-attention es un modelo de lenguaje experimental de tipo "conservative language model" basado en mecanica lagrangiana, desarrollado por el autor de Hugging Face dimitarpg13 dentro del proyecto SemSimula. No es un transformer: pertenece a la familia Fock-PARFLM, una arquitectura sin atencion (attention-free) que modela la generacion de texto como un sistema fisico con potencial escalar, registros virtuales y un "campo de intercambio". Tiene 384 dimensiones de modelo, 2 capas y fue entrenado sobre OpenWebText con exactamente 532.480.000 tokens, en el marco de un estudio de ablacion ("ladder") pre-registrado.

El modelo es una de las cinco variantes de la Generacion 2 del ladder, y su proposito es servir como brazo de control: elimina el transformer por completo manteniendo el resto de mecanismos. Su perplexity de validacion (63,51 en bloques de 512) se compara contra un GPT-2 emparejado (49,81) y contra otras variantes con mecanismos desactivados. Es relevante como pieza de investigacion sobre arquitecturas alternativas, no como modelo de produccion.

La model card advierte explicitamente de que esta generacion esta superada: todos los modelos se entrenaron con las fuentes de Vφ y ξ "detached", lo que impidio que el gradiente llegara a tokens anteriores por esos canales. Los modelos de la Generacion 3 con gradientes vivos obtienen perplexities sustancialmente mejores (por ejemplo, 53,12 frente a 66,98 en el brazo sin campo de intercambio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (conservative language model, sin atencion, no-transformer) con campo de intercambio activo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Fock-PARFLM, una arquitectura no-transformer y attention-free que interpreta la generacion de texto mediante mecanica lagrangiana: un potencial escalar (Vφ) y un campo de intercambio (ξ) que actuan como fuerzas sobre el estado del modelo. Incluye mecanismos como "virtual registers", "reverse-channel" y "exchange-field", y se describe como un energy-based model con informacion fisica (physics-informed). La variante "attention" mantiene el campo de intercambio activo con enrutamiento tipo atencion via ξ.

El entrenamiento se realizo sobre el dataset Skylion007/openwebtext con un presupuesto identico para todos los brazos del ladder: 32.500 pasos × 32 × 512 = 532.480.000 tokens, con el mismo corpus, tokenizer y lotes de validacion. No se menciona RLHF ni DPO. La innovacion metodologica del proyecto es el diseno pre-registrado de ablaciones: cada brazo elimina exactamente un mecanismo, de modo que las diferencias de perplexity aislan componentes por construccion. En esta Generacion 2, las fuentes de Vφ y ξ se mantuvieron detached, lo que se identifico posteriormente como una limitacion de gradiente (documentada en Gradient_Starvation_Investigation.md).

## Capacidades
- Generacion de texto en ingles (pipeline text-generation).
- Modelado de lenguaje autoregresivo evaluado por perplexity en OpenWebText.
- Capacidad de investigacion: sirve como brazo de control para medir el coste de eliminar el transformer en el ladder SemSimula.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision o audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso
- Investigacion academica sobre arquitecturas alternativas al transformer: el modelo permite comparar directamente, con presupuesto de tokens identico, el rendimiento de una arquitectura lagrangiana sin atencion frente a un GPT-2 emparejado, aislando el efecto de eliminar el transformer.
- Estudios de ablacion reproducible: al ser una de cinco variantes que difieren en un solo mecanismo, se puede usar para validar hipotesis pre-registradas sobre el papel del campo de intercambio y del potencial escalar.
- Experimentos de modelado fisico del lenguaje: investigadores en energy-based models pueden analizar si la formulacion lagrangiana captura regularidades del lenguaje mediante las metricas de perplexity publicadas.
- Linea base para comparar generaciones: su PPL de 63,51 sirve como referencia para medir la mejora de la Generacion 3 con gradientes vivos (53,12-61,11 en brazos comparables).
- Docencia y divulgacion: ejemplo concreto y reproducible de un modelo de lenguaje no-transformer entrenado con un presupuesto de tokens documentado.
- Prototipado de inferencia en PyTorch: el repositorio de 0,6 GB permite cargar y ejecutar el modelo en entornos de investigacion con GPU modesta, aunque no se documenta su rendimiento practico.

## Benchmarks y rendimiento

| Modelo | Mecanismo eliminado | PPL validacion (bloque 512) | Ratio vs GPT-2 |
|---|---|---|---|
| GPT-2 emparejado (baseline) | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo (este modelo) | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| Control solo conservativo | mecanismo Fock (ruta registro-a-token) | 87,93 | 1,765× |

Mediciones del autor (verified: false) sobre OpenWebText, split de validacion, perplexity media de las ultimas tres evaluaciones de 500 pasos en bloque 512. Todos los brazos vieron exactamente 532.480.000 tokens. La model card retira las lecturas de estas cifras como "precio de la conservatividad" o "precio del mecanismo Fock", ya que la convencion detached de la Generacion 2 sesga los resultados; los modelos de la Generacion 3 con gradientes vivos alcanzan 61,11, 53,12 y 57,76 en brazos equivalentes.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con un repo de 0,6 GB en PyTorch, la inferencia en precision completa cabe holgadamente en GPU consumer (menos de 2 GB de pesos).
- GPU recomendadas: no documentadas por el autor; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4090 o similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: el modelo es PyTorch puro (library_name: pytorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que estos motores lo soporten sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | no disponible | 63,51 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible (d=384, L=2) | no disponible | 49,81 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible (d=384, L=2) | no disponible | 66,98 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc | no disponible (d=384, L=2) | no disponible | 87,93 | no disponible | Hugging Face |

La comparativa natural es contra los otros brazos del mismo ladder, que comparten corpus, tokenizer y presupuesto de tokens. No se dispone de comparaciones con modelos de proposito general de tamano similar.

## Limitaciones y advertencias
- Modelo superado: la propia model card indica que la Generacion 2 esta superseded y que los modelos de la Generacion 3 con gradientes vivos son los actuales.
- Convencion detached: las fuentes de Vφ y ξ se entrenaron sin gradiente hacia tokens anteriores, lo que degrada el rendimiento y invalida las lecturas causales de las diferencias de perplexity.
- Solo ingles; no hay soporte multilingue documentado.
- No es un transformer ni usa atencion: la compatibilidad con herramientas y motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) no esta documentada y es dudosa.
- Riesgo de alucinacion: no evaluado; al ser un modelo de investigacion con PPL alta (63,51), la calidad de generacion libre es previsiblemente baja.
- Sesgos: no documentados; entrenado sobre OpenWebText, hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no esta pensado para produccion.
- No hay datos de parametros totales, contexto maximo, cuantizaciones ni rendimiento de inferencia.
- Los benchmarks declarados tienen verified: false (no verificados de forma independiente).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Sonda de gradiente (rglive): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Modelo Gen 3 con gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de investigacion sobre gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
