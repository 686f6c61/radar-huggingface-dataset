# electroglyph/Ternary-Bonsai-2.5-27B-Fiction

## Resumen

Ternary-Bonsai-2.5-27B-Fiction es un ajuste fino (SFT) del modelo Prism ML Ternary Bonsai 2.5 27B, desarrollado por el usuario electroglyph y publicado en Hugging Face. El modelo parte de una arquitectura con pesos ternarios (valores -1, 0 y +1 con escalas de bloque) y se especializa en generacion de ficcion en ingles, con etiquetas de creative writing y un unico idioma declarado (en).

El ajuste se realizo sobre el dataset electroglyph/prompts2 (96.824 filas, de las que se muestrearon 8.192 ejemplos distintos) mediante supervised fine-tuning sin optimizacion de preferencias ni RL. La innovacion tecnica principal es la adaptacion del metodo de eliminacion de puertas feed-forward de Lu et al. (arXiv:2611.10866) directamente sobre los coeficientes ternarios rotados almacenados en el GGUF, junto con actualizaciones directas de la cabeza LM mediante sombras FP32 y gradientes straight-through.

Su relevancia radica en que demuestra que es posible especializar modelos ternarios altamente comprimidos (el repo ocupa 6,2 GB) mediante tecnicas de poda estructurada y entrenamiento de bajo rango sobre pesos congelados, sin necesidad de reentrenar el modelo completo. Se distribuye exclusivamente en formato GGUF cuantizado PTQ1_0, autocontenido con tokenizer y pesos de draft para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (coeficientes rotados -1/0/+1 con escalas de bloque); detalles de capas y atencion no disponibles |
| Parametros totales | No disponible de forma verificada (el recuento de parametros de la ficha de HF es sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens segun el comando de ejemplo de la model card (maximo de entrenamiento: 2.048 tokens incluyendo prompt) |
| Tipos de cuantizacion | PTQ1_0 (ternaria post-training quantization), formato GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo unico `Ternary-Bonsai-2.5-27B-Fiction-PTQ1_0-mtp.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Prism ML Ternary Bonsai 2.5 27B, un transformer con pesos ternarios almacenados como codigos -1/0/+1 y escalas de bloque (bloques de 128 codigos en la cabeza de salida). El entrenamiento se aplico sobre los bloques 46 a 53 (indexados desde cero), concretamente sobre las proyecciones `ffn_gate`, con 9 matrices entrenadas y 1.994.362.880 parametros entrenables en total, repartidos entre logits de mascara de puerta (713.031.680), sombras de codigo de cabeza (1.271.398.400) y escalas de bloque de cabeza (9.932.800).

El metodo de eliminacion de puertas se inspira en Lu et al. (arXiv:2611.10866): se congela el codigo ternario original y las escalas, y se aprende una mascara FP32 por coeficiente mediante `w_soft = w × sigmoid(α × z)`, con una penalizacion de retencion `−λ × sum(w_soft²)` (λ = 1e-5) para favorecer la magnitud de los pesos. La inicializacion tipo Wanda elimina el 0,048828% de entradas no nulas con menor puntuacion (peso absoluto por norma de canal). Al exportar, los logits positivos conservan el coeficiente original y los cero o negativos se anulan, sin necesidad de mascaras en inferencia. La cabeza de salida se actualiza de forma independiente con sombras FP32 redondeadas a -1/0/+1 y gradientes straight-through, con AdamW (lr de sombras 0,003, lr de escalas 1,4717e-5, lr de mascaras 0,0005), clipping de norma de gradiente de 1,0 por separado y una sola epoca de 512 actualizaciones de optimizador con batch efectivo de 16 secuencias. El dataset de entrenamiento es electroglyph/prompts2 (revision 8e893d6), con 8.192 ejemplos muestreados con semilla 37 de 96.824 filas, formato prompt/respuesta, EOS anadido y mascara de perdida sobre la respuesta.

## Capacidades

- Generacion de texto en ingles orientada a ficcion y escritura creativa.
- Conversacion multi-turno (el modelo esta etiquetado como `conversational`).
- Razonamiento opcional: la model card menciona la etiqueta think y el comando de ejemplo usa `--reasoning off`, lo que indica que el modelo soporta un modo de razonamiento desactivable.
- Decodificacion especulativa mediante pesos de draft incluidos en el archivo GGUF (`-mtp` en el nombre del archivo).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se declaran capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la ficha.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo esta ajustado especificamente sobre prompts de ficcion en ingles, por lo que es adecuado para continuar historias, generar dialogos y describir escenas con un estilo controlado por prompt. La ventana de 4.096 tokens permite mantener continuidad en capitulos o escenas largas.
- Escritura creativa asistida en produccion editorial: integrado en un pipeline de borradores, el modelo puede generar variantes de parrafos o dialogos a partir de un prompt de contexto, manteniendo coherencia en la voz narrativa gracias al ajuste sobre el dataset prompts2.
- Generacion de contenido de rol y mundos interactivos: con el modo de razonamiento desactivable (`--reasoning off`), las respuestas son directas y adecuadas para juegos de texto o narradores interactivos donde la latencia importa.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y la compatibilidad con endpoints permiten desplegarlo como backend de chat en entornos de prueba con presupuesto de memoria reducido.
- Inferencia en entornos con VRAM limitada: al ser un modelo ternario en GGUF de 6,2 GB, puede ejecutarse en GPUs de consumo mediante llama.cpp con `-ngl 99`, lo que lo hace util para experimentacion local con modelos de 27B nominales.
- Experimentacion academica con tecnicas de poda y cuantizacion ternaria: el modelo sirve como caso de estudio reproducible de adaptacion de pesos ternarios congelados mediante mascaras aprendidas y actualizaciones de cabeza LM.
- Generacion de resumenes y continuaciones de texto en ingles dentro de aplicaciones de escritura: su entrenamiento SFT sobre pares prompt/respuesta lo hace adecuado para tareas de transformacion textual de un solo turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 6,2 GB en disco; la VRAM necesaria depende del contexto y de las capas descargadas a GPU, pero con `-ngl 99` (todas las capas en GPU) y contexto de 4.096 tokens se estima un consumo en el rango de 8-12 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del archivo, cabe previsiblemente en GPUs de consumo con 12-16 GB o mas (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090), pero no hay datos confirmados.
- Opciones de despliegue: Prism llama.cpp (fork especifico en github.com/PrismML-Eng/llama.cpp), con el comando `llama-cli -m Ternary-Bonsai-2.5-27B-Fiction-PTQ1_0-mtp.gguf -ngl 99 -c 4096 --reasoning off`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El uso de pesos de draft incluidos sugiere soporte de decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Fiction | No disponible (base 27B nominal) | 4.096 | No disponible | GGUF PTQ1_0 | Ajuste fino de ficcion en ingles sobre base ternaria |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B nominal (sin verificar) | No disponible | No disponible | GGUF | Modelo base sin ajuste de ficcion |
| Modelos GGUF de 27B en cuantizacion Q4_K_M | 27B nominal | Variable | Variable | GGUF | Alternativa no ternaria con mayor huella en disco (tipicamente 15-17 GB) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Es un caveat critico antes de cualquier despliegue en produccion.
- El recuento de parametros de la ficha de Hugging Face esta marcado como sin verificar; no debe usarse para estimar VRAM ni rendimiento.
- El ajuste se realizo con una sola epoca y 512 actualizaciones de optimizador sobre 8.192 ejemplos, lo que limita la cobertura del dominio de ficcion y puede producir sobreajuste al estilo del dataset.
- Riesgo de alucinacion inherente a los modelos generativos de texto; al estar especializado en ficcion, puede inventar hechos en prompts que requieran precision factual.
- La longitud maxima de entrenamiento fue de 2.048 tokens incluyendo el prompt, inferior a la ventana de 4.096 usada en inferencia; el comportamiento mas alla de 2.048 tokens no esta validado.
- Requiere el fork Prism llama.cpp para ejecutarse; no es compatible directamente con llama.cpp estandar, lo que anade una dependencia de mantenimiento.
- El modelo depende de la tecnica de eliminacion de puertas sobre pesos ternarios congelados; la calidad puede degradarse en tareas fuera de ficcion en ingles.
- No se dispone de informacion sobre sesgos, datos de preentrenamiento del modelo base ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/electroglyph/Ternary-Bonsai-2.5-27B-Fiction
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revision del base usada: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Dataset de entrenamiento: https://huggingface.co/datasets/electroglyph/prompts2
- Revision del dataset: https://huggingface.co/datasets/electroglyph/prompts2/tree/8e893d638daaf1fc0240be9ba990113dd454d35b
- Descarga directa del GGUF: https://huggingface.co/electroglyph/Ternary-Bonsai-2.5-27B-Fiction/resolve/main/Ternary-Bonsai-2.5-27B-Fiction-PTQ1_0-mtp.gguf
- Prism llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- Paper de referencia (Lu et al.): https://arxiv.org/abs/2611.10866
