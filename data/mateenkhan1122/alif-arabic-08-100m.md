# Mateenkhan1122/alif-arabic-08-100m

## Resumen

MSSE-100M-Arabic-8 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (publicado en el Hub bajo la cuenta Mateenkhan1122). Se trata de un modelo de lenguaje causal con arquitectura de mezcla de expertos (MoE) dispersa, con 98.550.272 parametros totales y aproximadamente 61 millones activos por token, pensado para investigacion sobre MoE de pequeno tamano.

El modelo fue preentrenado sobre unas 625 millones de tokens (objetivo de entrenamiento) con una longitud de secuencia de 2048 tokens, vocabulario de 48.000 unidades, 12 capas y dimension oculta de 512. Su relevancia radica en ser un ejemplo abierto y reproducible de MoE pequeno orientado a un idioma con recursos limitados, publicado con licencia CC-BY-4.0 y pesos en safetensors FP16.

Es un modelo base: no ha recibido ajuste por instrucciones ni alineamiento de seguridad. No se han publicado resultados de benchmarks formales, por lo que su utilidad practica debe evaluarse mediante experimentos propios. El repositorio tiene 0 descargas y 0 me gusta en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa, atencion multi-escala (ventana deslizante local + atencion global en capas 3, 7 y 11) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (solo pesos FP16 en safetensors publicados) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La arquitectura tiene 12 capas y dimension oculta 512, con atencion de consultas agrupadas (GQA) de 8 cabezas de consulta y 2 de clave-valor, RMSNorm en modo pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo. La atencion es multi-escala: las capas locales usan una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 usan atencion global. Cada capa incorpora 1 experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los 2 mejores por token; el bloque de experto usa SwiGLU con tamano intermedio 512. El router se entrena con una perdida auxiliar de balanceo de carga con coeficiente 0,01. El desglose de parametros es: expertos 66.060.288, embeddings atados 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800.

El entrenamiento usa AdamW con betas (0,9, 0,95), tasa de aprendizaje maxima de 6e-4 con 200 pasos de calentamiento y decaimiento coseno hasta el 10 % del pico, decaimiento de pesos 0,1, recorte de gradiente 1,0, 131.072 tokens por paso y unas 4.769 iteraciones planificadas en precision mixta (bfloat16 o float16). Los documentos se tokenizan y terminan con `</s>`, empaquetandose en secuencias de longitud fija. La perdida final reportada por el autor es aproximada, entre 2 y 3. No hay RLHF ni DPO.

## Capacidades

- Generacion de texto en arabe mediante continuacion de prefijos (language modeling causal).
- Razonamiento basico y generacion libre limitada por el tamano (98,6 M de parametros totales).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- Sin capacidades de vision ni audio.
- Sin modo de razonamiento explicito (no hay etiquetas think).
- Modularidad de atencion multi-escala (ventana local de 4096 + capas globales), aunque no entrenada mas alla de 2048 tokens.
- Idiomas: solo arabe; se esperan resultados debiles fuera de ese idioma.

## Casos de uso

- Experimentacion academica con MoE pequenos: permite comparar el efecto de 1 experto compartido y 6 enrutados con top-2 frente a modelos densos de tamano similar, con un coste de computo reducido (unos 61 M de parametros activos).
- Punto de partida para preentrenamiento continuado en arabe: el repositorio incluye el codigo del modelo (`model.py`) y los pesos FP16, de modo que es posible continuar el entrenamiento sobre un corpus arabe mayor.
- Ajuste fino supervisado (SFT) para tareas de generacion en arabe: al ser un modelo base sin instrucciones, sirve como inicializacion para tareas como resumen, parafrasis o generacion de titulares, siempre validando la calidad con evaluacion propia.
- Prototipado educativo de arquitecturas MoE: el desglose de parametros y la configuracion permiten reproducir el entrenamiento en una unica GPU de consumo.
- Investigacion sobre enrutamiento de expertos y balanceo de carga: el router con perdida auxiliar de 0,01 es un objeto de estudio directo con pesos disponibles.
- Generacion de texto de longitud corta en pipelines de investigacion en arabe (por ejemplo, completar frases o generar candidatos de texto dentro de un sistema mayor que filtre y valide la salida, dado el riesgo de alucinacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente una perdida aproximada de 2 a 3 y advierte de que la perdida por si sola no muestra la utilidad ni la precision de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: entorno a 0,2 GB por los pesos (tamano del repositorio 0,2 GB), mas el estado de la cache KV para secuencias de hasta 2048 tokens; en la practica, cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; no requiere A100, H100 ni modelos de datacenter. Una RTX 4090, RTX 3060 o incluso una GPU integrada con soporte de PyTorch son suficientes.
- Si cabe en GPU de consumo: si, en todas las tarjetas actuales con soporte de bfloat16/float16; el modelo ocupa unas decenas de megas en precision nativa.
- Opciones de despliegue: carga directa con PyTorch y `safetensors`, usando el codigo propio (`model.py` con las clases `ALIF` y `Cfg`). No es compatible con `AutoModelForCausalLM` del Hub. No se documenta ni se ha verificado exportacion a GGUF, vLLM, TGI u Ollama; llama.cpp requeriria conversion previa y soporte de atencion multi-escala, no disponible.
- Latencia y rendimiento: no disponibles. La decodificacion se hace token a token con `torch.multinomial` en el ejemplo del autor; no hay cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MSSE-100M-Arabic-8 (este modelo) | 98,6 M totales / ~61 M activos (MoE) | 2048 entrenados (8192 configurado) | CC-BY-4.0 | Hub de Hugging Face |
| MSSE-100M-Urdu-1 a -8 (misma familia) | ~98,6 M (MoE) | No disponible en la informacion | CC-BY-4.0 | Hub de Hugging Face |
| Otros modelos arabes de ~100 M | No disponible | No disponible | No disponible | No disponible |

No hay datos de rendimiento comparado disponibles para ninguno de los modelos de la misma categoria en la informacion proporcionada. Los unicos comparables documentados pertenecen a la propia familia MSSE, orientada a urdu con el mismo presupuesto de 625 M de tokens de entrenamiento.

## Limitaciones y advertencias

- Al ser un modelo base sin ajuste por instrucciones, puede no seguir instrucciones ni responder de forma dialogica.
- Tamano pequeno (98,6 M totales, ~61 M activos): es probable que genere texto falso, repetitivo o incoherente, con alta tasa de alucinacion.
- Solo entrenado en arabe; se esperan resultados muy debiles en cualquier otro idioma, incluido el castellano.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en el corpus `mateenkhan1122/MSSE-Dataset-Arabic`.
- Aunque la licencia CC-BY-4.0 permite uso comercial con atribucion, no hay garantias de calidad ni de idoneidad; el autor excluye explicitamente usos medicos, legales, financieros o de seguridad y cualquier aplicacion donde un error pueda causar dano.
- El contexto efectivo es de 2048 tokens durante el entrenamiento; aunque la configuracion contemple 8192, el modelo no ha sido entrenado mas alla de 2048, por lo que el rendimiento en contextos largos es incognito.
- El autor pide no usar el modelo para atacar sistemas sin autorizacion, crear malware, cometer fraude, acosar, invadir la privacidad o producir desinformacion, advertencias que no anaden condiciones a la licencia.
- No es cargable con el auto-clase de Hugging Face; ha de usarse el codigo propietario incluido en el repositorio.
- No hay evaluacion ni cifras de rendimiento verificables; el modelo no ha sido sometido a validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-08-100m
- Repositorio del tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Modelo de la familia (ejemplo): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Enlace web no relacionado: https://www.ar24.fr/produits-et-services/lettre-recommandee-electronique-eidas-qualifiee/ (resultado de busqueda no pertinente al modelo)
