# AiRukua/150M-Kilat-SMALL-10B

## Resumen

Kilat SMALL 150M (identificado en Hugging Face como `AiRukua/150M-Kilat-SMALL-10B`) es un modelo de lenguaje base preentrenado desde cero por el autor AiRukua sobre la arquitectura propietaria Kilat v2.0 Macro-Synergy. Combina tres innovaciones arquitectonicas: atencion lineal recurrente con decaimiento exponencial global, atencion latente multi-cabeza (MLA) inspirada en DeepSeek-V2 y mezcla de expertos fina (DeepSeekMoE) con 8 expertos enrutados y 1 compartido. El resultado es un modelo con unos 170,8 millones de parametros totales segun safetensors (151,5M segun la model card) y unos 66,5M activos por token.

El modelo se entrena sobre 10.000 millones de tokens de FineWeb-Edu, un corpus de texto web educativo en ingles filtrado por calidad. Su proposito es servir como modelo base compacto y eficiente en computo, adecuado para experimentacion, ajuste fino y despliegue en hardware modesto, manteniendo una ventana de contexto de 2.048 tokens y un vocabulario BPE de 50.257 tokens heredado de GPT-2.

Es relevante ahora porque demuestra que es viable entrenar desde cero arquitecturas hibridas sub-cuadraticas con MoE en el rango de los 150M de parametros, un segmento dominado por transformers densos convencionales. La licencia Apache 2.0 y la publicacion de pesos en safetensors facilitan su reutilizacion comercial y su estudio academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy (hibrida: atencion lineal con decaimiento global + MLA latente + DeepSeekMoE) |
| Parametros totales | 170.765.124 (safetensors); 151.466.340 segun model card |
| Parametros activos | 66.531.684 (~66,5M) por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |

Otros hiperparametros relevantes de la model card: 12 capas (6 de decaimiento global + 6 de MLA latente), `d_model` = 384, 6 cabezas de atencion con `d_head` = 64, dimension latente MLA de 96 (ratio de compresion 4x), dimension RoPE desacoplada de 32, 8 expertos enrutados con Top-2 activos, 1 experto compartido, tamano intermedio de experto de 1.024, vocabulario de 50.257 tokens y weight tying entre `lm_head` y `wte`.

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 alterna dos tipos de capa. Las capas pares usan un mecanismo de atencion lineal recurrente con decaimiento exponencial global: el estado `S_t` se actualiza como `S_t = lambda ⊙ S_{t-1} + K_t^T V_t`, con `lambda = sigma(log_lambda)` en (0,1), lo que permite procesamiento en tiempo lineal O(S) y memoria constante O(1) por paso durante la decodificacion autoregresiva. Las capas impares usan atencion latente multi-cabeza (MLA) al estilo DeepSeek-V2, comprimiendo queries, keys y values en un espacio latente de baja dimension (96) con RoPE desacoplado sobre queries y keys, lo que reduce el estado KV sin perder conciencia posicional de largo alcance.

La componente MoE sigue el esquema DeepSeekMoE: 8 expertos enrutados con activacion Top-2 mediante softmax y 1 experto compartido siempre activo, con FFN SwiGLU de tamano intermedio 1.024 (expansion 8/3 x d_model). El preentrenamiento se realizo desde cero sobre 10.000 millones de tokens de FineWeb-Edu, un dataset de texto web educativo en ingles. No se documenta en la informacion disponible si hubo fases de RLHF, DPO o ajuste instructivo; se trata de un modelo base, no alineado.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a continuacion de texto educativo y tecnico.
- Razonamiento basico y respuesta a preguntas factuales en dominios cientificos (biologia, fisica, genetica, informatica) segun los ejemplos de la model card.
- Procesamiento de secuencias de hasta 2.048 tokens con coste lineal gracias a las capas de atencion recurrente.
- Capacidad de ajuste fino para tareas especificas (el modelo se distribuye como base preentrenado, sin alineacion).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Experimentacion academica con arquitecturas hibridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de atencion lineal con decaimiento y MLA latente en el rango de los 150M de parametros, con un coste de entrenamiento e inferencia bajo.
- Ajuste fino para clasificacion o etiquetado de texto educativo: partiendo del modelo base, se puede entrenar una cabeza de clasificacion sobre textos de FineWeb-Edu para tareas como filtrado de calidad o categorizacion tematica.
- Generacion de texto de dominio cientifico en ingles: continuacion de parrafos sobre biologia, fisica o informatica, util para prototipos de asistentes de estudio o generacion de material didactico.
- Despliegue en hardware de consumo: con unos 66,5M de parametros activos y pesos en bfloat16 de aproximadamente 340 MB, cabe en GPUs consumer modestas y en CPU, lo que lo hace adecuado para demos locales, notebooks y entornos con recursos limitados.
- Base para investigacion en eficiencia de inferencia: su combinacion de atencion lineal y MLA permite medir latencias y consumo de memoria en decodificacion autoregresiva frente a transformers densos equivalentes.
- Prototipado rapido de pipelines de generacion de texto: al integrarse con `transformers` (version >= 4.45.0) y requerir `trust_remote_code`, se puede incorporar en scripts de generacion con streaming para validar ideas antes de escalar a modelos mayores.
- Estudio de enrutamiento MoE: los 8 expertos enrutados con Top-2 permiten analizar patrones de activacion y especializacion de expertos en un modelo pequeno y entrenado desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 340 MB en bfloat16 (170,8M parametros x 2 bytes) mas overhead de activaciones y cache KV; en float32, unos 680 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bfloat16, incluidas GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100 y H100; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` >= 4.45.0 con `trust_remote_code=True` (requerido por el codigo personalizado de la arquitectura); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que la atencion recurrente opera en tiempo lineal y memoria constante por paso, lo que sugiere ventajas frente a atencion cuadratica en secuencias largas, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilat SMALL 150M | 170,8M (safetensors) / 151,5M (card) | 66,5M | 2.048 | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 124M (denso) | 1.024 | MIT | Hugging Face |
| SmolLM-135M | 135M | 135M (denso) | 2.048 | Apache 2.0 | Hugging Face |
| Pythia-160M | 160M | 160M (denso) | 2.048 | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados para Kilat SMALL 150M en la informacion disponible. Frente a los transformers densos de tamano similar, Kilat destaca por su arquitectura hibrida con atencion lineal y MoE, que reduce los parametros activos a 66,5M, aunque su contexto de 2.048 tokens es equivalente al de SmolLM y Pythia y superior al de GPT-2 small.

## Limitaciones y advertencias

- Modelo base sin alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, toxico o factualmente incorrecto; no es adecuado para uso directo en produccion sin ajuste y filtros.
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede inventar hechos, especialmente en dominios especializados.
- Limitacion de idioma: entrenado unicamente en ingles segun la model card; su rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto limitado a 2.048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura, lo que implica ejecutar codigo del autor; conviene revisar el repositorio antes de desplegarlo.
- Discrepancia en el recuento de parametros: safetensors indica 170,8M y la model card 151,5M; conviene verificar el uso real de memoria antes de planificar el despliegue.
- No se documentan variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita su uso en herramientas de inferencia optimizadas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantias de calidad, el usuario asume la responsabilidad de validar sus salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/150M-Kilat-SMALL-10B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Referencia DeepSeek-V2 (MLA): no disponible en la informacion proporcionada
- Referencia DeepSeekMoE: no disponible en la informacion proporcionada
