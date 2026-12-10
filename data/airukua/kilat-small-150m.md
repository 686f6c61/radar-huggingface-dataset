# AiRukua/kilat-small-150M

## Resumen

Kilat SMALL 150M (identificado en el repositorio como AiRukua/kilat-small-150M) es un modelo de lenguaje base preentrenado desde cero por AiRukua sobre la arquitectura propietaria Kilat v2.0 Macro-Synergy. Combina tres componentes poco habituales en modelos de este tamano: un mecanismo de atencion lineal recurrente con decaimiento exponencial global (sub-cuadratico), una atencion latente multi-cabeza (MLA) inspirada en DeepSeek-V2 y una capa de mezcla de expertos fina (DeepSeekMoE) con 8 expertos enrutados y 1 experto compartido. El resultado es un modelo de 151,5 millones de parametros totales que activa aproximadamente 66,5 millones por token.

El modelo se ha entrenado sobre 100.000 millones de tokens de FineWeb-Edu, aunque solo los primeros 10.000 millones estan archivados publicamente bajo la etiqueta `10b`. Es un modelo base, sin ajuste por instrucciones ni alineamiento, orientado a generacion de texto en ingles y a servir como punto de partida para experimentacion en arquitecturas hibridas eficientes.

Su relevancia actual radica en la combinacion de atencion lineal con MLA y MoE en un presupuesto de parametros muy reducido, lo que lo convierte en un banco de pruebas util para investigar eficiencia computacional, enrutamiento disperso y decodificacion autoregresiva con memoria constante, sin necesidad de hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy: hibrida de atencion lineal recurrente con decaimiento exponencial global (capas pares) y atencion latente MLA (capas impares), con capas MoE DeepSeekMoE |
| Parametros totales | 151.466.436 (~151,5 M) |
| Parametros activos | 66.531.684 (~66,5 M) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye safetensors en bfloat16/float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, requiere `trust_remote_code=True`) |

Otros hiperparametros relevantes: 12 capas (6 de decaimiento global y 6 de MLA latente), dimension oculta 384, 6 cabezas de atencion con dimension de cabeza 64, dimension latente MLA 96 (ratio de compresion 4x), dimension RoPE desacoplada 32, 8 expertos enrutados con Top-2 activos, 1 experto compartido, tamano intermedio de experto 1.024, vocabulario de 50.257 tokens (BPE byte-level, vocabulario GPT-2) y weight tying entre `lm_head` y `wte`.

## Arquitectura y entrenamiento

La arquitectura alterna dos tipos de capas. Las capas pares implementan un estado recurrente con decaimiento exponencial global: el estado S_t se actualiza como lambda por S_{t-1} mas el producto K_t^T V_t, con lambda igual a sigmoide de log_lambda en el intervalo (0,1), y la salida se normaliza por la suma de decaimientos. Esto proporciona tiempo lineal O(S) y memoria constante O(1) por paso durante la decodificacion autoregresiva. Las capas impares usan atencion latente MLA: queries, keys y values se comprimen a un espacio latente de dimension 96 mediante proyecciones de baja rang, y las queries y keys reciben embeddings rotatorios desacoplados (RoPE) de dimension 32, lo que permite conciencia posicional de largo alcance sin almacenar estados KV de rango completo.

Sobre esta columna vertebral se aplica un bloque DeepSeekMoE con 8 expertos SwiGLU enrutados (Top-2 activos por token mediante softmax disperso) y un experto compartido siempre activo, con tamano intermedio de 1.024 (expansion 8/3 sobre d_model). El preentrenamiento se realizo desde cero sobre 100.000 millones de tokens de FineWeb-Edu, con una ventana de secuencia de 2.048 tokens. No se documenta en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo estrictamente base.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a continuacion de texto educativo y expositivo.
- Razonamiento basico y conocimiento factual derivado de FineWeb-Edu, limitado por el tamano del modelo.
- Procesamiento de secuencias largas con coste lineal gracias a las capas de decaimiento global y memoria constante.
- Capacidad multilingue: no disponible; la model card solo declara ingles.
- Tool calling / function calling: no disponible; al ser un modelo base sin ajuste, no soporta formatos de llamada a herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razon.
- Modo thinking, vision o audio: no disponible.
- Capacidades especiales: atencion lineal sub-cuadratica con estado recurrente, compresion KV latente y enrutamiento MoE disperso, utiles para investigacion en eficiencia.

## Casos de uso

- Investigacion en arquitecturas hibridas eficientes: el modelo sirve como referencia reproducible para estudiar la interaccion entre atencion lineal con decaimiento y MLA en un presupuesto de 151 M de parametros, comparando perplejidad y throughput frente a transformers densos equivalentes.
- Prototipado de decodificacion con memoria constante: gracias a las capas de decaimiento global, se puede desplegar en escenarios de streaming de texto donde el coste de memoria por paso no crece con la longitud de la secuencia.
- Generacion de texto educativo en ingles: continuacion de parrafos tecnicos sobre biologia, fisica o informatica, como muestran los ejemplos de la model card (fotosintesis, algoritmos, ADN frente a ARN).
- Base para fine-tuning supervisado: al ser un modelo base con licencia Apache 2.0, es adecuado como punto de partida para ajuste en dominios concretos con presupuesto de computo reducido.
- Experimentacion con enrutamiento MoE: permite analizar el comportamiento de Top-2 sobre 8 expertos y el experto compartido en tareas de lenguaje, midiendo carga de expertos y especializacion.
- Despliegue en entornos con VRAM limitada: con 151 M de parametros totales y 66 M activos, cabe en GPUs de consumo y en CPU, lo que facilita pruebas de concepto y demostraciones locales.
- Evaluacion de cuantizacion y compresion KV: la combinacion de MLA con atencion lineal ofrece un caso de estudio para medir el impacto de la compresion latente en la calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 para los pesos (151,5 M de parametros), mas overhead de activaciones y cache; en float32, alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere transformers >= 4.45.0); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible, y el codigo personalizado de la arquitectura probablemente requiera adaptaciones para esos motores.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kilat SMALL 150M | 151,5 M | 66,5 M | 2.048 | Apache 2.0 | Hibrido atencion lineal + MLA + MoE, solo ingles, base |
| GPT-2 small | 124 M | 124 M (denso) | 1.024 | MIT | Transformer denso clasico, base, solo ingles |
| SmolLM-135M | 135 M | 135 M (denso) | 2.048 | Apache 2.0 | Transformer denso moderno, base e instruct |
| Qwen2.5-0.5B | 494 M | 494 M (denso) | 32.768 | Apache 2.0 | Mayor tamano y contexto, multilingue |

La comparativa se limita a parametros, contexto y licencia; no se dispone de datos de benchmarks para Kilat SMALL 150M que permitan comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Alucinacion: al ser un modelo base de 151 M de parametros, la generacion de hechos es poco fiable y propensa a inventar datos, especialmente fuera del dominio educativo de FineWeb-Edu.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el entrenamiento sobre web educativa en ingles puede reflejar sesgos del corpus.
- Contexto limitado: la ventana de 2.048 tokens restringe tareas de contexto largo, a pesar de que la arquitectura este disenada para secuencias largas.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Ausencia de alineamiento: no hay ajuste por instrucciones ni RLHF/DPO, por lo que no es adecuado para uso conversacional directo sin fine-tuning.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye con codigo personalizado (`trust_remote_code=True`), lo que implica ejecutar codigo del autor y revisarlo antes de usarlo en produccion.
- Reproducibilidad: solo estan archivados 10.000 millones de los 100.000 millones de tokens declarados, lo que limita la reproduccion exacta del preentrenamiento.
- Compatibilidad: la arquitectura Kilat v2.0 no es estandar, por lo que las herramientas habituales (vLLM, llama.cpp, Ollama) pueden no funcionar sin adaptaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/kilat-small-150M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Paper de DeepSeek-V2 (referencia de MLA): no disponible en la informacion proporcionada
- Paper de DeepSeekMoE (referencia de enrutamiento): no disponible en la informacion proporcionada
