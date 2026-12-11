# 1kaiser/loopvim-moge3-thermal-webgpu

## Resumen

LoopViM (`moge2_loopvim`) es un conjunto de pesos en formato LiteRT/TFLite, exportados para ejecución íntegra en navegador mediante WebGPU, del modelo LoopViM (`Inception3D/LoopViM`, variante `loopvim-stage4-conv-final`, referencia arXiv:2612.11715). Lo publica el usuario 1kaiser como artefacto derivado orientado a reconstrucción 3D multivista y reconstrucción radiométrica térmica con la cámara HT-203U, empaquetado para el runtime `@litertjs/core@2.6.0`. No es un modelo de lenguaje: es un pipeline de visión por computador para estimación de profundidad, rayos y pose a partir de múltiples vistas.

El paquete se compone de cinco subgrafos `.tflite` (encoder DINOv2-B/14, dos pasos de memoria persistente LoopViM con S=4 y S=16, cabeza de rayos y pose, y cabeza de profundidad con ConvStack) más un fichero JSON con los tokens host (`camera_token`, `register_token`). El total asciende a 173,33 MB repartidos en 0,2 GB de repositorio. La entrada canónica es de 378×504 píxeles y la salida incluye mapas de profundidad, confianza, rayos por píxel y una codificación de pose de 9 dimensiones.

Su relevancia actual radica en que demuestra inferencia 3D multivista completa en cliente (sin servidor) sobre WebGPU, con cuantización INT8 solo en pesos y cabezas en FP16, manteniendo una paridad numérica muy alta frente a PyTorch FP32 (coseno ≥ 0,999 en todas las salidas verificadas). Está pensado para aplicaciones de fotogrametría ligera, gemelos digitales térmicos y captura 3D desde el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopViM (transformer con memoria persistente y bucle iterativo), encoder DINOv2-B/14, cabezas de rayos/pose y profundidad con ConvStack |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 378×504 píxeles y hasta 16 vistas (S=16) |
| Tipos de cuantizacion | INT8 solo en pesos (encoder y pasos de bucle), FP16 en pesos con E/S FP32 (cabezas de rayos y profundidad) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | `apache-2.0-and-vggt-research` (código Apache-2.0; pesos derivados de LoopViM sujetos a restricciones no comerciales de VGGT/NVIDIA Research; MoGe-2/MoGe-3 MIT) |
| Formato de pesos | `.tflite` (LiteRT) y JSON de parámetros host |
| Tamano del repositorio | 0,2 GB (173,33 MB de assets del modelo) |
| Resolucion de entrada | 378×504 |
| Vistas soportadas | S=4 (4 vistas, R=16) y S=16 (16 vistas, R=24) |
| Runtime | `@litertjs/core@2.6.0` sobre WebGPU |
| Salidas | `rays` [1,378,504,6], `pose_enc` [1,9], `depth` [1,378,504], `depth_conf` [1,378,504], `world_pts` |

## Arquitectura y entrenamiento

LoopViM es un transformer de visión con un mecanismo de bucle iterativo y memoria persistente: el estado latente se actualiza en pasos sucesivos (S=4 o S=16) manteniendo un tensor de memoria (`mem` de [1,276,768] para S=4 y [1,1104,768] para S=16) que acumula información entre iteraciones. El encoder es un DINOv2-B/14 que proyecta la entrada [1,378,504,3] a un tensor de tokens [1,972,768]. Sobre esa representación actúan las cabezas: una de rayos y pose (salida de 6 canales de rayos por píxel más una codificación de pose de 9 dimensiones) y otra de profundidad con un ConvStack que produce profundidad y confianza por píxel.

El paquete no incluye información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF/DPO (no aplicable en un modelo de visión de este tipo). La model card documenta exclusivamente el proceso de exportación y verificación numérica: comparación contra PyTorch FP32 en CPU con `ai_edge_litert` y verificación en hardware real (NVIDIA Tesla T4 vía Chrome y WebGPU), con 5/5 shards ejecutados sin fallback parcial a CPU y sin errores de invocación. La innovación técnica destacable es la exportación de un modelo de reconstrucción 3D multivista a subgrafos TFLite cuantizados que corren íntegramente en el navegador.

## Capacidades

- Reconstrucción 3D multivista a partir de 4 o 16 imágenes de entrada.
- Estimación de profundidad densa por píxel con mapa de confianza asociado.
- Predicción de rayos por píxel (6 canales) y codificación de pose de cámara (9 dimensiones).
- Generación de nube de puntos en coordenadas de mundo (`world_pts`).
- Reconstrucción radiométrica térmica con la cámara HT-203U (medición de temperatura por vértice y cobertura térmica).
- Ejecución íntegra en navegador sobre WebGPU, sin servidor ni backend GPU remoto.
- Integración como Agent Skill (`skills/loopvim-moge3-webgpu/SKILL.md`) para flujos automatizados.
- No soporta tool calling, function calling, agentes conversacionales ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Fotogrametría ligera en navegador: el usuario sube 4 o 16 fotos de un objeto o escena y obtiene malla y nube de puntos sin instalar software, aprovechando que todo el pipeline corre en WebGPU en el cliente.
- Inspección térmica de edificios: con imágenes de la cámara HT-203U, el modelo reconstruye la geometría y asigna temperatura por vértice (cobertura térmica del 90,38 % y error mediano de 0,76 °C en la verificación), útil para detectar puentes térmicos.
- Gemelos digitales de interior: captura multivista de una habitación para generar una representación 3D texturizada y medible, con poses de cámara estimadas automáticamente.
- Documentación de patrimonio: digitalización de esculturas o piezas arqueológicas con 16 vistas y exportación de malla para catálogo, sin depender de infraestructura de servidor.
- Prototipado de visión 3D en el navegador: desarrolladores que quieren integrar reconstrucción 3D en una web app pueden usar los shards TFLite con `@litertjs/core` y evitar costes de GPU en la nube.
- Verificación de calidad en obra: comparación de la reconstrucción térmica y geométrica de una estancia antes y después de una reforma, con medición de desviaciones en centímetros (la model card reporta una mejora de 27,76 cm a 10,07 cm entre etapas A y C).
- Educación e investigación: reproducción de experimentos de reconstrucción multivista en un portátil con GPU integrada, sin necesidad de clústeres.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de visión. Sí aporta métricas de paridad numérica y latencias medidas en una NVIDIA Tesla T4 con Chrome y WebGPU:

| Shard | Metrica de paridad | Latencia medida |
|---|---|---|
| `loopvim_encoder_378x504_int8.tflite` | cos_sim = 0,999882 | 96,1 ms |
| `loopvim_step_4x378x504_int8.tflite` | tokens_out cos_sim = 0,999991; memory_out cos_sim = 0,999990 | 160,9 ms/paso |
| `loopvim_step_16x378x504_int8.tflite` | tokens_out cos_sim = 0,999991; memory_out cos_sim = 0,999990 | 476,4 ms/paso |
| `loopvim_ray_head_378x504_fp16.tflite` | rays cos_sim = 1,0; pose_enc cos_sim = 1,0 | 39,4 ms |
| `loopvim_depth_head_378x504_fp16.tflite` | depth cos_sim = 1,0; depth_conf cos_sim = 1,0 | 58,2 ms |

Verificación CPU frente a PyTorch FP32 (`ai_edge_litert`):

| Configuracion | rays_cos | pose_enc_cos | depth_cos | depth_med_rel_err | world_pts_cos |
|---|---|---|---|---|---|
| S=4, R=16 | 0,999982 | 0,999982 | 0,999323 | 0,0233 | 0,999276 |
| S=16, R=24 | 0,999988 | 0,999996 | 0,999010 | 0,0259 | 0,999005 |

Prueba E2E completa en navegador (Tesla T4, `session2_4view` + MoGe-2 ViT-S + HT-203U): desviación Stage A→C de 27,76 cm a 10,07 cm, cobertura térmica del 90,38 %, error mediano |ΔT| de 0,76 °C, 102.410 triángulos RGB y 92.163 triángulos solo térmicos sin color, en 36,8 s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos suman 173,33 MB, por lo que la huella en memoria es moderada, pero el estado intermedio (tokens [16,977,768] y memoria [1,1104,768]) domina el consumo.
- GPU recomendadas: NVIDIA Tesla T4 verificada; cualquier GPU con soporte WebGPU (Vulkan/Metal/D3D12) debería funcionar. Para escritorio, se recomiendan RTX 3060 o superiores; en portátiles, GPUs integradas recientes con WebGPU.
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los pesos; el factor limitante es el soporte WebGPU del navegador y la memoria compartida del sistema.
- Opciones de despliegue: `@litertjs/core@2.6.0` en navegador con WebGPU; también es posible ejecutar los `.tflite` con LiteRT nativo o `ai_edge_litert` en CPU.
- Latencia y throughput: 96,1 ms (encoder), 160,9 ms por paso S=4, 476,4 ms por paso S=16, 39,4 ms (ray head) y 58,2 ms (depth head) en Tesla T4; E2E de 36,8 s para la sesión de 4 vistas con reconstrucción térmica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopViM (este paquete) | no disponible | 378×504, 4 o 16 vistas | Reconstrucción 3D multivista + térmica en WebGPU | Apache-2.0 + restricciones VGGT no comerciales | Hugging Face, GitHub, demo web |
| MoGe-2 / MoGe-3 | no disponible | no disponible | Estimación de profundidad monocular y multivista | MIT | Hugging Face (`1kaiser/solv3r-moge-depthpro2-webgpu`) |
| VGGT (NVIDIA Research) | no disponible | no disponible | Reconstrucción 3D multivista | Restricciones de investigación (upstream de LoopViM) | no disponible en este paquete |
| DUSt3R / MASt3R | no disponible | no disponible | Reconstrucción 3D por pares de imágenes | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: los pesos derivados de LoopViM conservan las restricciones no comerciales de VGGT/NVIDIA Research; solo el código fuente modificado es Apache-2.0. Es imprescindible revisar `LICENSE_NOTICES.md` antes de cualquier despliegue en producción.
- Modelo de visión sin capacidades de lenguaje: no genera texto, no soporta tool calling ni agentes conversacionales.
- Entrada fija de 378×504 píxeles: requiere preprocesado y reescalado de las imágenes originales, con posible pérdida de detalle en escenas de alta resolución.
- Número de vistas limitado a 4 o 16 según el shard; no hay soporte documentado para otras configuraciones.
- Dependencia de WebGPU: navegadores sin soporte WebGPU o con implementaciones incompletas pueden degradar el rendimiento o fallar; la verificación se realizó solo en Chrome sobre Tesla T4.
- Riesgo de alucinación geométrica: en regiones con poca textura o superficies reflectantes, la profundidad y la pose pueden ser inconsistentes, aunque el mapa `depth_conf` permite filtrar.
- Idiomas no aplicables; no hay sesgos lingüísticos documentados, pero sí posibles sesgos en la reconstrucción térmica derivados de la calibración de la cámara HT-203U.
- Cobertura térmica del 90,38 %: aproximadamente un 10 % de la superficie reconstruida carece de medición de temperatura fiable.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente por terceros.
- El artículo arXiv:2612.11715 no ha sido verificado en esta ficha; se cita tal como aparece en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/1kaiser/loopvim-moge3-thermal-webgpu
- Demo WebGPU: https://1kaiser.github.io/moge2_loopvim/
- Portfolio del autor: https://1kaiser.github.io/
- Repositorio GitHub: https://github.com/1kaiser/moge2_loopvim
- Pesos complementarios MoGe-3 / MoGe-2: https://huggingface.co/1kaiser/solv3r-moge-depthpro2-webgpu
- Agent Skill: `skills/loopvim-moge3-webgpu/SKILL.md` (dentro del repositorio)
- Avisos de licencia: https://huggingface.co/1kaiser/loopvim-moge3-thermal-webgpu/blob/main/LICENSE_NOTICES.md
- Paper LoopViM: https://arxiv.org/abs/2612.11715
