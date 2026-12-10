# MobiusDevelopment/Wan2.2-TI2V-5B-Q4_K_M

## Resumen

Wan2.2-TI2V-5B-Q4_K_M es una cuantizacion GGUF del modelo de generacion de video texto-a-video (y tambien imagen-a-video, de ahi TI2V) Wan 2.2 en su variante de 5B parametros, publicada por el usuario MobiusDevelopment sobre el modelo base original de Wan-AI. El paquete reune en un unico bundle el modelo de difusion cuantizado a Q4_K_M, el VAE de Wan 2.2 en safetensors y el codificador de texto umt5-xxl en Q8_0, todo ello pensado para la herramienta stable-diffusion.cpp. Su relevancia practica es clara: permite ejecutar un generador de video de 5.680 millones de parametros en GPUs con menos de 20 GB de VRAM, algo inviable con los pesos en precision completa.

El modelo resuelve el problema del coste de memoria de la difusion de video, que combina un transformer de difusion con un VAE temporal y un codificador de texto de gran tamano (umt5-xxl). Al empaquetar las tres piezas ya cuantizadas y con los ficheros sin modificar respecto a sus fuentes originales, elimina la friccion de tener que localizar y convertir cada componente por separado. La licencia Apache 2.0 del modelo base y del codificador de texto facilita su uso comercial.

La ficha se centra en el paquete cuantizado tal como se distribuye; los detalles de arquitectura y entrenamiento del modelo original Wan 2.2 no se detallan en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-video (Wan 2.2 TI2V) con VAE y codificador de texto umt5-xxl; el detalle interno de la arquitectura no se especifica en la informacion disponible |
| Parametros totales | 5.680.910.336 (5,68 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; la ventana relevante es la longitud del prompt y el numero de frames) |
| Tipos de cuantizacion | Q4_K_M para el modelo de difusion; Q8_0 para el codificador de texto umt5-xxl; VAE en safetensors sin cuantizar |
| Idiomas soportados | no disponible (el codificador umt5-xxl es multilingue, pero no se detalla el soporte efectivo por idioma) |
| Licencia | Apache 2.0 (modelo base Wan-AI; umt5-xxl de Google tambien Apache 2.0) |
| Formato de pesos | GGUF (modelo de difusion y codificador de texto) y safetensors (VAE) |

## Arquitectura y entrenamiento

El paquete es una distribucion de inferencia, no un modelo entrenado de nuevo. Combina tres componentes: el transformer de difusion Wan 2.2 TI2V de 5B parametros cuantizado a Q4_K_M, el VAE especifico de Wan 2.2 en formato safetensors y el codificador de texto umt5-xxl cuantizado a Q8_0 (procedente del repositorio city96/umt5-xxl-encoder-gguf). Los ficheros se declaran sin modificar respecto a sus fuentes: el modelo de difusion y el VAE provienen de QuantStack/Wan2.2-TI2V-5B-GGUF en un commit concreto y el codificador de texto de city96 en otro commit concreto.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de atencion del modelo original Wan 2.2. La unica innovacion atribuible a este paquete es la integracion de los tres componentes en un unico bundle listo para stable-diffusion.cpp, con soporte de atencion flash en difusion (flag `--diffusion-fa`) y offload a CPU (`--offload-to-cpu`) para reducir el pico de VRAM.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante difusion.
- Generacion de video a partir de imagen (image-to-video), segun la denominacion TI2V del modelo base.
- Control de resolucion, numero de frames y parametros de muestreo (CFG scale, metodo de muestreo, flow shift) a traves de la CLI de stable-diffusion.cpp.
- Uso de un codificador de texto multilingue (umt5-xxl) para procesar el prompt.
- Ejecucion en GPUs de menos de 20 GB gracias a la cuantizacion Q4_K_M y al offload a CPU.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de atencion flash para difusion (`--diffusion-fa`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla del propio pipeline de video.

## Casos de uso

- Prototipado de video generativo en estaciones de trabajo con GPU de gama alta de consumo: el bundle Q4_K_M permite generar clips de 33 frames a 832x480 en tarjetas con menos de 20 GB de VRAM, lo que facilita iterar sobre prompts sin depender de un cluster.
- Generacion de clips cortos para redes sociales y contenido promocional: con resolucion 832x480 y 33 frames se obtienen piezas breves que se pueden usar como borradores o storyboards animados antes de una produccion mayor.
- Animacion de imagenes fijas (image-to-video): a partir de una ilustracion o fotografia se puede generar un clip con movimiento, util para marketing, presentaciones o contenido educativo.
- Creacion de storyboards y previsualizaciones en produccion audiovisual: generar secuencias de referencia rapidas para validar encuadres y ritmo antes de rodar.
- Investigacion en difusion de video: al ser un paquete reproducible con ficheros fijados por commit, sirve para experimentar con parametros de muestreo (euler, flow-shift, cfg-scale) y comparar resultados en un entorno controlado.
- Integracion en pipelines automatizados de generacion de contenido: la CLI de stable-diffusion.cpp y la compatibilidad con endpoints permiten invocar el modelo desde scripts o servicios para producir videos bajo demanda.
- Educacion y demostraciones: permite mostrar generacion de video en hardware asequible sin necesidad de GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el bundle completo ocupa aproximadamente 11 GB, lo que encaja en GPUs con menos de 20 GB de VRAM. La cifra exacta de pico de VRAM durante la inferencia no se detalla.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria (menos de 20 GB) son candidatas tarjetas de consumo de gama alta y GPUs profesionales de gama media. No se confirma compatibilidad con modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, segun la afirmacion del autor de que es "el modelo de video para GPUs de menos de 20 GB"; no se enumeran modelos concretos.
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli` con `-M vid_gen`; el tag `endpoints_compatible` sugiere uso a traves de endpoints, aunque no se detalla la plataforma.
- Parametros de inferencia documentados: `--cfg-scale 6.0`, `--sampling-method euler`, `--flow-shift 3.0`, `-W 832`, `-H 480`, `--video-frames 33`, `--diffusion-fa`, `--offload-to-cpu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-Q4_K_M (este) | 5,68 mil millones | 832x480, 33 frames (config. documentada) | Q4_K_M + Q8_0 | Apache 2.0 | Hugging Face, bundle para stable-diffusion.cpp |
| Wan-AI/Wan2.2-TI2V-5B (base) | 5,68 mil millones | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| QuantStack/Wan2.2-TI2V-5B-GGUF | 5,68 mil millones | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos competidores de otros desarrolladores. No se dispone de cifras de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es un paquete de cuantizacion, no un modelo nuevo: la calidad final depende del modelo base Wan 2.2 y de la perdida introducida por Q4_K_M en el modelo de difusion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base en la informacion disponible.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos de difusion de video; no se aportan metricas de fidelidad.
- La configuracion documentada produce clips de 33 frames a 832x480; no se confirma soporte de resoluciones o duraciones mayores.
- El soporte de idiomas no esta detallado; aunque el codificador umt5-xxl es multilingue, se desconoce el rendimiento efectivo por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Wan-AI y del codificador umt5-xxl de Google por separado.
- Dependencia de stable-diffusion.cpp y de sus flags concretos; la integracion con otros runners (vLLM, TGI, Ollama) no se documenta y probablemente no aplique a un modelo de difusion de video.
- El offload a CPU reduce el pico de VRAM a costa de velocidad; no se publican cifras de latencia.
- El repositorio tiene pocas descargas (515) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MobiusDevelopment/Wan2.2-TI2V-5B-Q4_K_M
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Fuente del modelo de difusion y VAE cuantizados: https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF
- Fuente del codificador de texto: https://huggingface.co/city96/umt5-xxl-encoder-gguf
