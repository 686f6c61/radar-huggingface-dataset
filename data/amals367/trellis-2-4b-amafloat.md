# AmaLS367/TRELLIS.2-4B-AmaFloat

## Resumen
TRELLIS.2-4B-AmaFloat es una redistribucion comprimida de los cinco modelos de flujo (flow models) de TRELLIS.2, el generador de imagen a 3D con materiales PBR de Microsoft. El paquete conserva las mismas funcionalidades del modelo original: a partir de una imagen 2D genera una estructura 3D aproximada, despues la forma geometrica y finalmente los materiales PBR, repartiendo el proceso en cinco submodelos de 1.3B cada uno (estructura, forma 512³, forma 1024³, materiales 512³ y materiales 1024³).

La aportacion tecnica del autor es AmaFloat, un formato de compresion sin perdidas para pesos BF16 que reduce el almacenamiento de 12.92 GB a 8.91 GB (un 31.1% menos) manteniendo la reconstruccion exacta de cada tensor. En ejecucion, los pesos permanecen comprimidos en VRAM y se restauran a su valor BF16 exacto justo antes de que cada capa se ejecute, con lo que el ahorro de VRAM por etapa es de unos 0.75 GB.

Es relevante para quienes despliegan TRELLIS.2 en GPUs con limites de memoria ajustados (Microsoft exige al menos 24 GB de VRAM para el pipeline completo) y necesariamente licencia MIT, ya que el modelo base es MIT. No es un modelo nuevo ni un fine-tuning: es una compresion verificada bit a bit del modelo de Microsoft.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Cinco modelos de flujo (flow models) DiT de 1.3B, uno por etapa del pipeline de imagen a 3D |
| Parametros totales | 4B en el pipeline TRELLIS.2-4B (5 modelos de 1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion/flow, no de lenguaje) |
| Tipos de cuantizacion | Compresion sin perdidas AmaFloat sobre BF16 (formato .amaf.safetensors); sin cuantizacion con perdida |
| Idiomas soportados | No disponible (entrada basada en imagen, no en texto) |
| Licencia | MIT |
| Formato de pesos | `.amaf.safetensors` (AmaFloat, safetensors) con configuracion JSON; los decodificadores se toman del repo original de Microsoft |

## Arquitectura y entrenamiento
TRELLIS.2-4B genera objetos 3D en etapas: primero una estructura aproximada, despues la forma fina y por ultimo los materiales PBR. Cada etapa la resuelve un flow model DiT de 1.3B (uno para estructura, dos para forma en resolucion 512³ y 1024³, y dos para materiales en 512³ y 1024³). Los pesos quedan representados en BF16 y el repo no incluye los decodificadores, que son FP16 y proceden de Microsoft/TRELLIS.2-4B.

El aporte del repackaging es AmaFloat: compresion sin perdidas que reduce el peso total de 12.92 GB a 8.91 GB (2.58 GB a 1.78-1.79 GB por modelo). De los 3,200 tensores (640 por modelo), 1,067 estan comprimidos y el resto se almacenan tal cual; todos los tensores se compararon con los ficheros de Microsoft y resultaron identicos. En inferencia, los pesos comprimidos siguen al modelo entre RAM y VRAM y se restauran a BF16 exacto como maestro del forwards. No hay datos publicados sobre los datos de entrenamiento, el numero de tokens ni el uso de RLHF/DPO, ya que este repo solo contiene pesos reempaquetados del modelo base.

## Capacidades
- Generacion de mallas 3D a partir de una imagen 2D (image-to-3d).
- Sintesis de materiales PBR asociados al objeto generado.
- Pipeline multietapa: estructura, forma (512³ y 1024³) y materiales (512³ y 1024³).
- Compatible con el pipeline oficial `Trellis2ImageTo3DPipeline` de Microsoft mediante el cargador `trellis2_amafloat.py`.
- Ahorro de VRAM por etapa: saturacion de pesos comprimidos en VRAM y descompresion por capa bajo demanda.
- Verificacion bit a bit frente al modelo original de Microsoft.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling, agentes ni multilingues.

## Casos de uso
- Prototipado de activos 3D en estudio indie: generar variantes de mallas con PBR a partir de fotos de producto, usando el ahorro de 0.75 GB por etapa para trabajar en GPUs de 16 GB siempre que se acepten tiempos de decodificacion mayores.
- Reconstruccion de objetos para e-commerce: convertir fotos de catalogo en modelos 3D texturizados con materiales PBR listos para visores web.
- Investigacion academica sobre generacion 3D: reproducir los resultados de TRELLIS.2 con pesos identicos en aritmetica BF16, validos porque la compresion es sin perdidas.
- Integracion en pipelines de captura en movil y escritorio: usar el modelo en servidores con A100/H100 o RTX 4090 que cumplen el requisito de Microsoft de al menos 24 GB de VRAM para el pipeline completo.
- Evaluacion de formatos de compresion: comparar latencia, VRAM y fidelidad de AmaFloat frente a BF16 original, como base para decisiones de despliegue.
- Generacion de modelos para impresion 3D o realidad aumentada en flujos moderados, donde el cuello de botella es la calidad del modelo base, no la compresion.
- Educacion y demos: desplegar TRELLIS.2 en entornos Colab (T4 16 GB) con un modelo de flujo activo a la vez, aceptando tiempos por paso de 6.3-6.8 s en 512³ y ~35 s en 1024³.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (PSNR, Chamfer, etc.) en la informacion disponible. El repo si publica mediciones de rendimiento y uso de memoria en una T4 de 16 GB (Colab, un flow model activo, entradas aleatorias, 4,096 voxeles activos para 512³ y 12,288 para 1024³, atencion lenta por falta de soporte BF16 de la T4):

| Modelo de flujo | Pesos en VRAM (BF16 → AmaFloat) | VRAM pico (BF16 → AmaFloat) | Tiempo por paso (BF16 → AmaFloat) |
|---|---:|---:|---:|
| Estructura | 2.66 → 1.91 GB | 3.74 → 3.00 GB | 6.28 → 6.28 s |
| Forma 512³ | 2.66 → 1.90 GB | 3.78 → 3.03 GB | 6.36 → 6.31 s |
| Forma 1024³ | 2.66 → 1.91 GB | 5.98 → 5.23 GB | 35.1 → 35.4 s |
| Materiales 512³ | 2.66 → 1.91 GB | 3.78 → 3.03 GB | 6.37 → 6.37 s |
| Materiales 1024³ | 2.66 → 1.91 GB | 5.98 → 5.23 GB | 34.9 → 35.7 s |

Los tiempos son comparativos entre BF16 y AmaFloat, no velocidades absolutas de TRELLIS.2. Los decodificadores no estan incluidos y se cargan desde Microsoft; son FP16 y no se comprimen porque solo reducen un 11% sin ahorro real de VRAM.

## Requisitos de hardware
- Requisito de Microsoft para el pipeline completo: Linux con GPU NVIDIA y al menos 24 GB de VRAM; el repo no ha probado el pipeline completo en tarjetas menores.
- VRAM del repo completo: 8.91 GB en disco frente a 12.92 GB del original; ahorro de ~0.75 GB por etapa al mantener un flow model activo.
- Cabe en GPU de consumo: si, con matices; en una RTX 4090 de 24 GB el pipeline completo entra en el limite marcado por Microsoft, y en T4 de 16 GB solo se han medido submodelos por separado.
- GPU recomendadas: A100, H100 o RTX 4090 con al menos 24 GB para el pipeline oficial; T4 16 GB validada solo con un flow model a la vez.
- Opciones de despliegue: libreria `trellis2` de microsoft/TRELLIS.2, mas `pip install amafloat-torch huggingface_hub` con driver NVIDIA 550 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI por ser un pipeline de difusion imagen a 3D.
- Latencia medida en T4 con atencion lenta: 6.3-6.8 s por paso en 512³ y 34.9-35.7 s por paso en 1024³; en GPUs con atencion BF16 rapida los tiempos seran distintos y no se han publicado.
- El pipeline descarga un codificador de imagen y un eliminador de fondo de repositorios separados; puede requerir aceptar terminos en Hugging Face.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| AmaLS367/TRELLIS.2-4B-AmaFloat | 4B (5 x 1.3B) | No disponible (imagen a 3D) | Imagen a 3D con PBR | MIT | Pesos BF16 comprimidos sin perdidas, 8.91 GB en disco |
| microsoft/TRELLIS.2-4B | 4B (5 x 1.3B) | No disponible | Imagen a 3D con PBR | MIT | Original; 12.92 GB en BF16, decodificadores incluidos |
| Otros generadores imagen a 3D | No disponible | No disponible | Imagen a 3D | No disponible | No se dispone de informacion verificada en la documentacion proporcionada |

No hay comparativas publicadas frente a modelos alternativos de imagen a 3D en la informacion disponible.

## Limitaciones y advertencias
- No es un modelo nuevo; depende completamente de microsoft/TRELLIS.2-4B y de sus decodificadores, que se descargan aparte.
- El cargador estandar de TRELLIS.2 no puede leer los ficheros `.amaf.safetensors` sin el script `trellis2_amafloat.py`.
- Los decodificadores FP16 no se incluyen y solo se comprimen un 11%, por lo que no hay ahorro de VRAM en esa parte.
- El pipeline completo no ha sido probado en GPUs de menos de 24 GB; Microsoft exige minimo 24 GB para el flujo oficial.
- Las cifras de rendimiento publicadas provienen de una T4 con atencion lenta, por lo que no representan velocidad absoluta en GPUs modernas.
- Requiere driver NVIDIA 550 o superior para `amafloat-torch`.
- Los pesos comprimidos ocupan RAM/VRAM entre fases; el gestor de offload debe ir acorde al dispositivo activo para no agotar memoria.
- No hay datos publicados sobre sesgos, alucinacion geometrica, calidad de texturas ni errores de reconstruccion 3D; al ser una compresion sin perdidas, el comportamiento coincide con el del modelo de Microsoft.
- Licencia MIT heredada del modelo base: uso comercial permitido, pero la redistribucion debe mantener aviso de copyright y licencia.
- El repo no tiene descargas ni likes (0/0) en el momento de esta ficha; no existe soporte de comunidad verificado.
- No es aplicable a tareas de lenguaje, codigo o agentes.

## Enlaces
- Hugging Face: https://huggingface.co/AmaLS367/TRELLIS.2-4B-AmaFloat
- Pesos: https://huggingface.co/AmaLS367/TRELLIS.2-4B-AmaFloat/tree/main/ckpts
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Repositorio TRELLIS.2: https://github.com/microsoft/TRELLIS.2
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Script de carga: https://huggingface.co/AmaLS367/TRELLIS.2-4B-AmaFloat/blob/main/trellis2_amafloat.py
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
