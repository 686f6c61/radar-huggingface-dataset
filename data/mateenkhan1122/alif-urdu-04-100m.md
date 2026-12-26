# Mateenkhan1122/alif-urdu-04-100m

## Resumen
ALIF Urdu 04 100M (MSSE-100M-Urdu-4) es un modelo de generacion de texto en urdu de tipo base, desarrollado por Abdul Mateen. Pertenece a la familia MSSE (Multi-scale Sparse Expert) y es un modelo causal de mezcla de expertos dispersa con 98.550.272 parametros totales y aproximadamente 61 millones de parametros activos por token. Su ventana de entrenamiento fue de 2048 tokens, con una longitud maxima configurada de 8192 que no fue utilizada durante el entrenamiento.

El modelo se presenta como un ejercicio de investigacion en modelos MoE pequenos: fue entrenado desde cero con unos 625 millones de tokens objetivo del dataset MSSE-Dataset-Urdu, sin etapa de instruction tuning ni alineamiento de seguridad. Es relevante para quienes estudian arquitecturas MoE de escala reducida, para experimentos academicos y como punto de partida para fine-tuning en urdu.

Con vocabulario de 48.000 tokens, atencion de consulta agrupada y atencion global combinada con ventanas deslizantes en capas locales, el modelo prioriza la investigacion sobre la utilidad en produccion. Solo admite urdu como idioma y no ha publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos dispersa (MoE), 12 capas, hidden size 512, atencion de consulta agrupada (8 cabezas de consulta, 2 de clave-valor) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens en entrenamiento; 8192 configurados pero no entrenados mas alla de 2048 |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 en safetensors) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento
El modelo tiene 12 capas con dimension oculta 512 y utiliza atencion de consulta agrupada con 8 cabezas de consulta y 2 de clave-valor. Combina atencion local mediante una ventana deslizante de 4096 tokens en las capas locales con atencion global en las capas 3, 7 y 11 (contadas desde 0). Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se activan los 2 principales por token; el bloque de experto es SwiGLU con tamano intermedio 512. Emplea RMSNorm pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo. El desglose de parametros es: 66.060.288 en expertos de todas las capas, 24.576.000 en embeddings atados, 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion total.

El entrenamiento se realizo con AdamW (betas 0.9 y 0.95), tasa de aprendizaje pico de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay 0.1 y recorte de gradiente de 1.0. Se procesaron 131.072 tokens por paso optimizador durante aproximadamente 4.769 pasos planificados (objetivo de 625 millones de tokens), con precision mixta (bfloat16 o float16) y semilla de inicializacion 1234 compartida en la familia. Los datos consisten en el dataset MSSE-Dataset-Urdu: se extrae el texto de cada registro, se unen campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento y se termina con el token de fin de secuencia antes de empaquetar en secuencias de longitud fija. No hubo fases de RLHF ni DPO y el modelo es unicamente base, sin ajuste por instrucciones.

## Capacidades
- Generacion de texto causal en urdu a partir de un prefijo.
- Modelado de lenguaje autorregresivo con ventana efectiva de 2048 tokens.
- Investigacion sobre enrutamiento de expertos y eficiencia de modelos MoE pequenos.
- Capacidad de fine-tuning como modelo base para tareas posteriores en urdu.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de capacidades de vision o audio.
- No dispone de instruccion tuning, por lo que el seguimiento de instrucciones es debil o inexistente.
- Cobertura multilingue muy limitada: solo entrenado en urdu.

## Casos de uso
- Investigacion academica sobre modelos MoE: el modelo sirve para reproducir y analizar el comportamiento de enrutadores con un experto compartido y 6 enrutados, con 12 capas y ~98,6 M de parametros, un tamano manejable para estudios controlados de eficiencia.
- Fine-tuning para generacion de texto en urdu: al ser un modelo base entrenado con 625 millones de tokens de urdu, puede adaptarse con datasets propios para tareas concretas como completar frases o resumir textos cortos.
- Experimentos docentes sobre tokenizacion y empaquetado de secuencias: la ventana de 2048 tokens y el vocabulario de 48.000 tokens permiten practicar pipelines de entrenamiento de extremo a extremo.
- Prototipos de autocompletado en editores especializados en urdu: se puede condicionar el modelo con texto previo y muestrear continuaciones, aunque la calidad esperada seria limitada y requeriria supervision humana.
- Evaluacion de herramientas de despliegue ligero: al cargarse con safetensors y codigo propio (model.py) en FP16, es un candidato para probar conversiones a cuantizacion y comparar rendimiento en GPUs pequenas.
- Generacion sintetica de texto para augmentacion de datos en urdu: el modelo puede producir continuaciones para su uso como datos de baja calidad en experimentos, siempre revisadas por hablantes nativos.
- Estudio de sesgos y deriva en modelos pequenos de urdu: puede emplearse para medir incoherencias, repeticiones y contenido ofensivo como caso de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una perdida aproximada de 2 a 3 y advierte de que la perdida por si sola no refleja utilidad ni precision.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,2 GB para pesos FP16 segun el tamano del repositorio (0,2 GB) y ~197 MB teoricos para 98,6 M de parametros en FP16; con activaciones y secuencias de 2048 tokens se recomienda al menos 2 o 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria; modelos como RTX 3050, RTX 3060, RTX 4060, T4 o superiores; A100 y H100 funcionan pero sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el modelo usa codigo propio (model.py) y no carga con AutoModelForCausalLM, por lo que no es compatible directamente con vLLM, TGI, llama.cpp u Ollama sin conversion o implementacion propia; la inferencia indicada en la model card es en PyTorch con torch, safetensors, tokenizers y huggingface_hub.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-4 | 98,55 M totales, ~61 M activos | 2048 entrenados (8192 configurados) | CC-BY-4.0 | Hugging Face | Base, solo urdu, codigo propio |
| MSSE-100M-Urdu-1 a Urdu-8 | ~98,6 M cada uno | 2048 | CC-BY-4.0 | Hugging Face | Misma familia, mismo objetivo de 625 M de tokens |
| Otros modelos urdu de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay informacion proporcionada |

No se dispone en la informacion proporcionada de modelos comparables de otros autores con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias
- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No esta ajustado por instrucciones; no debe esperarse seguimiento de comandos.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en urdu; el rendimiento fuera de ese idioma sera debil.
- El contexto efectivo es de 2048 tokens, aunque se configuren 8192; mas alla del limite de entrenamiento la calidad degrada.
- La perdida reportada (2 a 3) es aproximada y no garantiza utilidad en aplicaciones reales.
- Solo requiere codigo propio para cargarse; no es compatible con AutoModelForCausalLM y las herramientas estandar no lo soportan directamente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor desaconseja explicitamente usos medicos, legales, financieros o decisiones de seguridad.
- Riesgo elevado de alucinacion y de contenido danino; debe revisarse la salida por una persona cualificada antes de confiar en ella.
- Sin verificado de seguridad ni alineamiento; no debe emplearse para atacar sistemas, crear malware, cometer fraude, acosar, invadir la privacidad ni generar desinformacion.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Mateenkhan1122/alif-urdu-04-100m
- Model card original (referencia): https://huggingface.co/Mateenkhan1122/alif-urdu-04-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: enlace no disponible en la informacion proporcionada
