# Jarbas/Mistral-5-Flash-IQ2_XXS-Basalt

## Resumen

Mistral-5-Flash-IQ2_XXS-Basalt es una cuantizacion experimental de Mistral 5 Flash (422B de parametros totales, 24B activos) empaquetada en un unico archivo para Basalt, un motor de inferencia disenado para GPU NVIDIA Blackwell. Lo publica Jarbas (TigreGotico) y deriva del checkpoint de vista previa mistralai/NemoChonk-Flash-422B-A24B-Preview. Su proposito es hacer viable un modelo de 422B en una sola tarjeta de 32 GB con 96 GB de RAM, leyendo del SSD las partes que no caben en memoria.

La relevancia es de ingenieria: combina expertos enrutados cuantizados a 2 bits (IQ2_XXS, tomados de la cuantizacion GGUF de Xylolabs) con matrices densas en Q5_K, reordenando los pesos para el formato nativo de Basalt. El resultado es un unico fichero de 133,1 GB (123,9 GiB) con cuantizacion mixta: 2 bits en los expertos y 5 bits en las matrices densas. No existe comparacion publicada contra el modelo original en calidad, y solo se ha probado en Linux x64 con una RTX 5090.

Es un artefacto de nicho, no un modelo generalista: requiere un fork especifico del motor (TigreGotico/dolerite, rama dev), ya que ninguna version publicada de Basalt carga el archivo. Su utilidad practica es ejecutar un MoE de gran escala por capas desde SSD en hardware de consumo premium, aceptando una penalizacion de velocidad y calidad frente a cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); inferida del modelo base y de las etiquetas del repositorio |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 131.072 tokens (valor de `--max-context` en el ejemplo de ejecucion); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: IQ2_XXS (2 bits) en expertos enrutados; Q5_K en matrices densas; formato de archivo .basalt |
| Idiomas soportados | No disponible (la model card menciona pruebas de generacion en ingles y portugues) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | .basalt (fichero unico de 133,1 GB / 123,9 GiB, SHA-256 `f37542d9225e08716955836c4316711ac1d6431550425e756d224344e715b344`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. Parte de mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE de 422B parametros totales con 24B activos por token. La cuantizacion es hibrida y proviene de dos fuentes: los expertos enrutados toman los valores de 2 bits ya elegidos y refinados por Xylolabs en su archivo GSQ-RCO-GGUF, y el repositorio de Jarbas solo reordena esos pesos; el resto de pesos (matrices densas) se cuantizan a Q5_K directamente desde los tensores BF16 originales de Mistral, sin matriz de importancia.

El empaquetado se realiza para Basalt, motor orientado a GPU Blackwell que puede leer porciones del fichero desde SSD cuando no caben en VRAM o RAM. La model card indica que el archivo y su codigo de conversor y ejecucion fueron generados con asistencia de un modelo de lenguaje (Claude Opus 5.6) sin revision humana. No se documentan datos de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y portugues (comprobado en las pruebas de velocidad del autor).
- Razonamiento y agentes: la model card reporta una prueba de agente con llamadas reales a herramientas y verificacion por scripts.
- Soporte de tool calling y API compatible con OpenAI y Anthropic al exponerse con el servidor de Basalt.
- Contexto largo: carga configurada con `--max-context 131072` y KV cache en fp8.
- Solo texto: el archivo no incluye la parte de vision del modelo original.
- Una sola tarjeta, sin adaptadores (LoRA o similares) en la configuracion probada.
- No confirmado: idiomas distintos de ingles y portugues, capacidades multimodales, audio o modo de razonamiento explicito.

## Casos de uso

- Ejecucion local de un MoE de 422B en una RTX 5090 con 96 GB de RAM: el caso de diseno del archivo; permite usar un modelo de gran escala en una unica tarjeta de 32 GB pagando el coste de leer del SSD las capas que no caben.
- Agentes con herramientas en bucle: la prueba del autor con 10 tareas duras y 20 normales mostro 7/10 y 19/20 resueltas, suficiente para prototipos de agentes con llamadas a funciones sobre la API compatible con OpenAI.
- Analisis de prompts largos: la lectura de un prompt de 15.062 tokens a 1.401 tokens por segundo indica que el prefill de contexto es viable para tareas de resumen o recuperacion sobre documentos extensos.
- Generacion de codigo en entornos con VRAM limitada: 40 tokens por segundo escribiendo codigo permite completar funciones y parches en desarrollo interactivo, aunque con peor rendimiento que Mistral 5 Nano 4-bit.
- Generacion de texto en portugues: 46 tokens por segundo con el contexto configurado, util para pipelines de redaccion o traduccion en ingles/portugues.
- Investigacion en cuantizacion de MoE: servir de referencia reproducible para evaluar el impacto de IQ2_XXS en expertos frente a Q5_K en matrices densas y el reordenamiento de pesos para lectores por SSD.

## Benchmarks y rendimiento

| Prueba | Resultado | Entorno |
|---|---:|---|
| Generacion de codigo | 40 tok/s | RTX 5090, 96 GB RAM a 3600 MT/s, media de dos ejecuciones |
| Prosa en ingles | 43 tok/s | mismo entorno |
| Generacion en portugues | 46 tok/s | mismo entorno |
| Lectura de prompt de 15.062 tokens | 1.401 tok/s | mismo entorno |

| Test de agente con herramientas reales | Tareas duras (de 10) | Tareas normales (de 20) |
|---|---:|---:|
| Este archivo (IQ2_XXS + Q5_K) | 7 | 19 |
| Mistral 5 Nano 4-bit | 9 | 20 |

El autor indica que uno de los tres fallos en tareas duras fue por agotamiento de contexto y que Mistral 5 Nano es bastante mas rapido en la misma maquina. No hay resultados de MMLU, HumanEval, GSM8K ni comparacion de calidad con el modelo original.

## Requisitos de hardware

- VRAM: una GPU de 32 GB; el archivo esta disenado para una sola tarjeta.
- RAM: 96 GB recomendados, con reserva de 4 GiB (`--ram-reserve-mib 4096`).
- Almacenamiento: SSD rapido, porque las partes que no caben en VRAM y RAM se leen de disco; el fichero ocupa 133,1 GB.
- GPU probada: RTX 5090 (Blackwell); el motor Basalt esta orientado a GPUs NVIDIA Blackwell, por lo que no hay resultados publicados en A100, H100 ni RTX 4090.
- Opciones de despliegue: solo el fork TigreGotico/dolerite (rama dev) de Basalt, compilado desde codigo (`cmake --workflow --preset release`); no compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Rendimiento: 40-46 tokens por segundo generando y 1.401 tokens por segundo en prefill de 15.062 tokens en RTX 5090 con 96 GB de RAM a 3600 MT/s.
- Aceleracion: KV cache en fp8 (`--kv fp8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-IQ2_XXS-Basalt | 422B totales / 24B activos | 131.072 en configuracion de ejemplo | .basalt, expertos IQ2_XXS y densas Q5_K | Mistral 5 Ecosystem Open-Weight License | HF, 4.210 descargas |
| NemoChonk-Flash-422B-A24B-Preview (original) | 422B / 24B | no disponible | BF16 en safetensors (segun modelo base; no confirmado en la informacion) | Mistral 5 Ecosystem Open-Weight License | HF, autor mistralai |
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF | 422B / 24B | no disponible | GGUF, IQ2_XXS en expertos | no disponible | HF |
| Mistral 5 Nano 4-bit | no disponible | no disponible | 4 bits | no disponible | usado como referencia de la model card |

Sin datos publicados de MMLU, HumanEval ni GSM8K para ninguno de los comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo genera texto: el archivo no contiene la parte de vision del modelo original.
- Calidad sin validar: el propio autor indica que no existe comparacion con el modelo original, y en pruebas de agente rinde peor que Mistral 5 Nano 4-bit (7/10 frente a 9/10 en tareas duras).
- Degradacion esperable por la cuantizacion: expertos en 2 bits y matrices densas en Q5_K sin matriz de importancia, lo que suele afectar a tareas de razonamiento y precision numerica.
- Dependencia de software: no lo carga ninguna version publicada de Basalt; requiere el fork TigreGotico/dolerite en la rama dev, compilado desde fuente.
- Rendimiento dependiente del almacenamiento: las capas que no caben en VRAM y RAM se leen del SSD, de modo que la latencia puede degradarse con discos lentos.
- Plataforma: solo probado en Linux x64 con RTX 5090; sin pruebas en otros sistemas.
- Restriccion de una tarjeta y sin soporte de adaptadores (LoRA) en la configuracion probada.
- Licencia: Mistral 5 Ecosystem Open-Weight License exige leer el texto antes de uso comercial, ya que algunas empresas necesitan una licencia separada.
- Gobernanza: la model card y el codigo fueron generados por un modelo de lenguaje y no han sido revisados por humanos.
- Idiomas: no se documenta soporte multilingue completo; solo hay evidencia de ingles y portugues.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks de factualidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jarbas/Mistral-5-Flash-IQ2_XXS-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizacion IQ2_XXS de origen (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork requerido (dolerite, rama dev): https://github.com/TigreGotico/dolerite
- Requisitos de compilacion de dolerite: https://github.com/TigreGotico/dolerite#requirements
- Licencia: LICENSE.md del repositorio Hugging Face
