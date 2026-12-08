# beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO-GGUF

## Resumen

Wan2.2-TI2V-5B-GSQ-RCO-GGUF es una compresión experimental del modelo de difusión de vídeo Wan2.2-TI2V-5B, publicado por el laboratorio independiente beemodels-lab. El modelo base, desarrollado por Wan-AI (Alibaba), genera vídeo a partir de texto e imagen (image-text-to-video) mediante una arquitectura de difusión con un transformer de difusión (DiT) de aproximadamente 5.680 millones de parámetros. Esta versión concreta aplica una técnica propia de cuantización mixta denominada GSQ-RCO que reduce el DiT a 3,5 bits por peso (bpw).

La relevancia de esta ficha radica en que demuestra la viabilidad de comprimir modelos de generación de vídeo de ~5,7B parámetros hasta un presupuesto de 3,5 bpw manteniendo un formato GGUF ejecutable en hardware de consumo mediante stable-diffusion.cpp. No es una release oficial ni una reproducción exacta de ningún paper: el propio autor lo describe como un artefacto de investigación para probar si las asignaciones discretas aprendidas y la asignación de precisión mixta ayudan a los modelos de difusión de vídeo a bajo ancho de bits.

El checkpoint tiene licencia Apache 2.0, un tamaño de repositorio de 9,7 GB y alrededor de 1027 descargas en el momento de la consulta. La información disponible sobre idiomas, benchmarks numéricos y detalles completos de entrenamiento es limitada, por lo que varios apartados de esta ficha indican explícitamente "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión con transformer de difusión (DiT) sobre base Wan2.2-TI2V-5B |
| Parámetros totales | 5.680.910.336 (~5,68B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GSQ-RCO mixta: 15 bloques a 3 bits + 15 bloques a 4 bits = 3,5 bpw en el DiT; T5 q8_0 para el encoder de texto; VAE en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (DiT, encoder T5 y VAE por separado) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo condicionado por texto e imagen, con un transformer de difusión (DiT) como componente principal de generación. Esta versión GGUF no reentrena el modelo desde cero, sino que cuantiza el DiT del checkpoint original aplicando dos técnicas combinadas. Por un lado, RCO (asignación de tipo de cuantización por bloque) fija un tipo de cuantización por cada bloque del DiT bajo un presupuesto medio exacto, mediante una búsqueda en la variedad de presupuesto que usa proyección tangente, Adam, retracción y transporte vectorial, con Gumbel straight-through y un paso discreto con restricción de presupuesto. La asignación final resultante es de 15 bloques a 3 bits y 15 bloques a 4 bits, lo que da 3,5 bpw para el DiT.

Por otro lado, GSQ parte de una solución GPTQ calculada a partir de estadísticas de Hessiano de calibración y entrena un vector de logits Gumbel-Softmax sobre desplazamientos locales para cada peso. Todos los pesos de un bloque se optimizan conjuntamente con Lion, con un schedule de 22 pasos, temperatura de 2,0 a 0,15 y escala de logits de 100 a 320. La calibración es sintética y el schedule está acortado, por lo que el autor advierte que el resultado debe leerse como de fidelidad reducida y no como la receta completa de entrenamiento de los papers originales. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) y a partir de imagen (image-to-video), con pipeline image-text-to-video.
- Generación condicionada conjuntamente por texto e imagen (image-text-to-video).
- Ejecución en formato GGUF mediante stable-diffusion.cpp, lo que permite inferencia local.
- Cuantización mixta por bloques del DiT con presupuesto medio controlado (3,5 bpw).
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No se ha documentado modo thinking, visión general, audio ni otras capacidades especiales más allá de la generación de vídeo.

## Casos de uso

- Generación de clips de vídeo cortos a partir de prompts de texto en estaciones de trabajo con GPU de consumo: al estar en GGUF y ejecutarse con stable-diffusion.cpp, permite prototipar vídeo generativo sin depender de infraestructura en la nube.
- Animación de imágenes fijas (image-to-video): útil para convertir ilustraciones, fotogramas o fotografías en secuencias animadas breves en flujos de preproducción.
- Investigación sobre cuantización de modelos de difusión: el checkpoint sirve como artefacto de referencia para comparar la calidad de GSQ-RCO frente a una cuantización uniforme de 3 bits, tal como plantea el autor.
- Pruebas de concepto en pipelines creativos locales: generación de vídeo de bajo coste para moodboards, storyboards o demos internas donde no se requiere máxima fidelidad.
- Evaluación de despliegue en hardware limitado: permite medir latencia, uso de VRAM y calidad percibida de un modelo de vídeo de ~5,7B cuantizado a 3,5 bpw antes de decidir si migrar a una versión de mayor precisión.
- Docencia y experimentación reproducible: al ser Apache 2.0 y estar en GGUF, facilita ejercicios sobre difusión, cuantización mixta y ejecución local de modelos generativos de vídeo.

## Benchmarks y rendimiento

El autor menciona una imagen de métricas que compara BF16, este checkpoint GSQ-RCO y una línea base de 3 bits uniforme, pero no se proporcionan los valores numéricos en la información disponible. No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 9,7 GB y el DiT está cuantizado a 3,5 bpw, pero el consumo real depende del encoder T5 (q8_0), del VAE y de la resolución y duración del vídeo generado.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es plausible su ejecución en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el formato GGUF y el uso de stable-diffusion.cpp apuntan a esa posibilidad, pero no se especifican modelos concretos.
- Opciones de despliegue: stable-diffusion.cpp con el DiT GGUF, el encoder T5 q8_0 y el VAE GGUF de Wan2.2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO-GGUF | ~5,68B | No disponible | GGUF (3,5 bpw DiT) | Apache 2.0 | Compresión experimental GSQ-RCO |
| Wan-AI/Wan2.2-TI2V-5B (base) | ~5,68B | No disponible | Safetensors (BF16) | Apache 2.0 | Modelo original sin cuantizar |
| Línea base uniforme 3 bits (mencionada por el autor) | ~5,68B | No disponible | GGUF | No disponible | Referencia de comparación del propio autor |

No se dispone de datos de rendimiento numérico para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de investigación, no una release oficial ni una reproducción exacta de ningún paper; el autor lo indica explícitamente.
- La calibración es sintética y el schedule de GSQ está acortado (22 pasos), por lo que la calidad puede ser inferior a la de la receta completa.
- La cuantización a 3,5 bpw del DiT puede introducir degradación de calidad frente al modelo en BF16; no se aportan métricas numéricas para cuantificarla.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión de vídeo, potencialmente acentuados por la baja precisión.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible.
- Licencia Apache 2.0, lo que permite uso comercial, pero al ser un artefacto experimental conviene validar la calidad antes de usarlo en producción.
- Requiere montar tres componentes por separado (DiT GGUF, T5 q8_0 y VAE GGUF) y usar stable-diffusion.cpp; no se documentan otras rutas de despliegue.
- No hay información sobre límites de duración, resolución o número de fotogramas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
