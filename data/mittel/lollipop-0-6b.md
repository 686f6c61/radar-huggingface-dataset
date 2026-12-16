# mittel/lollipop-0.6B

## Resumen

Lollipop-0.6B es un modelo de lenguaje experimental de 0,6B parámetros desarrollado por el usuario mittel, construido como un fine-tune de Qwen/Qwen3-0.6B. Su propuesta técnica es un transformer con recurrencia dinámica en dos ejes: por un lado, un bloque central (capas 6 a 21) que puede repetirse entre 1 y 4 veces (recurrencia vertical R), y por otro, un mecanismo de "pensamiento latente continuo" que pasa vectores ocultos sin palabras dentro de las etiquetas think durante entre 1 y 12 pasos (K). Ambos ejes se controlan mediante cabezas de halting tipo PonderNet entrenadas que deciden dinámicamente cuánto cómputo asignar a cada consulta.

El modelo añade además un enrutador autónomo de herramientas: sin pistas de tarea, decide si responder directamente, escalar el cómputo latente 2D o detenerse en K=1 y emitir una llamada a un sandbox de Python. La relevancia de esta publicación es fundamentalmente de investigación: demuestra que a escala 0,6B es posible obtener ganancias en benchmarks generales (MMLU +5,7 pt, ARC-C +2,8 pt, WinoGrande +2,1 pt respecto al modelo base) mediante asignación dinámica de cómputo, aunque con retrocesos claros en matemáticas simbólicas y razonamiento complejo.

El modelo está orientado a inglés y japonés, se distribuye bajo licencia Apache 2.0 y se publica como release de investigación con pesos safetensors estándar más artefactos auxiliares (gates, cabezas de halting, script de inferencia y logs de benchmarks). No tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia vertical dinámica (R entre 1 y 4 sobre capas 6-21) y pensamiento latente continuo horizontal (K entre 1 y 12), con cabezas de halting PonderNet 2D |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), mas artefactos .pt auxiliares (multitask_meta.pt, best_2d_halting_heads.pt) y script lollipop_model.py |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y le añade dos mecanismos de cómputo adaptativo. La recurrencia vertical consiste en un bloque residual con compuerta (ResidualLoopGate) entrenada sobre las capas 6 a 21, que permite ejecutar ese tramo entre 1 y 4 veces; el diseño garantiza equivalencia exacta con R=1 respecto al modelo base, de modo que la ruta estándar de transformers reproduce el comportamiento original. La dimensión horizontal introduce vectores de pensamiento latente continuo (K entre 1 y 12) que se pasan dentro de las etiquetas think sin materializarse como tokens de texto, algo que el autor denomina "wordless continuous latent thought". Sobre ambos ejes operan cabezas de halting PonderNet congeladas tras el entrenamiento del backbone, almacenadas en best_2d_halting_heads.pt.

El tercer componente es el enrutamiento autónomo de herramientas: el modelo decide, sin identificador de tarea, si responde directamente, escala el cómputo 2D (K x R) o se detiene en K=1 y emite una llamada a un sandbox de Python aislado a nivel de sistema operativo. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento con cómputo adaptativo: el modelo decide cuántas iteraciones verticales (R) y cuántos pasos de pensamiento latente (K) aplicar según la dificultad estimada.
- Razonamiento latente continuo sin tokens intermedios visibles (etiquetas think con vectores ocultos).
- Enrutamiento autónomo a herramienta Python: emite llamadas a un sandbox aislado cuando detecta problemas numéricos o de manipulación de estado.
- Tool calling orientado específicamente a Python (no se documenta soporte genérico de function calling para otras herramientas).
- Razonamiento multi-paso en tareas de deducción lógica (ProofWriter, grafos de profundidad variable).
- Halting dinámico en dos ejes mediante cabezas PonderNet entrenadas.
- No se documenta soporte de visión, audio ni modo thinking explícito adicional al pensamiento latente descrito.

## Casos de uso

- Investigación en asignación dinámica de cómputo: el modelo sirve como banco de pruebas reproducible para estudiar cómo un transformer de 0,6B distribuye iteraciones (R) y pasos latentes (K) según la dificultad de la tarea, con logs de benchmark incluidos (phase3_2d_wave2a_benchmark.json).
- Evaluación de enrutamiento autónomo de herramientas: útil para experimentar con políticas de delegación a Python sin pistas de tarea, comparando tasas de uso de herramienta (99,3% en GSM8K PoT) frente a respuesta directa.
- Razonamiento lógico de profundidad variable: en ProofWriter alcanza 97,3% en profundidad vista y 93,3% en profundidad OOD (d=5), lo que lo hace adecuado para prototipos de deducción simbólica ligera donde el coste de cómputo debe escalar con la profundidad.
- Seguimiento de estado en grafos: en la tarea red_graph muestra correlación positiva entre profundidad y capas efectivas (corr = +0,488), útil para estudiar cómputo proporcional a la longitud del razonamiento.
- Generación de código numérico con ejecución verificada: el sandbox de Python aislado permite prototipar pipelines de "razonar y ejecutar" para problemas aritméticos (GSM8K PoT 59,0% con exec_ok 98,0%).
- Base para fine-tuning experimental: al ser un fine-tune de Qwen3-0.6B con licencia Apache 2.0 y pesos safetensors estándar, puede reutilizarse como punto de partida en proyectos de investigación sobre recurrencia y halting dinámico.
- Despliegue ligero en entornos con recursos limitados: con 0,6B parámetros y formato transformers, cabe en GPUs de consumo para pruebas de concepto, aunque su naturaleza experimental lo desaconseja en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando con Qwen/Qwen3-0.6B vanilla bajo el mismo harness:

| Benchmark | Split / N | Qwen3-0.6B | Lollipop-0.6B | Delta |
|---|---|---:|---:|---:|
| MMLU (57 materias) | test (n=1.425) | 42,9% | 48,6% | +5,7 pt |
| ARC-Challenge | test completo (n=1.172) | 34,3% | 37,1% | +2,8 pt |
| WinoGrande | val completo (n=1.267) | 50,8% | 52,9% | +2,1 pt |
| HellaSwag (acc_norm) | val (n=1.000) | 44,5% | 44,2% | -0,3 pt |
| BBH (4 tareas) | test (n=200) | 33,0% | 29,5% | -3,5 pt |
| GSM8K | test oficial (n=300) | 56,3% (CoT) | 51,7% (py=99,3%) | -4,6 pt |
| MATH-500 | Lv 1-5 (n=200) | 42,5% (CoT) | 24,5% (py=86,0%) | -18,0 pt |

Resultados de escalado de cómputo 2D y enrutamiento autónomo:

| Tarea | Precision | Formato OK | Tasa tool Python | K / R / capas efectivas |
|---|---:|---:|---:|---:|
| boolq_easy (n=200) | 78,5% | 100,0% | 0,0% | K=2,00 / R=2,00 / 88,0L |
| ProofWriter ID (d=0..4, n=150) | 97,3% | 100,0% | 0,0% | K=2,00 / R=2,00 / 88,0L |
| ProofWriter OOD (d=5, n=30) | 93,3% | 100,0% | 0,0% | K=2,00 / R=2,00 / 88,0L |
| red_graph ID (d=1..10, n=200) | 84,0% | 99,5% | 0,0% | K=2,50 / R=1,74 / 97,1L |
| red_graph OOD (d=12,14,16, n=90) | 58,9% | 100,0% | 0,0% | K=2,90 / R=1,59 / 108,4L |
| const_swap ID (d=1..6, n=36) | 100,0% | 100,0% | 100,0% | K=1,00 / R=2,00 / 44,0L |
| const_swap OOD (d=7..10, n=24) | 100,0% | 100,0% | 100,0% | K=1,00 / R=2,00 / 44,0L |
| GSM8K PoT (n=100, val) | 59,0% | 99,0% | 99,0% | K=1,00 / R=2,00 / 44,0L |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 596 millones de parámetros en FP16/BF16 se sitúa en torno a 1,2 GB de pesos, más overhead de activaciones y del sandbox Python.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU con al menos 4 GB de VRAM debería poder ejecutarlo en precisión completa.
- Cabe en GPU de consumo: sí, por tamaño (0,6B) es compatible con GPUs de consumo tipo RTX 3060 en adelante; no se aportan mediciones concretas.
- Opciones de despliegue: transformers (ruta estándar, modo equivalente a R=1); inferencia 2D dinámica mediante lollipop_model.py (Lollipop2DModel). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, aunque el tag text-generation-inference está presente en los metadatos del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lollipop-0.6B | 596.049.920 | No disponible | MMLU 48,6%; GSM8K 51,7%; MATH-500 24,5% | Apache 2.0 | Hugging Face (mittel/lollipop-0.6B) |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la informacion | MMLU 42,9%; GSM8K 56,3%; MATH-500 42,5% | Apache 2.0 | Hugging Face |
| Alternativas de 0,6B de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es frente a su modelo base Qwen3-0.6B: Lollipop mejora en MMLU, ARC-C y WinoGrande pero empeora en BBH, GSM8K y especialmente MATH-500. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Matemáticas simbólicas: en MATH-500 cae 18 puntos respecto al base (24,5% frente a 42,5%) porque el sandbox Python no incluye sympy y solo cubre aritmética numérica básica.
- Sensibilidad al prefijo: prefijos como "Problem:" sesgan el enrutamiento hacia la herramienta Python incluso en tareas lógicas no numéricas (por ejemplo, BBH), lo que puede degradar resultados.
- Release de investigación: el autor lo declara explícitamente como modelo experimental para estudiar asignación de cómputo 2D y delegación de herramientas a escala 0,6B; no está pensado para producción.
- Riesgo de alucinación: no se documenta una evaluación específica de tasas de alucinación; al ser un modelo de 0,6B, el riesgo es alto en dominios abiertos.
- Idiomas: solo inglés y japonés; no hay soporte declarado de español ni de otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza experimental y los retrocesos en benchmarks desaconsejan su uso en producción sin validación adicional.
- Dependencia de artefactos auxiliares: las funcionalidades de recurrencia y halting requieren cargar multitask_meta.pt, best_2d_halting_heads.pt y lollipop_model.py; la ruta estándar de transformers solo reproduce el modo R=1.
- Sin métricas de latencia ni throughput publicadas, lo que impide estimar costes operativos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mittel/lollipop-0.6B
- Repositorio GitHub: https://github.com/mittel-miteru/lollipop-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Script de inferencia: https://huggingface.co/mittel/lollipop-0.6B/blob/main/lollipop_model.py
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
