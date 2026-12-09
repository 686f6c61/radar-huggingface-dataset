# doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw

## Resumen

Kimi-K3.1-Pro-VeloQ1-1.86bpw es un paquete de cuantizacion de tipo VeloQ1 creado por el usuario doth4580 sobre el modelo base moonshotai/Kimi-K3.1-Pro, un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Moonshot AI. El modelo original cuenta con 2,8 billones de parametros totales y 104.000 millones de parametros activos, 93 capas (69 KDA y 24 Gated DSA), 896 expertos Latent MoE con top-16, una ventana de contexto de 1M tokens y un codificador de vision MoonViT-V2 de 401 millones de parametros. Esta version cuantizada reduce el peso en disco a 714,5 GB (665,4 GiB) mediante una combinacion de formatos trellis de tasa variable y NVFP4.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion agresiva (1,86 bits por peso en los expertos enrutados) aplicada a un modelo de razonamiento de escala frontera, con proteccion explicita de los expertos criticos para la terminacion del razonamiento. El autor emplea cuatro tecnicas combinadas (RTAQ, CMPQ, JointQ y CHALICE-NVFP4) sobre dos formatos de almacenamiento (TFP5 v5 y NVFP4 de NVIDIA), e incluye un borrador especulativo complementario para decodificacion sin perdida.

El modelo esta pensado para despliegue en hardware Blackwell, concretamente en ocho NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada coherente), donde el paquete ocupa 82,03 GiB por rango con TP=8 y deja entre 22 y 25 GiB libres por rango con contexto activo de 256K. Es, por tanto, una ficha orientada a investigadores que necesitan ejecutar un modelo de 2,8T en un cluster de pequeno formato con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Latent MoE (896 expertos, top-16), 69 capas KDA + 24 capas Gated DSA, activacion SiTU-GLU, atencion con AttnRes; codificador de vision MoonViT-V2 (401M) |
| Parametros totales | 2,8 billones (modelo base); 44.091.415.296 parametros en el checkpoint safetensors del pack cuantizado |
| Parametros activos | 104.000 millones |
| Longitud de contexto | 1M tokens (modelo base); 256K de contexto activo recomendado en el despliegue de referencia |
| Tipos de cuantizacion | VeloQ1: trellis Asym-TFQ5 de tasa variable (L=16, RTAQ + CMPQ + JointQ) a 1,86 bpw en expertos enrutados; CHALICE-NVFP4 en nucleo denso; BF16 Gold en espina critica y vision; bf12 en cache KV |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | kimi-k3.1-pro (other), heredada del modelo base |
| Formato de pesos | safetensors (shards nonmoe), contenedores TFP5 v5 (.tffp5) y codebook PWV5 v5 (.bin); requiere custom_code |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro es un transformer MoE de 93 capas que combina 69 capas con KDA (Kimi Delta Attention) y 24 capas con Gated DSA (Deep Sparse Attention), con 896 expertos Latent MoE y enrutamiento top-16, activacion SiTU-GLU y un codificador de vision MoonViT-V2 de 401M de parametros. La innovacion principal del pack cuantizado es el esquema VeloQ1, que aplica una asignacion de tasa variable por experto (RTAQ) con umbral tau=0.8 y tasas de 1,5 a 4,0 bpw segun la sensibilidad de cada matriz. Los 13 expertos criticos para la etiqueta think de cierre en cada capa (1,45% del total) se fijan a 3,33 bpw para evitar el fallo de terminacion del razonamiento por debajo de 2 bits, mientras que los expertos frios se compactan hasta 1,67 bpw.

El proceso de calibracion emplea FragCal-DC con 393.216 tokens (384 secuencias de 1.024), incluyendo 8.407 posiciones de pensamiento de cierre y verificacion de solapamiento cero de 32-gramas contra el conjunto de evaluacion. Se aplican dos tecnicas adicionales: CMPQ (atenuacion de deriva secuencial con lambda=0.05) para evitar el sobreajuste al ruido de cuantizacion en las 92 capas MoE, y JointQ (resolucion acoplada de escalas con busqueda Viterbi trellis de L=16 en memoria compartida, re-resolucion de superbloques 128x128 y equilibrado Sinkhorn FP16 con FWHT-128 ortonormal bilateral). El nucleo denso y las matrices sensibles se almacenan en CHALICE-NVFP4 (formato PTX-legal de NVIDIA ModelOpt) o en BF16 Gold cuando la metrica rel_l2 supera 0.035. El autor declara verificacion de integridad XXH64 bit-exacta en los 92 contenedores .tffp5 y en el codebook.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), incluyendo terminacion controlada del razonamiento.
- Generacion de codigo y matematicas, con soporte nativo del dominio code en los idiomas declarados.
- Capacidades multimodales de imagen a texto gracias al codificador MoonViT-V2 de 401M de parametros.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento agentico de multiples pasos con contexto largo de hasta 1M tokens en el modelo base.
- Capacidades multilingues en ingles y chino, con cobertura adicional de codigo.
- Decodificacion especulativa sin perdida para muestreo con temperatura T > 0 mediante el borrador complementario DSpark.
- Cache KV en formato bf12 con prefix caching habilitado.

## Casos de uso

- Razonamiento agentico de contexto largo: el modelo puede mantener conversaciones o tareas de mas de 256K tokens activos, adecuado para analisis de repositorios completos o documentacion extensa con multiples pasos intermedios.
- Generacion de codigo en produccion: el soporte de tool calling y el dominio code permiten integrarlo en pipelines de CI/CD para revision automatica, generacion de parches y explicacion de errores en bases de codigo grandes.
- Analisis multimodal de documentos: la combinacion de MoonViT-V2 y contexto de 1M tokens permite procesar capturas, diagramas y texto en una sola pasada para tareas de extraccion y resumen.
- Atencion al cliente automatizada: las conversaciones multi-turno con contexto largo y el razonamiento controlado permiten gestionar hilos de soporte complejos sin perder el estado previo.
- Investigacion en compresion de modelos: el pack sirve como referencia reproducible de cuantizacion trellis de tasa variable sobre un MoE de escala frontera, con codebook y verificacion de integridad publicos.
- Despliegue en clusters de memoria unificada: con TP=8 sobre ocho DGX Spark GB10, el modelo cabe con 22-25 GiB libres por rango, lo que habilita prototipos de agentes multimodales en hardware de sobremesa de gama alta.
- Evaluacion de decodificacion especulativa: el borrador DSpark de 1,52 GiB permite medir aceleraciones sin perdida en muestreo con temperatura, util para estudiar latencia en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 82,03 GiB por rango con TP=8 en el despliegue de referencia, dejando 22-25 GiB libres por rango con contexto activo de 256K y salida maxima de 64K.
- GPU recomendadas: ocho NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada coherente) para el despliegue completo; el pack esta optimizado para arquitectura Blackwell.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) por el tamano total del pack (714,5 GB en disco); requiere memoria unificada o agregacion multi-GPU.
- Opciones de despliegue: el pack usa libreria custom y custom_code, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin adaptacion; el autor describe el despliegue sobre el stack VeloQ1 para GB10.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona decodificacion especulativa con el borrador DSpark y cache KV bf12, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-VeloQ1-1.86bpw (este pack) | 2,8T / 104B | 1M (256K activo en despliegue de referencia) | VeloQ1 trellis Asym-TFQ5 1,86 bpw + CHALICE-NVFP4 + BF16 Gold | kimi-k3.1-pro (other) | Hugging Face, libreria custom |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T / 104B | 1M | BF16 original | kimi-k3.1-pro (other) | Hugging Face |
| doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 (borrador) | no disponible (1,52 GiB en disco) | no aplica (borrador especulativo) | CHALICE-NVFP4 + BF16 Gold | no disponible | Hugging Face |
| Inferact/Kimi-K3.1-Pro-DSpark (BF16) | no disponible (4,62 GiB en disco) | no aplica (borrador especulativo) | BF16 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 1,86 bpw en los expertos enrutados implica una perdida de precision no cuantificada en la informacion disponible; el autor solo reporta integridad XXH64 y ausencia de deriva secuencial, no metricas de calidad downstream.
- El modelo base declara solo ingles, chino y codigo; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia kimi-k3.1-pro (other) hereda las restricciones del modelo base; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El pack depende de custom_code y de la libreria custom del autor; no es portable a stacks estandar sin trabajo de adaptacion, lo que limita su uso en produccion convencional.
- El despliegue de referencia exige ocho DGX Spark GB10 con memoria unificada; no es viable en GPU de consumo ni en servidores con menos memoria agregada.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas para este pack; los sesgos del modelo base no se mitigan con la cuantizacion.
- El contexto activo recomendado en el despliegue de referencia es de 256K, inferior al 1M del modelo base, por limitaciones de memoria.
- El numero de descargas (17) y de likes (0) indica una adopcion muy temprana; no hay validacion independiente de la calidad del pack.

## Enlaces

- Hugging Face del pack: https://huggingface.co/doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Borrador especulativo complementario: https://huggingface.co/doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4
- Borrador especulativo de referencia: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
