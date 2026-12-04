# heyanzhuo/qwq-dit-high

## Resumen

QwQ DiT High es un modelo de difusion para generacion de retratos condicionada por atributos a una resolucion de 192 × 288 pixeles. Lo publica el usuario heyanzhuo en Hugging Face bajo la libreria diffusers, con pesos en formato safetensors y un peso total de repositorio de 1,2 GB. Se distribuye en tres variantes: un modelo maestro (teacher) que soporta condicionamiento por atributos y por silueta, y dos estudiantes podados que destilan la guia de clasificador libre (CFG 3.0) y la guia de pose (1.5) en una sola evaluacion por paso de muestreo.

El modelo se apoya en un VAE procedente de Black Forest Labs FLUX.2 Klein 4B, con licencia Apache 2.0 en el archivo `vae/LICENSE`. La generacion se realiza mediante muestreo de Heun de 24 pasos por defecto en el modelo maestro, y de 4 u 8 pasos en los estudiantes podados, lo que reduce el coste de inferencia de forma notable.

La relevancia actual del modelo es limitada pero concreta: se trata de un experimento de destilacion de guia en difusion para generacion de retratos con control fino de atributos y silueta, una linea de trabajo activa para reducir el coste de muestreo en modelos de difusion. No hay informacion publicada sobre licencia del modelo principal, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con VAE de FLUX.2 Klein 4B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el modelo principal; VAE bajo Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) condicionado por atributos y, opcionalmente, por silueta. El modelo maestro (`teacher-base.safetensors`) genera retratos a 192 × 288 y sirve como referencia para los estudiantes podados. Los estudiantes (`cfg8.safetensors` y `cfg4.safetensors`) incorporan en una sola evaluacion por paso la guia de clasificador libre con escala 3.0 y la guia de pose con escala 1.5, lo que elimina la doble pasada tipica del CFG clasico. El estudiante `cfg4` esta disenado para 4 pasos por defecto (y tambien admite 8), mientras que `cfg8` opera a 8 pasos.

El VAE incluido procede de Black Forest Labs FLUX.2 Klein 4B y conserva su licencia Apache 2.0 en `vae/LICENSE`. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La innovacion tecnica destacable es la destilacion de la guia (CFG y pose) en el propio modelo para reducir el numero de evaluaciones por paso, lo que abarata el muestreo a 4-8 pasos frente a los 24 pasos del maestro.

## Capacidades

- Generacion de imagenes de retrato a 192 × 288 pixeles.
- Condicionamiento por atributos faciales mediante un vocabulario definido en `cache/attributes.json`.
- Condicionamiento por silueta o pose mediante mascara en escala de grises con proporcion 2:3 y primer plano en blanco (flag `--pose-mask`).
- Destilacion de guia de clasificador libre (CFG 3.0) y guia de pose (1.5) en una sola evaluacion por paso en los estudiantes podados.
- Muestreo rapido: 4 u 8 pasos en los estudiantes, 24 pasos de Heun en el maestro.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de avatares de bajo coste: los estudiantes `cfg4` y `cfg8` permiten producir retratos en 4-8 pasos, adecuado para pipelines que necesitan muchas imagenes pequenas con presupuesto de computo ajustado.
- Prototipado de personajes con control de atributos: el vocabulario de `cache/attributes.json` permite fijar rasgos faciales y generar variaciones sistematicas para guiones o storyboards.
- Control de silueta en ilustracion: el flag `--pose-mask` con una mascara 2:3 permite imponer la forma del retrato, util para integrar personajes en composiciones con encuadre fijo.
- Investigacion en destilacion de difusion: el par maestro-estudiante sirve para estudiar la perdida de calidad al destilar CFG y guia de pose en una sola evaluacion por paso.
- Generacion de datasets sinteticos de rostros: a 192 × 288 y con atributos controlados, puede alimentar tareas de deteccion o clasificacion facial a pequena escala.
- Pruebas de integracion con diffusers: el repositorio incluye `requirements.txt` y un modulo `qwq_high.sample`, lo que facilita incorporarlo a entornos de experimentacion con PyTorch CUDA en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,2 GB, por lo que en BF16 los pesos caben holgadamente en GPUs de consumo, aunque el VAE de FLUX.2 Klein 4B anade carga adicional no cuantificada en la model card.
- GPU recomendadas: no disponible. El autor solo indica que se requiere PyTorch con CUDA en BF16.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, pero no hay confirmacion del autor.
- Opciones de despliegue: el autor documenta ejecucion via `python -m qwq_high.sample` con `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (retratos condicionados por atributos a baja resolucion con destilacion de guia).

## Limitaciones y advertencias

- Resolucion de salida fija y baja (192 × 288), insuficiente para produccion de imagen de calidad.
- Licencia del modelo principal no disponible: no se puede asumir uso comercial sin consultar al autor.
- El VAE hereda la licencia Apache 2.0 de FLUX.2 Klein 4B, pero esa licencia no cubre necesariamente los pesos del DiT.
- No se documentan sesgos del dataset de entrenamiento; al generar rostros, es esperable que reproduzca sesgos demograficos del corpus, aunque no hay confirmacion.
- Riesgo de alucinacion visual y artefactos propios de la difusion, especialmente a 4 pasos.
- Sin datos de benchmarks, idiomas ni parametros: dificil evaluar calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Requiere seguir el esquema exacto de mascara (grises, 2:3, primer plano blanco) para el condicionamiento por pose.

## Enlaces

- Hugging Face: https://huggingface.co/heyanzhuo/qwq-dit-high
- VAE de origen (FLUX.2 Klein 4B): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
