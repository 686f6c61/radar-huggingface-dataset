# Mateenkhan1122/alif-urdu-07-100m

## Resumen

MSSE-100M-Urdu-7 es un modelo de generacion de texto en urdu de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (publicado bajo el usuario Mateenkhan1122 en Hugging Face). Se trata de un modelo de lenguaje causal con arquitectura Mixture-of-Experts dispersa, entrenado desde cero, con 98.550.272 parametros totales y aproximadamente 61 millones activos por token.

El modelo esta pensado como base preentrenada de investigacion y experimentacion, sin etapa de ajuste por instrucciones ni alineamiento de seguridad. Su relevancia radica en ser un ejemplo abierto y compacto de MoE disperso con atencion multi-escala (ventana deslizante local combinada con capas de atencion global) y tokenizador propio de 48.000 entradas, orientado a un idioma con relativamente pocos recursos como el urdu.

Se entrena con secuencias de 2048 tokens y una ventana de atencion local de 4096, con 12 capas, tamano oculto 512 y un objetivo de 625 millones de tokens de entrenamiento. El repositorio ocupa 0,2 GB y los pesos se publican en safetensors en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts disperso (SwiGLU), atencion multi-escala (ventana deslizante local + capas globales), GQA |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | Entrenado con 2048 tokens; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas, tamano oculto 512 y atencion con 8 cabezas de consulta y 2 de clave-valor (grouped-query attention). La atencion es multi-escala: las capas locales usan una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 (contando desde 0) emplean atencion global. Cada capa integra un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se seleccionan los 2 superiores por token; el bloque experto usa SwiGLU con tamano intermedio 512 y una perdida auxiliar de balanceo de carga con coeficiente 0,01. Ademas, utiliza RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos y sin terminos de sesgo en las capas lineales. El reparto de parametros es: expertos 66.060.288, embedding de tokens 24.576.000 (compartido), atencion 7.864.320, routers 36.864 y normalizacion 12.800.

El entrenamiento se realiza con AdamW (betas 0,9 y 0,95), tasa de aprendizaje maxima de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, recorte de gradientes de 1,0 y precision mixta (bfloat16 o float16). Se procesan 131.072 tokens por paso de optimizador durante aproximadamente 4.769 pasos (objetivo de 625 millones de tokens). Los datos provienen de MSSE-Dataset-Urdu; el texto se tokeniza, se termina cada documento con la etiqueta de fin de secuencia y se empaqueta en secuencias de longitud fija. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en urdu a partir de una semilla de texto.
- Razonamiento y generacion de codigo: no disponibles de forma verificada; al ser un modelo base pequeno y sin ajuste, su desempeño en estas tareas es limitado y no documentado.
- Tool calling y function calling: no soportado (modelo base sin instrucciones).
- Uso en agentes y razonamiento multi-paso: no soportado de forma nativa.
- Capacidades multilingues: solo urdu; el rendimiento fuera de urdu es debil segun el autor.
- Capacidades especiales: atencion multi-escala con capas globales y expertos dispersos; no se documenta modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion sobre MoE dispersos de tamano reducido: util como banco de pruebas para estudiar enrutamiento de expertos, balanceo de carga y perdidas auxiliares con 98,5 millones de parametros y 2 expertos activos de 6.
- Docencia y experimentos academicos: permite ilustrar el funcionamiento de grouped-query attention, atencion multi-escala y embeddings compartidos en un modelo entrenable en hardware modesto.
- Punto de partida para ajuste fino en urdu: al ser un modelo base con licencia permisiva (CC-BY-4.0), se puede continuar su preentrenamiento con dominio especifico y luego ajustar por instrucciones.
- Generacion de texto en urdu para prototipos de bajo coste: con ~61 millones de parametros activos y pesos FP16 de 0,2 GB, es viable en CPU y GPU de consumo para generar borradores o completar frases.
- Evaluacion comparativa de familias de modelos pequenos: la familia MSSE-100M-Urdu incluye ocho variantes con el mismo presupuesto de datos (625 millones de tokens), lo que permite comparar configuraciones de entrenamiento.
- Base para modelos didacticos de procesamiento de lenguaje natural en lengua urdu, con tokenizador propio de 48.000 entradas que puede reutilizarse en otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente una perdida aproximada de 2 a 3, sin datos separados de MMLU, HumanEval, GSM8K ni evaluaciones en urdu.

## Requisitos de hardware

- VRAM para inferencia: en FP16 los pesos ocupan aproximadamente 0,2 GB; con el estado de activaciones y cache de clave-valor para 2048 tokens, el consumo real es ligeramente superior, pero inferior a 1 GB en la practica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluida RTX 3050, RTX 3060, RTX 4060 o superiores; tambien A100 o H100 por capacidad pero no necesarias.
- Cabe en GPU de consumo: si, con holgura, en practicamente cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: el modelo no se carga con `AutoModelForCausalLM`; requiere su propio codigo (`model.py` con las clases `ALIF` y `Cfg`), `safetensors` y `tokenizers` de la libreria Hugging Face. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-7 | 98,5 M (61 M activos) | 2048 entrenado / 8192 configurado | CC-BY-4.0 | Urdu | MoE disperso, pesos FP16, codigo propio |
| MSSE-100M-Urdu-1 a 6 y 8 | 98,5 M (familia) | 2048 entrenado | CC-BY-4.0 | Urdu | Variantes de la misma familia; no disponible el detalle de cada una |
| Otros modelos pequenos para urdu | No disponible | No disponible | No disponible | Urdu | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo base pequeno: puede generar texto falso, repetitivo o incoherente.
- No sigue instrucciones, porque no tiene ajuste por instrucciones ni alineamiento de seguridad.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento (MSSE-Dataset-Urdu).
- Entrenado solo en urdu; el rendimiento fuera de urdu es debil.
- Probable alucinacion en tareas factuales por su tamano y presupuesto de entrenamiento (625 millones de tokens).
- Aunque la ventana configurada es de 8192 tokens, no se entreno mas alla de 2048, por lo que el comportamiento en longitudes superiores no esta garantizado.
- Requiere cargar el modelo con codigo propio (`model.py`), ya que no es compatible con `AutoModelForCausalLM`; esto complica pipelines estandar de despliegue.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se documentan condiciones adicionales; las recomendaciones del autor (no usar para ataques, malware, fraude, etc.) son peticiones y no anaden restricciones a la licencia.
- No apto para decisiones medicas, legales, financieras o de seguridad sin revision humana cualificada.

## Enlaces

- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-07-100m
- Model card en Hugging Face (familia MSSE-100M-Urdu): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 y sucesivos hasta MSSE-100M-Urdu-8
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
