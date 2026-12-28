# mesmertech/MAGI-2-INT4-ConvRot

## Resumen

MAGI-2-INT4-ConvRot es una version cuantizada a INT4 del transformer de difusion audio-video MAGI-2 de Sand AI (482B parametros, 36 capas con bloques de expertos de tipo mixture-of-experts), publicada por el usuario mesmertech. El checkpoint reduce el modelo completo a pesos de 4 bits mediante la tecnica ConvRot (rotacion Hadamard normalizada por grupos de 256 columnas de entrada y escalas FP32 por fila de salida), lo que permite cargar un modelo de esta escala en infraestructura mucho mas modesta que el checkpoint original en BF16.

El modelo base es un todo-en-uno de generacion de video (text-to-video e image-to-video) y audio sincronizado, con un pipeline de difusion apoyado en codificadores de texto, VAE de video y audio, y decodificador de video que se distribuyen por separado. La cuantizacion es una modificacion no oficial de Sand AI y conserva la licencia MAGI Model Community License v1.0, que restringe el uso a fines no comerciales salvo licencia escrita aparte.

Es relevante ahora porque reduce drasticamente la huella de almacenamiento (repo de 197,8 GB frente a reconstruccion BF16 de ~965 GB adicionales) y habilita despliegue en estaciones de trabajo con SSD local mediante el cargador experimental ComfyUI-MAGI2Wrapper. No obstante, la subida esta marcada como en progreso (WIP) y la validacion end-to-end esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video con 36 capas mixture-of-experts |
| Parametros totales | 482B (modelo completo cuantizado a INT4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 ConvRot (`convrot_w4a4`): 4 bits por peso con escalas FP32 por fila de salida; tensores FP32 conservados sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License v1.0 (uso no comercial; comercial con licencia escrita de Sand AI) |
| Formato de pesos | safetensors cuantizado con tensores `.comfy_quant` (JSON UTF-8) y sufijo `.weight`; reconstruccion BF16/FP32 opcional con `restore_bf16.py` |

## Arquitectura y entrenamiento

El modelo es el transformer de difusion de MAGI-2 en su configuracion completa de 482B parametros, con 36 capas que incluyen bancos de expertos tridimensionales (mixture-of-experts) con claves `W_gate_up` y `W_down` y eje logico `[expert, output, input]`. Todas las matrices BF16 se cuantizan a INT4 mediante ConvRot, mientras que los tensores FP32 mantienen sus valores originales.

El esquema de cuantizacion empaqueta dos enteros con signo de 4 bits en complemento a dos por byte (columnas de entrada pares en el nibble bajo) y aplica ConvRot, una transformada de Hadamard normalizada sobre grupos de 256 columnas de entrada que es su propia inversa. El wrapper de ComfyUI desempaqueta los pesos y realiza la multiplicacion de matrices en BF16. Los detalles de datos de entrenamiento, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada; el autor indica que la cuantizacion es lossy y puede afectar a la calidad.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Generacion de audio sincronizado junto con el video.
- Arquitectura mixture-of-experts en las 36 capas del transformer.
- Ejecucion en ComfyUI mediante un nodo de carga especifico (ComfyUI-MAGI2Wrapper) con streaming desde SSD local.
- Soporte de tool calling, agentes, capacidades multilingues o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de clips de video con audio sincronizado a partir de prompts de texto, orientada a experimentacion en investigacion y prototipado creativo.
- Animacion de imagenes estaticas (image-to-video) para pruebas de concepto en estudios de diseno y arte digital.
- Prototipado de pipelines de difusion audio-video para investigacion academica sobre modelos generativos multimodales.
- Evaluacion comparativa de tecnicas de cuantizacion (ConvRot a INT4) frente al checkpoint BF16 original de Sand AI mediante `restore_bf16.py`.
- Demostraciones internas no comerciales en entornos con GPU y SSD local, usando el workflow t2v del wrapper de ComfyUI.
- Flujos de postproduccion asistida en laboratorios de investigacion con restricciones de licencia no comercial y recursos de almacenamiento limitados (197,8 GB frente a ~965 GB de reconstruccion BF16).
- Analisis de tolerancia a la degradacion de calidad por cuantizacion en tareas generativas de video y audio dentro de un entorno de validacion controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint completo ocupa 197,8 GB en disco (INT4) y el wrapper desempaca y ejecuta en BF16, por lo que el pico de memoria excede ampliamente lo que cabe en una unica GPU de consumo.
- GPU recomendadas: no disponibles. Por el tamano del modelo (482B), son necesarios aceleradores de clase数据中心 tipo A100/H100 en configuracion multi-GPU para ejecucion completa, aunque no se proporcionan cifras concretas.
- Cabe en GPU de consumo: no en un unico dispositivo; el diseno del wrapper permite streaming desde SSD local con desempacado progresivo, lo que amortigua el requisito de almacenamiento pero no garantiza ejecucion en GPU de consumo.
- Opciones de despliegue: ComfyUI con el nodo experimental ComfyUI-MAGI2Wrapper (`--format int4` en el downloader); el ComfyUI estandar y el cargador original de MAGI-2 no soportan este checkpoint empaquetado. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El wrapper realiza la multiplicacion de matrices en BF16 tras desempacar los pesos, lo cual previsiblemente reduce el throughput respecto al checkpoint BF16 original.
- Almacenamiento: ~197,8 GB para el repo cuantizado; ~965 GB adicionales para una reconstruccion BF16 completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT4-ConvRot (mesmertech) | 482B (INT4) | no disponible | Benchmarks no disponibles; validacion end-to-end pendiente | MAGI Model Community License v1.0 (no comercial) | Hugging Face, en progreso (WIP) |
| MAGI-2 (sand-ai) | 482B | no disponible | Benchmarks no disponibles en esta ficha | MAGI Model Community License v1.0 | Hugging Face, repo oficial |
| Modelos comparables de video-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos equivalentes adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a INT4 es lossy y puede degradar la calidad del video y del audio generados.
- La subida esta en progreso (WIP): pueden faltar shards o el indice del checkpoint; no descargar hasta que finalice.
- Probado solo mediante un wrapper experimental (ComfyUI-MAGI2Wrapper); la validacion end-to-end completa esta pendiente.
- El ComfyUI estandar y el cargador original de MAGI-2 no soportan este checkpoint empaquetado.
- Licencia: uso no comercial unicamente sin licencia escrita de Sand AI; cualquier uso comercial, incluida inferencia alojada gratuita, requiere autorizacion.
- La seccion V.2 de la licencia prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa escrita (salvo derivados no comerciales basados en los pesos de MAGI-2).
- La redistribucion solo puede hacerse bajo la seccion IV, conservando licencia, aviso y atribucion, identificando modificaciones e informando de las restricciones.
- Es una modificacion no oficial de Sand AI; las referencias a Sand AI no implican respaldo.
- Sesgos conocidos, riesgos de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Requiere aproximadamente 965 GB de disco adicionales para la reconstruccion BF16.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Wrapper ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Workflow text-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Workflow image-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Guia upstream de MAGI-2: https://github.com/SandAI-org/MAGI-2
- Contacto de licencias: opensource@sand.ai
