# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive

## Resumen

`semsimula-ladder-owt-d384-l2-attention-potential-rglive` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia "semsimula" de modelos de lenguaje conservativos basados en mecánica lagrangiana. Se trata de un "probe" de Generación 2 dentro de un estudio escalonado (ladder study) pre-registrado, no un modelo de producción: su propósito es aislar el efecto de un único cambio en el grafo de gradientes respecto a su modelo padre `attention_potential`.

El modelo emplea una arquitectura no-transformer y sin atención clásica ("attention-free"), con un campo de intercambio escalar ("exchange field") que actúa como potencial conservativo sobre los estados ocultos. La innovación clave de este probe es que el gradiente del campo de intercambio se deja "vivo" (live) en la retropropagación, en lugar de estar desacoplado (detached) como en el padre. Este cambio, que no altera ningún valor de la pasada forward, reduce la perplejidad de validación en OpenWebText de 80,90 a 61,11 (−24,5%), lo que identifica la "inanición de gradiente" (gradient starvation) como la causa del mal rendimiento del padre.

Con 384 dimensiones de modelo y 2 capas (d384-l2), el checkpoint ocupa 0,6 GB y está orientado exclusivamente a inglés, con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free, modelo de lenguaje conservativo con potencial escalar y campo de intercambio (mecánica lagrangiana) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "parflm" (probablemente *particle-field language model*) y combina conceptos de mecánica lagrangiana, campos de potencial escalar y espacios de Fock con registros virtuales ("virtual registers") y un "reverse channel". La arquitectura es explícitamente no-transformer y attention-free, sustituyendo la atención estándar por un campo de intercambio conservativo ("conservative attention") con conservatividad controlada. El modelo tiene dimensión d=384 y 2 capas (l2), y se entrena sobre OpenWebText.

El entrenamiento se realizó con un presupuesto de tokens emparejado ("matched-token-budget") frente a los demás brazos del ladder study, con un esquema de learning rate WSD (warmup-stable-decay). La diferencia técnica central de este probe respecto a su padre `attention_potential` es que el gradiente del campo de intercambio se escribe explícitamente sobre tensores vivos (`relax_grad_path='live'` en `model_parf_multixi.py`), de modo que la retropropagación alcanza cada token a través de queries, keys y values. En el padre, las fuentes (Vφ y ξ) se mantenían desacopladas, y la fuerza del campo no podía enviar gradiente a ningún estado oculto. El modelo se entrenó hasta aproximadamente el paso 31.000–32.500 (mejor PPL 59,09 en el paso 31.000; final 61,06), con 0 avisos del watchdog, 0 picos, 0,8% de clip-hit (5 de 649 pasos registrados, norma máxima 1,12) y monitor de fuga SCAF limpio en las siete auditorías.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación orientado a ablación de mecanismos, no a uso general: su propósito es medir el efecto de canales de gradiente en arquitecturas conservativas.
- Razonamiento y matemáticas: no disponible como capacidad evaluada.
- Generación de código: no disponible como capacidad evaluada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: interpretabilidad mecanicista mediante "gradient-path probe", lecturas de inercia, geodésica amortiguada Vθ, canal inverso y espacio de Fock; no dispone de modo de pensamiento ni visión.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si los campos conservativos pueden igualar o superar a la atención estándar bajo un presupuesto de tokens emparejado.
- Ablación de mecanismos de gradiente: permite reproducir el experimento que demuestra que el desacoplamiento del gradiente (gradient starvation) explica la brecha de perplejidad entre el padre (80,90) y este probe (61,11).
- Validación de estudios pre-registrados: el checkpoint documenta una predicción pre-registrada (banda 63–72, punto 67) y su resultado real (61,11), útil como caso de estudio de metodología científica en ML.
- Reproducción de experimentos de física informada: investigadores que trabajen con modelos basados en energía o mecánica lagrangiana pueden usar el checkpoint para verificar lecturas de inercia, refinamiento a temperatura fija y deflexión geodésica.
- Análisis de estabilidad de entrenamiento: con 0,8% de clip-hit frente al 29,2% del brazo `attention`, sirve para estudiar condiciones de entrenamiento estables en modelos conservativos.
- Docencia y divulgación: ejemplo concreto de cómo un cambio en el grafo de gradientes que no altera la pasada forward puede cambiar drásticamente el rendimiento, útil en cursos de deep learning.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en OpenWebText, split de validación, perplejidad con bloque de 512 tokens:

| Modelo | Gradiente del campo de intercambio | PPL asentada | vs GPT-2 |
|---|---|---|---|
| `attention_potential` (padre) | detached | 80,90 | 1,624× |
| **este probe** | **live** | **61,11** | **1,227×** |
| `attention` (campo no conservativo) | live | 63,51 | 1,275× |
| `no-exchange` (sin campo de intercambio) | n/a | 66,98 | 1,345× |
| `gpt2-matched` | n/a | 49,81 | 1,000× |

Datos adicionales del autor: mejor PPL 59,09 en el paso 31.000; final 61,06. En el paso 3.000 (primera ejecución del probe): 133,74 frente a 148,99 del padre (−10,2%). Pre-registro de la ejecución completa: banda 63–72, punto 67; resultado real 61,11 (fallo por el lado bueno). Lecturas del probe frente al padre: inercia (subida de PPL al reiniciar la velocidad) +32,66 frente a +18,80; deflexión R(geo) 1,144 frente a 1,274; deflexión sin canal inverso 0,877 frente a 1,021; gate efectivo del canal inverso 0,034 frente a 0,024.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,6 GB, lo que sugiere que el checkpoint en precisión de entrenamiento cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño (d=384, l2) es probable que quepa en cualquier GPU consumer moderna (RTX 3060 o superior), aunque el autor no lo especifica.
- Cabe en GPU consumer: sí, por tamaño del repo (0,6 GB), aunque no hay confirmación explícita del autor.
- Opciones de despliegue: no disponible; la librería es PyTorch y el código de inferencia reside en el notebook `colab_fock_cfc_baoab_lowrank_depth_ladder` del repositorio `dimitarpg13/semsimula-paper`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **este probe** | no disponible (d=384, l2) | no disponible | 61,11 | CC-BY-4.0 | Hugging Face |
| `attention_potential` (padre) | no disponible (d=384, l2) | no disponible | 80,90 | no disponible | Hugging Face |
| `attention` (campo no conservativo) | no disponible (d=384, l2) | no disponible | 63,51 | no disponible | Hugging Face |
| `gpt2-matched` | no disponible (emparejado) | no disponible | 49,81 | no disponible | Hugging Face |
| GPT-2 (referencia del autor) | no disponible | no disponible | ~49,81 (1,000×) | no disponible | no disponible |

La comparativa relevante es interna a la familia semsimula: este probe supera a su padre en un 24,5% de perplejidad y al brazo no conservativo en un 3,8%, pero sigue un 22,7% por encima del modelo emparejado a GPT-2.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: el propio autor lo etiqueta como "NOT A LADDER ARM: a Generation 2 probe"; no debe usarse como modelo de lenguaje general.
- Solo inglés; sin capacidades multilingües.
- Riesgo de alucinación: no evaluado; al ser un modelo de perplejidad y no de instrucciones, no hay datos de fidelidad factual.
- Sin soporte documentado de tool calling, agentes ni instrucciones; el pipeline es `text-generation` puro.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para ello.
- El resultado de perplejidad (61,11) está marcado como `verified: false` en el model-index; es un dato declarado por el autor.
- La banda pre-registrada (63–72) no se cumplió (61,11), aunque por el lado favorable; el autor lo documenta explícitamente.
- La lectura 6b-13 dio un MISS contra la banda [3,3, 4,2], aunque el autor indica que esa banda estaba pre-registrada para el brazo sin campo de intercambio y no aplica a este probe.
- El código de inferencia y reproducción está en un notebook de Colab dentro de un repositorio de paper, no en una librería empaquetada; la integración en producción requeriría trabajo adicional.
- Sesgos conocidos: no disponible; no hay evaluación de sesgos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Modelo padre `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo `attention` (campo no conservativo): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo `no-exchange`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo `gpt2-matched`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Contraparte Generación 3 (everything-live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Repositorio del paper y notebooks: https://github.com/dimitarpg13/semsimula-paper
- Verificación del gradiente (gradient_path_check_output.txt): https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/results/cfc_baoab_owt_xi5long_topk16_dt32da16_mh4_aniso_dcvt5x8_vtjoint_cgqk_L2probe_ob_untied_wsd_e5c_plgate_rep0.05_fockreg0.005_g0.1_baoab_cfc_lowrank_idt4_lr0p0012_attnpot/gradient_path_check_output.txt
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
