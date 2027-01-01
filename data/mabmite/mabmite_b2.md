# mabmite/mabmite_B2

## Resumen

mabmite_B2 (denominado `mabmite_2B` o `Mabmite2B` en la model card) es un proyecto experimental en Python y PyTorch que implementa un transformer de arquitectura causal con tokenización a nivel de carácter. Lo desarrolla el usuario `mabmite` y se publica en Hugging Face con licencia MIT. El modelo declara exactamente 2.000.000.000 de parámetros con un vocabulario de 73 símbolos y una ventana de contexto de 578 tokens.

Su relevancia es limitada: la propia model card advierte de que, por defecto, el modelo se inicializa con pesos aleatorios sin entrenar. El repositorio sirve para estudiar la arquitectura, comprobar formas de tensores y estimar consumo de memoria, no como modelo listo para producción. El "chat" incluido resuelve aritmética y comparaciones mediante un analizador `ast`, no mediante los pesos de la red.

Se trata, por tanto, de una implementación de referencia docente o de experimentación sobre transformers a nivel de carácter para ruso, sin evidencia publicada de entrenamiento a escala ni de resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con enmascaramiento causal (`is_causal=True`), tokenización a nivel de carácter |
| Parametros totales | 2.000.000.000 (con vocabulario de 73 símbolos; incluye `pad_param` de 793 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 578 tokens (`BLOCK_SIZE`) |
| Tipos de cuantizacion | No disponible (solo se documentan pesos en float32 y float16) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`mabmite_2b.pt`, checkpoint generado con `--save`); el archivo está excluido del repositorio vía `.gitignore` |

Datos arquitectónicos adicionales declarados por el autor: `EMBED_DIM` = 2048, `N_HEADS` = 16, `N_LAYERS` = 40, `FFN_DIM` = 7941.

## Arquitectura y entrenamiento

El modelo es un transformer causal clásico definido en `mabmite.py` (clase `Mabmite2B`), con 40 capas, dimensión de embedding de 2048, 16 cabezas de atención y una capa FFN de dimensión 7941. Opera sobre un vocabulario de 73 caracteres derivado de un archivo `web_data.txt`, lo que implica tokenización a nivel de carácter y, por tanto, secuencias de contexto muy cortas en términos semánticos (578 caracteres). El dimensionado se ajusta con un `pad_param` de 793 parámetros para alcanzar la cifra redonda de 2.000.000.000.

No hay información disponible sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La model card indica explícitamente que, por defecto, los pesos son aleatorios y no entrenados; el script permite ejecutar `--train-steps N` sobre el texto de `web_data.txt`, pero no se documenta ningún entrenamiento realizado ni checkpoint publicado. No se describen innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto a nivel de carácter: la arquitectura permite producir secuencias de caracteres, pero con pesos aleatorios la salida no es coherente.
- Chat interactivo (`--chat`): interfaz de línea de comandos incluida en el script.
- Resolución de aritmética y comparaciones mediante un analizador `ast` integrado (por ejemplo, `(12 + 8) * 3` o `5 * 4 > 19`); esta capacidad proviene del código, no de los pesos del modelo.
- Comando `bold` en el chat, según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo ruso declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de arquitecturas transformer: el repositorio permite inspeccionar una implementación completa y autocontenida de un transformer causal de 2.000 millones de parámetros en PyTorch, útil para docencia y para entender el dimensionado de capas, cabezas y FFN.
- Estimación de consumo de memoria: al conocer el tamaño exacto de los tensores, sirve para calcular requisitos de VRAM en float32 (unos 7,45 GB de pesos) y float16 (unos 3,73 GB), así como el coste de activaciones con `BLOCK_SIZE` = 578.
- Pruebas de infraestructura de entrenamiento: el flag `--train-steps N` permite validar pipelines de entrenamiento, comprobar formas de tensores y medir throughput sin depender de un dataset grande.
- Benchmarking de tokenización a nivel de carácter en ruso: con un vocabulario de 73 símbolos se pueden comparar estrategias de tokenización carácter frente a BPE en tareas de modelado de lenguaje sobre textos rusos.
- Prototipado de interfaces de chat: el modo `--chat` con parser `ast` sirve como base para integrar herramientas deterministas (calculadora, comparadores) en un bucle conversacional.
- Verificación de checkpointing: el flujo `--save` genera `mabmite_2b.pt` (unos 7,45 GB), útil para probar sistemas de almacenamiento, carga y distribución de pesos de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,45 GB solo para pesos en float32 y 3,73 GB en float16; hay que sumar el coste de activaciones y caché KV con contexto de 578 tokens, no cuantificado en la documentación.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, en float16 cabría en GPUs consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) siempre que se añada margen para activaciones; en float32 requeriría al menos 10-12 GB, encajando en RTX 3080/3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en float16 en tarjetas de 12 GB o más, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el repositorio solo documenta ejecución con Python y PyTorch (`pip install -r requirements.txt` y `python mabmite.py --chat`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado / disponibilidad |
|---|---|---|---|---|---|
| mabmite_B2 | 2.000 millones | 578 tokens | Ruso | MIT | Pesos no entrenados por defecto; checkpoint no incluido en el repo |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (transformers a nivel de carácter para ruso de tamaño equivalente) en la documentación proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios por defecto: la model card indica que el modelo se inicializa sin entrenar, por lo que no produce texto coherente ni respuestas fiables.
- La resolución aritmética y de comparaciones del chat proviene del parser `ast` incluido en el código, no del modelo; no debe atribuirse a capacidad de razonamiento aprendida.
- Contexto muy limitado en términos semánticos: 578 tokens a nivel de carácter equivalen a unos pocos cientos de caracteres, insuficiente para conversaciones multi-turno o documentos.
- Solo ruso declarado; no hay evidencia de capacidades multilingües.
- No se publican pesos entrenados en el repositorio (`mabmite_2b.pt` está en `.gitignore`), lo que impide su uso directo sin ejecutar entrenamiento local.
- Riesgo de alucinación: no evaluado; con pesos aleatorios la salida es esencialmente aleatoria.
- Sesgos conocidos: no documentados; el corpus `web_data.txt` no se describe.
- Licencia MIT: permisiva para uso comercial, pero sin garantías ni soporte del autor.
- Ausencia de benchmarks y de pipeline declarado en Hugging Face, lo que limita su integración en herramientas estándar.
- Para producción no se recomienda su uso tal cual: requiere entrenamiento y evaluación previos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mabmite/mabmite_B2
- Repositorio de código: no disponible como enlace independiente; el archivo `mabmite.py` y `web_data.txt` se mencionan en la model card pero no se proporcionan URL adicionales.
- Paper, blog o demo: no disponible.
