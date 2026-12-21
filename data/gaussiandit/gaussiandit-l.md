# GaussianDiT/GaussianDiT-L

## Resumen

GaussianDiT-L es un modelo de difusión basado en flow matching para la generación de escenas 3D completas representadas como gaussianas 3D (3D Gaussian Splatting). Lo desarrolla el equipo GaussianDiT, vinculado al artículo *GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion* (arXiv:2612.02454, 2026). El modelo genera la rejilla latente que posteriormente decodifica el VAE asociado, GaussianVAE, en gaussianas 3D; cada token representa un bloque de 64 cm compuesto por 8 celdas de 512 dimensiones latentes más 8 indicadores de presencia.

Arquitectónicamente es un Transformer de flow matching con anchura 1280 y profundidad 20, con 606 millones de parámetros en precisión float32. Su principal atractivo es la velocidad: genera una escena interior completa en aproximadamente dos segundos en una sola GPU. Además de generación incondicional, soporta completado de escenas manteniendo fijos los tokens conocidos durante el muestreo.

Es relevante porque aborda la generación de escenas 3D a nivel de escena completa (no de objetos aislados) mediante difusión en espacio latente, una línea de trabajo emergente que combina flow matching con representaciones de gaussianas 3D. No obstante, conviene señalar que el modelo principal del artículo es GaussianDiT-B (314M parámetros), que obtiene mejores métricas KID y de completado que esta variante L.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (anchura 1280, profundidad 20) sobre espacio latente de GaussianVAE |
| Parametros totales | 606.012.424 (606M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre rejillas latentes de escena, no sobre texto) |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (modelo de generacion 3D, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, EMA en el update 200K) |

## Arquitectura y entrenamiento

GaussianDiT-L es un Transformer de flow matching que opera sobre una rejilla latente espacial producida por GaussianVAE. Cada token de la rejilla corresponde a un bloque de 64 cm y contiene 8 celdas × 512 dimensiones latentes más 8 flags de presencia. El modelo genera esta rejilla latente y GaussianVAE la decodifica a gaussianas 3D. El mismo modelo sirve para generación incondicional y para completado de escenas: en este último caso, los tokens conocidos se mantienen fijos mientras se muestrean los desconocidos.

El entrenamiento consistió en 200.000 actualizaciones con 4 GPU × 2 pasos de acumulación × 20.480 tokens por actualización, empaquetados a partir de recortes de escena de hasta 4.096 tokens. Se usó AdamW con learning rate 2e-4, betas (0.9, 0.95), sin weight decay, warmup de 2.000 actualizaciones seguido de schedule constante y EMA de 0.9999. Las máscaras de contexto fueron: 25 % de escenas con una mitad conocida (dividida por un plano vertical), 15 % con todo lo exterior a una caja xy conocido, y el resto incondicional. Los datos son los latentes de las 6.367 escenas de entrenamiento del split full_A, codificados con el GaussianVAE congelado.

## Capacidades

- Generación incondicional de escenas interiores completas como gaussianas 3D, con un tiempo de muestreo de aproximadamente dos segundos en una GPU.
- Completado de escenas: mantiene fijos los tokens conocidos (por ejemplo, la mitad de la escena o todo lo exterior a una caja) y muestrea el resto.
- Salida en formato PLY estándar de 3D Gaussian Splatting (color de grado 0), en metros y con eje z hacia arriba.
- Control de tamaño de escena mediante el parámetro `size` (por ejemplo, 6,4 m × 4,8 m × 2,88 m) y de semilla para reproducibilidad.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de soporte multilingüe ni de modo de razonamiento (etiquetas think).

## Casos de uso

- Generación rápida de escenas interiores sintéticas para entrenamiento de modelos de percepción 3D: el modelo produce escenas completas en unos dos segundos, lo que permite generar grandes volúmenes de datos sintéticos etiquetados como gaussianas 3D para aumentar datasets de robótica o visión por computador.
- Completado de escenas parciales en pipelines de escaneado: dado un escaneo incompleto de una habitación, el modelo rellena las zonas no observadas manteniendo fijos los tokens conocidos, útil para reconstrucción de interiores con oclusiones.
- Prototipado de herramientas de diseño de interiores: el modelo genera una habitación con dimensiones controladas (por ejemplo, 6,4 × 4,8 × 2,88 m) que puede exportarse a PLY e importarse en visores de 3DGS para iterar sobre distribuciones de mobiliario.
- Generación de entornos para simulación y robótica: las escenas en formato 3DGS pueden renderizarse en tiempo real y usarse como fondos o entornos de simulación para políticas de navegación, aprovechando el bajo coste de generación por escena.
- Investigación en generación 3D generativa: sirve como línea base reproducible (pesos EMA, configuración y scripts de evaluación publicados) para comparar métodos de difusión latente sobre gaussianas 3D con las métricas FID, KID, COV y MMD del protocolo del artículo.
- Aumento de datos para visión artificial en interiores: combinando generación incondicional y completado se pueden crear variantes de escenas con distintas configuraciones espaciales para entrenar detectores o segmentadores en dominios con poca disponibilidad de datos reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 64 recortes de test:

Generación incondicional:

| Modelo | Parametros | FID ↓ | KID ×10³ ↓ |
|---|---|---|---|
| GaussianDiT-B | 314M | 187,9 | **99,4** |
| GaussianDiT-L | 606M | **182,6** | 100,9 |

Completado de escenas (con una mitad conocida):

| Modelo | FID ↓ | KID ×10³ ↓ | PSNR ↑ |
|---|---|---|---|
| GaussianDiT-B | **154,0** | **64,7** | **14,87** |
| GaussianDiT-L | 154,8 | 66,1 | 14,79 |

FID, KID, COV y MMD siguen el protocolo del artículo (`scripts/eval_generation.py`). FID y KID usan Inception-v3 de torchvision, por lo que solo son comparables dentro de este protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 2,4 GB y los pesos están en float32 (606M parámetros), por lo que la carga del Transformer requiere del orden de 2,4 GB de VRAM, más la memoria del GaussianVAE y de las activaciones durante el muestreo.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la generación se realiza en una sola GPU en aproximadamente dos segundos.
- Compatibilidad con GPU de consumo: no disponible de forma explícita. Dado el tamaño de pesos en float32 y la ausencia de cuantizaciones publicadas, no se puede confirmar el encaje en GPU de consumo concretas.
- Opciones de despliegue: el uso previsto es mediante la librería `gaussiandit` del repositorio oficial (`GaussianDiTPipeline.from_pretrained`), con dependencia del checkout de Chorus en el commit `ba0cee2c`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: aproximadamente dos segundos por escena completa en una sola GPU (dato de la model card); no se proporcionan cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Rendimiento (FID / KID ×10³) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaussianDiT-L | 606M | Rejilla latente de bloques de 64 cm | 182,6 / 100,9 (incondicional); 154,8 / 66,1 (completado) | MIT | Hugging Face |
| GaussianDiT-B | 314M | Rejilla latente de bloques de 64 cm | 187,9 / 99,4 (incondicional); 154,0 / 64,7 (completado) | No disponible en la informacion proporcionada | Hugging Face (modelo principal del articulo) |
| GaussianVAE | No disponible | No aplica (VAE) | No aplica | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de información sobre otros modelos comparables de generación de escenas 3D con gaussianas en la información proporcionada.

## Limitaciones y advertencias

- El modelo principal del artículo es GaussianDiT-B (314M), que obtiene mejor KID en generación incondicional (99,4 frente a 100,9) y mejores métricas de completado (FID 154,0, KID 64,7, PSNR 14,87 frente a 154,8, 66,1 y 14,79). GaussianDiT-L solo mejora el FID incondicional (182,6 frente a 187,9) a costa de duplicar parámetros.
- Las métricas FID y KID solo son comparables dentro del protocolo del artículo (Inception-v3 de torchvision); no deben compararse directamente con cifras de otros trabajos.
- El modelo está entrenado únicamente con las 6.367 escenas del split full_A, por lo que su generalización a tipos de escena fuera de esa distribución no está documentada.
- No se han publicado cuantizaciones: los pesos están en float32, lo que limita el despliegue en entornos con VRAM reducida.
- El modelo no es de lenguaje ni multimodal: no soporta texto, visión, tool calling ni agentes. No aplica la evaluación de sesgos lingüísticos, pero sí existe el riesgo habitual de sesgos en los datos de escenas de entrenamiento (distribuciones de mobiliario, estilos y geometrías).
- La licencia MIT permite uso comercial, pero el modelo depende de GaussianVAE y del repositorio `gaussiandit` con un checkout específico de Chorus (commit `ba0cee2c`), cuyas condiciones de licencia deben verificarse por separado.
- La salida es color de grado 0 en el PLY; no se documentan capacidades de color de grado superior ni de materiales.
- No se documentan limitaciones específicas de alucinación geométrica, pero al ser un modelo generativo de escenas, las zonas muestreadas pueden no ser físicamente coherentes con el contexto conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GaussianDiT/GaussianDiT-L
- GaussianVAE: https://huggingface.co/GaussianDiT/GaussianVAE
- GaussianDiT-B: https://huggingface.co/GaussianDiT/GaussianDiT-B
- Página del proyecto: https://gaussiandit.github.io/
- Artículo (arXiv): https://arxiv.org/abs/2612.02454
- Código: https://github.com/GaussianDiT/GaussianDiT
- Vídeo: https://www.youtube.com/watch?v=bdCAz1tl5cI
