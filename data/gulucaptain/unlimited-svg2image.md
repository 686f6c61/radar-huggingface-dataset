# gulucaptain/Unlimited-SVG2Image

## Resumen

Unlimited-SVG2Image (denominado en su model card como Unlimited-SVG2Real) es un adaptador LoRA de rango 64 sobre el transformer de FLUX.2-klein-base-4B, desarrollado por el usuario gulucaptain, que convierte un dibujo vectorial SVG en una fotografia realista manteniendo la composicion original. El modelo utiliza las rutas visibles del SVG para guiar el layout, el color y la oclusion de los objetos, y admite opcionalmente una descripcion textual de la escena (caption) para orientar materiales e iluminacion.

El repositorio incluye dos checkpoints: B512, entrenado para salidas de unos 512x512 pixeles, y B1024, que continua el entrenamiento de B512 a tamanos mixtos de 512 y 1024 pixeles. Ambos incorporan un codificador de rutas visibles y cuatro embeddings de abstraccion que representan distintos niveles de simplificacion del trazado (desde el trazado original hasta siluetas suavizadas con presupuesto de ocho colores).

Es relevante porque propone un puente practico entre el diseno vectorial y la generacion fotorrealista: en lugar de depender de un prompt de texto, el modelo respeta la geometria y la paleta del SVG de entrada, lo que resulta util en flujos de diseno, storyboarding y prototipado visual donde la composicion ya esta definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre transformer de FLUX.2-klein-base-4B, con flow matching |
| Parametros totales | No disponible (el adaptador se distribuye como checkpoint de 1,18 GB en B512 y 1,58 GB en B1024, incluyendo estado del optimizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la inferencia de referencia usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (.pt) |
| Pipeline | image-to-image |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Tamano del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador de tipo LoRA de rango 64 acoplado al transformer de FLUX.2-klein-base-4B, un modelo de difusion basado en flow matching. Ademas del LoRA, el adaptador anade un codificador de rutas visibles (visible-path encoder) que procesa la geometria del SVG y cuatro embeddings de abstraccion entrenados, correspondientes a los niveles `original-trace`, `pruned-trace` (rutas pequenas eliminadas, presupuesto de 64 colores), `merged-regions` (regiones adyacentes fusionadas y retrazadas, presupuesto de 16 colores) y `sparse-silhouettes` (siluetas suavizadas, presupuesto de 8 colores). La condicion de entrada combina una rasterizacion del SVG con un buffer geometrico que codifica las rutas, y opcionalmente una instruccion textual con caption de escena.

El entrenamiento se organiza en dos fases: el checkpoint B512 (paso 3000) genera imagenes de aproximadamente 512x512 pixeles mediante buckets de relacion de aspecto, y el checkpoint B1024 (paso 5000) continua el entrenamiento a tamanos mixtos de 512 y 1024 pixeles. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La inferencia de referencia utiliza 28 pasos de muestreo y una escala de classifier-free guidance de 4.

## Capacidades

- Conversion de SVG a imagen fotorrealista preservando composicion, layout, color y oclusion.
- Condicionamiento opcional mediante caption de escena para guiar materiales e iluminacion.
- Cuatro niveles de abstraccion del trazado seleccionables mediante el parametro `--level`, adaptados a distintos estilos de dibujo.
- Generacion en dos resoluciones: aproximadamente 512x512 (B512) y aproximadamente 1024x1024 (B1024), con buckets de relacion de aspecto.
- Control de reproducibilidad mediante semilla (`--seed`).
- Inferencia en precision bfloat16 sobre GPU NVIDIA.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Prototipado de diseno grafico: convertir bocetos vectoriales en imagenes fotorrealistas para presentar conceptos a clientes sin pasar por un pipeline de render 3D, aprovechando que el modelo respeta la geometria del SVG.
- Storyboarding y previsualizacion cinematografica: generar fotogramas realistas a partir de layouts vectoriales de escena, usando el caption para fijar hora del dia, iluminacion y materiales.
- Generacion de assets para videojuegos: producir variaciones fotorrealistas de ilustraciones vectoriales manteniendo la composicion original, con el nivel `sparse-silhouettes` para siluetas simplificadas.
- Enriquecimiento de catalogos de ilustracion: transformar un SVG plano en una imagen de catalogo realista para e-commerce o editorial, controlando la paleta mediante el presupuesto de colores del nivel de abstraccion.
- Creacion de fondos y escenas para presentaciones: partir de un diagrama vectorial de composicion y obtener una imagen fotografica coherente con el layout, con caption opcional para el estilo.
- Flujos de diseno asistido por IA: integrar el modelo en una herramienta donde el usuario dibuja en vectorial y obtiene una previsualizacion fotografica iterativa, ajustando semilla y caption entre iteraciones.
- Educacion y visualizacion: convertir esquemas vectoriales (por ejemplo, una cabana, un faro o un paisaje) en imagenes realistas para material didactico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte de bfloat16; la documentacion indica explicitamente Linux con GPU NVIDIA compatible con BF16.
- El adaptador pesa 1,18 GB (B512) y 1,58 GB (B1024) incluyendo estado del optimizador; a ello se suman los componentes del pipeline FLUX.2 (transformer base, text encoder, tokenizer, scheduler y VAE), por lo que la VRAM total depende del modelo base de 4B y de la resolucion de salida.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU NVIDIA con BF16, lo que en la practica apunta a gamas profesionales o consumer recientes con soporte BF16.
- Opciones de despliegue: inferencia via CLI (`python -m svg2real.infer`) o script Python con el modulo `svg2real`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; la configuracion de referencia usa 28 pasos de muestreo y CFG 4.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG2Image (B512/B1024) | Adaptador LoRA sobre FLUX.2-klein-base-4B | No disponible (base de 4B) | No disponible | Apache 2.0 | Hugging Face y GitHub |
| FLUX.2-klein-base-4B | Modelo base de difusion | 4B | No disponible | No disponible en la informacion | Hugging Face (black-forest-labs) |
| Alternativas de SVG a imagen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que la inferencia de referencia requiere Linux y GPU NVIDIA con BF16; no se documenta soporte para CPU ni otras plataformas.
- El CLI genera por defecto a aproximadamente 512x512; para 1024x1024 es necesario usar el checkpoint B1024 y un bucket de tamano 1024 mediante script Python.
- El modelo depende de los componentes del pipeline FLUX.2 (text encoder, VAE, scheduler, transformer base), que deben descargarse por separado y cachearse antes de la inferencia.
- Los checkpoints distribuidos incluyen estado del optimizador, lo que incrementa el tamano de descarga respecto al peso efectivo del adaptador.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FLUX.2-klein-base-4B tiene su propia licencia que debe verificarse antes de uso en produccion.
- El modelo esta especializado en SVG a imagen; no es un modelo de proposito general y no se documentan capacidades de texto, codigo o razonamiento.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un proyecto reciente con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/Unlimited-SVG2Image
- GitHub e codigo de inferencia: https://github.com/gulucaptain/Unlimited-SVG2Real
- Informe tecnico (PDF): https://github.com/gulucaptain/Unlimited-SVG2Real/blob/main/assets/Unlimited-SVG2Real.pdf
- Checkpoint B512: https://huggingface.co/gulucaptain/Unlimited-SVG2Real/resolve/main/B512/ckpt_003000.pt
- Checkpoint B1024: https://huggingface.co/gulucaptain/Unlimited-SVG2Real/resolve/main/B1024/ckpt_005000.pt
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
