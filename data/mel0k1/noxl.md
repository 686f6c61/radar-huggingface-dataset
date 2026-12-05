# mel0k1/Noxl

## Resumen

Noxl es un modelo de lenguaje experimental de tipo híbrido no-transformer desarrollado por el usuario mel0k1. Su propuesta central es sustituir por completo la atención softmax por una mezcla de mecanismos de mezcla de secuencia de tiempo lineal: capas SSM selectivas (Mamba-2 SSD), reglas delta con compuertas (Gated DeltaNet), Gated DeltaNet-2, atención lineal estilo RWKV-7, celdas de memoria matricial xLSTM (mLSTM), retención multi-escala (RetNet), convoluciones largas implícitas de Hyena, Kimi Delta Attention, la recurrencia completa de RWKV-7, una capa de espacio de estados estilo Mamba-3, una capa de entrenamiento en tiempo de test (TTT) y una memoria neural a largo plazo estilo Titans, intercaladas de forma dispersa con bloques feed-forward de mezcla de expertos.

El repositorio aloja dos checkpoints entrenados: uno de 11,15 M de parámetros sobre TinyStories (vocabulario BPE de 4k, d_model 256, 6 capas, con MoE en las capas 1/3/5) y otro de 3,13 M de parámetros sobre Tiny Shakespeare a nivel de carácter. El checkpoint principal reporta una pérdida de validación de 2,90 frente a 3,10 de la programación base, lo que sugiere que la mezcla de mixers aporta una mejora medible en ese régimen de escala.

Es relevante ahora porque concentra en un único código varias de las arquitecturas recurrentes y lineales más discutidas del momento (Mamba-2, DeltaNet, RWKV-7, xLSTM, Titans), lo que lo convierte en un banco de pruebas útil para investigar alternativas a la atención cuadrática. No obstante, se trata de un proyecto de investigación a pequeña escala, sin benchmarks estándar publicados ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida no-transformer: mezcla de SSM, atención lineal, memoria matricial y convoluciones implícitas, con MoE disperso |
| Parametros totales | 3.130.380 (checkpoint demo); 11,15 M (checkpoint TinyStories) |
| Parametros activos | no disponible (MoE top-2 de 4 expertos más 1 compartido, sin recuento de activos publicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (partido en partes con script `join_model.py` para el checkpoint principal) |

## Arquitectura y entrenamiento

Noxl no usa atención softmax en ninguna capa. Cada mixer mantiene un estado recurrente de tamaño fijo, de modo que el entrenamiento es de tiempo lineal y la generación cuesta O(1) por token sin caché KV. La intercalación por capas sigue recetas híbridas de Jamba, Zamba, Kimi Linear y Gated DeltaNet-2, combinando mecanismos complementarios de memoria: SSD (Mamba-2) con decaimiento escalar por cabeza y conv causal depthwise; DeltaNet con memoria de pesos rápidos de valor matricial; Gated DeltaNet-2 con compuertas de borrado y escritura desacopladas por canal; GLA de la familia RWKV-7; mLSTM de xLSTM con denominador estabilizado; RetNet con retención multi-escala; Hyena con filtros generados por una MLP pequeña; KDA con decaimiento por canal; la recurrencia completa de RWKV-7; Mamba-3 con discretización trapezoidal exponencial y estado complejo como rotaciones 2x2; TTT con un modelo lineal por cabeza entrenado por descenso de gradiente dentro del forward; y Titans con una matriz de memoria persistente actualizada en línea.

Los bloques feed-forward son de mezcla de expertos con top-2 de 4 expertos más un experto compartido siempre activo (estilo DeepSeek) y pérdida de equilibrio de carga estilo switch. En el checkpoint TinyStories, la programación de capas es `ssd3,kda,ssd3,rwkv7,ssd3,gd2` con MoE en las capas 1/3/5. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva con coste O(1) por token y estado recurrente de tamaño fijo.
- Modelado de secuencias largas en tiempo lineal durante el entrenamiento, gracias a los algoritmos chunkwise-parallel de cada mixer.
- Memoria en contexto persistente vía Titans y TTT, que siguen aprendiendo en tiempo de test.
- Mezcla de expertos con enrutado top-2 más experto compartido para capacidad efectiva mayor que el recuento de parámetros activos.
- Entrenamiento a nivel de carácter y a nivel de subpalabra (BPE 4k) según checkpoint.
- No se documentan tool calling, function calling, capacidades de agente, multilingüismo, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en alternativas a la atención: el código permite sustituir o reordenar mixers por capa y comparar pérdida de validación, como muestra la mejora de 3,10 a 2,90 en TinyStories.
- Experimentación con arquitecturas recurrentes lineales: sirve para reproducir Mamba-2, DeltaNet, RWKV-7, xLSTM o RetNet en un mismo marco y medir su comportamiento conjunto.
- Prototipado de modelos pequeños en hardware modesto: con 3,13 M y 11,15 M de parámetros, el entrenamiento y la inferencia caben en una GPU de consumo o incluso en CPU.
- Docencia y divulgación: el checkpoint char-level de Tiny Shakespeare es un ejemplo didáctico de modelo generativo de texto mínimo y reproducible.
- Estudio de memoria en tiempo de test: las capas Titans y TTT permiten investigar adaptación en línea sin reentrenamiento completo.
- Evaluación de MoE disperso a pequeña escala: la configuración top-2 de 4 más experto compartido sirve para analizar equilibrio de carga y enrutado en modelos de juguete.
- Generación de texto creativo breve a nivel de carácter o subpalabra, limitada al dominio de los datos de entrenamiento (cuentos infantiles o Shakespeare).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de validación del checkpoint TinyStories: 2,90 con la programación de nuevos mixers frente a 3,10 de la programación base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para ambos checkpoints en precisión completa (3,13 M y 11,15 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos integrados.
- Opciones de despliegue: al ser un modelo PyTorch con implementaciones propias, requiere el código del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noxl | 3,13 M / 11,15 M | no disponible | Híbrida no-transformer con MoE | Apache-2.0 | Hugging Face y GitHub |
| Mamba-2 | no disponible en la información | no disponible | SSM selectivo | no disponible | paper y código públicos |
| Gated DeltaNet | no disponible en la información | no disponible | Regla delta con compuertas | no disponible | paper público |
| RWKV-7 | no disponible en la información | no disponible | Atención lineal recurrente | no disponible | paper público |

La comparación cuantitativa con alternativas no está disponible porque Noxl no publica benchmarks ni especificaciones de escala comparables.

## Limitaciones y advertencias

- Modelo de investigación a muy pequeña escala (millones de parámetros), no apto para producción ni para tareas de propósito general.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K) publicados, por lo que su calidad real frente a modelos convencionales es desconocida.
- Idiomas soportados no declarados; los datos de entrenamiento (TinyStories, Tiny Shakespeare) son en inglés y de dominio muy restringido.
- Riesgo elevado de alucinación y de generar texto incoherente fuera del dominio de entrenamiento.
- Longitud de contexto no documentada; los mixers mantienen estado fijo, pero no se especifica la ventana efectiva.
- Los checkpoints se distribuyen en partes sin LFS y requieren ejecutar `join_model.py` para reconstruir el archivo safetensors.
- Licencia Apache-2.0 permite uso comercial, pero la madurez del proyecto y la ausencia de garantías desaconsejan su uso en entornos productivos.
- No se documentan sesgos concretos; al entrenar con corpus infantiles y de Shakespeare, los sesgos reflejarán esos dominios.

## Enlaces

- Hugging Face: https://huggingface.co/mel0k1/Noxl
- Repositorio GitHub: https://github.com/mel0k1/Noxl
- Mamba-2 (Dao y Gu, 2024): https://arxiv.org/abs/2405.21060
- Gated DeltaNet (Yang et al., 2024): https://arxiv.org/abs/2412.06464
- Gated DeltaNet-2 (Hatamizadeh et al., 2026): https://arxiv.org/abs/2605.22791
