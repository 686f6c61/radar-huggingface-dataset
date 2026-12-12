# AiRukua/Kilat2.0-150M-MoE-Base

## Resumen

Kilat2.0-150M-MoE-Base es un modelo de lenguaje base preentrenado desde cero por el desarrollador independiente AiRukua, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer hibrido de 151,5 millones de parametros totales que activa aproximadamente 66,5 millones por token, combinando dos mecanismos de atencion distintos en capas alternas: atencion lineal recurrente con decaimiento exponencial global (capas pares) y atencion latente multi-cabeza al estilo MLA de DeepSeek-V2 (capas impares). Sobre esa columna vertebral se anade un MoE de grano fino inspirado en DeepSeekMoE con 8 expertos enrutados (top-2 activos) y 1 experto compartido siempre activo.

El modelo se entrena sobre 100.000 millones de tokens de FineWeb-Edu, aunque solo se archivan 10.000 millones en el repositorio bajo la etiqueta `10b`. Con 12 capas, dimension oculta de 384, 6 cabezas de atencion y una ventana de contexto de 2.048 tokens, esta disenado como pieza compacta para experimentacion con arquitecturas sub-cuadraticas y enrutamiento disperso, no como modelo de proposito general.

Su relevancia actual radica en que reproduce a pequena escala combinaciones arquitectonicas que solo suelen verse en modelos mucho mayores (MLA, decaimiento global recurrente, MoE con experto compartido), lo que permite estudiar su comportamiento, coste y calidad con recursos muy limitados. Es un modelo exclusivamente en ingles, sin ajuste por instrucciones ni alineamiento, por lo que su uso practico se restringe a generacion de texto y como base para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal recurrente con decaimiento exponencial global (capas pares) + atencion latente MLA (capas impares) + DeepSeekMoE |
| Parametros totales | 151.466.340 (~151,5 M) |
| Parametros activos | 66.531.684 (~66,5 M) por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors en bfloat16/float32 es convertible a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por codigo personalizado) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Capas | 12 (6 de decaimiento global + 6 de MLA latente) |
| Dimension oculta (d_model) | 384 |
| Cabezas de atencion | 6 (d_head = 64) |
| Dimension latente MLA | 96 (ratio de compresion 4x del estado KV) |
| Dimension RoPE desacoplada | 32 |
| Expertos enrutados | 8 (top-2 activos) |
| Expertos compartidos | 1 (siempre activo) |
| Tamano intermedio de experto | 1.024 (expansion SwiGLU 8/3 x d_model) |
| Vocabulario | 50.257 (BPE byte-level, vocabulario GPT-2) |
| Weight tying | Si (`lm_head` ligado a `wte`) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 alterna dos tipos de capa. Las capas pares implementan una atencion lineal recurrente con decaimiento exponencial global: un estado recurrente S_t se actualiza como S_t = lambda * S_{t-1} + K_t^T V_t, con lambda = sigmoide(log_lambda) en (0,1), y la salida se normaliza por la suma de decaimientos historicos. Esto da coste lineal O(S) en tiempo y memoria constante O(1) por paso durante la decodificacion autorregresiva. Las capas impares usan atencion latente multi-cabeza (MLA) al estilo DeepSeek-V2: queries, keys y values se comprimen a un espacio latente de dimension 96 (4x de compresion del estado KV) y las queries y keys reciben RoPE desacoplado de dimension 32 para preservar informacion posicional de largo alcance sin almacenar estados KV de rango completo.

El bloque feed-forward es un DeepSeekMoE de grano fino: 8 expertos SwiGLU enrutados con seleccion top-2 mediante softmax con puerta, mas 1 experto compartido siempre activo que actua como tronco denso. El entrenamiento se realizo desde cero sobre 100.000 millones de tokens de FineWeb-Edu, un corpus de texto web educativo en ingles filtrado por calidad. No se documenta en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineamiento; se trata de un modelo estrictamente base. El tokenizador es BPE byte-level con vocabulario GPT-2 de 50.257 entradas y pesos ligados entre embedding y cabeza de salida.

## Capacidades

- Generacion de texto autoregresiva en ingles, con continuacion de prompts y finalizacion de parrafos.
- Razonamiento basico y conocimiento factual derivado del corpus educativo FineWeb-Edu (ciencia, matematicas, historia, genetica, fisica).
- Procesamiento de secuencias de hasta 2.048 tokens con coste lineal en las capas de decaimiento global.
- Decodificacion eficiente en memoria gracias al estado recurrente constante y a la compresion latente KV de las capas MLA.
- Capacidad de servir como base para fine-tuning supervisado o ajuste por instrucciones.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso orientado a agentes ni modo thinking; la model card no menciona etiquetas think.
- No dispone de vision, audio ni capacidades multimodales.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion en arquitecturas sub-cuadraticas: el modelo permite reproducir y medir el comportamiento de capas de decaimiento global frente a MLA en un mismo transformer, con un coste de entrenamiento e inferencia muy bajo y pesos abiertos.
- Fine-tuning para clasificacion o generacion de texto educativo: al estar preentrenado sobre FineWeb-Edu, es un punto de partida razonable para tareas de resumen o generacion de material didactico en ingles tras un ajuste supervisado.
- Prototipado de pipelines de generacion de texto: su tamano (1,9 GB en safetensors) permite cargarlo en una unica GPU consumer y validar integraciones con Transformers, TextStreamer y decodificacion muestreada antes de escalar a modelos mayores.
- Experimentacion con enrutamiento MoE: el modelo expone 8 expertos enrutados top-2 mas un experto compartido, lo que facilita estudiar balanceo de carga, colapso de expertos y tecnicas de regularizacion en un entorno controlado.
- Generacion de texto en entornos con memoria limitada: la combinacion de estado recurrente constante y KV latente comprimido reduce el coste de decodificacion en secuencias largas, util para demos en CPU o GPU de gama baja.
- Base para destilacion o modelos docentes en ingles: su tamano compacto y licencia Apache 2.0 permiten usarlo como generador de datos sinteticos o como estudiante en experimentos de destilacion.
- Evaluacion comparativa de tokenizadores y weight tying: al reutilizar el vocabulario GPT-2 con pesos ligados, sirve para medir el impacto de estas decisiones en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB de pesos (151,5 M de parametros), mas overhead de activaciones y cache; en la practica cabe en cualquier GPU con 2 GB o mas.
- En float32: aproximadamente 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs de gama de entrada; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por el codigo personalizado de la arquitectura); el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza hibrida con estado recurrente y MLA puede requerir adaptaciones para motores de inferencia alternativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilat2.0-150M-MoE-Base | 151,5 M / 66,5 M | 2.048 | Hibrida: decaimiento global + MLA + MoE top-2 | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M / 124 M | 1.024 | Transformer denso | MIT | Hugging Face |
| SmolLM-135M | 135 M / 135 M | 2.048 | Transformer denso | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M / 494 M | 32.768 | Transformer denso con GQA | Apache 2.0 | Hugging Face |

La comparacion con GPT-2 small y SmolLM-135M es la mas directa por rango de parametros. Kilat2.0 ofrece un coste activo menor (66,5 M frente a 124-135 M densos) y una arquitectura mas novedosa, pero con contexto mas corto que Qwen2.5-0.5B y sin datos publicados de benchmarks que permitan comparar calidad. No se dispone de resultados de rendimiento en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente base: no esta ajustado por instrucciones ni alineado, por lo que no sigue ordenes de forma fiable y puede generar contenido incoherente o inapropiado.
- Solo ingles: no soporta castellano ni otros idiomas de forma nativa.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion alto, comun en modelos base de este tamano entrenados sobre texto web; no debe usarse como fuente de verdad sin verificacion.
- Sesgos heredados de FineWeb-Edu: sesgos de genero, culturales y de representacion presentes en el corpus web filtrado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene revisar el codigo antes de desplegarlo en produccion.
- Sin soporte documentado para motores de inferencia estandar como vLLM, llama.cpp, Ollama o TGI; la integracion en produccion puede requerir trabajo adicional.
- No hay datos publicados de benchmarks, evaluaciones de seguridad ni analisis de sesgos; la calidad real del modelo no esta verificada de forma independiente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de alineamiento y de garantias de calidad desaconseja su uso directo en produccion sin fine-tuning y evaluacion previa.
- El repositorio ocupa 1,9 GB y solo archiva 10.000 millones de los 100.000 millones de tokens de entrenamiento declarados, lo que limita la reproducibilidad completa del preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Dataset de entrenamiento FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DOI asociado: https://doi.org/10.57967/hf/12357
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
