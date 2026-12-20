# 1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF

## Resumen

TinyLlama-1.1B-Chat-v1.0-GGUF es un reempaquetado en formato GGUF de la cuantización Q4_K_M que TheBloke generó a partir de TinyLlama/TinyLlama-1.1B-Chat-v1.0, un modelo de lenguaje conversacional de 1.100.048.384 parámetros (aproximadamente 1,1 mil millones) publicado bajo licencia Apache 2.0. El repositorio lo mantiene el usuario 1bit-MONSTER y su aportación principal no es la cuantización en sí, sino la re-publicación de los bytes originales de TheBloke junto con mediciones reproducibles de rendimiento sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S) mediante el motor propio "1bit engine".

El modelo base es un transformer decoder-only de la familia Llama, entrenado por TinyLlama con un objetivo de 3 billones de tokens según la documentación pública del proyecto original, y ajustado para conversación (chat). Con 1,1B parámetros y un archivo de aproximadamente 0,7 GB, está pensado para escenarios de inferencia en el borde, CPU o GPU de consumo, donde el presupuesto de memoria es muy reducido.

La relevancia de esta ficha radica en que el propio autor advierte explícitamente de que la cuantización Q4_K_M está por debajo de su umbral de calidad: mide un 90,4 % de coincidencia top-1 (KLD media de 0,0402) frente al BF16 del modelo base, cuando su criterio para una cuantización anunciada es del 95 %. Para uso en producción con requisitos de calidad, el autor recomienda un GGUF Q8_0 o superior del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 1.100.048.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente, TinyLlama/TinyLlama-1.1B-Chat-v1.0, es un transformer decoder-only de la familia Llama con 1.100.048.384 parámetros, diseñado como un modelo compacto de propósito general y ajustado para uso conversacional. La model card de este repositorio no aporta detalles adicionales sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información pertenece al repositorio del modelo base y no se reproduce aquí.

La innovación técnica destacable de este repositorio no está en la arquitectura, sino en el proceso de verificación: el autor re-aloja los bytes de TheBloke sin reconvertir ni recuantizar (revisión `52e7645ba7c309695bec7ac98f4f005b139cf465`), y publica una medición de fidelidad de la cuantización frente al BF16 del modelo base (16 ventanas de 512 tokens sobre wikitext-2, en CPU, el 29 de noviembre de 2026): 90,4 % de coincidencia top-1 y KLD media de 0,0402. Esa cifra queda por debajo del umbral del 95 % que el propio autor fija para una cuantización "anunciada", lo que constituye una advertencia explícita sobre la calidad de esta variante concreta.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del ajuste de TinyLlama-1.1B-Chat-v1.0.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 1,1B parámetros.
- Generación de código y matemáticas sencillas, sin garantías de fiabilidad en tareas complejas.
- Soporte de conversaciones multi-turno mediante plantilla de chat de la familia Llama.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base declara inglés; no se confirma en esta ficha).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente conversacional local en CPU: el archivo Q4_K_M ocupa aproximadamente 0,7 GB, por lo que puede cargarse en portátiles sin GPU dedicada y responder en modo chat con latencia aceptable para uso interactivo no crítico.
- Prototipado rápido de pipelines de chat: sirve para validar plantillas de prompt, flujos multi-turno y lógica de aplicación antes de migrar a un modelo mayor, gracias a que el formato GGUF es compatible con llama.cpp, Ollama y motores derivados.
- Inferencia en el borde con presupuesto de memoria muy ajustado: en dispositivos con menos de 1 GB de RAM libre para pesos, este GGUF es una de las opciones más pequeñas de la familia Llama y permite ejecutar generación de texto sin acelerador dedicado.
- Evaluación de cuantizaciones: el repositorio publica métricas de fidelidad (top-1 y KLD frente a BF16), lo que lo convierte en un caso de estudio útil para comparar Q4_K_M con Q8_0 en la misma familia de modelos.
- Benchmarking de motores de inferencia: el autor proporciona cifras reproducibles con `llama-bench -p 512 -n 128 -r 3` sobre Strix Halo (pp512: 10.029 ± 193 tok/s; tg128: 275 ± 0,2 tok/s), útiles como referencia para comparar backends (HRX frente al antiguo Vulkan, que medía 8.252 tok/s en pp512 y 250 tok/s en tg128).
- Generación de texto offline en entornos sin conectividad: al ser un archivo único y autónomo, se puede distribuir con la aplicación y ejecutar sin descargas adicionales, siempre que la calidad de Q4_K_M sea suficiente para la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio sí publica métricas de fidelidad de la cuantización y de rendimiento del motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 90,4 % | 16 x 512 tokens, wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0402 | Misma medición |
| Umbral de calidad del autor | 95 % top-1 | Criterio para cuantizaciones anunciadas |
| pp512 (HRX, Strix Halo) | 10.029 ± 193 tok/s | `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 (HRX, Strix Halo) | 275 ± 0,2 tok/s | Misma ejecución |
| pp512 (Vulkan, retirado) | 8.252 tok/s | Medición de 2026-09 |
| tg128 (Vulkan, retirado) | 250 tok/s | Medición de 2026-09 |

Hardware de las mediciones: AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, una ventana en una máquina compartida.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 0,7 GB para el archivo Q4_K_M; el modelo cabe holgadamente en cualquier GPU de consumo y en la mayoría de sistemas con 2 GB de RAM libres.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha VRAM adicional por su tamaño.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, incluidas iGPU (el autor lo mide en una Radeon 8060S integrada).
- Opciones de despliegue: llama.cpp, Ollama, motores compatibles con GGUF; el autor usa su propio "1bit engine" con backend HRX (`1bit serve -m tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf --device hrx`). vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: en Strix Halo con HRX, 10.029 tok/s de prompt processing (pp512) y 275 tok/s de generación (tg128); en backends más modestos, las cifras serán proporcionalmente menores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-GGUF (este) | 1,1B | No disponible | Apache 2.0 | GGUF Q4_K_M en Hub | Re-host de TheBloke; calidad Q4_K_M por debajo del umbral del autor |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 (BF16) | 1,1B | No disponible | Apache 2.0 | Pesos originales en Hub | Referencia de calidad frente a la cual se mide la cuantización |
| TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF | 1,1B | No disponible | Apache 2.0 | Múltiples cuantizaciones GGUF | Fuente original de los bytes re-alojados aquí |
| Modelos de ~1B de otras familias (p. ej. Qwen, Phi) | ~1B | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: Q4_K_M mide 90,4 % de coincidencia top-1 frente a BF16, por debajo del umbral del 95 % que el autor exige; recomienda Q8_0 o superior para uso con requisitos de calidad.
- Tamaño muy reducido (1,1B parámetros): alta probabilidad de alucinaciones, errores de razonamiento y conocimiento factual limitado; no apto para tareas que exijan precisión factual sin verificación.
- Contexto: la longitud de contexto no se especifica en la información disponible; no debe asumirse una ventana amplia.
- Idiomas: no confirmados en la información proporcionada; el modelo base está orientado principalmente al inglés.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero un modelo de este tamaño entrenado con datos web hereda sesgos de esos datos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; el autor indica que la licencia se hereda del modelo base.
- Caveat de producción: el repositorio es un espejo de terceros con 419 descargas y 1 like; para producción conviene usar el repositorio original de TheBloke o los pesos oficiales de TinyLlama, y fijar la revisión del archivo.
- El motor "1bit engine" y el backend HRX son herramientas propias del autor; las cifras de rendimiento publicadas corresponden a ese entorno y no son directamente trasladables a otros backends.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Cuantización original de TheBloke: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
