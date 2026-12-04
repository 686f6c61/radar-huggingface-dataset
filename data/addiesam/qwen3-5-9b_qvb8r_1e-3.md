# addiesam/Qwen3.5-9B_qvb8r_1e-3

## Resumen

Qwen3.5-9B_qvb8r_1e-3 es un paquete de pesos comprimidos del modelo Qwen/Qwen3.5-9B, publicado por el investigador independiente addiesam (Dr. Addie Sam) bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino una cuantizacion certificada del modelo base de Qwen que emplea el formato propietario QVB8r, disenado especificamente para el motor de inferencia QVB8 del mismo autor. Su proposito es permitir que un modelo de 9B parametros con vision se ejecute en GPUs de 8 GB de VRAM, algo imposible con los pesos en bf16 originales.

La innovacion central es el control del error maximo (L-infinito) en lugar del error medio: cada peso restaurado difiere del valor original en bf16 en menos de tau = 0.001, y el error maximo real medido (0.000999928) queda registrado por tensor en el archivo `manifest.json`. Los tensores comprimidos ocupan 5,76 GB (6,7 GB el repositorio completo con la torre de vision), con una media de 5,01 bits por peso sobre los 258 tensores comprimidos.

Es relevante ahora porque demuestra una via alternativa a la cuantizacion convencional (GPTQ, AWQ, GGUF) basada en garantias formales de error por peso, y porque el motor QVB8 permite mantener la cache KV en RAM del sistema en lugar de VRAM, reduciendo aun mas los requisitos de memoria. La contrapartida es que el paquete no carga en `transformers` ni en otros motores: requiere el motor QVB8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated-DeltaNet / atencion (heredada del modelo base Qwen3.5-9B), con torre de vision |
| Parametros totales | 457.092.848 (segun safetensors del repositorio; el modelo base se denomina 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QVB8r (210 tensores) y QVB8 (48 tensores pequenos: `in_proj_a`, `in_proj_b`, conservados por diseno); media de 5,01 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QVB8r y QVB8 (safetensors como contenedor; requiere el motor QVB8) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: deriva del modelo Qwen/Qwen3.5-9B en bf16, que emplea una arquitectura hibrida que combina capas Gated-DeltaNet (un tipo de modelo de espacio de estados) con atencion clasica, e incorpora entrada de vision (pipeline `image-text-to-text`). El proceso de compresion parte de un paquete QVB8 con tau = 1e-3 y lo transcodifica a QVB8r re-codificando cada identificador de banda de forma sin perdidas, escribiendo, releyendo desde disco y verificando en GPU. No se utiliza ningun dato de calibracion.

La innovacion tecnica principal es la certificacion L-infinito: tras el empaquetado se comprueba tensor por tensor que el error maximo contra el valor bf16 original no supera tau, y el peor error encontrado se almacena en `manifest.json` (`max_err`). El formato QVB8r ocupa aproximadamente un 20% menos de bytes que QVB8 para los mismos pesos certificados (de 7,20 GB a 5,76 GB en los tensores comprimidos), y los pesos restaurados son identicos a los del paquete QVB8 con el mismo tau. La certificacion cubre fp16 y bf16 (`restore: fp16+bf16` en el manifiesto).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (image-text-to-text, con torre de vision incluida en el repositorio).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.5-9B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 9B con vision en GPUs de consumo de 8 GB: el paquete comprimido (5,76 GB de tensores comprimidos) y la posibilidad de alojar la cache KV en DRAM permiten ejecutar el modelo en tarjetas como la RTX 3060 Ti, RTX 4060 Ti o RTX 3070, donde los pesos bf16 no caberian.
- Investigacion sobre cuantizacion con garantias formales: util para estudiar el efecto del error maximo acotado (tau) frente a metricas medias de perplexidad, comparando packs con distintos valores de tau.
- Evaluacion de motores de inferencia alternativos: sirve para medir el rendimiento del motor QVB8 (descodificacion de pesos en kernels CUDA propios) frente a vLLM, llama.cpp o TGI en tareas de vision-lenguaje.
- Prototipado de asistentes multimodales en estaciones de trabajo modestas: la combinacion de vision y contexto conversacional permite construir demos de descripcion de imagenes o respuesta a preguntas visuales sin infraestructura de datacenter.
- Verificacion de integridad de pesos comprimidos: el `manifest.json` con `max_err` por tensor facilita auditorias de reproducibilidad en pipelines de publicacion de modelos comprimidos.
- Educacion y divulgacion: como ejemplo practico de compresion certificada L-infinito y de transcodificacion sin perdidas entre formatos (QVB8 a QVB8r).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los tensores comprimidos ocupan 5,76 GB y el repositorio completo 6,7 GB; el modelo esta disenado para caber en una GPU de 8 GB.
- Cache KV: el motor QVB8 puede mantenerla en RAM del sistema (DRAM) en lugar de VRAM, lo que reduce la presion sobre la memoria de la GPU.
- GPUs recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4060 de 8 GB); para mayor holgura, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente el motor QVB8 (github.com/addiesam/qvb8), que debe ser la ultima version capaz de leer el formato QVB8r. No carga en `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.5-9B_qvb8r_1e-3 | 457.092.848 (segun safetensors; base 9B) | no disponible | QVB8r / QVB8 | Apache-2.0 | Solo motor QVB8 |
| Qwen/Qwen3.5-9B (base, bf16) | 9B (nominal) | no disponible | safetensors bf16 | Apache-2.0 | transformers, vLLM, TGI, llama.cpp |
| Cuantizaciones GGUF del mismo base (p. ej. Q4_K_M) | 9B (nominal) | no disponible | GGUF | Apache-2.0 | llama.cpp, Ollama |
| Cuantizaciones GPTQ/AWQ del mismo base | 9B (nominal) | no disponible | safetensors cuantizado | Apache-2.0 | vLLM, TGI, transformers |

La diferencia clave frente a las alternativas es la garantia L-infinito por peso (tau = 0.001) y el requisito de un motor propietario; las cuantizaciones GGUF, GPTQ y AWQ no ofrecen cota de error maxima y funcionan en ecosistemas mas amplios.

## Limitaciones y advertencias

- No es cargable en `transformers` ni en otros motores: requiere el motor QVB8, lo que limita la portabilidad y ata el despliegue a un unico proyecto mantenido por un investigador independiente.
- La cota L-infinito cubre solo los pesos almacenados; no garantiza que las respuestas del modelo sean identicas a las del original ni correctas. Diferencias de motor, tamano de lote u orden de operaciones en coma flotante producen salidas ligeramente distintas.
- El numero de parametros reportado por safetensors (457 millones) no coincide con la denominacion "9B" del modelo base; conviene verificar la composicion real de los tensores antes de dimensionar el despliegue.
- Sin datos de calibracion: la compresion no se ajusta a un dataset, lo que puede afectar de forma distinta a capas sensibles.
- Idiomas soportados no documentados en la informacion disponible; no se puede confirmar el comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3.5-9B.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantia alguna ("no warranty") y remite al README del motor para el descargo completo.
- El repositorio incluye `escape_tables.json` junto a `manifest.json`: debe descargarse completo, no archivos sueltos, o el motor no podra decodificar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/addiesam/Qwen3.5-9B_qvb8r_1e-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Motor QVB8: https://github.com/addiesam/qvb8
- Paper I (The Contract and the Virtual-Band Index): https://doi.org/10.5281/zenodo.23815007
- Paper II (Compressing a Language Model's Weights, Key-Value Cache and Activations): https://doi.org/10.5281/zenodo.23816044
- Patrocinio del autor: https://github.com/sponsors/addiesam
