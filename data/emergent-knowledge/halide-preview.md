# Emergent-Knowledge/halide-preview

## Resumen

Halide Preview es un modelo experimental de texto a imagen desarrollado por Emergent-Knowledge, presentado como el primer checkpoint publico de investigacion de la familia Halide. Se trata de un modelo de flow-matching entrenado desde cero a resolucion 768×768 con solo 194 millones de parametros, cuyo objetivo es explorar si la separacion entre planificacion semantica global y sintesis espacial local puede producir escenas coherentes y detalladas con una fraccion del coste parametrico de los grandes diffusion transformers.

La arquitectura divide el trabajo en dos componentes: un "thinker" de tipo Perceiver que actua como planificador global sobre una rejilla espacial de 24×24, y un "renderer" basado en ConvNeXt V2 que realiza el denoising local en el espacio latente. El modelo usa el VAE congelado sd-vae-ft-mse y se condiciona con texto en ingles a traves de DistillT5 con proyeccion aprendida a 512 dimensiones.

Es relevante ahora porque ofrece un checkpoint autocontenido, inspeccionable y con licencia Apache 2.0, entrenado hasta el paso 291.000 (unos 4,66 millones de pares imagen-caption). No pretende competir con modelos frontier de miles de millones de parametros, sino servir como banco de pruebas abierto para arquitecturas alternativas a los diffusion transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching con thinker Perceiver (planificador global) y renderer ConvNeXt V2 SpatialMod U-Net |
| Parametros totales | 194.328.196 (192.230.532 generador + 2.097.664 adaptador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento de texto, no contexto conversacional) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (EMA con decay 0.9995); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo separa la composicion de alto nivel del denoising a nivel de pixel. El thinker es un transformer estilo Perceiver que opera sobre una rejilla de plan espacial de 24×24 y 16 tokens globales (p_dim = 256, dim = 640), con 4 bloques Perceiver: 3 de prelude, un nucleo recurrente de 3 bloques repetido 4 veces y 2 bloques de coda. Incorpora RoPE 2D, QK-RMSNorm y una rama ConvRead multirresolucion. El renderer es un U-Net puro de ConvNeXt V2 con GRN (widths = [288, 832, 1664], depths = [4, 6, 2], expansion 3, steering de bajo rango [128, 256, 256]), un upsampler guiado PlanUp y una inyeccion de coordenadas CoordIn.

La sintesis a 768×768 se realiza en el espacio latente del VAE congelado stabilityai/sd-vae-ft-mse (rejilla latente 96×96×4, escala 0.18215). El condicionamiento de texto usa DistillT5 congelado con tokenizador t5-base, proyectado a contexto de 512 dimensiones mediante un adaptador ctx_proj aprendido. El entrenamiento emplea rectified flow-matching (t = 0 ruido a t = 1 datos, prediccion de velocidad) y se detuvo en el paso 291.000, con 4.656.000 muestras vistas y una perdida EMA de 0.679. Todo el modelado esta en PyTorch plano (halide_modeling.py) sin extensiones CUDA personalizadas.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales en ingles a resolucion 768×768.
- Composicion de escenas con planificacion semantica global gracias al thinker Perceiver.
- Sintesis detallada de paisajes, texturas y estructuras mediante el renderer ConvNeXt V2.
- Generacion con classifier-free guidance (CFG 4.0 en los ejemplos publicados) y 50 pasos Euler.
- Control de resolucion mediante resolution shift (2.5 en los ejemplos).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Generacion de arte conceptual de paisajes: el modelo esta claramente orientado a escenas naturales y arquitectonicas, como demuestran las muestras de los Alpes, Islandia o Provenza, utiles para moodboards y prototipado visual.
- Investigacion en arquitecturas de difusion: al ser un checkpoint inspeccionable con separacion thinker/renderer, sirve para estudiar si la planificacion global desacoplada mejora la coherencia frente a diffusion transformers.
- Pruebas de concepto en pipelines de imagen: su tamano reducido (repo de 0.8 GB) permite integrarlo en entornos de experimentacion con recursos limitados.
- Generacion de fondos e ilustraciones para prototipos de producto, dado el soporte de prompts descriptivos detallados en ingles.
- Educacion y divulgacion: el codigo en PyTorch plano sin extensiones CUDA facilita explicar el funcionamiento interno de un modelo de flow-matching.
- Benchmarking de investigacion: como linea base ligera para comparar tecnicas de flow-matching, Perceiver y ConvNeXt en tareas de texto a imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 194M parametros en precision completa el modelo es muy ligero (del orden de menos de 1 GB solo en pesos), mas el VAE y el codificador de texto congelados.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna deberia poder ejecutarlo.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros, aunque no se confirma oficialmente.
- Opciones de despliegue: el autor solo indica PyTorch (halide_modeling.py); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halide Preview | 194M | 768×768 | Ingles (DistillT5) | Apache 2.0 | Hugging Face |
| Modelos frontier de texto a imagen | Miles de millones | Variable | Multilingue | Variable | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo con alternativas concretas en la informacion proporcionada; el propio autor indica que el modelo no busca competir con modelos frontier de miles de millones de parametros.

## Limitaciones y advertencias

- Checkpoint experimental y temprano: entrenado solo hasta el paso 291.000, con calidad inferior a modelos frontier segun el propio autor.
- Solo soporta ingles; los prompts en otros idiomas no estan contemplados.
- Riesgo de alucinacion visual y de composiciones incoherentes en prompts complejos o fuera del dominio de paisajes.
- Posibles sesgos derivados de los datos de entrenamiento, no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de pesos congelados de terceros (sd-vae-ft-mse, DistillT5, t5-base) cuyas condiciones deben verificarse por separado.
- No se documentan cuantizaciones ni optimizaciones de despliegue para produccion.
- Requiere implementacion propia en PyTorch; no hay integracion con frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/halide-preview
- Paper FCDM citado: arXiv:2603.09408
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Codificador de texto: https://huggingface.co/LifuWang/DistillT5
- Tokenizador: https://huggingface.co/google-t5/t5-base
