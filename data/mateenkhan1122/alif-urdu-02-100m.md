# Mateenkhan1122/alif-urdu-02-100m

## Resumen

MSSE-100M-Urdu-2 es un modelo de generacion de texto en urdu de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen y publicado bajo el identificador `Mateenkhan1122/alif-urdu-02-100m`. Se trata de un modelo base causal de arquitectura Mixture-of-Experts dispersa con 98.550.272 parametros totales (aproximadamente 61 millones activos por token), 12 capas, tamano oculto 512 y un vocabulario de 48.000 tokens. Su entrenamiento se realizo sobre unos 625 millones de tokens de un dataset propio en urdu (`MSSE-Dataset-Urdu`).

El modelo combina atencion multi-escala (capas locales con ventana deslizante de 4096 tokens y atencion global en las capas 3, 7 y 11) con expertos enrutados mediante top-2 sobre 6 expertos por capa mas un experto compartido. Se entrenó con secuencias de 2048 tokens, aunque la configuracion admite hasta 8192. Es relevante como ejemplo abierto de investigacion sobre MoE de escala reducida en un idioma de bajos recursos como el urdu, y como punto de partida para fine-tuning, aunque no cuenta con alineamiento de instrucciones ni resultados de benchmarks publicados.

El repositorio no registra descargas ni likes en el momento de redaccion de esta ficha (0 descargas, 0 likes) y fue creado el 26 de diciembre de 2026. La licencia es CC-BY-4.0 y los pesos se distribuyen en FP16 safetensors con un tamano aproximado de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con MoE dispersa y atencion multi-escala (GQA) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; 8192 configurados (no entrenado por encima de 2048) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 safetensors) |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | Safetensors (FP16) con codigo propio (`model.py`, clase `ALIF`) |

## Arquitectura y entrenamiento

La arquitectura sigue un transformer decoder-only causal de 12 capas con tamano oculto 512, 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention). La atencion es multi-escala: la mayoria de capas usan ventana deslizante local de 4096 tokens y las capas 3, 7 y 11 (indexadas desde 0) usan atencion global. Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados de los cuales se activan los 2 principales por token. Los bloques de experto usan SwiGLU con tamano intermedio 512. El router emplea una perdida auxiliar de balanceo de carga con coeficiente 0,01. El resto de componentes incluye RMSNorm pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados (tied) y capas lineales sin terminos de sesgo. El desglose de parametros es: 66.060.288 en expertos, 24.576.000 en el embedding atado, 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion.

El entrenamiento uso AdamW con betas (0,9 / 0,95), learning rate pico de 6e-4 con 200 pasos de warmup y decaimiento coseno hasta el 10 % del pico, weight decay 0,1 y clipping de gradiente 1,0. Se procesaron 131.072 tokens por paso de optimizador durante aproximadamente 4.769 pasos, lo que corresponde a unos 625 millones de tokens objetivo, en precision mixta (bfloat16 o float16) con semilla de inicializacion 1234 compartida por toda la familia. Los datos se tokenizan documento a documento terminando con `</s>` y se empaquetan en secuencias de longitud fija; los campos de instruccion y respuesta se unen con saltos de linea. No se aplico instruccion tuning, RLHF ni alineamiento de seguridad. La perdida reportada es de aproximadamente 2 a 3, cifra aproximada del autor.

## Capacidades

- Generacion de texto autoregresiva en urdu a partir de un prompt parcial.
- Modelado de lenguaje causal (next-token prediction) sobre secuencias de hasta 2048 tokens.
- Capacidad de atencion global puntual en 3 de las 12 capas, lo que permite cierto alcance de contexto global dentro de la ventana de entrenamiento.
- Soporte de tool calling / function calling: no disponible (modelo base sin instruccion tuning).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma fiable; el modelo no ha sido entrenado para ello.
- Capacidades multilingues: solo urdu; el autor advierte resultados debiles fuera de ese idioma.
- Modo de razonamiento explicito (thinking), vision o audio: no disponible.
- Uso principal como base para continuar preentrenamiento o fine-tuning.

## Casos de uso

- Investigacion sobre MoE de escala reducida: el modelo permite experimentar con routing, balanceo de carga e inicializacion en un presupuesto de computo pequeno (98,5M parametros, 0,2 GB en disco), comparando resultados frente a los otros 8 miembros de la familia MSSE-100M-Urdu.
- Punto de partida para fine-tuning en urdu: al ser un modelo base con licencia CC-BY-4.0, se puede adaptar con datos propios de dominio (noticias, foros, texto academico) y evaluar la mejora sobre la perdida base de 2 a 3.
- Generacion de texto experimental en urdu: completar frases o parrafos cortos en demos educativas y cuadernos de investigacion, con prompts de hasta 2048 tokens.
- Estudio comparativo de arquitecturas: medir el efecto de atencion local frente a global (capas 3, 7 y 11) en tareas de modelado de lenguaje en un idioma de bajos recursos.
- Educacion sobre modelos de lenguaje: ilustrar el funcionamiento interno de un MoE (expertos compartidos, routing top-2, perdida auxiliar de balanceo) cargando los pesos con coigo propio y ejecutando un bucle de muestreo con temperatura.
- Benchmarking interno de infraestructura de inferencia: el modelo pequeno y ligero sirve para validar pipelines de despliegue propios o scripts de evaluacion de perplejidad en urdu antes de escalar a modelos mayores.
- Prototipado de tokenizador: al usar el `MSSE-Tokenizer` (vocabulario de 48.000), permite validar la cobertura del tokenizador en textos urdu reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de 2 a 3 y advierte explicitamente de que la perdida por si sola no muestra la utilidad o exactitud de la salida. No hay datos de MMLU, HumanEval, GSM8K ni de cualquier otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,2 GB en FP16 (98,5M parametros); en cuantizacion de 8 bits rondaria 0,1 GB y en 4 bits menos de 0,1 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es adecuado para GTX 1060, RTX 3060, RTX 4090, A100, H100 o incluso CPU.
- Cabe ampliamente en tarjetas de consumo: si, en practicamente cualquier GPU consumer moderna y en portatiles integrados con memoria suficiente para el contexto.
- Opciones de despliegue: al usar codigo propio (`model.py`, clase `ALIF`) no es compatible con `AutoModelForCausalLM`; la ejecucion se hace con PyTorch, `safetensors`, `tokenizers` y `huggingface_hub` segun el ejemplo del autor. No se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI por compatibilidad de arquitectura personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-2 | 98,55M (activos ~61M) | 2048 entrenados / 8192 config | MoE dispersa con atencion multi-escala | CC-BY-4.0 | Solo perdida ~2-3 |
| MSSE-100M-Urdu-1..8 (familia) | 98,55M | 2048 entrenados / 8192 config | MoE dispersa con atencion multi-escala | CC-BY-4.0 | Solo perdida ~2-3 |
| Modelos base de urdu de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; las unicas alternativas documentadas son los otros miembros de la propia familia MSSE-100M-Urdu, entrenados en paralelo con la misma semilla y objetivo de 625 millones de tokens.

## Limitaciones y advertencias

- Es un modelo base de tamano reducido: puede generar texto falso, repetitivo o incoherente.
- No sigue instrucciones ni tiene alineamiento de seguridad (sin instruccion tuning, RLHF ni DPO).
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en urdu: se esperan resultados debiles en cualquier otro idioma.
- El contexto de entrenamiento es de 2048 tokens; aunque se configure hasta 8192, el modelo no ha sido entrenado mas alla de 2048 y la calidad fuera de ese rango no esta garantizada.
- La perdida reportada (2 a 3) es aproximada y no es un indicador de calidad util para produccion.
- Requiere codigo propio (`model.py`); `AutoModelForCausalLM` no lo carga, lo que dificulta su integracion en ecosistemas estandar.
- Sin resultados de benchmarks publicados.
- El autor declara fuera de alcance los usos medicos, legales, financieros o de seguridad y cualquier aplicacion donde una respuesta incorrecta pueda causar dano.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor pide (sin que anada condiciones a la licencia) no usar el modelo para atacar sistemas, crear malware, fraude, acoso, invadir la privacidad o crear desinformacion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe comunidad ni validacion externa documentada.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-02-100m
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Miembros de la familia: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
