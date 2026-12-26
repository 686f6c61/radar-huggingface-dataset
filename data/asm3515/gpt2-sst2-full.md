# asm3515/gpt2-sst2-full

## Resumen

`asm3515/gpt2-sst2-full` es un ajuste fino completo de GPT-2 (124,4 millones de parametros) para clasificacion binaria de sentimiento en frases de resenas de peliculas en ingles. Lo publica Ajinkya Shekhar More (usuario `asm3515`), autor de un trabajo de investigacion sobre robustez adversarial de metodos de ajuste eficiente en parametros (PEFT) presentado en IEEE SoutheastCon 2026.

El modelo parte de `openai-community/gpt2`, la conocida arquitectura transformer decoder-only de OpenAI, y se entrena sobre el conjunto SST-2 (`stanfordnlp/sst2`) para predecir dos etiquetas: `LABEL_0` (negativo) y `LABEL_1` (positivo). Su relevancia no esta en la tarea en si, que es un benchmark clasico, sino en que sirve como referencia de comparacion frente a variantes LoRA dentro de un estudio sobre si el ajuste fino completo es mas o menos vulnerable a ataques adversariales que el ajuste con LoRA.

Con una exactitud declarada del 89,68% y un F1 macro de 0,8966 sobre la particion de validacion de SST-2 (872 ejemplos), el modelo se situa en el rango habitual de los clasificadores basados en GPT-2 afinados para esta tarea. La licencia es MIT y el repositorio ocupa 0,5 GB en formato `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) con cabeza de clasificacion de secuencia |
| Parametros totales | 124.441.344 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2; la evaluacion recorta a 512 tokens) |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; al ser un modelo transformers estandar es convertible a 8 y 4 bits con herramientas externas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 de 124 millones de parametros (12 capas, 12 cabezas de atencion, dimension de embedding 768), una arquitectura transformer decoder-only con atencion causal completa. Sobre la representacion de la secuencia se anade una cabeza de clasificacion para producir la etiqueta binaria de sentimiento. El entrenamiento consiste en un ajuste fino completo, no PEFT: se actualizan todos los pesos del modelo base.

Segun la model card, el entrenamiento se realizo sobre SST-2 durante 3 epocas, con tasa de aprendizaje 5e-05, tamano de lote 16, optimizador Adam y semilla 42. El registro de entrenamiento muestra una perdida de entrenamiento que cae de 0,2113 (epoca 1) a 0,0988 (epoca 3), y una exactitud de validacion que pasa de 0,8991 en la primera epoca a 0,9117 en la tercera. El autor advierte de que el checkpoint guardado puede proceder de una epoca anterior a la ultima. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion binaria de sentimiento (positivo o negativo) en frases de resenas de peliculas en ingles.
- Salida con dos etiquetas (`LABEL_0` = negativo, `LABEL_1` = positivo) consumible directamente con el pipeline `text-classification` de `transformers`.
- Evaluacion sobre secuencias de hasta 1024 tokens; el autor reporta la metrica con textos recortados a 512 tokens.
- Uso como modelo de referencia en experimentos de robustez adversarial frente a ataques de perturbacion de texto.
- No dispone de generacion de texto, razonamiento, generacion de codigo, matematicas, vision, audio, tool calling ni capacidad de agentes.
- Monolingue en ingles: no hay soporte multilingue declarado.

## Casos de uso

- **Analisis de sentimiento en resenas de cine**: el modelo clasifica frases de criticas y resenas como positivas o negativas con una exactitud cercana al 89,7% en SST-2, suficiente para agregar valoraciones por pelicula en un corpus de criticas en ingles.
- **Investigacion en robustez adversarial**: sirve como linea base de ajuste fino completo frente a variantes LoRA del mismo modelo, lo que permite reproducir el estudio del autor sobre si el PEFT cambia la vulnerabilidad a ataques de sustitucion de palabras.
- **Clasificacion de opiniones en encuestas abiertas en ingles**: puede etiquetar comentarios textuales de usuarios en productos o servicios cuando el dominio de entrada se parezca al de resenas y no se requiera sensibilidad a matices finos.
- **Generacion de etiquetas debiles para preentrenamiento**: con su ventana de 1024 tokens y su cabeza de clasificacion se puede usar para anotar automaticamente grandes volumenes de frases en ingles y construir datos de entrenamiento para otros modelos.
- **Demostracion docente de ajuste fino de transformers**: el codigo de uso en la model card ilustra en dos lineas un pipeline de clasificacion y sirve como ejemplo de reproducibilidad en cursos sobre NLP.
- **Evaluacion comparativa de familias de modelos pequenos**: por su tamano (124 M) y su licencia MIT, puede integrarse en bancos de pruebas locales que midan el coste-efectividad de models decoder-only pequenos frente a encoders como BERT.
- **Punto de partida para clasificadores de dominio**: aunque no es su proposito principal, su cabeza de clasificacion y su contexto de 1024 tokens facilitan un reajuste rapido con nuevos datos de resenas o de otros dominios en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados externamente):

| Conjunto | Ejemplos | Exactitud | F1 macro | Verificado |
|---|---|---|---|---|
| SST-2 validacion | 872 | 0,8968 (89,7%) | 0,8966 (0,897) | No |

Registro de entrenamiento por epoca (detalles del autor):

| Epoca | Paso | Perdida entrenamiento | Perdida validacion | Exactitud | F1 | Precision | Recall |
|---|---|---|---|---|---|---|---|
| 1 | 4210 | 0,2113 | 0,5260 | 0,8991 | 0,8991 | 0,9159 | 0,8829 |
| 2 | 8420 | 0,1357 | 0,3950 | 0,8968 | 0,9011 | 0,8798 | 0,9234 |
| 3 | 12630 | 0,0988 | 0,4220 | 0,9117 | 0,9138 | 0,9087 | 0,9189 |

El autor indica que la medicion se hizo en diciembre de 2026 sobre el conjunto completo de validacion, recortando el texto a 512 tokens. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: alrededor de 0,5 GB en FP32 (124 M de parametros x 4 bytes) y del orden de 0,25 GB en FP16 o BF16. El repositorio ocupa 0,5 GB en `safetensors`.
- **GPU recomendadas**: cualquier GPU con 1 GB o mas de memoria es suficiente; el modelo no requiere A100, H100 ni placas de datacenter. Ejecuta con holgura en RTX 3060, RTX 4060, RTX 4090, Tesla T4 o incluso en Apple Silicon con MPS.
- **Cabe en GPU de consumo**: si, en cualquier GPU consumer moderna y tambien en CPU, dado el tamano del modelo.
- **CPU y RAM**: la inferencia cabe en menos de 1 GB de RAM en FP32; la longitud de contexto (1024 tokens) es el factor dominante en memoria de activaciones.
- **Opciones de despliegue**: `transformers` con pipeline `text-classification`, `text-generation-inference` (TGI) como backend de clasificacion, `vLLM` (el modelo es compatible con endpoints), `Ollama` o `llama.cpp` previa conversion a GGUF, y `optimum` con ONNX para entornos sin PyTorch.
- **Latencia y throughput**: no disponible. El autor no publica mediciones; por el tamano del modelo se espera una latencia de milisegundos por frase en GPU consumer y orden de decenas de milisegundos en CPU, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | SST-2 validacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| `asm3515/gpt2-sst2-full` | GPT-2 decoder-only + cabeza de clasificacion | 124 M | 1024 tokens | 0,8968 exactitud / 0,8966 F1 (autor) | MIT | safetensors |
| `openai-community/gpt2` (base, sin ajuste) | GPT-2 decoder-only | 124 M | 1024 tokens | No aplica (modelo de generacion) | MIT | safetensors |
| Modelos BERT-base afinados en SST-2 | BERT encoder-only | 110 M | 512 tokens | Alrededor de 0,92-0,94 en literatura (no medido aqui) | Variable segun checkpoint | safetensors |

La comparativa con los clasificadores BERT base se ofrece como referencia general; los valores citados no proceden de mediciones de esta ficha y no se han verificado. No se dispone de comparativas directas publicadas por el autor frente a variantes LoRA del mismo modelo fuera de las conclusiones del estudio: en 54 pruebas directas, el ajuste completo gano en 27, LoRA en 26 y hubo un empate.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es vulnerable a cambios pequenos en la redaccion: es exactamente el fenomeno que estudiaba su trabajo. No debe usarse donde un usuario pueda intentar enganarlo sin protecciones adicionales.
- Entrenado solo con frases de resenas de peliculas en ingles; el rendimiento en otros dominios o en otros idiomas sera sensiblemente inferior y no esta cuantificado.
- El modelo no ha sido auditado para sesgos; el autor lo describe como construido para investigacion.
- Riesgo de alucinacion bajo para la tarea de clasificacion binaria, pero la salida se limita a una etiqueta y no proporciona explicaciones ni confianza calibrada.
- Sesgo de dominio y de genero de la fuente SST-2: las resenas de cine tienen patrones estilisticos que el modelo puede estar infraajustando o sobreajustando.
- El checkpoint guardado puede corresponder a una epoca anterior a la tercera, por lo que las metricas de validacion del ultimo registro (0,9117) no coinciden necesariamente con las del modelo publicado.
- No hay modelo indexado ni verificacion independiente de las metricas declaradas; el dato es de verificacion no confirmada.
- La licencia MIT permite uso comercial, incluida la redistribucion, siempre que se incluya el aviso de copyright y de licencia correspondiente. No se mencionan restricciones adicionales por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/gpt2-sst2-full
- Modelo base: https://huggingface.co/openai-community/gpt2
- Conjunto de datos SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Paper IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis doctoral (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor en GitHub: https://github.com/Asm3515
- Perfil del autor en LinkedIn: https://linkedin.com/in/ajinkyasmore
- Web personal del autor: https://www.theasmtheory.com
