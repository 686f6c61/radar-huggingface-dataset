# IntMeGroup/UniGIQA

## Resumen

UniGIQA (publicado en el repositorio como MOE-IQA-Full) es un modelo multimodal de evaluacion de calidad de imagen desarrollado por IntMeGroup, construido mediante ajuste fino del backbone MoE Qwen/Qwen3.5-35B-A3B. Resuelve tres tareas relacionadas: puntuar la calidad perceptiva de una imagen generada, medir la correspondencia entre la imagen y el prompt que la origino, y describir y localizar artefactos visuales sospechosos mediante segmentacion de instancias.

El modelo conserva la arquitectura MoE del backbone (40 matrices de enrutamiento aprendidas que seleccionan 8 de 256 expertos por capa y token) y anade cabezas de regresion duales, un planificador de conteo de regiones (V7) y una cabeza de instancias UPerNet (SynthScars V8). El checkpoint completo pesa aproximadamente 67 GiB en BF16, distribuido en 15 shards de safetensors, lo que lo situa en el rango de despliegues de gran memoria. Su relevancia practica radica en ofrecer, en un unico pipeline local, evaluacion automatica de calidad, alineacion texto-imagen y localizacion de defectos con mascaras binarias, tareas habitualmente cubiertas por varios modelos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.5-35B-A3B) con adaptacion V8, cabezas de regresion duales, planificador de conteo V7 y cabeza UPerNet de instancias |
| Parametros totales | 37.662.246.550 |
| Parametros activos | 8 de 256 expertos por capa y token (40 matrices de enrutamiento) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, indice estandar) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) en el que cada token selecciona dinamicamente 8 de 256 expertos por capa. Sobre el backbone se aplica una adaptacion de lenguaje V8 compuesta por 350 actualizaciones LoRA de escala fija (rank 16, alpha 32) plegadas en las matrices de proyeccion en FP32 y almacenadas en BF16. Las 40 matrices de enrutamiento MoE son aprendidas y sustituyen a las originales del backbone.

El pipeline incorpora ademas varios componentes especializados: dos cabezas de regresion FP32 que puntuan calidad y correspondencia con el prompt (el modelo genera un nivel textual, lo reproduce en una plantilla de respuesta y regresa su estado oculto normalizado); un planificador de conteo V7 en FP32 congelado que lee los bloques visuales 5, 11, 17 y 26 y predice el numero de regiones (limitado a 1-24); y una cabeza de instancias SynthScars V8 basada en UPerNet binario que, tras decodificacion greedy con etiquetas think desactivadas, extrae los marcadores SEG y predice una mascara por region. El paquete incluye correccion sin perdida de las proyecciones BF16 originales (dos factores FP32 por proyeccion, unos 1,76 GB adicionales, el 2,4 % del paquete) para reproducir el calculo low-rank original. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Evaluacion de calidad perceptiva de imagenes generadas con puntuacion continua en la escala MOS del entrenamiento (sin recorte).
- Alineacion imagen-texto: puntuacion de correspondencia entre una imagen y su prompt de generacion.
- Descripcion y localizacion de artefactos visuales sospechosos mediante mascaras binarias de instancias (PNG con valores 0 y 255).
- Planificacion del numero de regiones a inspeccionar (1-24), incluso en imagenes limpias.
- Procesamiento local: todas las lecturas de modelo y procesador son locales, con soporte de CPU en BF16 y fallback PyTorch para gated delta attention.
- Inferencia en acelerador BF16 con backend SDPA por defecto o FlashAttention 2 opcional.
- Reutilizacion de un pipeline para peticiones secuenciales de multiples imagenes y tareas en un mismo proceso.
- No dispone de generacion de texto generica: los clientes genericos de Qwen solo exponen el backbone, y las tareas de scoring y localizacion requieren el punto de entrada incluido.

## Casos de uso

- Control de calidad en pipelines de generacion de imagen: cada imagen producida se evalua con `--task perception` para obtener una puntuacion MOS y filtrar automaticamente salidas por debajo de un umbral antes de publicarlas.
- Verificacion de fidelidad al prompt en servicios de text-to-image: con `--task alignment --prompt "..."` se puntua la correspondencia imagen-prompt y se descartan generaciones que no representan la peticion del usuario.
- Localizacion de defectos para post-procesado: `--task synthscars --output regions` devuelve mascaras binarias por region sospechosa, que pueden alimentar procesos de inpainting o reintento selectivo sobre las zonas marcadas.
- Auditoria de datasets sinteticos: el pipeline permite puntuar y describir artefactos en lotes secuenciales reutilizando una instancia, lo que facilita curar conjuntos de imagenes generadas antes de usarlos en entrenamiento.
- Evaluacion combinada en un solo paso: `--task all` produce puntuacion de calidad, alineacion y localizacion de artefactos en un unico JSON, util para informes de evaluacion de modelos generativos.
- Integracion en entornos sin GPU: la inferencia en CPU con BF16 y el fallback de gated delta attention permiten ejecutar la evaluacion en un host de gran memoria, adecuado para validaciones offline o entornos aislados.
- Analisis de artefactos en imagenes de produccion: las descripciones por region y las mascaras asociadas sirven para documentar incidencias visuales en revisiones manuales asistidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 67 GiB de pesos en BF16, mas buffers de aritmetica de referencia, activaciones, cache y sobrecoste de runtime. Un unico host CPU de gran memoria es suficiente.
- GPU recomendadas: acelerador con soporte BF16 (el ejemplo de la model card usa `--device cuda:0`); no se especifican modelos concretos de GPU.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; el peso del checkpoint (67 GiB) excede la memoria de las GPU consumer habituales.
- Opciones de despliegue: punto de entrada local `infer.py` y API Python `MoEIQA.load()`; backend SDPA por defecto y FlashAttention 2 opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la verificacion de la release se realizo en CPU y que los experimentos originales usaron FlashAttention 2 y kernels gated-delta del entorno del acelerador.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de evaluacion de calidad de imagen con localizacion de artefactos.

## Limitaciones y advertencias

- El planificador limita el numero de regiones a 1-24 incluso en imagenes limpias, por lo que puede generar regiones en imagenes sin defectos.
- Las salidas de localizacion pueden incluir frases incompletas, regiones repetidas, mascaras vacias o falsos positivos; el modelo describe defectos sospechosos, no confirmados.
- El presupuesto de decodificacion es de 36 tokens por region y 512 en total, lo que acota la longitud de las descripciones.
- Los niveles no reconocidos caen en el valor de respaldo original "good"; las puntuaciones se devuelven sin recorte.
- El modo `--arithmetic merged` puede alterar, por redondeo en precision finita, alguna palabra de nivel o mascara de region respecto al modo de referencia.
- Cada instancia del pipeline solo admite peticiones secuenciales, porque sus hooks de caracteristicas retienen las activaciones de la imagen actual.
- Los clientes genericos de Qwen solo exponen generacion del backbone; el scoring y la localizacion exigen el punto de entrada incluido.
- Las mascaras se generan en la rejilla de evaluacion original, reducida con proporcion preservada cuando la entrada supera 524.288 pixeles; para mapearlas a la imagen fuente hay que usar remuestreo por vecino mas cercano.
- No se documentan sesgos conocidos, idiomas soportados ni restricciones adicionales de licencia; la licencia es Apache 2.0.
- El modelo tiene 15 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/IntMeGroup/UniGIQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
