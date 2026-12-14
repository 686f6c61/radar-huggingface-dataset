# darbybailey/cetris-bio-nemotron

## Resumen

CETRIS-Bio es un adaptador LoRA de rango 16 entrenado sobre el modelo NVIDIA Nemotron 3.5 Lightning 30B A3B BF16. Lo desarrolla el usuario darbybailey en el contexto de la competición White Circle Halo, y su función es muy concreta: predecir una decisión de conservación o inversión (keep o flip) por cada nodo interno de un árbol binario ordenado, minimizando el número de pares de hojas discordantes respecto a un orden fijo. No es un modelo de propósito general, sino un artefacto especializado en una tarea sintética de orientación de árboles con coste combinatorio.

El adaptador no modifica los pesos del modelo base: se distribuye como un checkpoint PEFT que debe cargarse sobre la instantánea BF16 original de Nemotron 3.5 Lightning. El repositorio no incluye pesos completos ni datos de rendimiento generales; toda la evidencia disponible se refiere a la tarea de orientación de árboles y a una evaluación held-out de 384 árboles.

Su relevancia es acotada y experimental: demuestra que un ajuste fino ligero sobre un modelo grande puede resolver una tarea estructurada de decisión discreta con una tasa de óptimos muy superior a la del modelo base (92,62 % frente a 8,51 % de media en la evaluación principal), aunque sin garantía de optimalidad general ni validez biológica pese al nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE NVIDIA Nemotron 3.5 Lightning 30B A3B |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base tiene 30B totales) |
| Parametros activos | no disponible en la informacion (el modelo base es A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y pensado para cargarse en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, con revisión base `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`. El entrenamiento se realizó con Halo 1.3.0 sobre una única GPU B200, semilla 42, una época, 288 actualizaciones, batch efectivo de 8, scheduling coseno y learning rate máximo de 0,00008. La pérdida se calcula únicamente sobre las completaciones del asistente.

El dataset es sintético: 2.048 conversaciones de orientación más 256 conversaciones de repaso (rehearsal). El formato de entrada es postorder, con un símbolo por nodo, y la salida esperada es un único token K o F por nodo interno. El autor indica que debe usarse el tokenizador correspondiente sin modo thinking, y que existe un decodificador restringido opcional que solo permite los tokens K y F.

## Capacidades

- Predicción de decisiones binarias keep o flip por nodo interno de un árbol binario ordenado.
- Generación de secuencias de símbolos K/F alineadas con la entrada en postorder.
- Compatibilidad con decodificación restringida a los tokens K y F para garantizar salidas legales.
- Evaluación de optimalidad mediante conteo de inversiones sobre el orden de hojas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta modo thinking; de hecho, el autor indica explícitamente usar el tokenizador sin thinking.

## Casos de uso

- Investigación en optimización combinatoria: el adaptador sirve como banco de pruebas para estudiar si un LLM ajustado con LoRA puede aproximar soluciones de orientación de árboles con coste mínimo, comparando su tasa de óptimos frente a reglas heurísticas como la regla de la mediana.
- Evaluación de decodificación restringida: permite medir el impacto de un decodificador que solo admite K y F frente a salida libre, un escenario útil para estudiar gramáticas y control de formato en modelos generativos.
- Reproducción de experimentos de ajuste fino ligero: con 288 actualizaciones y un dataset de 2.048 conversaciones, es un caso práctico para validar pipelines PEFT sobre modelos MoE de 30B en hardware B200.
- Docencia y divulgación sobre LoRA: el repositorio documenta hiperparámetros, semilla, hash del adaptador y protocolo de evaluación, lo que lo hace útil como ejemplo reproducible de adaptación de bajo rango.
- Pruebas de verificación independiente: el autor incluye código y un informe en un Space, de modo que el adaptador puede usarse como entrada para validar que las salidas cumplen la restricción de un token por nodo interno.
- Estudio de generalización a formas de árbol no vistas: la evaluación held-out usa 20 formas ausentes del entrenamiento, por lo que el adaptador es adecuado para analizar transferencia dentro de una familia sintética de tareas.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador CETRIS-Bio |
|---|---|---|
| Optimos, seed 42 (384 arboles) | 39 | 356 |
| Optimos, seed 43 (384 arboles) | 34 | 357 |
| Optimos, seed 44 (384 arboles) | 25 | 354 |
| Tasa media de optimos | 8,51 % | 92,62 % |
| Regla de la mediana | 372 de 384 | no aplica |
| Conteo exacto con signo | 384 de 384 | no aplica |
| Salida libre, seed 42 | 27 | 354 |

Los datos proceden de la evaluación held-out descrita en la model card, con gramática que impone un token K o F por nodo interno en ambos brazos. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa un espacio mínimo (repositorio de 0,0 GB según Hugging Face), pero requiere cargar el modelo base Nemotron 3.5 Lightning 30B A3B en BF16.
- VRAM estimada para el modelo base en BF16: no disponible en la información; dependerá del reparto de expertos y del runtime empleado.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se recomienda hardware de clase数据中心 con memoria suficiente para el base en BF16.
- No se confirma que quepa en GPU de consumo (RTX 4090, etc.) en BF16; no hay datos de cuantización del adaptador.
- Opciones de despliegue: PEFT sobre el modelo base original; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CETRIS-Bio (este adaptador) | LoRA r16 sobre base 30B | no disponible | 92,62 % de optimos de media | no disponible | Hugging Face |
| Modelo base Nemotron 3.5 Lightning 30B A3B | 30B totales (A3B) | no disponible | 8,51 % de optimos de media | no disponible | Hugging Face |
| Regla de la mediana (heurística) | no aplica | no aplica | 372 de 384 optimos | no aplica | Implementación propia |
| Conteo exacto con signo (algoritmo) | no aplica | no aplica | 384 de 384 optimos | no aplica | Implementación propia |

No se dispone de comparación con otros adaptadores LoRA de la misma competición ni con modelos generales en benchmarks estándar.

## Limitaciones y advertencias

- Tarea sintética y de orden fijo: no hay evidencia de validez biológica pese al nombre CETRIS-Bio.
- El adaptador no certifica optimalidad en dibujos generales de dos lados; sus salidas deben verificarse de forma independiente.
- La evaluación se limita a 384 árboles de 20 formas no vistas y a tres semillas de decodificación; no hay datos de robustez fuera de esa distribución.
- El uso correcto exige entrada en postorder, un símbolo por nodo, tokenizador sin thinking y, preferiblemente, decodificador restringido a K y F; fuera de ese protocolo el rendimiento cae (27 óptimos con salida libre en la semilla 42).
- Licencia no declarada: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Idiomas no declarados; el adaptador está orientado a una salida simbólica, no a texto libre multilingüe.
- Riesgo de alucinación en el sentido de generar secuencias K/F no válidas si no se aplica la gramática de decodificación.
- No se documentan sesgos, pero al entrenarse con datos sintéticos no hay garantía de comportamiento fuera de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darbybailey/cetris-bio-nemotron
- Código y verificación: https://github.com/darbybailey/halo/tree/submit/ft-nemotron/cetris_bio
- Dataset: https://huggingface.co/datasets/darbybailey/cetris-bio-trees
- Informe: https://huggingface.co/spaces/darbybailey/cetris-bio-report
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
