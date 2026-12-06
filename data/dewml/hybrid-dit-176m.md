# dewml/hybrid-dit-176m

## Resumen

hybrid-dit-176m es un modelo de difusion latente texto-a-imagen de 176 millones de parametros desarrollado por dewml. Genera imagenes de 256x256 pixeles a partir de descripciones en lenguaje natural, empleando una arquitectura hibrida poco habitual que combina bloques de espacio de estados (S5) con bloques de atencion en una proporcion de 3:1, en lugar de un transformer puro. El modelo se entrena y ejecuta con Dew, un framework propio del autor escrito en JAX y Flax, lo que lo vincula al ecosistema JAX mas que a PyTorch.

El modelo resuelve la tarea clasica de sintesis de imagenes condicionada por texto, pero su interes tecnico esta en la eleccion arquitectonica: los bloques S5 ofrecen coste lineal en la longitud de secuencia frente al coste cuadratico de la atencion, lo que resulta relevante para escalar a resoluciones mayores. Usa un codificador de texto CLIP ViT-L/14 congelado y el VAE de Stable Diffusion (ft-mse) tambien congelado, de modo que solo el denoiser de 176M se entrena.

Es un modelo pequeno y experimental, con 72 descargas y sin resultados de benchmarks publicados. Su relevancia es mas academica que practica: sirve como referencia reproducible de una diffusion transformer hibrida en JAX a 256x256, con licencia MIT y pesos publicados en un directorio de ejecucion de Dew.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `hybrid_dit`: 16 bloques de ancho 768, 12 cabezas, patch size 2; bloques S5 (espacio de estados) y de atencion en proporcion 3:1, orden de escaneo zigzag, fusion espacial 2D |
| Parametros totales | 175.640.848 (solo el denoiser; el codificador de texto y el VAE son separados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por CLIP ViT-L/14, limite de 77 tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador CLIP ViT-L/14 esta entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint del directorio de ejecucion de Dew, libreria `dewml`; no se publican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El denoiser es un `hybrid_dit` de 16 bloques con ancho 768 y 12 cabezas de atencion, con patch size 2 sobre los latentes de 32x32x4. La innovacion central es la mezcla de bloques: tres bloques de espacio de estados S5 por cada bloque de atencion, con un orden de escaneo en zigzag sobre la rejilla espacial y una etapa de fusion espacial 2D. Los bloques S5 modelan dependencias de largo alcance con coste lineal, mientras que los bloques de atencion aportan la capacidad de mezcla global densa. La difusion usa parametrizacion EDM, con muestreo mediante DPM-Solver multistep y classifier-free guidance.

El condicionamiento textual lo aporta un CLIP ViT-L/14 congelado (`openai/clip-vit-large-patch14`) y la decodificacion a pixeles un VAE de Stable Diffusion congelado (`pcuenq/sd-vae-ft-mse-flax`). El entrenamiento cubre 1.350.000 pasos con batch size 128 sobre el conjunto `laion12m_coco`, compuesto por LAION-Aesthetics 12M filtrado con aesthetic score mayor o igual a 6 y MS-COCO 2017. Los pesos publicados son la media movil exponencial de los pesos de entrenamiento con decaimiento 0,999. No se documenta RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de difusion de este tamano.

## Capacidades

- Generacion de imagenes a partir de texto en resolucion fija de 256x256 pixeles, con latentes de 32x32x4.
- Condicionamiento por prompts en lenguaje natural mediante CLIP ViT-L/14; el prompt efectivo queda limitado por la ventana de 77 tokens del codificador CLIP.
- Muestreo configurable: numero de pasos (por ejemplo 20) y escala de classifier-free guidance (por ejemplo 5,0) mediante `CFG`.
- Salida en coma flotante en el rango [-1, 1] con forma [prompts, 256, 256, 3], convertible a 8 bits con `dew.artifacts.uint8_pixels`.
- Ejecucion en JAX/Flax, con soporte de aceleracion CUDA 13 mediante el extra `[cuda13]` de Dew.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es exclusivamente texto-a-imagen.

## Casos de uso

- Prototipado de pipelines de difusion en JAX: el modelo sirve como referencia funcional de un denoiser hibrido S5/atencion dentro de Dew, util para validar infraestructura de entrenamiento y muestreo antes de escalar a modelos mayores.
- Investigacion sobre arquitecturas hibridas: permite comparar empiricamente el coste y la calidad de una mezcla 3:1 de bloques S5 y atencion frente a un transformer de difusion de tamano equivalente, con pesos reproducibles y licencia permisiva.
- Generacion de miniaturas y bocetos a 256x256: adecuado para maquetas rapidas de interfaz o ilustracion de baja resolucion donde no se requiere detalle fino.
- Aumento de datos sinteticos: con licencia MIT y sin restricciones de uso comercial, puede generar imagenes de relleno para conjuntos de entrenamiento de clasificadores o detectores a baja resolucion.
- Docencia y demostraciones: su tamano de 176M y su API compacta (`TextToImage.from_pretrained`, muestreo con DPM-Solver) lo hacen manejable para explicar difusion latente, EDM y classifier-free guidance en un curso.
- Pruebas de integracion en produccion de infraestructura JAX: validar el despliegue de checkpoints en formato de directorio de ejecucion de Dew, la carga de codificador de texto y VAE congelados y la conversion de salidas a pixeles de 8 bits.
- Experimentos de destilacion o reduccion de pasos: al ser un modelo pequeno y abierto, sirve de base para probar tecnicas de muestreo acelerado sin coste elevado de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye FID, CLIP score, Inception Score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 9,9 GB e incluye pesos del denoiser, del codificador de texto CLIP ViT-L/14 y del VAE; el denoiser de 176M en precision de entrenamiento (probablemente float32) ronda los 0,7 GB, a lo que hay que sumar el codificador CLIP (unos 0,9 GB en float32) y el VAE.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores, dado el reducido numero de parametros del denoiser; sin confirmacion del autor.
- Opciones de despliegue: exclusivamente mediante la libreria Dew instalada desde GitHub en el commit probado (`e51ace7452e0956aa15e95bec33e7011d6327690`), con el extra `[cuda13]` en NVIDIA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. La model card solo indica el uso de 20 pasos con DPM-Solver multistep como configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros (denoiser) | Resolucion | Contexto de texto | Licencia | Framework |
|---|---|---|---|---|---|
| hybrid-dit-176m (dewml) | 176M | 256x256 | CLIP ViT-L/14, 77 tokens | MIT | JAX/Flax (Dew) |
| Stable Diffusion 1.5 | 860M (UNet) | 512x512 | CLIP ViT-L/14, 77 tokens | CreativeML OpenRAIL-M | PyTorch (Diffusers) |
| PixArt-alpha | 610M (DiT) | 512x512 | T5-XXL, 120 tokens | OpenRAIL++-M | PyTorch (Diffusers) |
| Kandinsky 2.1 | 1.000M aprox. (UNet) | 512x512 | CLIP + mCLIP | Apache 2.0 | PyTorch (Diffusers) |

La comparativa se limita a parametros, resolucion, condicionamiento y licencia, porque no hay resultados de benchmarks publicados para hybrid-dit-176m que permitan contrastar calidad. Frente a SD 1.5 o PixArt-alpha, el modelo de dewml es entre tres y cinco veces mas pequeno y genera a la mitad de resolucion, pero ofrece licencia MIT pura (mas permisiva que las variantes OpenRAIL) y una arquitectura hibrida orientada a coste lineal, ademas de ejecutarse en JAX en lugar de PyTorch.

## Limitaciones y advertencias

- Resolucion fija de 256x256; no admite generacion a mayor resolucion sin reentrenamiento o ajuste.
- Entrenado con imagenes web y sus textos alternativos (alt text), por lo que hereda los sesgos de ese corpus en genero, etnia, cultura y representacion.
- Tiende a reproducir bandas blancas o negras propias de imagenes con letterboxing, segun reconoce el autor.
- Riesgo de alucinacion visual: puede generar objetos, texturas o composiciones incoherentes con el prompt, especialmente con descripciones complejas o composiciones con multiples objetos.
- El condicionamiento depende de CLIP ViT-L/14, entrenado principalmente en ingles; el rendimiento con prompts en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- No hay informacion sobre cuantizacion ni formatos alternativos de pesos, lo que limita su uso fuera del ecosistema Dew/JAX.
- El checkpoint no incluye estado del optimizador: sirve para muestrear, no para reanudar el entrenamiento.
- La instalacion exige un commit concreto de Dew desde GitHub, con riesgo de incompatibilidades si la libreria evoluciona.
- Aunque la licencia MIT permite uso comercial, la procedencia de los datos de entrenamiento (LAION y MS-COCO) puede plantear dudas sobre derechos de las imagenes originales; conviene revisar las condiciones de esos conjuntos antes de un despliegue comercial.
- Sin benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas establecidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dewml/hybrid-dit-176m
- Repositorio de Dew (framework de entrenamiento y muestreo): https://github.com/AshishKumar4/dew
- Codificador de texto CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- VAE de Stable Diffusion en Flax: https://huggingface.co/pcuenq/sd-vae-ft-mse-flax
- Paper de S5 (espacios de estados estructurados): no disponible en la informacion proporcionada
- Paper de EDM (Elucidating the Design Space of Diffusion-Based Generative Models): no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible
