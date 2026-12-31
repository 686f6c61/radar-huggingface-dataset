# Grand011/Kitten-V2-24M-Instruct

## Resumen

Kitten-V2-24M-Instruct es el ajuste fino conversacional del modelo base Grand011/Kitten-V2-24M-Base, desarrollado por el usuario Grand011 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje de 23,43 millones de parámetros con una longitud de contexto de 512 tokens, diseñado para generación de texto y conversación en inglés. Su relevancia radica en que implementa una arquitectura experimental poco habitual en modelos de este tamaño: un transformer con profundidad elástica (*elastic-depth*), LoRA por bucle (*per-loop LoRA*), convoluciones cortas (*shortconv*) y decodificación especulativa propia.

El modelo ha sido entrenado sobre una mezcla de subconjuntos de SmolTalk, Dolly-15k, SciQ, Alpaca-Cleaned, SQuAD y una fracción reducida de ejemplos de Python, JSON, lógica y seguimiento de estado. Su principal interés para desarrolladores e investigadores es que permite estudiar técnicas de decodificación especulativa sin pérdida de calidad y arquitecturas de profundidad variable en un modelo lo suficientemente pequeño como para ejecutarse en el navegador mediante WebAssembly y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad elástica (*looped-transformer*), LoRA por bucle, *shortconv* y *jepa* |
| Parametros totales | 23.429.248 (23,43 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en float32 en el ejemplo de uso; repo de 0,1 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Grand011/Kitten-V2-24M-Base y emplea un transformer con profundidad elástica: el número de bucles de cómputo (`k_loops`) puede variar en inferencia, con `k=4` como configuración de referencia. Cada bucle dispone de su propio adaptador LoRA, lo que permite ajustar el comportamiento por iteración. Además, incorpora convoluciones cortas (*shortconv*) y componentes asociados a *jepa*. Esta combinación habilita la decodificación especulativa propia: un borrador con `k_draft=1` es verificado con `k_verify=4`, produciendo resultados idénticos bit a bit al modo voraz con `k=4` y una aceleración de 1,58x con una tasa de aceptación del 87,1 %.

El ajuste fino instructivo se realizó durante 2 épocas con tamaño de lote 64, decaimiento lineal de la tasa de aprendizaje de 5e-5 a 0 y entropía cruzada calculada sobre la media de tokens. Los datos provienen de subconjuntos limpios de SmolTalk, Dolly-15k, SciQ, Alpaca-Cleaned, SQuAD y un 12 % de ejemplos de Python, JSON, lógica, seguimiento de estado y recuperación multiturno. Para evitar el olvido catastrófico del conocimiento del modelo base, el 35 % de cada lote consiste en repetición de datos de preentrenamiento anclada al modelo base congelado mediante Skew-KL, junto con destilación de profundidad propia (`k=4 -> k=1`) para la decodificación especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles dentro de una ventana de 512 tokens.
- Razonamiento logico basico y seguimiento de estado, con un 12 % del material de entrenamiento dedicado a ejemplos de logica y estado.
- Generacion de codigo Python y estructuras JSON sencillas.
- Recuperacion de informacion del contexto (SQuAD forma parte del conjunto de entrenamiento).
- Capacidad de profundidad elástica: el usuario puede seleccionar el numero de bucles (`k_loops`) en inferencia.
- Decodificacion especulativa propia sin perdida de calidad mediante `generate_self_speculative` (`k_draft`, `k_verify`, `gamma`).
- Soporte de ejecucion en navegador mediante WebAssembly y ONNX a traves de la demo asociada.
- No se documenta soporte de tool calling, function calling ni capacidades multimodales (vision, audio).

## Casos de uso

- Investigacion sobre decodificacion especulativa: el modelo permite medir tasas de aceptacion y aceleracion con `k_draft=1` y `k_verify=4` sin necesidad de un modelo borrador externo, gracias a su decodificacion especulativa propia e identica bit a bit.
- Estudio de profundidad elástica en transformadores: permite comparar calidad con `k=1` frente a `k=4` en el mismo checkpoint, util para analisis de compromisos entre latencia y precision en modelos de menos de 25 M de parametros.
- Demostraciones interactivas en navegador: al ejecutarse via WebAssembly/ONNX en la demo de Grand011/Kitten-V2-24M-Demo, sirve para mostrar generacion de texto en cliente sin servidor, en un tamano de repositorio de 0,1 GB.
- Generacion de respuestas conversacionales cortas en ingles: su ajuste sobre Dolly-15k y SmolTalk lo hace adecuado para tareas de chat acotadas con prompt "User: ... Assistant: ..." y decodificacion voraz con `repetition_penalty=1.15` y `no_repeat_ngram_size=3`.
- Prototipado de pipelines educativos de razonamiento logico: los ejemplos de logica y seguimiento de estado incluidos en el entrenamiento permiten ilustrar resolucion de silogismos sencillos en un entorno de recursos minimos.
- Evaluacion comparativa de modelos pequenos: con 23,4 M de parametros y resultados publicados en ARC-Easy, ARC-Challenge, PIQA, HellaSwag y WinoGrande, sirve como punto de referencia para experimentos de replicacion en entornos academicos.

## Benchmarks y rendimiento

Zero-shot en 4 benchmarks (`n=500` por tarea para Kitten-V2; tablas publicadas de lm-evaluation-harness para los modelos externos):

| Modelo | Parametros | Tokens | ARC-Easy | PIQA | HellaSwag | WinoGrande | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kitten-V2-24M-Instruct (`k=4`) | 23,4 M | 1,55 B | 34,8 % | 60,4 % | 34,6 % | 52,2 % | 45,50 % |
| Kitten-V2-24M-Base (`k=4`) | 23,4 M | 1,55 B | 36,6 % | 58,6 % | 39,4 % | 50,4 % | 46,25 % |
| Pythia-70M | 70 M | 300 B | 37,4 % | 59,8 % | 27,3 % | 51,9 % | 44,10 % |
| Pythia-160M | 162 M | 300 B | 43,2 % | 62,1 % | 30,2 % | 52,6 % | 47,03 % |
| GPT-2 Small | 124 M | 40 B | 43,8 % | 62,9 % | 31,1 % | 51,6 % | 47,35 % |
| SmolLM2-135M | 135 M | 2,0 T | 64,3 % | 68,3 % | 43,2 % | 53,4 % | 57,30 % |

Comparativa de la serie Kitten instruct:

| Metrica | Kitten-V1-12M | Kitten-V1.5-22.5M | Kitten-V2-24M |
|---|---:|---:|---:|
| Parametros | 11,84 M | 22,52 M | 23,43 M |
| ChatVal PPL (`k=4`) | 14,10 | 10,32 | 4,94 |
| Media 5-Bench (`k=4`) | 37,60 % | 40,00 % (`n=200`) | 40,84 % (`n=500`) |
| Self-Spec (`k=1->4`, bit-exact) | 1,58x | 1,54x | 1,58x (87,1 % de aceptacion) |

Desglose 5-Bench (`k=4`, `n=500`): ARC-Easy 34,8 %, ARC-Challenge 22,2 %, PIQA 60,4 %, HellaSwag 34,6 %, WinoGrande 52,2 % (media 40,84 %).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; 23,43 M de parametros en float32 ocupan aproximadamente 94 MB de pesos. Con el repo completo de 0,1 GB cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con mas de 1 GB de memoria es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en cualquier modelo, incluidos portatiles y sistemas integrados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (formato nativo); la model card no documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Existe una demo en WebAssembly/ONNX en Grand011/Kitten-V2-24M-Demo.
- Latencia y throughput estimados: no se publican cifras absolutas de latencia; si se documenta una aceleracion de 1,58x con la decodificacion especulativa propia frente al modo voraz con `k=4`, con un 87,1 % de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 4-Bench | Licencia | Idiomas |
|---|---:|---:|---:|---|---|
| Kitten-V2-24M-Instruct | 23,43 M | 512 | 45,50 % | Apache 2.0 | Ingles |
| Pythia-70M | 70 M | 2.048 (estandar) | 44,10 % | Apache 2.0 | Ingles |
| Pythia-160M | 162 M | 2.048 (estandar) | 47,03 % | Apache 2.0 | Ingles |
| GPT-2 Small | 124 M | 1.024 | 47,35 % | No disponible en la informacion | Ingles |
| SmolLM2-135M | 135 M | 2.048 (estandar) | 57,30 % | Apache 2.0 | Ingles |

Nota: la longitud de contexto de los modelos externos no se indica en la model card; los valores de contexto mostrados son aproximaciones basadas en la documentacion habitual de esos modelos, no en datos proporcionados para esta ficha. Kitten-V2-24M-Instruct iguala o supera a Pythia-70M con un tercio de los parametros, pero queda por debajo de Pythia-160M, GPT-2 Small y SmolLM2-135M en la media de los cuatro benchmarks.

## Limitaciones y advertencias

- Tamano muy reducido (23,43 M de parametros): la aritmetica de varios pasos y el conocimiento factual amplio siguen siendo dificiles, y el modelo alucira fuera de su capacidad segun reconoce el autor.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta ingles; no hay evidencia de calidad multilingue.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado (`custom_code`), lo que implica revisar el codigo del repositorio antes de usarlo en produccion.
- Licencia Apache 2.0: uso comercial permitido con atribucion y aviso de cambios; no impone restricciones de campo de uso.
- No documenta soporte de tool calling, function calling ni agentes autonomos; no debe asumirse su uso en pipelines agenticos.
- En pruebas locales el autor recomienda decodificacion voraz con `repetition_penalty=1.15` y `no_repeat_ngram_size=3` para evitar bucles de repeticion; no se garantiza la estabilidad con muestreo aleatorio.
- El ajuste instructivo reduce ligeramente la puntuacion media frente al modelo base (45,50 % frente a 46,25 % en la media 4-Bench), por lo que el base puede ser preferible para tareas puramente de completado.
- Popularidad muy baja (91 descargas, 1 like en el momento de la consulta), con soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grand011/Kitten-V2-24M-Instruct
- Modelo base: https://huggingface.co/Grand011/Kitten-V2-24M-Base
- Demo en navegador (WebAssembly/ONNX): https://huggingface.co/spaces/Grand011/Kitten-V2-24M-Demo
- Version anterior Kitten-V1-12M-Instruct: https://huggingface.co/Grand011/Kitten-V1-12M-Instruct
- Version anterior Kitten-V1.5-22.5M-Instruct: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Instruct
