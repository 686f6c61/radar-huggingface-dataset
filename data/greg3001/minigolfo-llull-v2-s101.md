# Greg3001/minigolfo-llull-v2-s101

## Resumen

minigolfo-llull-v2-s101 es un modelo de lenguaje de tipo MoE (mezcla de expertos) con ventana de contexto fija de 1.000 tokens, desarrollado por Greg3001 como un envio de la iniciativa Parámetro Minigolfo de CervantesLabs. Se trata de un modelo pequeno y denso en innovaciones arquitectonicas orientado a lenguas ibericas: espanol (es), catalan (ca), gallego (gl) y euskera (eu). Publicado bajo licencia Apache 2.0 en Hugging Face con 12,4 GB de pesos en safetensors.

El modelo parte de machado-eco (Iznardo) escalado al preset de picaro-v3 (ArthurOstapenko): 18 capas, dimension oculta de 512 y MoE activo en todas las capas, con 320 como dimension de cada experto y modulos Engram en las capas 5 y 12. Incorpora dropout lexico de 0,1 y dropout residual de 0,03, ademas de weight decay de 0,03 en las tablas.

Su interes radica en ser un ejercicio reproducible de entrenamiento de bajo coste (menos de 3 x 10^17 FLOPs, 1,5 pasadas sobre las primeras 500.000 filas del dataset comun) con resultados de BPB publicados en lm-eval para las cuatro lenguas. La numeracion "s101" indica la semilla utilizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos en las 18 capas) con modulos Engram en capas 5 y 12 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000 tokens (ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos de configuracion declarados: hidden_size 512, num_hidden_layers 18, attn_dim 512, moe_expert_dim 320, moe_layers 0-17, engram_layers [5, 12], lex_drop 0,1, resid_drop 0,03, lex_v4_buckets 262.144, semilla 101.

## Arquitectura y entrenamiento

El modelo es un transformer de 18 capas con dimension oculta y de atencion de 512, con capa MoE en todas las capas y dimension de experto de 320. Incorpora dos modulos Engram (en las capas 5 y 12), un mecanismo de memoria o embedding adicional asociado al proyecto parametro-golfo. El vocabulario lexico emplea 262.144 buckets (lex_v4_buckets).

El entrenamiento se realizo sobre las primeras 500.000 filas del dataset comun, en orden, con las repeticiones declaradas en el envio, a razon de 1,5 pasadas y un coste computacional inferior a 3 x 10^17 FLOPs. Se aplicaron dropout lexico de 0,1, dropout residual de 0,03 y weight decay de 0,03 en las tablas. La evaluacion oficial de BPB se realizo con lm-eval a max_length 1000 en precision FP32. Cada carpeta ck_XXX corresponde a un checkpoint publicado como modelo de Hugging Face independiente, con codigo propio (trust_remote_code=True) y su tokenizador oficial.

## Capacidades

- Modelado de lenguaje y generacion de texto en espanol, catalan, gallego y euskera.
- Ventana de contexto fija de 1.000 tokens, adecuada para tareas de prompt corto y continuacion.
- Soporte de codigo propio mediante trust_remote_code=True (tokenizador oficial incluido por checkpoint).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada a las cuatro lenguas ibericas indicadas.
- Uso principal como modelo de investigacion y experimentacion con la arquitectura parametro-golfo.

## Casos de uso

- Investigacion sobre arquitecturas MoE de bajo coste: el modelo sirve como punto de partida reproducible para estudiar el efecto de Engram, dropout lexico y residual en modelos pequenos.
- Experimentacion con lenguas minorizadas: permite medir BPB y calidad en gallego y euskera, donde hay pocos modelos abiertos de este tamano.
- Continuacion de texto corta en espanol: con ventana de 1.000 tokens encaja en tareas de autocompletado o generacion breve en entornos de prueba.
- Evaluacion comparativa de checkpoints: los cortes ck_010 a ck_100 permiten trazar curvas de aprendizaje y validar metodologias de evaluacion.
- Prototipado de tokenizadores y vocabularios ibericos: el tokenizador oficial por checkpoint facilita pruebas de segmentacion multilingue.
- Docencia y formacion: por su licencia Apache 2.0 y bajo coste de entrenamiento declarado, es util como ejemplo practico de entrenamiento de MoE.
- Base para fine-tuning ligero en tareas de clasificacion o generacion muy acotadas en las cuatro lenguas, siempre que la longitud de entrada no supere 1.000 tokens.

## Benchmarks y rendimiento

Resultados de BPB oficial (lm-eval, max_length=1000, FP32) por corte de entrenamiento:

| Corte | ES | CA | GL | EU | Ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| ck_010 | 1,0717 | 1,1952 | 1,2488 | 1,3651 | 1,1905 |
| ck_025 | 0,9685 | 1,0701 | 1,1292 | 1,2281 | 1,0729 |
| ck_050 | 0,9207 | 1,0084 | 1,0673 | 1,1557 | 1,0146 |
| ck_075 | 0,8955 | 0,9765 | 1,0351 | 1,1161 | 0,9837 |
| ck_100 | 0,8789 | 0,9537 | 1,0137 | 1,0907 | 0,9632 |

Nota: la fila ck_100 de la model card original contiene un valor anómalo (749.952.000) en la columna ES que no es coherente con el resto; se ha omitido o debe tratarse como errata. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 12,4 GB en safetensors, por lo que la inferencia en FP16 ronda ese orden de magnitud y puede reducirse con cuantizacion (no declarada).
- GPU recomendadas: no disponibles en la documentacion. Por tamano de pesos, cabria en GPU con 16-24 GB (RTX 4090, A10, L4) en precision reducida.
- Opciones de despliegue: no se documentan; el modelo requiere trust_remote_code=True por checkpoint, lo que limita el uso directo en vLLM, llama.cpp u Ollama sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| minigolfo-llull-v2-s101 | no disponible (18 capas, d=512, MoE) | 1.000 | apache-2.0 | Envio Parámetro Minigolfo, 4 lenguas ibericas |
| picaro-v3 (ArthurOstapenko) | no disponible | no disponible | no disponible | Referencia de escala citada en la model card |
| machado-eco (Iznardo) | no disponible | no disponible | no disponible | Base arquitectonica del modelo |
| Alternativas multilingues ibericas | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Ventana de contexto de solo 1.000 tokens: inutil para documentos largos, conversaciones multi-turno extensas o tareas que requieran memoria amplia.
- Entrenamiento acotado a 500.000 filas y 1,5 pasadas con < 3 x 10^17 FLOPs: el modelo es experimental y su calidad general sera limitada.
- Riesgo alto de alucinacion por tamano y datos de entrenamiento reducidos.
- No se documentan sesgos ni evaluciones de seguridad.
- Idiomas limitados a es, ca, gl y eu; no se garantiza cobertura fuera de estos.
- El uso requiere trust_remote_code=True, lo que implica ejecutar codigo del autor: revisar la seguridad antes de produccion.
- La model card contiene una posible errata en el valor ES del corte ck_100 (749.952.000), lo que obliga a verificar los datos antes de usarlos en publicaciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es de investigacion y no esta validado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Greg3001/minigolfo-llull-v2-s101
- Codigo: https://github.com/Greg3001/parametro-golfo/tree/llull/llull
- Repositorio base citado: https://github.com/Greg3001/parametro-golfo
