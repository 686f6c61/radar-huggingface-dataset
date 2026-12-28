# Grand011/Kitten-V2-24M-Base

## Resumen

Kitten-V2-24M-Base es un modelo de lenguaje de 23,43 millones de parametros desarrollado por Grand011, entrenado desde cero sobre 1.550 millones de tokens sin modelos maestros externos. Se trata de un transformer recursivo de profundidad elastica ("relaxed recursive transformer") que aplica dos mejoras arquitectonicas sobre el backbone Kitten: adaptacion de bajo rango por bucle (LoopLoRA, rank 24) en cada pasada del nucleo recurrente y convolucion causal depthwise de tamano 3 (ShortConv) sobre las proyecciones Key y Value.

El modelo resuelve el problema de escalar capacidad computacional en modelos de escala micro mediante recursion elastica: el mismo nucleo compartido se ejecuta entre 1 y 4 veces segun el presupuesto de calculo, produciendo profundidades efectivas de 8, 12 o 20 capas. Alcanza una perplejidad de 29,41 en FineWeb-Edu y un BPB medio de 0,9969 en cuatro dominios con solo 1,55B de tokens de preentrenamiento, lo que supone una mejora de 9,02 puntos de PPL frente a Kitten-V1.5-22.5M-Base usando un 32 % menos de tokens.

Su relevancia actual reside en que demuestra, a escala de laboratorio y con hardware de consumo (2x T4 durante 10,6 horas), tecnicas de inferencia adaptativa y decodificacion especulativa sin perdida (auto-especulacion bit-exacta con 72 % de aceptacion y 1,52x de aceleracion) que son aplicables a modelos mayores. Es un modelo de investigacion en ingles, con contexto de 512 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo de profundidad elastica (2 Prelude + 4 Shared Core en bucle + 2 Coda) con Gated-GQA, QK-Norm, ShortConv causal en K/V, SwiGLU y RoPE |
| Parametros totales | 23.429.248 (23,43M) |
| Parametros activos | No aplica (no es MoE); la profundidad efectiva varia entre 8, 12 y 20 capas segun k_loops en {1, 2, 4} |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el quickstart usa float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code por custom_code) |

Detalles adicionales de arquitectura: dimension del modelo D=384, atencion Gated-GQA con 6 cabezas de query y 2 de KV, FF=1280, vocabulario de 16.384 tokens con BPE digit-aware, theta de RoPE de 50.000.

## Arquitectura y entrenamiento

El modelo es un transformer recursivo con atencion global y local hibrida. La estructura se divide en 2 capas de Prelude, un nucleo compartido de 4 capas que se aplica en bucle k veces (k = 1, 2 o 4) y 2 capas de Coda, dando profundidades efectivas de 8, 12 y 20 capas. Cada pasada del nucleo incorpora LoopLoRA de rank 24 sobre las proyecciones wo y w_dn con Loop Dropout de 0,15, lo que permite que cada iteracion se especialice como si fuera una capa semineuvia sin aumentar los parametros totales. La atencion combina Gated-GQA con QK-Norm y una ShortConv causal depthwise (k=3) aplicada a las proyecciones Key y Value, que aporta modelado de n-gramas locales junto a la atencion global. Usa SwiGLU con FF=1280, RoPE con theta=50.000 y embeddings atados con un vocabulario BPE digit-aware de 16.384 tokens.

El preentrenamiento consumio 1.550 millones de tokens en 10,6 horas sobre 2x T4, con un curriculum de datos en dos etapas que combina FineWeb-Edu, Cosmopedia-v2, FineMath-4+ y CodeParrot, mas una fase de annealing con datos de alta calidad. Los objetivos de entrenamiento incluyen cross-entropy de siguiente token, un predictor JEPA de latente futuro, auto-destilacion latente y destilacion de profundidad Skew-KL (de k=4 hacia k=1 y k=2). No se menciona RLHF ni DPO en la informacion disponible. El checkpoint publicado es el de EMA base.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 512 tokens.
- Razonamiento basico a escala micro, medido en tareas zero-shot (ARC-Easy, ARC-Challenge, PIQA, HellaSwag, WinoGrande).
- Modelado de codigo y matematicas: entrenado con CodeParrot y FineMath-4+, con BPB de 0,573 en Python a k=4.
- Profundidad de computo elastica: el usuario elige k_loops en {1, 2, 4} para intercambiar calidad por latencia.
- Decodificacion especulativa auto-generada sin perdida: `generate_self_speculative` con borrador k=1, verificacion k=4, gamma=4, 72,0 % de aceptacion y coincidencia bit-exacta con k=4 greedy.
- Modo hibrido de atencion local/global gracias a ShortConv en K/V.
- No dispone de tool calling, function calling, ni capacidades multimodales (vision o audio) documentadas en la informacion disponible.
- No soporta otros idiomas fuera del ingles.

## Casos de uso

- Investigacion de arquitecturas recursivas y de profundidad elastica: el modelo permite validar en hardware modesto si LoopLoRA por pasada y ShortConv mejoran la relacion calidad/tokens frente a un transformer estandar, con metricas publicadas de BPB por dominio.
- Prototipado de decodificacion especulativa sin perdida: `generate_self_speculative` sirve como banco de pruebas reproducible para estudiar aceptacion de borradores, ganancias de 1,52x y verificacion bit-exacta en entornos de investigacion.
- Experimentos de inferencia adaptativa por presupuesto: integrar k_loops como parametro de servicio permite servir respuestas rapidas con k=1 (8L) y respuestas de mayor calidad con k=4 (20L) sobre el mismo checkpoint.
- Ensenanza y demostraciones de destilacion de profundidad: la combinacion de Skew-KL (k=4 -> k=1,2) y JEPA sirve para ilustrar objetivos auto-supervisados alternativos en cursos y talleres.
- Generacion de texto en ingles de dominio acotado en entornos con restricciones de memoria, por ejemplo completado de articulos tecnicos o resumenes de texto con contexto inferior a 512 tokens.
- Evaluacion de pipelines de transformers con `trust_remote_code`: util como caso practico de modelos con codigo personalizado y comparacion de formatos safetensors en despliegues ligeros.
- Generacion de codigo y matematicas a escala de juguete para tareas de formateo o autocompletado muy especifico, dado su BPB de 0,573 en Python.

## Benchmarks y rendimiento

Resultados publicados por el autor (checkpoint base EMA):

| Metrica (k=4, 20L) | Kitten-V1-12M-Base | Kitten-V1.5-22.5M-Base | Kitten-V2-24M-Base |
|---|---:|---:|---:|
| Parametros de inferencia | 11,84M | 22,52M | 23,43M |
| Tokens de preentrenamiento | 260M | 2,27B | 1,55B |
| FineWeb-Edu PPL | 55,68 | 38,43 | 29,41 |
| BPB medio en 4 dominios (V2) | 1,3964 | 1,1340 | 0,9969 |
| BPB en codigo Python | 0,858 | 0,692 | 0,573 |
| Media zero-shot en 5 benchmarks | 38,16 % (n=500) | 40,80 % (n=200) | 41,40 % (n=500) |
| Auto-especulacion sin perdida (k=1->4) | 1,60x | 1,50x | 1,52x (72,0 % aceptacion) |

| Profundidad | Capas efectivas | FineWeb-Edu PPL (BPB) | FineMath BPB | Python Code BPB | SimpleWiki BPB | BPB medio V2 |
|---|---:|---:|---:|---:|---:|---:|
| k=1 | 8L | 30,55 (1,229) | 1,218 | 0,580 | 1,122 | 1,0090 |
| k=2 | 12L | 29,69 (1,219) | 1,206 | 0,573 | 1,112 | 0,9992 |
| k=4 | 20L | 29,41 (1,215) | 1,202 | 0,573 | 1,109 | 0,9969 |

| Zero-shot (n=500) | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | WinoGrande | Media 5 benchmarks |
|---|---:|---:|---:|---:|---:|---:|
| k=1 (8L) | 36,4 % | 22,2 % | 58,8 % | 39,8 % | 51,2 % | 41,68 % |
| k=4 (20L) | 36,6 % | 22,0 % | 58,6 % | 39,4 % | 50,4 % | 41,40 % |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,10 GB solo para pesos (23,43M x 4 bytes), mas activaciones y cache KV; en la practica cabe en cualquier GPU con 1-2 GB o incluso en CPU.
- GPU recomendadas: el preentrenamiento se realizo en 2x T4; para inferencia basta una T4, RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer contemporanea (GTX 1060 en adelante) sin cuantizacion; la cuantizacion no esta documentada en la informacion disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI u otros runners. Se menciona una demo en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; solo se indica una aceleracion de 1,52x con auto-especulacion sin perdida respecto a k=4 greedy (72 % de aceptacion, gamma=4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de preentrenamiento | FineWeb-Edu PPL (k=4) | BPB 4 dominios | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Kitten-V2-24M-Base | 23,43M | 512 | 1,55B | 29,41 | 0,9969 | Apache 2.0 |
| Kitten-V1.5-22.5M-Base | 22,52M | 512 | 2,27B | 38,43 | 1,1340 | Apache 2.0 |
| Kitten-V1-12M-Base | 11,84M | 256 | 260M | 55,68 | 1,3964 | Apache 2.0 |

No se dispone de comparaciones con modelos de otros autores (por ejemplo Pythia-31M o TinyLlama) en la informacion proporcionada, por lo que no se incluyen datos externos.

## Limitaciones y advertencias

- Tamano muy reducido (23,43M de parametros) y contexto limitado (512 tokens): el conocimiento factual del mundo esta acotado y no debe usarse como fuente de hechos.
- Riesgo alto de alucinacion en preguntas abiertas, especialmente fuera de dominios como FineWeb-Edu, FineMath o codigo Python.
- Solo ingles; no hay capacidades multilingues documentadas.
- Rendimiento zero-shot moderado-bajo (media de 41,40 % en 5 benchmarks a k=4), con comportamiento similar o ligeramente inferior a k=1 en tareas de sentido comun; conviene elegir k=loops segun la tarea.
- Requiere `trust_remote_code=True` por el codigo personalizado del modelo; auditar el codigo remoto antes de ejecutarlo en produccion.
- No es un modelo instructivo: no dispone de alineamiento RLHF/DPO ni soporte de tool calling o agentes.
- La licencia Apache 2.0 permite uso comercial, pero la falta de garantias y la naturaleza experimental del modelo lo hacen inadecuado para aplicaciones en produccion con requisitos de fiabilidad.
- No se documentan cuantizaciones ni runners alternativos (llama.cpp, Ollama, vLLM), lo que limita las opciones de despliegue eficiente.

## Enlaces

- Hugging Face: https://huggingface.co/Grand011/Kitten-V2-24M-Base
- Kitten-V1.5-22.5M-Base: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Base
- Kitten-V1-12M-Base: https://huggingface.co/Grand011/Kitten-V1-12M-Base
- Version instructiva: https://huggingface.co/Grand011/Kitten-V2-24M-Instruct
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Grand011/Kitten-V2-24M-Demo
