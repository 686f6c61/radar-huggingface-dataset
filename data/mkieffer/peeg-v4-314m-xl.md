# mkieffer/pEEG-v4-314M-XL

## Resumen

pEEG-v4-314M-XL es un codificador fundacional (*encoder*) para electroencefalografía de cuero cabelludo (EEG), desarrollado por Max Kieffer y colaboradores del grupo thepiglab. No es un modelo generativo de lenguaje, sino un extractor de representaciones: transforma señales EEG de 200 Hz en vectores de 1280 dimensiones que sirven como base para tareas clínicas y de neurociencia (detección de crisis epilépticas, clasificación de sueño, monitorización en UCI, interfaces cerebro-computador). Resuelve el problema de la escasez de etiquetas en EEG clínico mediante preentrenamiento auto-supervisado sobre un corpus de 5.791 sujetos.

La arquitectura es un transformer de tipo JEPA (Joint-Embedding Predictive Architecture) con objetivo puro EMA-JEPA más un regularizador SIGReg, operando a una frecuencia efectiva de 2 Hz tras el parcheado de la señal. El checkpoint total contiene 314,53 millones de parámetros, de los cuales 279,2 millones corresponden al codificador de inferencia. La dimensión del modelo es 1280, con 14 capas y 20 cabezas de atención.

Es relevante ahora porque es la versión XL de la cuarta generación de la familia pEEG y se presenta como el nuevo ancla clínica de la serie, con una media estricta de 55,41% en 14 tareas sobre particiones de validación aisladas por sujeto (protocolo de cero fugas), superando en 2,35 puntos porcentuales al ancla anterior v2_big con 1,96 veces más throughput en GPU. La licencia es de uso responsable restringido a investigación académica y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EEGV2 Fast-JEPA 2 Hz XL (transformer JEPA con EMA y SIGReg), d_model=1280, depth=14, n_heads=20, patch_samples=100 |
| Parametros totales | 314,53 M (checkpoint completo); 279,2 M en el codificador de inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; entrada de 10 s a 200 Hz (2000 muestras) en el ejemplo de uso; montajes arbitrarios de 2 a 128+ canales |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión nativa; el ejemplo usa bfloat16 en CUDA) |
| Idiomas soportados | No aplica (modelo de señales EEG, no de texto) |
| Licencia | peeg-responsible-use-research (uso responsable; solo investigación académica y evaluación no comercial) |
| Formato de pesos | PyTorch (`ckpt.pt`, 1199,9 MB) más `config.json` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia EEGV2 Fast-JEPA y se entrena con un objetivo puro EMA-JEPA (predicción en el espacio de embeddings con una copia del codificador actualizada por media móvil exponencial) complementado con un regularizador SIGReg que actúa como ancla clínica. La configuración reportada indica `spec_weight=0.00` y `b=128`. La señal de entrada se preprocesa con filtro paso banda de 0,3 a 75 Hz, notch de red eléctrica, normalización dividiendo entre 100 µV y recorte al rango [-20, 20]. El parcheado usa `patch_samples=100`, lo que a 200 Hz da parches de 0,5 s y una frecuencia efectiva de 2 Hz en la representación.

El preentrenamiento se realizó sobre el corpus Pre-Quarantine Commercial-27, con una partición unificada de 5.791 sujetos y protocolo de cero fugas entre sujetos (las particiones TEST permanecen selladas). El corpus contiene un 0,42% de almacenes upstream con licencia no comercial (`-NC`). El modelo acepta montajes referenciales 10-20 y 10-10, así como bipolares, mediante codificación posicional de electrodos `ElectrodePE6D`, lo que permite uso zero-shot con configuraciones de canales distintas a las del entrenamiento.

## Capacidades

- Extracción de características EEG: produce representaciones agrupadas (`pooled`, [B, 1280]) y por canal (`per_channel`, [B, C, 1280]) listas para sondas lineales o clasificadores posteriores.
- Clasificación clínica de eventos: detección de crisis epilépticas, eventos EEG anómalos y patrones de monitorización en UCI.
- Clasificación de fases de sueño (Sleep-EDF, HMC).
- Decodificación de imaginación motora e interfaces cerebro-computador (BCIC-IV-2a, PhysioNet-MI).
- Detección de potenciales evocados P300 y clasificación de SSVEP.
- Estimación de carga cognitiva (EEGMAT) y análisis de afecto (FACED).
- Soporte de montajes arbitrarios de 2 a 128+ canales sin reentrenamiento.
- Inferencia en bfloat16 sobre CUDA y en CPU.
- No dispone de tool calling, agentes, generación de texto ni capacidades multimodales de lenguaje.

## Casos de uso

- Detección de crisis epilépticas en monitorización continua: usar las representaciones `pooled` como entrada a una sonda logística entrenada con pocas etiquetas del hospital; el AUROC de 98,22% en Siena con sonda congelada indica que la separación de patrones ictales es alta sin ajuste fino.
- Clasificación automática de fases de sueño en estudios de polisomnografía: el modelo alcanza 75,62% de balanced accuracy en HMC y 73,78% en Sleep-EDF, suficiente para triaje previo a la revisión del especialista.
- Monitorización de UCI y detección de eventos críticos: con 56,88% de balanced accuracy en HMS-6, sirve como extractor para sistemas de alerta temprana que combinen EEG con otras señales.
- Interfaces cerebro-computador basadas en imaginación motora: el salto de +4,98 pp en BCIC-IV-2a frente a v2_big permite construir decodificadores con menos datos de calibración por usuario.
- Sistemas P300 para comunicación asistida: el AUROC de 69,77% en ERP-BCI (+10,23 pp) lo hace útil como extractor en deletreadores P300 que necesitan reducir el número de repeticiones por carácter.
- Análisis de carga cognitiva en entornos de trabajo o conducción: el AUROC de 88,42% en EEGMAT permite estimar el esfuerzo mental a partir de EEG de pocos canales.
- Investigación en neurociencia computacional: servir como backbone congelado para estudiar representaciones neuronales en nuevos datasets sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados estrictos sobre particiones de validación aisladas por sujeto, con sondas lineales congeladas (regresión logística L2, máximo de 3 cabezas sobre `encoder_pooled`, `encoder_per_channel` y `encoder_pooled_time`). Las particiones TEST permanecen selladas.

| Benchmark | Metrica | pEEG-v4-314M-XL (VAL) | v2_big (VAL) | Delta |
|---|---|---|---|---|
| HMS-6 (UCI) | BAcc (%) | 56,88 | 56,78 | +0,10 pp |
| TUEV (eventos) | BAcc (%) | 63,58 | 54,62 | +8,96 pp |
| Siena (crisis) | AUROC (%) | 98,22 | 97,86 | +0,36 pp |
| HMC (sueño) | BAcc (%) | 75,62 | 75,14 | +0,48 pp |
| Sleep-EDF | BAcc (%) | 73,78 | 74,13 | -0,35 pp |
| BCIC-IV-2a (MI) | BAcc (%) | 43,26 | 38,28 | +4,98 pp |
| BCIC-2a NA (4-40 Hz) | BAcc (%) | 28,07 | 28,40 | -0,33 pp |
| PhysioNet-MI (64ch) | BAcc (%) | 45,21 | 45,62 | -0,40 pp |
| PhysMI NA (4-40 Hz) | BAcc (%) | 31,50 | 34,10 | -2,60 pp |
| FACED (afecto) | BAcc (%) | 27,22 | 25,88 | +1,34 pp |
| ERP-BCI (P300) | AUROC (%) | 69,77 | 59,54 | +10,23 pp |
| EEGMAT (carga) | AUROC (%) | 88,42 | 90,34 | -1,92 pp |
| SSVEP-Nakanishi | BAcc (%) | 48,06 | 35,56 | +12,50 pp |
| Inner Speech | BAcc (%) | 26,10 | 26,54 | -0,44 pp |
| Media 14 tareas | Macro mean | 55,41% | 53,06% | +2,35 pp (8/14 victorias) |

Throughput: 3,56 ms por muestra de 19 canales x 10 s, 1,96 veces el de v2_big.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1199,9 MB en precisión nativa; en bfloat16 el codificador de 279,2 M parámetros requiere aproximadamente 0,6 GB de pesos más activaciones, por lo que una GPU consumer de 8 GB es suficiente para lotes pequeños.
- GPU recomendadas: RTX 4090, A100 o H100 para mayor throughput; cualquier GPU CUDA con soporte bfloat16 sirve para inferencia; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: PyTorch nativo mediante `eegfm.eval.run.load_encoder` y el repositorio `thepiglab/pEEG`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,56 ms por muestra de 19 canales x 10 s en la GPU de referencia del autor; 1,96x frente a v2_big.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Media 14 tareas (VAL) | Licencia |
|---|---|---|---|---|
| pEEG-v4-314M-XL | 314,53 M (279,2 M inferencia) | 10 s a 200 Hz, 2-128+ canales | 55,41% | Uso responsable, solo investigación |
| pEEG v2_big (ancla anterior) | No disponible | No disponible | 53,06% | Uso responsable, solo investigación |
| Otros codificadores EEG fundacionales (p. ej. LaBraM, EEGPT) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card declara explícitamente que es un modelo de investigación e ingeniería, no apto para diagnóstico ni uso clínico directo.
- Licencia restrictiva: `peeg-responsible-use-research` limita el uso a investigación académica y evaluación no comercial; cualquier uso comercial requiere autorización expresa.
- El corpus de entrenamiento incluye un 0,42% de almacenes upstream con licencia no comercial, lo que condiciona la redistribución y el uso.
- Las puntuaciones reportadas son sobre VAL, no sobre TEST; el rendimiento real en datos completamente nuevos puede diferir.
- Rendimiento bajo en varias tareas: 26,10% en Inner Speech, 27,22% en FACED y 28,07% en BCIC-2a NA indican que la representación no captura bien esos fenómenos.
- Dependencia del preprocesado: el modelo espera señal a 200 Hz con filtro 0,3-75 Hz, notch de red, normalización /100 µV y recorte [-20, 20]; desviarse de ese pipeline degrada las representaciones.
- No es un modelo generativo ni conversacional: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- Riesgo de sesgo por composición del corpus: los datasets clínicos no representan por igual a todas las poblaciones, edades ni equipos de registro.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, etc.), lo que limita el despliegue en entornos de muy baja memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkieffer/pEEG-v4-314M-XL
- Repositorio de código: https://github.com/thepiglab/pEEG
- Licencia: https://huggingface.co/mkieffer/pEEG-v4-314M-XL/blob/main/LICENSE
- Configuración: https://huggingface.co/mkieffer/pEEG-v4-314M-XL/blob/main/config.json
- Resultados de evaluación VAL: https://huggingface.co/mkieffer/pEEG-v4-314M-XL/blob/main/bench_val_only.json
