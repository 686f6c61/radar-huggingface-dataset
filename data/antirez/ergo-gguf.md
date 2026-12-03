# antirez/ergo-gguf

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el identificador Amazon-FMR) y publicado originalmente en formato BF16/F32. Esta ficha cubre la cuantizacion GGUF realizada por Salvatore Sanfilippo (antirez) para su motor de inferencia DwarfStar (ds4), que permite ejecutar el modelo en backends Metal, CUDA y ROCm con streaming desde SSD. El modelo base cuenta con 1.105.550.933.760 parametros totales, lo que lo situa en la categoria de modelos masivos de tipo MoE.

La relevancia de esta publicacion radica en la tecnica de cuantizacion agresiva aplicada solo a las proyecciones de los expertos enrutados (IQ2_XXS para las up projections y Q2_K para las down projections), mientras que el router y el resto de pesos conservan su precision original BF16 o F32. Esto permite reducir el modelo a un unico fichero GGUF de 368 GiB, ejecutable en hardware de consumo alto o estaciones de trabajo con suficiente RAM y SSD rapido, algo impensable con los pesos originales.

Ergo emplea una arquitectura MoE con activacion squared ReLU y sin proyeccion de gate separada en los expertos enrutados, una decision de diseno que simplifica el grafo computacional. La model card no proporciona informacion sobre longitud de contexto nativa, idiomas soportados ni datos de entrenamiento; el ejemplo de uso de DwarfStar emplea `--ctx 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, activacion squared ReLU, sin gate separado en expertos enrutados |
| Parametros totales | 1.105.550.933.760 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de DwarfStar usa `--ctx 8192`) |
| Tipos de cuantizacion | Routed experts: IQ2_XXS (up) + Q2_K (down); router y resto de pesos en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (other) |
| Formato de pesos | GGUF (fichero unico de 368.112.467.968 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Amazon con 1,1 billones de parametros totales. La model card de la cuantizacion indica que Ergo usa squared ReLU como activacion y carece de proyeccion de gate separada en los expertos enrutados, lo que reduce el numero de matrices por experto. No se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes de alineamiento.

La innovacion principal de esta publicacion es la estrategia de cuantizacion selectiva: solo las proyecciones de los expertos enrutados se comprimen (IQ2_XXS en las up projections, Q2_K en las down projections), mientras que el router y el resto de pesos mantienen BF16 o F32. Esta decision preserva la calidad de enrutamiento y de las capas no expertas, que son las mas sensibles a la cuantizacion, a costa de un tamano de fichero de 368 GiB. La conversion respeta el tokenizer y el formato de chat originales de Amazon. El motor DwarfStar (ds4) soporta streaming desde SSD, lo que permite ejecutar el modelo sin cargarlo completamente en memoria.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento multi-paso: el ejemplo de la model card habilita explicitamente el modo de razonamiento (`reasoning enabled`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo thinking / razonamiento: soportado segun la model card (el flag de razonamiento queda activado por defecto en el ejemplo de ds4).

## Casos de uso

- **Ejecucion local de un MoE de escala frontera en estaciones de trabajo**: gracias al streaming desde SSD de DwarfStar, un equipo con Apple M5 Max, NVIDIA DGX Spark o AMD Strix Halo puede servir Ergo sin disponer de la VRAM necesaria para los pesos BF16 completos. El fichero GGUF de 368 GiB se lee desde disco local rapido.
- **Investigacion sobre cuantizacion selectiva de MoE**: la combinacion IQ2_XXS/Q2_K solo en expertos enrutados, manteniendo router en BF16, es un caso de estudio directo para medir el impacto de la cuantizacion en la calidad de enrutamiento y en la perplejidad final.
- **Desarrollo y validacion de motores de inferencia**: el modelo sirve como banco de pruebas para backends Metal, CUDA y ROCm en DwarfStar, incluyendo pruebas de streaming SSD y gestion de contexto.
- **Asistentes conversacionales con razonamiento explicito**: el modo de razonamiento activado por defecto permite usos donde se requiere traza de pensamiento, como analisis de problemas o generacion de respuestas justificadas.
- **Despliegue en entornos con restricciones de VRAM**: al mantener el router y las capas no expertas en BF16/F32 y comprimir solo los expertos, se obtiene un equilibrio entre calidad y huella de memoria util para laboratorios con GPUs de gama alta pero no de datacenter.
- **Evaluacion comparativa de cuantizaciones GGUF**: el fichero unico permite comparar directamente contra otras cuantizaciones del mismo modelo base (por ejemplo, variantes con mayor precision en expertos) para trazar la curva calidad/tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el fichero GGUF ocupa 368.112.467.968 bytes (aproximadamente 343 GiB). Con streaming desde SSD, la memoria necesaria se reduce a la ventana de pesos cargados activamente, no especificada en la model card.
- **GPU validadas por el autor**: Apple M5 Max (Metal), NVIDIA DGX Spark (CUDA) y AMD Strix Halo (ROCm).
- **GPU de consumo**: no se confirma compatibilidad con GPUs de consumo tipo RTX 4090; el autor solo cita los tres sistemas anteriores. El requisito practico es un SSD rapido y un backend DwarfStar compatible con Ergo.
- **Opciones de despliegue**: DwarfStar (ds4) con backends Metal, CUDA y ROCm. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles.
- **Almacenamiento**: se requiere un SSD local rapido para el streaming; el autor lo indica explicitamente como requisito.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Amazon Ergo (esta cuantizacion) | 1,1 B (1.105.550.933.760) | no disponible | amazon-ergo-open-weights-license | GGUF unico 368 GiB | MoE, squared ReLU, sin gate en expertos; streaming SSD en DwarfStar |
| Amazon-FMR/Ergo (original) | 1,1 B | no disponible | amazon-ergo-open-weights-license | BF16/F32 (safetensors) | Pesos completos sin cuantizar; requiere hardware de datacenter |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia `amazon-ergo-open-weights-license` es de tipo "other" e incluye una politica de uso aceptable de Amazon. Es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- **Cuantizacion muy agresiva en expertos**: IQ2_XXS y Q2_K son formatos de 2 bits, con la consiguiente perdida de calidad respecto a los pesos BF16 originales. No se han publicado mediciones de esa degradacion.
- **Requisito de hardware especifico**: solo funciona con builds de DwarfStar compatibles con Ergo y con streaming SSD; no es portable a otros motores sin conversion adicional.
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible; es esperable en cualquier LLM de esta escala, especialmente en modo de razonamiento.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- **Contexto**: la longitud de contexto nativa no esta documentada; el ejemplo usa 8192 tokens, lo que puede ser insuficiente para tareas de contexto largo.
- **Parametros activos desconocidos**: al no conocerse el numero de parametros activos por token, no se puede estimar el coste computacional por inferencia.
- **Fecha de publicacion futura**: el repositorio figura creado el 2026-12-02, dato que conviene verificar en la fuente original.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/antirez/ergo-gguf
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint fuente citado en la model card: https://huggingface.co/Amazon-FMR/Ergo/tree/5700ec7df58ec686f71aff5705e640c03aa530f9
- Motor DwarfStar (ds4): https://github.com/antirez/ds4
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/antirez/ergo-gguf/blob/main/LICENSE.md
