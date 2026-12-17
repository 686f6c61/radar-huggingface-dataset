# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. Se trata de un modelo no transformer y sin atención (attention-free) construido sobre un núcleo conservativo de ocho capas con un potencial escalar y formulación de mecánica lagrangiana, entrenado sobre OpenWebText con un presupuesto de tokens emparejado. El checkpoint corresponde a la rama "KB" del estudio escalera (ladder study) de profundidad variable, que parte del modelo base SR2-NP-L8-LN0 en el paso 22.500 y entrena hasta el paso 32.500.

Su relevancia es metodológica más que de producto: demuestra que un único conjunto de pesos puede ejecutarse con distintos números de pasos de profundidad (de 4 a 28) con una penalización pequeña y conocida en perplejidad, lo que permite ajustar el coste computacional en inferencia sin reentrenar. Concretamente, cuatro pasos sobre las capas 1 a 7 cuestan un 1,6 % de perplejidad frente al modelo base, y la caminata más fina (14 pasos) no mejora al modelo base (50,07 frente a 50,09). El modelo tiene 384 dimensiones de ocultación, ocho capas y un tamaño de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; núcleo conservativo de 8 capas con potencial escalar lagrangiano, integrador exacto BAOAB/CFC, espacio de Fock, potencial gaussiano anisotrópico y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | No disponible (dimensión de ocultación d=384, 8 capas; el tamaño del repo es de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (checkpoint nativo; librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 del proyecto semsimula y se describe como un "conservative language model" con potencial escalar: en lugar de atención, propaga el estado oculto mediante una dinámica lagrangiana integrada con un esquema exacto (BAOAB y CFC), sin fuerza de par ("no-pair-force") y con una proyección LayerNorm únicamente en la capa 0. La profundidad se trata como tiempo de integración: la capa 0 ejecuta un único paso entrenado y las capas 1 a 7 se recorren en N pasos, interpolando el código de profundidad en tiempo de profundidad. El atributo `depth_walk` controla N (con `reencode_velocity = True` por defecto, necesario para que la caminata sea correcta); N = 7 reproduce el modelo base y cualquier otro N recorre los mismos pesos más fina o más gruesamente.

El entrenamiento parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y continúa hasta el paso 32.500 sobre los mismos lotes de OpenWebText (Skylion007/openwebtext), con presupuesto de tokens emparejado. Cada paso del optimizador recorre cada lote dos veces: una caminata fina de 14 pasos que aporta la pérdida de entrenamiento, y una caminata gruesa de 4 o 5 pasos cuya pérdida incluye 0,3 veces su propia pérdida de lenguaje más la divergencia KL respecto de la caminata fina, sin gradiente hacia la caminata fina. El estudio está pre-registrado y es un experimento de ablación de mecanismo ("live-gradients", "matched-token-budget").

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), evaluada con perplejidad sobre OpenWebText.
- Ajuste de profundidad en inferencia mediante el atributo `depth_walk`: de 4 a 28 pasos sobre las capas 1 a 7, con coste de perplejidad conocido y pequeño salvo en N = 7.
- Mezcla de profundidades por token para presupuestos intermedios (por ejemplo, 5 pasos en tres de cada cinco entradas y 10 en las otras dos para un presupuesto de ocho pasos de capa por token).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés según la model card.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar dinámicas conservativas, integradores exactos y geometría riemanniana en modelos de lenguaje, con código y notas de diagnóstico públicas.
- Estudio de eficiencia por profundidad adaptativa: permite medir en un mismo conjunto de pesos el compromiso entre número de pasos de capa y perplejidad (4 pasos cuestan un 1,6 %, 5 pasos un 0,8 %), útil para diseñar políticas de presupuesto computacional por token.
- Experimentos de ablación de mecanismos: la rama KB forma parte de un estudio pre-registrado con brazos KB1 a KB5, adecuado para validar hipótesis sobre objetivos de destilación de profundidad (KL entre caminata fina y gruesa).
- Reproducción académica de la línea semsimula: el checkpoint permite replicar las tablas de perplejidad y energía cinética en CPU sobre los lotes de validación documentados, sin necesidad de GPU.
- Evaluación de la hipótesis de "coarsening graceful": útil para comparar contra técnicas de transformer como LayerDrop o LayerSkip en condiciones controladas de presupuesto de tokens.
- Docencia y divulgación sobre modelos basados en energía: su formulación física (energía cinética Σ‖Δh‖²/(dτ), potencial escalar) lo hace adecuado para explicar alternativas a la atención en un entorno experimental pequeño (0,3 GB).

## Benchmarks y rendimiento

Resultados de perplejidad en CPU en el paso 31.000, sobre 12 lotes de 4 × 512 tokens de validación (celda 6b-7 del cuaderno de diagnóstico):

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Este modelo, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| SR2-NP-L8-LN0, perplejidad | 66,70 | 53,42 | 48,58 | 50,27 | 51,02 | 51,40 | 52,35 |
| Diferencia frente al base a 7 pasos, nats | 0,016 | 0,008 | 0,021 | 0,002 | 0,002 | 0,003 | 0,005 |
| Este modelo, energía cinética | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |
| SR2-NP-L8-LN0, energía cinética | 0,389 | 0,619 | 0,774 | 0,856 | 0,837 | 0,771 | 0,735 |

Notas del autor: el hueco de calidad es estrecho y se concentra en N = 7 (0,0194 nats frente a la caminata propia de 14 pasos; 6 pasos 0,0110, 8 pasos 0,0035, 10 pasos 0,0002). La energía cinética bajó sin término cinético explícito (0,716 a 14 pasos frente a 0,837 del base). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,3 GB de repositorio y d=384, 8 capas, el checkpoint cabe holgadamente en cualquier GPU de consumo e incluso en CPU (las evaluaciones del autor se leen en CPU).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060 o superior) es sobrada, y el modelo está pensado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: PyTorch nativo (librería `pytorch`); no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles; el autor indica que el ahorro de tiempo al reducir pasos es menor que el ahorro en pasos de capa (embedding y cabeza de lectura no se reducen) y que no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (semsimula KB, Gen 3) | No disponible (d=384, 8 capas, repo 0,3 GB) | No disponible | No transformer, attention-free, conservativo, profundidad variable | CC-BY-4.0 | Hugging Face, PyTorch |
| SR2-NP-L8-LN0 (modelo base) | No disponible (misma arquitectura) | No disponible | No transformer, conservativo, 7 pasos fijos | No disponible en la información | Hugging Face |
| LayerDrop (transformer con dropout de capas) | Depende del transformer base | Depende del base | Transformer con eliminación de capas | No aplica (método) | Paper arXiv:1909.11556 |
| LayerSkip (transformer con salida temprana) | Depende del transformer base | Depende del base | Transformer con early exit | No aplica (método) | Paper arXiv:2404.16710 |

El propio autor advierte que LayerDrop y LayerSkip logran reducciones de capas con pérdida pequeña y que un transformer entrenado con este objetivo probablemente rendiría de forma similar; no se reclama como ventaja del diseño.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para aplicaciones de usuario final; los tags incluyen `research` y `mechanism-ablation`.
- Solo inglés; no hay soporte multilingüe documentado.
- El punto N = 7 (el recuento entrenado del modelo base) es el peor: queda un 2,15 % por detrás y el objetivo nunca lo recorre; si `depth_walk` se deja en `None`, el modelo ejecuta precisamente esa caminata de 7 pasos.
- Sin `reencode_velocity = True` la caminata es incorrecta; el atributo no se guarda con los pesos y debe fijarse tras cargar el checkpoint.
- Los brazos KB1 y KB3 del estudio fallaron, ambos en 7 pasos; el resultado positivo se limita a KB2, KB4 y KB5.
- No hay datos de benchmarks estándar ni de contexto máximo; la evaluación es únicamente de perplejidad sobre OpenWebText.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un modelo de 0,3 GB entrenado en un subconjunto de OpenWebText, la calidad de generación libre es previsiblemente baja.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.
- El ahorro de tiempo al reducir pasos de capa no está medido y es menor que la reducción teórica, porque embedding y cabeza de lectura no se reducen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo base SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Colección de profundidad variable (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Cuaderno de diagnóstico (celda 6b-7): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Teoría del depth knob: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/depth_knob_theory/README.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- LayerDrop (arXiv:1909.11556): https://arxiv.org/abs/1909.11556
- LayerSkip (arXiv:2404.16710): https://arxiv.org/abs/2404.16710
