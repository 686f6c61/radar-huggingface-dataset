# Hackwithhassan/transformer-en-hi

## Resumen

transformer-en-hi es un modelo de traduccion automatica ingles-hindi desarrollado por el usuario Hackwithhassan. Se trata de una reimplementacion desde cero de la arquitectura Transformer original (Vaswani et al., 2017) en PyTorch, entrenada especificamente para la tarea de traduccion EN→HI sobre el corpus IITB English-Hindi. El modelo es deliberadamente pequeno: 9.4 millones de parametros, d_model de 256 y 4 capas en encoder y decoder, frente a los 65 millones del Transformer base del paper.

El interes del modelo no reside en su rendimiento absoluto, sino en su caracter didactico y reproducible: atencion multi-cabeza, posiciones sinusoidales, embeddings compartidos, warmup schedule, label smoothing, checkpoint averaging, beam search, BPE y calculo de BLEU estan implementados a mano. Todo el entrenamiento se realizo en un solo portatil Apple M1 Pro con 16 GB de RAM en 20.000 pasos.

Es relevante como referencia para quienes quieren entender el Transformer original a nivel de implementacion, como baseline ligero de traduccion EN-HI y como ejemplo de que un modelo funcional de traduccion puede entrenarse con recursos de consumidor. No obstante, sus resultados (12.7 sacreBLEU, 39.3 chrF2) estan lejos de los sistemas NMT modernos y su uso en produccion es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Vaswani et al., 2017), implementacion from-scratch en PyTorch |
| Parametros totales | 9.4 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor no especifica max sequence length) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch float; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (en), hindi (hi) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dicts (.pt), no compatibles con `transformers` |
| d_model | 256 |
| Capas | 4 encoder + 4 decoder |
| Vocabulario | 8k BPE byte-level compartido |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

El modelo sigue fielmente la arquitectura Transformer original: encoder-decoder con atencion multi-cabeza, codificacion posicional sinusoidal, embeddings de entrada y salida compartidos, warmup schedule para el learning rate y label smoothing. La implementacion es propia, escrita a mano en PyTorch, e incluye tambien el beam search (beam 4, length penalty 0.6) y el calculo de BLEU/chrF. Los checkpoints son state dicts planos para la clase `Transformer` del repositorio del autor, no modelos compatibles con la libreria `transformers`.

El entrenamiento se realizo sobre el corpus IITB English-Hindi, con 1.36 millones de pares tras limpieza, durante 20.000 pasos en un Apple M1 Pro de 16 GB. El vocabulario es un BPE byte-level compartido de 8k merges. Para la evaluacion se promedian los ultimos 5 checkpoints (pasos 16000 a 20000), siguiendo la seccion 6.1 del paper original. No se menciona uso de RLHF, DPO ni tecnicas de alineacion; es un modelo puramente supervisado. El autor indica que el BLEU de validacion seguia subiendo en el paso 20.000, por lo que el modelo esta infraentrenado respecto a su potencial.

## Capacidades

- Traduccion automatica directa ingles → hindi, unica tarea para la que fue entrenado.
- Generacion de texto condicionada a la entrada mediante beam search (beam 4, length penalty 0.6).
- Tokenizacion BPE byte-level compartida entre origen y destino.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente al par en-hi.
- No es compatible con la API de `transformers` (AutoModel, pipeline); requiere el codigo del repositorio del autor.

## Casos de uso

- Baseline academico de traduccion EN-HI: util como punto de partida reproducible para comparar mejoras (mas datos, mas capas, BPE mayor) en experimentos docentes o de investigacion.
- Aprendizaje y docencia: el codigo escrito a mano permite estudiar paso a paso atencion multi-cabeza, warmup, label smoothing y beam search en un caso real.
- Prototipado rapido en local: al ocupar 0.2 GB y ejecutarse en CPU, permite probar un pipeline de traduccion EN-HI sin GPU ni servicios externos.
- Preprocesamiento o traduccion de textos administrativos y enciclopedicos: el corpus IITB es mayoritariamente de ese dominio, por lo que el modelo rinde mejor en ese tipo de contenido.
- Generacion de datos sinteticos de traduccion para aumento de datos en tareas posteriores de NLP en hindi, aceptando la menor calidad.
- Experimentos de destilacion o compresion: su tamano reducido lo hace adecuado como alumno o como referencia para estudiar el efecto de reducir d_model y capas.
- Pruebas de integracion en pipelines de CI: sirve para validar infraestructura de inferencia (carga de state dicts, tokenizacion, beam search) sin coste de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`) sobre el test set IITB / WAT English-Hindi (2.507 frases), con los ultimos 5 checkpoints promediados, beam 4 y length penalty 0.6:

| Metrica | Valor |
|---|---|
| sacreBLEU (13a) | 12.7 |
| chrF2 | 39.3 |

El autor cita como referencia los 12.23 BLEU del sistema NMT del paper del corpus IITB, aunque advierte que la tokenizacion es distinta y no es una comparacion equivalente. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente (GTX 1050, RTX 3060, etc.). Para entrenamiento, el autor uso un Apple M1 Pro de 16 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e integradas.
- Opciones de despliegue: solo mediante el codigo del repositorio del autor (`translate.py` con PyTorch). No es compatible con vLLM, llama.cpp, Ollama ni TGI porque los pesos no siguen el formato de `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 9.4M de parametros en CPU, la latencia por frase sera del orden de decenas o cientos de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU EN-HI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| transformer-en-hi (este) | 9.4M | no disponible | 12.7 sacreBLEU (13a) | MIT | Hugging Face, requiere repo propio |
| Transformer base del paper (Vaswani et al.) | 65M | no disponible | no aplica (entrenado en WMT En-De/En-Fr) | no disponible | no disponible |
| Sistema NMT del paper IITB | no disponible | no disponible | 12.23 BLEU (tokenizacion distinta) | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos NMT modernos (IndicTrans, NLLB, etc.) en el par EN-HI.

## Limitaciones y advertencias

- Modelo muy pequeno (9.4M parametros): calidad limitada en frases largas, habla coloquial, jerga y dominios distintos del administrativo/enciclopedico.
- Entrenado solo sobre IITB English-Hindi, con sesgo de dominio hacia texto gubernamental y enciclopedico.
- La salida tiende a ser aproximadamente un 13% mas corta que la referencia, segun el propio autor.
- El BLEU de validacion seguia subiendo en el paso 20.000: el modelo esta infraentrenado.
- Riesgo de alucinacion y de traducciones inexactas, especialmente fuera del dominio de entrenamiento.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el codigo del repositorio del autor para inferencia.
- Resultados de benchmark no verificados (`verified: false`) y con tokenizacion distinta a la del paper de referencia.
- Licencia MIT: permite uso comercial, pero la calidad no es apta para produccion sin evaluacion previa.
- Solo soporta el par en-hi; no traduce en la direccion inversa ni a otros idiomas.
- No se especifica la longitud maxima de secuencia soportada, lo que complica su uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Hackwithhassan/transformer-en-hi
- Repositorio de codigo: https://github.com/ANDROIDHASSAN/attention-is-all-you-need-hindi
- Paper original del Transformer: https://arxiv.org/abs/1706.03762
- Dataset IITB English-Hindi: https://huggingface.co/datasets/cfilt/iitb-english-hindi
