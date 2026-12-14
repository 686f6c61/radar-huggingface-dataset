# GaussianDiT/GaussianDiT-B

## Resumen

GaussianDiT-B es un modelo generativo de escenas 3D interiores que produce nubes de Gaussianas 3D completas a partir de ruido, sin necesidad de imágenes o nubes de puntos de entrada. Lo desarrolla el equipo GaussianDiT (Runyi Yang, Mengjiao Ma, Letian Shi y colaboradores, con afiliaciones que incluyen ETH Zúrich y la Universidad de Surrey según los autores del paper) y se presenta en el artículo *GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion* (arXiv:2612.02454, 2026).

El modelo es un transformer de flow matching de 314 millones de parámetros (anchura 1024, profundidad 16) que opera sobre el espacio latente de un VAE específico, GaussianVAE. Cada bloque de 64 cm de la escena se representa con un token compuesto por 8 celdas × 512 dimensiones latentes más 8 flags de presencia. El mismo transformer sirve tanto para generación incondicional como para completado de escenas, manteniendo fijos los tokens conocidos durante el muestreo.

Su relevancia radica en la velocidad: genera una escena interior completa en aproximadamente dos segundos en una sola GPU, y su variante B supera a GaussianGPT en métricas de completado de escenas con un margen amplio (FID 154,0 frente a 182,2; CD ×10³ 163 frente a 5737). Es la variante pequeña de la familia, junto a GaussianDiT-L.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (difusión en espacio latente espacial), anchura 1024, profundidad 16 |
| Parámetros totales | 314.093.576 (~314 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre rejillas de hasta 4096 tokens empaquetados durante entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica (modelo generativo 3D, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, `model.safetensors`); salida en PLY estándar de 3DGS |

## Arquitectura y entrenamiento

GaussianDiT-B es un transformer de flow matching que modela la distribución del latente espacial de GaussianVAE. La escena se discretiza en bloques de 64 cm; cada bloque se codifica como un token de 8 celdas × 512 dimensiones latentes más 8 flags de presencia, lo que permite una representación compacta y regular de la geometría y apariencia. El modelo genera la rejilla latente y GaussianVAE la decodifica a Gaussianas 3D. La misma arquitectura soporta generación incondicional y completado de escenas: en el segundo caso, los tokens conocidos se mantienen fijos mientras se muestrea el resto.

El entrenamiento consistió en 220K actualizaciones con 8 GPUs × 20.480 tokens por actualización, empaquetados a partir de recortes de escena de hasta 4096 tokens. Se usó AdamW con learning rate 2e-4, betas (0,9, 0,95), sin weight decay, warmup de 2K actualizaciones seguido de schedule constante y EMA de 0,9999. Los datos son los latentes de las 6.367 escenas de entrenamiento del split full_A, codificados con el GaussianVAE congelado. Las máscaras de contexto fueron: 25 % de escenas con una mitad conocida (dividida por un plano vertical), 15 % con todo lo exterior a una caja xy conocido, y el resto incondicionales. Los pesos publicados son los EMA en la actualización 220K.

## Capacidades

- Generación incondicional de escenas 3D interiores completas como Gaussianas 3D.
- Completado de escenas: reconstruye la parte desconocida a partir de una mitad o de una región exterior conocida.
- Generación condicionada por el tamaño de la habitación (por ejemplo, 6,4 m × 4,8 m × 2,88 m) mediante el parámetro `size`.
- Salida en formato PLY estándar de 3DGS (color de grado 0), en metros y con eje z hacia arriba.
- Control de semilla para reproducibilidad (`seed`).
- No soporta tool calling, agentes, texto, visión ni audio: es un modelo puramente generativo 3D.
- No tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Previsualización rápida de interiores para arquitectura y diseño: generar una habitación completa en ~2 s permite iterar sobre distribuciones de mobiliario y geometría antes de un modelado detallado.
- Poblar escenarios de simulación y robótica: producir escenas interiores variadas en formato 3DGS para entrenar o evaluar agentes en entornos sintéticos con geometría plausible.
- Completado de escaneos parciales: dado un escaneo con una mitad o una región conocida, el modelo rellena la parte faltante, útil para reconstrucción asistida en captura 3D.
- Generación de datos sintéticos para investigación en 3D: aumentar un dataset de escenas interiores con muestras nuevas y diversas para tareas de detección, segmentación o navegación.
- Prototipado en motores de renderizado de Gaussianas: exportar PLY de 3DGS directamente a visores y pipelines de render en tiempo real para validar shaders o técnicas de compresión.
- Docencia y demostraciones de difusión 3D: el modelo cabe en una GPU y genera en segundos, lo que facilita demostraciones interactivas de flow matching aplicado a escenas.
- Baseline reproducible: al ser MIT y de tamaño moderado, sirve como referencia para comparar nuevos métodos de generación de escenas 3DGS.

## Benchmarks y rendimiento

Resultados sobre 64 recortes de test, según el protocolo del paper (`scripts/eval_generation.py`). FID y KID usan Inception-v3 de torchvision, por lo que solo son comparables dentro de este protocolo.

Generación incondicional:

| Modelo | FID ↓ | KID ×10³ ↓ | COV-CD % ↑ | MMD-CD ×10³ ↓ |
|---|---|---|---|---|
| GaussianGPT | 188,3 | **91,9** | 40,6 | 1926 |
| **GaussianDiT-B** | **187,9** | 99,4 | **64,1** | **1104** |

Completado de escenas (una mitad conocida):

| Modelo | FID ↓ | KID ×10³ ↓ | PSNR ↑ | SSIM ↑ | LPIPS ↓ | CD ×10³ ↓ |
|---|---|---|---|---|---|---|
| GaussianGPT | 182,2 | 94,0 | 11,97 | 0,396 | 0,654 | 5737 |
| **GaussianDiT-B** | **154,0** | **64,7** | **14,87** | **0,540** | **0,579** | **163** |

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan aproximadamente 1,26 GB (314 M × 4 bytes); el repo completo pesa 1,3 GB. Con activaciones y el VAE adicional, se estima un uso de VRAM de varios GB, aunque no se publica una cifra oficial.
- GPU recomendadas: una sola GPU es suficiente según el autor ("about two seconds on one GPU"); se espera que funcione en GPUs de datacenter (A100, H100) y en consumer de gama alta (RTX 4090, RTX 3090). No se especifican modelos mínimos.
- Cabe en GPU consumer: sí, por el tamaño de los pesos; no se detalla el mínimo exacto.
- Opciones de despliegue: el paquete propio `gaussiandit` con `GaussianDiTPipeline`, más el checkout de Chorus en el commit `ba0cee2c` (ver `INSTALL.md` del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~2 s por escena en una GPU según la model card; no se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / representación | FID (incond.) | FID (completado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GaussianDiT-B | 314 M | Rejilla latente de bloques de 64 cm | 187,9 | 154,0 | MIT | Hugging Face |
| GaussianDiT-L | no disponible | no disponible | no disponible | no disponible | MIT (según repo) | Hugging Face |
| GaussianGPT | no disponible | no disponible | 188,3 | 182,2 | no disponible | no disponible |

GaussianGPT es el único baseline con resultados publicados en la model card. No se dispone de datos de otros generadores de escenas 3DGS comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con escenas interiores del split full_A (6.367 escenas); no se garantiza generalización a exteriores u otras distribuciones.
- Dependencia del VAE: requiere GaussianVAE para decodificar latentes; no se puede usar de forma autónoma sin ese componente.
- Dependencia de software: necesita el checkout de Chorus en un commit concreto, lo que añade fragilidad en la instalación y reproducibilidad.
- Métricas no comparables fuera del protocolo: FID y KID usan Inception-v3 de torchvision y solo son válidos dentro del protocolo del paper.
- Riesgo de alucinación geométrica: en completado de escenas, la parte generada puede ser plausible pero no fiel a la realidad; no debe usarse como reconstrucción métrica sin validación.
- Sesgos: no se documentan sesgos, pero al entrenar con un dataset concreto de interiores puede reproducir sesgos de estilo, distribución de mobiliario y tipología de habitaciones de ese dataset.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de GaussianVAE y de Chorus, que son dependencias separadas.
- Sin soporte de texto ni idiomas: no es un modelo multimodal de lenguaje; no admite prompts textuales.
- Advertencia de producción: la latencia de ~2 s es una cifra del autor y puede variar según GPU y lote; no se publican pruebas de estrés ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GaussianDiT/GaussianDiT-B
- Variante grande: https://huggingface.co/GaussianDiT/GaussianDiT-L
- VAE: https://huggingface.co/GaussianDiT/GaussianVAE
- Página del proyecto: https://gaussiandit.github.io/
- Paper: https://arxiv.org/abs/2612.02454
- Código: https://github.com/RunyiYang/GaussianDiT
- Vídeo: https://www.youtube.com/watch?v=bdCAz1tl5cI
