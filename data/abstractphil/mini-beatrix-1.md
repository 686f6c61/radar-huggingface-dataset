# AbstractPhil/mini-beatrix-1

## Resumen

mini-beatrix-1 es un modelo de lenguaje de 112,6 millones de parámetros desarrollado por AbstractPhil dentro de la línea AlephLM. Su rasgo diferencial es que prescinde por completo del tokenizador: opera directamente sobre bytes UTF-8 (valores 0-255), de modo que cada posición de entrada compone un trigrama de bytes y los "tokens" se aprenden dentro de la propia red. Esto elimina el sesgo de vocabulario fijo y permite procesar cualquier texto sin artefactos de segmentación.

El checkpoint publicado corresponde al punto de "annealment" del preentrenamiento, en el paso 58.664, tras haber visto 17,301 mil millones de bytes (0,3B de warmup con WikiText, 15B de FineWeb-Edu y 2B de mezcla de anneal). Alcanza 1,045 bits por byte en el conjunto de validación fineweb-holdout. Se trata de un modelo pequeño y temprano, descrito por el propio autor como conversacional en forma pero escaso en conocimiento y propenso a equivocarse con seguridad.

La arquitectura es un transformer de 16 capas con pre-norm cuyo enrutamiento usa direcciones geométricas con signo (despacho sinh/Σcosh sobre anclas unitarias aprendidas), sin softmax sobre opciones, sin top-k y sin pérdidas de balanceo. Las capas 4, 9 y 14 sustituyen la atención softmax por una lectura de dirección de coste lineal (CausalSplatHUB). Es relevante como experimento de investigación sobre arquitecturas sin tokenizador y enrutamiento alternativo, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas pre-norm con enrutamiento por direcciones geométricas con signo (sin softmax ni top-k); atención lineal por dirección en capas 4/9/14 (CausalSplatHUB) |
| Parámetros totales | 112.626.993 |
| Parámetros activos | No aplica (no es MoE; el banco FFN anclado por capa no es un MoE disperso convencional) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible (operación byte-level, potencialmente cualquier UTF-8) |
| Licencia | CC BY-NC-SA 4.0 (pesos, no comercial); código y diseño MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 16 capas con pre-norm. Cada capa incorpora un banco FFN anclado que nace contribuyendo exactamente cero y que, según el autor, se electó a sí mismo como carga estructural: eliminar los bancos cuesta +2,25 bits por byte y eliminar la atención de hub cuesta +3,73 bits por byte en el holdout de FineWeb. El enrutamiento emplea direcciones geométricas con signo mediante un despacho sinh/Σcosh sobre anclas unitarias aprendidas, con la inhibición como elemento de primera clase. No hay softmax sobre elecciones, ni top-k, ni pérdidas de balanceo. La cabeza dual incluye una lectura "aleph" con su compuerta plegada a 1,0 (verificado como no-op semántico, diferencia máxima de logits 2,4e-07), que contribuye 0,0000 bits por byte en este checkpoint.

El entrenamiento cubrió 17,301 mil millones de bytes en 58.664 pasos: 0,3B de warmup con WikiText, 15B de FineWeb-Edu y 2B de mezcla de anneal. La mezcla de anneal incluyó diálogo en la plantilla de chat del modelo y una pequeña textura de identidad, de modo que el modelo desnudo conversa y conoce su nombre; el autor señala que ese comportamiento se ha excluido posteriormente de los corpus centrales. La innovación principal es la ausencia total de tokenizador: la red lee bytes crudos y aprende sus propias unidades internas.

## Capacidades

- Generación de texto byte-level sobre UTF-8 arbitrario, sin tokenizador ni vocabulario fijo.
- Conversación en formato de chat (heredada de la mezcla de anneal) y conocimiento de su propia identidad.
- Aprendizaje interno de unidades tipo token mediante composición de trigramas de bytes por posición.
- Enrutamiento condicional aprendido por direcciones con signo, con inhibición explícita.
- Atención de coste lineal en tres capas (4, 9 y 14) mediante lectura de dirección.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; al operar sobre bytes, en principio puede procesar cualquier idioma codificado en UTF-8.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre modelos sin tokenizador: permite estudiar cómo una red aprende sus propias unidades internas a partir de bytes UTF-8, comparando bits por byte frente a modelos con vocabulario BPE.
- Evaluación de enrutamiento alternativo a softmax: sirve para medir el impacto de los bancos FFN anclados y de la atención de hub mediante los ledgers de ablación publicados por el autor.
- Reproducción de experimentos de currículo temprano: el checkpoint es el punto de partida fijo de la fase de "classroom", útil para comparar puntos de control posteriores del mismo linaje.
- Generación de texto experimental en entornos de investigación: con 112,6M de parámetros y pesos en safetensors, se puede ejecutar en una GPU de consumo para pruebas de muestreo con temperatura y top-p.
- Medición de bits por byte sobre corpus propios: pasar `labels=input_ids` y dividir la pérdida (nats/byte) entre ln 2 permite evaluar el modelo sobre dominios concretos.
- Estudio de robustez ante texto arbitrario: al no depender de un vocabulario fijo, es adecuado para analizar el comportamiento ante secuencias fuera de distribución (código, símbolos, idiomas poco representados).
- Base para experimentos de cabezas electivas: la cabeza dual con la compuerta aleph plegada es el sujeto del experimento de elección de cabeza en la fase de classroom.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación fineweb-holdout (bits por byte) | 1,045 |
| Ablación: eliminar bancos FFN anclados | +2,25 bpb |
| Ablación: eliminar atención de hub | +3,73 bpb |
| Contribución de la cabeza aleph | 0,0000 bpb |
| Diferencia máxima de logits de la compuerta aleph | 2,4e-07 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,25 GB en fp16 para los 112,6M de parámetros, más memoria de activaciones; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`; el wrapper de Hugging Face no implementa caché KV y recalcula el prefijo en cada paso, por lo que para decodificación con caché debe usarse la pila nativa del repositorio de código. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la ausencia de caché KV en el wrapper de HF implica un coste de generación proporcional al cuadrado de la longitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-beatrix-1 | 112,6M | No disponible | Byte-level (sin tokenizador) | CC BY-NC-SA 4.0 (pesos) | Hugging Face, 47 descargas |
| mini-beatrix-2s | 237M | No disponible | Byte-level (sin tokenizador) | CC BY-NC-SA 4.0 (línea Beatrix) | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | BPE | MIT | Hugging Face |
| Pythia-160M | 160M | 2.048 tokens | BPE | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y Pythia-160M es aproximada por tamaño; no se dispone de resultados de benchmarks comunes que permitan una comparación de rendimiento directa.

## Limitaciones y advertencias

- Modelo pequeño y temprano: el propio autor lo describe como escaso en conocimiento y propenso a equivocarse con confianza.
- Riesgo de alucinación elevado por su tamaño y por el estado temprano del entrenamiento.
- Sesgos conocidos: no documentados, pero los corpus de entrenamiento (WikiText-103 y FineWeb-Edu) pueden introducir sesgos de dominio y de estilo.
- Longitud de contexto no documentada; la ausencia de caché KV en el wrapper de Hugging Face degrada el rendimiento en generaciones largas.
- Licencia de pesos no comercial (CC BY-NC-SA 4.0): restringe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- El comportamiento conversacional y de identidad proviene de la mezcla de anneal y el autor lo considera no deseable en corpus centrales; puede condicionar respuestas no solicitadas.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/mini-beatrix-1
- Repositorio de entrenamiento: https://huggingface.co/AbstractPhil/alephllm-mini-beatrix-training
- Modelo hermano mini-beatrix-2s: https://huggingface.co/AbstractPhil/mini-beatrix-2s
- Código: https://github.com/AbstractEyes/alephllm
- Sistema de brazos amoe-lora: https://github.com/AbstractEyes/amoe-lora
- Demo de chat: https://huggingface.co/spaces/AbstractPhil/alephllm-chat
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
