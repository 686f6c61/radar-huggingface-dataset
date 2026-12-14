# huiwon/vwam_robodojo_c1_hist2_fred_sigma1_s1cap_rep4_c3init_fmax04_full_b64_60k

## Resumen

vwam_robodojo_c1_hist2_fred_sigma1_s1cap_rep4_c3init_fmax04_full_b64_60k es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon. Se trata de un ActionDiT (Diffusion Transformer de acciones) construido sobre el backbone de video de Qwen3-VL, con una variante de la receta de entrenamiento de 2026-11 aplicada al conjunto de datos RoboDojo. El modelo predice acciones de robot condicionadas por video y texto, integrando difusion de video con generacion de acciones.

La arquitectura combina un backbone de video Qwen3-VL (capas hasta la 21 usadas como encoder, siguiendo el esquema DeepStack) con 30 bloques de ActionDiT que atienden a filas de contexto generadas por el backbone. Incorpora dos latentes de historial limpios delante del clip, autodestilacion FRED en su forma de dos pasadas sobre la capa 21, y filas de contexto unicamente de los dos latentes ruidosos del horizonte de accion (160 tokens).

El repositorio ocupa 97,5 GB y contiene unicamente el checkpoint final (iteracion 60000) en formato torch DistributedCheckpoint de 4 rangos, sin estado del optimizador. Es un modelo de investigacion con licencia "other" y sin descargas ni likes en el momento de la consulta, orientado a evaluacion y reproduccion de experimentos mas que a uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer) sobre backbone de video Qwen3-VL con DeepStack; 30 bloques de accion |
| Parametros totales | no disponible (el merger reporta 83,9M parametros; el total no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (filas de contexto de 160 tokens para los dos latentes ruidosos del horizonte de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 rangos); directorios `model/` (net + net_ema), `scheduler/`, `trainer/` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida video-accion. El backbone de video Qwen3-VL, hasta la capa 21, actua como encoder segun el esquema DeepStack: la salida del flujo generativo de la capa 21 se convierte en filas de contexto dentro del ActionDiT (filas limpias en t=0 sobre los ids de posicion del backbone). Las salidas de las capas 6, 11 y 16 se suman a esas filas tras los bloques 0, 1 y 2. Las filas recorren los mismos 30 bloques y solo se atienden entre si; las filas de accion del bloque j leen las claves y valores que el bloque j produce a partir de ellas, con las K/V de texto de la capa j del backbone como antes. Los niveles estan desconectados, de modo que la perdida de accion no alcanza al backbone.

Sobre la receta de release se anaden: dos latentes de historial limpios delante del clip (History 2); autodestilacion FRED en su forma de dos pasadas solo sobre la capa 21 (el nivel desde el que arrancan las filas de contexto); y filas de contexto solo de los dos latentes ruidosos del horizonte de accion (160 tokens, sin fila de latente de historial ni de latente de condicionamiento, `deepstack_skip_latents: 3`). El merger emplea un patch merger de Qwen3-VL por nivel (LayerNorm, Linear, GELU, Linear; sin fusion de tokens) con 83,9M parametros. El entrenamiento se realizo en 4 GPU H200 con batch global 64 (16 clips por rango) durante 60.000 iteraciones.

## Capacidades

- Generacion de acciones de robot condicionadas por video y texto (world-action modeling).
- Difusion de video como parte del pipeline de prediccion.
- Razonamiento multi-paso implicito en la generacion de trayectorias de accion.
- Integracion de historial de observaciones mediante dos latentes de historial limpios.
- Condicionamiento por texto a traves de las K/V de texto del backbone Qwen3-VL.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, vision o audio especial: no disponible.

## Casos de uso

- Investigacion en world-action models: el modelo sirve como base para reproducir y evaluar la receta de entrenamiento 2026-11 sobre RoboDojo, comparando variantes de historial y autodestilacion.
- Manipulacion robotica condicionada por video: genera acciones a partir de observaciones de video y texto, adecuado para tareas de pick-and-place en entornos simulados de RoboDojo.
- Evaluacion de arquitecturas DeepStack para robotica: permite estudiar como las filas de contexto del backbone de video influyen en la calidad de las acciones generadas.
- Experimentos de autodestilacion FRED: el checkpoint permite analizar el efecto de la autodestilacion en dos pasadas sobre la capa 21 en el rendimiento de accion.
- Generacion de trayectorias con historial: los dos latentes de historial permiten modelar tareas que requieren memoria de observaciones previas.
- Reproduccion de experimentos academicos: al incluir `config.yaml` y `launch_info.yaml`, facilita la reanudacion y evaluacion con el codigo de la rama `huiwon/20261120`.
- Base para fine-tuning en dominios roboticos especificos: el checkpoint final sin estado del optimizador puede servir como inicializacion para nuevos entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 97,5 GB, lo que sugiere requisitos elevados incluso en precision reducida.
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; para inferencia se recomienda hardware de clase H200 o A100 de 80 GB.
- Cabe en GPU consumer: no disponible; el tamano del checkpoint hace improbable su despliegue en GPU consumer sin cuantizacion agresiva no documentada.
- Opciones de despliegue: el autor indica servir con el codigo de la rama `huiwon/20261120`, con la configuracion `release_2026_11_fred_robodojo.yaml` y `C3_VIDEO_THEN_ACTION=2:10`, incluyendo los dos latentes de historial del cliente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (world-action models sobre RoboDojo) con parametros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Modelo de investigacion sin descargas ni likes; no hay evidencia de validacion por la comunidad.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifican restricciones en la model card.
- Solo se incluye el checkpoint final (iteracion 60000) sin estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- El formato de pesos es torch DistributedCheckpoint de 4 rangos, lo que complica su carga fuera del entorno de entrenamiento original.
- No se documentan idiomas soportados ni capacidades multilingues.
- Riesgo de alucinacion y sesgos: no disponible; al ser un modelo de accion, el riesgo principal es la generacion de trayectorias invalidas o inseguras en entornos reales.
- Requiere el codigo especifico de la rama `huiwon/20261120` para evaluacion; no es compatible con pipelines estandar de Hugging Face.
- El checkpoint contiene `net` y `net_ema`; no se especifica cual debe usarse para inferencia.
- No se proporcionan datos de benchmarks que permitan estimar su rendimiento relativo.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_fred_sigma1_s1cap_rep4_c3init_fmax04_full_b64_60k
- Configuracion de entrenamiento referenciada: `vwam/configs/deepstack_fred_robodojo.yaml` (no se proporciona URL)
- Configuracion de servicio referenciada: `release_2026_11_fred_robodojo.yaml` (no se proporciona URL)
- Rama de codigo: `huiwon/20261120` (no se proporciona URL)
