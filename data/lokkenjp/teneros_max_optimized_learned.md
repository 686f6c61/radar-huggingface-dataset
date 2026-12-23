# LokkenJP/TenEros_Max_optimized_learned

## Resumen

TenEros_Max_optimized_learned es un paquete de checkpoints cuantizados del transformer de TenStrip/10Eros-Max (variante ErosMax v1 Ref2VA Orthfix), publicado por LokkenJP para su uso en ComfyUI dentro del ecosistema MiniMax H3. El modelo base es un modelo de generacion de video condicionada por texto, imagen y medios de referencia, con capacidad de audio, y con soporte de contenido adulto explicito. Esta publicacion ofrece cuatro niveles de cuantizacion (HQ, Ultra, Compact y Micro) obtenidos mediante ajuste de pesos empaquetados para reproducir las salidas por capa del transformer original en BF16.

La relevancia practica del checkpoint reside en la reduccion de requisitos de memoria: el archivo recomendado (HQ) ocupa 17,92 GB en disco, frente a los 22,89 GB de Ultra o los 9,995 GB de Micro, lo que permite ejecutar el modelo en GPUs de consumo con cuantizaciones W3-W6 e INT8. Se mantiene el comportamiento Turbo de ocho pasos del modelo base. Los codificadores de texto (Qwen3-VL), los VAE y el upscaler son descargas separadas y no forman parte de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (pipeline image-text-to-video), base MiniMax H3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8, convrot, activation-aware (cuantizacion con ajuste de pesos) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (con ficheros .sha256 y .quantization.json opcionales) |

Variantes incluidas en el repositorio:

| Variante | Tamano en disco | Precision |
|---|---:|---|
| HQ (recomendada) | 17,92 GB | W6 e INT8, con refiner de tokens INT8 |
| Ultra | 22,89 GB | INT8 aprendido en bloques centrales, BF16 en extremos y refiner |
| Compact | 13,99 GB | W4, W6 e INT8; comparte refiner con HQ |
| Micro | 9,995 GB | W3, W4 y W5, con refiner W5 |

Tamano total del repositorio: 471,5 GB.

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del transformer BF16 de TenStrip/10Eros-Max (ErosMax v1 Ref2VA Orthfix), un modelo de difusion para generacion de video y audio condicionada por texto, imagen inicial y medios de referencia. El autor ajusto cuatro tamanos de cuantizacion para que las salidas por capa reprodujeran las del modelo original en BF16, empleando cuantizacion activation-aware con esquemas W3A8 a W6A8 e INT8, y un mecanismo denominado convrot. El refiner de tokens se cuantiza de forma independiente (INT8 en HQ, W5 en Micro).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el procedimiento de ajuste de pesos empaquetados ("learned") para minimizar el error de salida por capa tras la cuantizacion, junto con la preservacion del modo Turbo de ocho pasos del modelo base.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen inicial (image-to-video).
- Generacion condicionada por medios de referencia (reference-to-video/audio, Ref2VA).
- Continuacion de clips.
- Generacion de audio conjunta con el video.
- Comportamiento Turbo de ocho pasos de muestreo.
- Compatibilidad con flujos de trabajo de ComfyUI mediante nodos Lokken VideoTools (2.0.1 o superior) y nodos de upscaler latente LBH.
- Capacidad de producir contenido adulto explicito (etiqueta not-for-all-audiences).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Prototipado de video generativo en local: usar la variante HQ (17,92 GB) con el codificador de texto Qwen3-VL Compact para generar clips cortos en una GPU de consumo con offloading, aprovechando el modo Turbo de ocho pasos para reducir el tiempo de muestreo.
- Flujos de image-to-video para animacion de storyboards: partir de una imagen fija y generar movimiento y audio sincronizado, util en previsualizacion de escenas antes de produccion.
- Continuacion de clips existentes: encadenar generaciones usando el soporte de continuacion de clips para construir secuencias mas largas a partir de un fragmento inicial.
- Generacion condicionada por referencias: emplear medios de referencia (imagenes o audio) para mantener coherencia de personajes o estilo entre planos, usando el codificador de texto HQ cuando el prompt incluya varias referencias y haya memoria suficiente.
- Despliegue en hardware limitado: usar la variante Micro (9,995 GB) en GPUs con poca VRAM para pruebas de concepto, asumiendo la mayor perdida de calidad documentada por el autor.
- Investigacion sobre cuantizacion de modelos de difusion: los ficheros .quantization.json y los checksums permiten auditar la precision asignada a cada matriz y comparar el error de salida entre variantes (Ultra como referencia de menor error medido).
- Integracion en pipelines de ComfyUI: cargar los grafos JSON de ejemplo del autor y sustituir los loaders por las variantes locales, facilitando la automatizacion de generacion por lotes dentro de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona cualitativamente que Ultra presenta el "menor error medido" y que Micro implica el mayor compromiso de calidad, pero no se aportan cifras numericas de evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el autor indica que depende de la resolucion, la duracion, el offloading y los demas modelos cargados. Como referencia, los pesos en disco van de 9,995 GB (Micro) a 22,89 GB (Ultra).
- GPU recomendadas: no disponible. El modelo esta disenado para ComfyUI con offloading, lo que sugiere viabilidad en GPUs de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente si con las variantes Compact y Micro y offloading, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ComfyUI (con Lokken VideoTools 2.0.1 o superior y nodos LBH upscaler). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles. Se conoce el regimen de ocho pasos Turbo, pero no tiempos medidos.
- Componentes adicionales necesarios: codificador de texto Qwen3-VL-H3 (variantes Compact y HQ), VAE y upscaler, descargados por separado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| TenEros_Max_optimized_learned (HQ) | Video/audio cuantizado | 17,92 GB | no disponible | minimax-h3-community-license-agreement | Hugging Face (382.416 descargas) |
| TenStrip/10Eros-Max (base, BF16) | Video/audio | no disponible (BF16, mayor que las variantes cuantizadas) | no disponible | no disponible | Hugging Face |
| LokkenJP/Qwen3-VL-H3_optimized_learned | Codificador de texto (complementario, no sustituto) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido adulto: el modelo puede generar material explicito (etiqueta not-for-all-audiences); no es apto para entornos sin control de contenido.
- Licencia: minimax-h3-community-license-agreement; es una licencia comunitaria con condiciones que deben revisarse antes de cualquier uso comercial.
- Calidad variable segun variante: Micro (W3-W5) implica el mayor compromiso de calidad; el autor recomienda HQ como punto de partida.
- Dependencias externas: el transformer por si solo no es funcional; requiere codificador de texto Qwen3-VL-H3, VAE, upscaler y nodos de ComfyUI especificos (Lokken VideoTools >= 2.0.1, LBH upscaler).
- Requisitos de memoria no cuantificados: la VRAM depende de resolucion, duracion y offloading; no hay cifras oficiales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas: no disponibles; no se confirma soporte multilingue.
- Repositorio de gran tamano (471,5 GB): la descarga completa no es necesaria, solo un checkpoint transformer, pero conviene verificar checksums SHA-256.
- Sin datos de entrenamiento ni evaluaciones cuantitativas publicadas, lo que dificulta la comparacion objetiva con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Checkpoint base BF16: https://huggingface.co/TenStrip/10Eros-Max/blob/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix.safetensors
- Codificadores de texto Qwen3-VL-H3: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Nodos Lokken VideoTools: https://registry.comfy.org/nodes/lokken-videotools
- Upscaler latente LBH: https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
- Checkpoint HQ: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_HQ_v2d.safetensors
- Checkpoint Ultra: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Ultra_v2d.safetensors
- Checkpoint Compact: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Compact_v2d.safetensors
- Checkpoint Micro: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/resolve/main/10Eros_Max_8stepTurbo_v1.0_ref2va_orthfix_activation_learned_Micro_v2d.safetensors
