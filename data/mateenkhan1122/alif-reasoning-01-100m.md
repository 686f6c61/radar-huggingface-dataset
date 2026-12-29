# Mateenkhan1122/alif-reasoning-01-100m

## Resumen

alif-reasoning-01-100m (denominado MSSE-100M-Reasoning-1 en su model card) es un modelo de generacion de texto de tipo Mixture-of-Experts (MoE) disperso, con 98.550.272 parametros totales y aproximadamente 61 millones activos por token. Lo desarrolla Abdul Mateen (usuario de Hugging Face Mateenkhan1122) y pertenece a la familia MSSE (Multi-scale Sparse Expert). Se distribuye como modelo base preentrenado, sin etapas de instruction tuning ni alineamiento de seguridad.

Su interes practico reside en ser un MoE pequeño entrenado desde cero, con una arquitectura poco habitual (atencion global y local combinadas, experto compartido y enrutado top-2), que sirve como banco de pruebas para investigacion en MoE de baja escala y como punto de partida para fine-tuning. El modelo esta orientado a la categoria "reasoning", usa un vocabulario de 48.000 tokens y se entreno con secuencias de 2048 tokens, aunque la configuracion maxima declarada es de 8192.

Se publica bajo licencia CC-BY-4.0, en formato safetensors FP16, con codigo propio (`model.py`) que impide cargarlo mediante `AutoModelForCausalLM`. En el momento de la consulta registra 160 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts disperso, 12 capas, hidden size 512, GQA (8 cabezas query, 2 key-value) |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens de entrenamiento; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (solo pesos FP16 safetensors publicados) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas con hidden size 512. La atencion usa grouped-query attention con 8 cabezas de query y 2 cabezas key-value. Incorpora un esquema de contexto multi-escala: las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indexadas desde 0) usan atencion global; como las secuencias de entrenamiento eran de 2048 tokens, la ventana local nunca se supero durante el preentrenamiento. Cada capa dispone de un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se activan los top-2 por token; el bloque de experto es SwiGLU con tamano intermedio 512. El enrutador se regula con una perdida auxiliar de balanceo de carga con coeficiente 0,01.

El desglose de parametros es: 66.060.288 en expertos (todas las capas), 24.576.000 en embeddings de tokens (atados con la salida), 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion. Se usan RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin terminos de bias.

El entrenamiento, con AdamW (betas 0,9 y 0,95), learning rate maximo 6e-4, warmup de 200 pasos, decaimiento coseno hasta el 10 % del maximo, weight decay 0,1 y gradient clipping 1,0, planifico unas 3.815 iteraciones con 131.072 tokens por paso (objetivo de 500M tokens), en precision mixta (bf16 o fp16) y semilla de inicializacion 1234. Los datos provienen del dataset mateenkhan1122/MSSE-Dataset-Reasoning: se toma el texto de cada registro, se unen campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento terminando en `</s>` y se empaqueta en secuencias de longitud fija. No se aplico RLHF, DPO ni alineamiento posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin plantilla de chat ni seguimiento de instrucciones garantizado.
- Orientado a la categoria "reasoning" (razonamiento elemental sobre texto), aunque sin benchmarks que lo avalen.
- Modelo base preentrenado: no dispone de instruction tuning, por lo que el formato de respuesta depende de la distribucion del dataset de entrenamiento.
- Tokenizador propio (MSSE-Tokenizer, vocabulario de 48.000 tokens) con token de fin de secuencia `</s>`.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; el resto de repositorios de la familia MSSE son de urdu, pero este modelo concreto no cubre urdu.

## Casos de uso

- Investigacion sobre MoE de baja escala: comparar el comportamiento de un MoE de ~98,6M parametros totales y ~61M activos con transformers densos equivalentes en experimentos de investigacion sobre enrutamiento y balanceo de expertos.
- Punto de partida para fine-tuning: al ser un modelo base con licencia CC-BY-4.0, puede ajustarse con LoRA o fine-tuning completo en tareas de razonamiento o dominio especifico partiendo de los pesos publicados en FP16.
- Entorno educativo: ilustrar el reparto de parametros (expertos, embeddings, atencion, routers) y la implementacion de GQA y atencion multi-escala en un modelo que cabe en una GPU domestica.
- Generacion de texto en prototipos de bajo coste: para completar prefijos o generar continuaciones en tareas de laboratorio con requisitos de memoria minimos.
- Evaluacion de diseno de atencion hibrida: el esquema de ventana local de 4096 tokens con capas globales en 3, 7 y 11 permite estudiar el impacto de la atencion global dispersa en secuencias medias.
- Experimentos de tokenizacion: probar el tokenizador MSSE-Tokenizer y la concatenacion de campos del dataset MSSE-Dataset-Reasoning en pipelines propios de preprocesamiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra reportada es una perdida aproximada de 2 a 3, estimada por el autor, que no permite inferir calidad de salida.

## Requisitos de hardware

- Inventario de pesos: 98.550.272 parametros en FP16, aproximadamente 0,2 GB en disco (tamano del repo 0,2 GB).
- VRAM estimada en FP16: alrededor de 0,2-0,4 GB para los pesos, mas memoria para activaciones y KV cache; una GPU con 4-6 GB es holgada incluso con secuencias de 2048-8192 tokens.
- Cabe en cualquier GPU de consumo, incluidas integradas o tarjetas antiguas con 4 GB (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090); tambien es viable en CPU.
- Despliegue: no es compatible con `AutoModelForCausalLM`; requiere el codigo `model.py` del repositorio, `safetensors`, `tokenizers` y `huggingface_hub`. No hay conversiones a GGUF ni integracion documentada con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles; con 61M parametros activos, la inferencia en una GPU moderna deberia ser muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alif-reasoning-01-100m (MSSE-100M-Reasoning-1) | 98,55M / ~61M | 2048 entrenado, 8192 configurado | CC-BY-4.0 | Hugging Face, codigo propio |
| Otros modelos MoE pequenos de la misma familia (MSSE-100M-Urdu-1 a -7) | ~98,55M / ~61M | Igual | No disponible en la informacion | Hugging Face, idioma urdu |
| Alternativas externas de ~100M parametros | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base muy pequeno (~98,6M parametros): puede generar texto falso, repetitivo o incoherente.
- No esta instruido ni alineado; es probable que ignore instrucciones o formatos de conversacion.
- Puede reproducir sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado para una unica categoria (razonamiento en ingles); se esperan resultados debiles fuera de ese dominio y fuera del idioma ingles.
- Contexto real limitado a 2048 tokens pese a declarar 8192 configurados; no se entreno con secuencias mas largas.
- La perdida reportada (2-3) es una estimacion del autor y no mide utilidad ni precision.
- No debe usarse en decisiones medicas, legales, financieras ni de seguridad, ni en escenarios donde un error pueda causar daño.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion; el autor añade recomendaciones de uso responsable que no modifican la licencia.
- No es compatible con las utilidades estandar de Hugging Face (`AutoModelForCausalLM`), lo que complica su integracion en frameworks de produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Mateenkhan1122/alif-reasoning-01-100m)
- [Tokenizador MSSE-Tokenizer](https://huggingface.co/mateenkhan1122/MSSE-Tokenizer)
- [Dataset MSSE-Dataset-Reasoning](https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Reasoning)
- [MSSE-100M-Urdu-1 (familia)](https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1)
