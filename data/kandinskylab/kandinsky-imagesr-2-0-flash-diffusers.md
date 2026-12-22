# kandinskylab/Kandinsky-ImageSR-2.0-Flash-Diffusers

## Resumen

Kandinsky-ImageSR-2.0-Flash-Diffusers es el paquete para Modular Diffusers del modelo de superresolucion de imagenes Kandinsky ImageSR 2.0 Flash, desarrollado por kandinskylab. Resuelve la mejora y el reescalado de imagenes en un solo paso: puede realzar una imagen a su resolucion original (x1) o aplicar un factor de escala x2 o x4, sintetizando detalle fino cuando es necesario. Se presenta como una alternativa ligera frente a la variante de 4B del mismo proyecto.

El componente principal es un transformer de aproximadamente 2,03 mil millones de parametros que procesa una unica rejilla de latentes mediante ventanas de atencion deslizantes de 31 x 31. El repositorio empaqueta los pesos originales del transformer Flash y del VAE junto con un indice de Modular Diffusers, configuraciones de componentes y un scheduler de flow matching. Los pesos se distribuyen en bf16 y el repositorio ocupa 4,2 GB. La licencia del modelo es MIT, mientras que el VAE proviene de FLUX.1-schnell bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con atencion por ventanas deslizantes de 31 x 31 y scheduler de flow matching |
| Parametros totales | 2.030.654.528 (~2,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bf16 (pesos publicados en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | MIT (modelo); VAE bajo Apache 2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors (integrado en Modular Diffusers) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de ~2,03B de parametros que opera sobre una unica rejilla de latentes y aplica atencion por vecindad con ventanas deslizantes de 31 x 31, lo que permite procesar imagenes de mayor resolucion sin un coste cuadratico en atencion global. El pipeline utiliza un scheduler de flow matching y un VAE procedente de FLUX.1-schnell (Apache 2.0). El repositorio incluye un indice de Modular Diffusers, configuraciones de componentes y el scheduler, lo que facilita su carga con `ModularPipeline`.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La model card menciona una correccion de color por wavelets activada por defecto y un procesador de atencion en PyTorch enmascarado por defecto, con soporte opcional para NATTEN (`na2d`) para acelerar la inferencia en GPUs compatibles. El parametro `creativity` (de 0 a 8, por defecto 4) controla el equilibrio entre preservar detalle y generar textura nueva.

## Capacidades

- Superresolucion de imagenes en un solo paso con factores x1 (mejora a resolucion original), x2 y x4.
- Generacion de detalle fino y textura controlable mediante el nivel de `creativity` (0-8).
- Correccion de color por wavelets activada por defecto (desactivable con `wavelet_correction=False`).
- Pipeline image-to-image compatible con la libreria diffusers mediante `ModularPipeline`.
- Aceleracion opcional con atencion por vecindad NATTEN (`na2d`) en GPUs compatibles.
- Entrada esperada en espacio de color sRGB.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multimodalidad de lenguaje.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo puede aplicar un factor x2 o x4 en un solo paso para recuperar detalle y textura, ajustando `creativity` a niveles bajos (0-2) para preservar la fidelidad de la imagen original.
- Escalado de miniaturas y assets web: permite generar versiones de mayor resolucion de imagenes de catalogo o portadas manteniendo coherencia cromatica gracias a la correccion por wavelets activada por defecto.
- Mejora de imagenes medicas o tecnicas de baja calidad: con `creativity` bajo se prioriza la preservacion de estructuras y patrones finos, util en flujos donde no se desea inventar detalle.
- Preparacion de datasets de entrenamiento: se puede usar para aumentar la resolucion de imagenes de entrenamiento antes de alimentar otros modelos de vision, con control del nivel de sintesis.
- Postprocesado en pipelines de generacion de imagen: integrar el modelo tras un generador de imagenes para reescalar el resultado a x2 o x4 sin un segundo paso de difusion completo.
- Mejora de capturas o renders de baja resolucion en produccion: el procesamiento en un solo paso con atencion por ventanas reduce el coste frente a metodos iterativos, adecuado para lotes grandes.
- Prototipado rapido en espacios de Hugging Face: existe una demo publica (Kandinsky-ImageSR-2.0-Demo) para probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~2,03B de parametros en bf16 (aproximadamente 4 GB de pesos) mas el VAE y las activaciones, se estima un consumo en torno a 6-10 GB, aunque el dato no esta confirmado en la documentacion.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona GPUs compatibles con NATTEN para acelerar la inferencia.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-12 GB o mas de VRAM, pero no confirmado por el autor.
- Opciones de despliegue: diffusers con `ModularPipeline` (carga con `load_components(dtype=torch.bfloat16)` y `pipe.to("cuda")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-Diffusers | ~2,03B | No aplica | Superresolucion x1/x2/x4 en un paso | MIT (VAE Apache 2.0) | Hugging Face (diffusers) |
| Kandinsky-ImageSR-2.0-Diffusers (4B) | ~4B (segun nombre) | No aplica | Superresolucion de mayor capacidad | No disponible en la informacion | Hugging Face |
| Kandinsky-ImageSR-2.0-Flash (original) | ~2,03B | No aplica | Version original del modelo Flash | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros modelos de superresolucion.

## Limitaciones y advertencias

- El modelo puede sintetizar detalles inexistentes; la model card recomienda revisar texto pequeno y patrones finos en el resultado.
- El nivel de `creativity` alto aumenta la generacion de textura, lo que puede alejar el resultado de la imagen original.
- Requiere entradas en sRGB; otras codificaciones de color pueden producir resultados incorrectos.
- La licencia MIT del modelo no cubre el VAE, que proviene de FLUX.1-schnell bajo Apache 2.0 y debe cumplir esa licencia.
- No se documentan sesgos conocidos ni limitaciones de idioma (el modelo no procesa texto).
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita evaluar sesgos o cobertura de dominios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.
- El uso de NATTEN es opcional y requiere una build compatible; sin ella se usa atencion PyTorch enmascarada, potencialmente mas lenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-Diffusers
- Modelo base (Flash original): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante 4B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Diffusers
- Demo: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
- NATTEN (instalacion): https://natten.org/install/
