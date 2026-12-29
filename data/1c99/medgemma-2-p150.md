# 1c99/medgemma-2-p150

## Resumen

MedGemma 2 P150 (`1c99/medgemma-2-p150`) es un empaquetado para hardware Tenstorrent p150 de `google/medgemma-2-26B-A4B-it`, el modelo medico multimodal de Google obtenido a partir de Gemma-4 26B-A4B mediante post-entrenamiento especifico de dominio sanitario. El paquete no modifica los pesos: incluye el servidor HTTP del modelo, los perfiles de servicio para la tarjeta p150 y scripts de cliente, y descarga los pesos originales (gated) en tiempo de ejecucion.

El modelo subyacente combina un codificador de vision de 27 capas (hidden size 1152, posiciones rotatorias 2D) que agrupa las caracteristicas de cada imagen en como maximo 1120 tokens suaves, con un decodificador MoE de 30 capas (hidden size 2816, 128 expertos por capa con enrutamiento top-8 y un MLP GeGLU denso ejecutado en paralelo). Tiene 25,8 mil millones de parametros totales y aproximadamente 3,8 mil millones activos por token, con una ventana de contexto de 262 000 tokens y un vocabulario de 262 000 entradas.

Su relevancia radica en que permite ejecutar un modelo medico multimodal de gran tamano sobre aceleradores Tenstorrent, algo poco habitual en el ecosistema de modelos privativos de GPU. La publicacion esta orientada a investigacion, evaluacion offline frente a una referencia fp32 en CPU y trabajo de ingenieria sobre el port, no a despliegue clinico en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language: vision transformer de 27 capas + decodificador transformer con mezcla de expertos (MoE) de 30 capas |
| Parametros totales | 25,8 mil millones (25.8B) |
| Parametros activos | Aproximadamente 3,8 mil millones por token |
| Longitud de contexto | 262 000 tokens; atencion con ventana deslizante de 1024 tokens en 25 capas y 5 capas globales |
| Tipos de cuantizacion | Perfil `fast`: expertos en bfloat4_b, atencion y MLP denso en bfloat8_b, router/LM head/embeddings en bf16. Perfil `accurate`: todos los pesos de matmul en bfloat8_b, router/LM head/embeddings en bf16, calculo en HiFi4 con acumulacion fp32 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Health AI Developer Foundations (licencia propia de Google, enlazada en la model card) |
| Formato de pesos | Pesos de `google/medgemma-2-26B-A4B-it` descargados en tiempo de servicio (repo de 1,0 GB que contiene codigo, perfiles y muestras; los pesos ocupan unos 52 GB); se compilan y almacenan en la cache de tensores de Tenstorrent (unos 18 GB en `fast` y 29 GB en `accurate`) |

## Arquitectura y entrenamiento

La parte de vision es un transformer de 27 capas con hidden size 1152 y posiciones rotatorias bidimensionales; sus parches se agrupan mediante pooling hasta un maximo de 1120 tokens suaves por imagen, que se proyectan al decodificador. El decodificador tiene 30 capas con hidden size 2816: cada capa ejecuta en paralelo un MLP GeGLU denso y una capa MoE con 128 expertos y enrutamiento top-8. Del total de capas, 25 usan atencion de ventana deslizante de 1024 tokens y 5 usan atencion global, lo que da una ventana efectiva de 262 000 tokens. El vocabulario es de 262 000 entradas.

No se dispone de detalles propios de entrenamiento de este paquete: la model card remite al informe tecnico de Gemma 4 (arXiv:2607.02770) y a las model cards originales de `google/medgemma-2-26B-A4B-it` y `google/gemma-4-26B-A4B-it`. El numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. La innovacion del paquete es de tipo sistemico: traduce la arquitectura MoE y el codificador visual a operadores Tenstorrent con dos perfiles de precision, uno centrado en throughput y otro centrado en exactitud numerica (HiFi4 con acumulacion fp32).

## Capacidades

- Generacion de texto condicionada por una imagen: respuestas greedy a preguntas visuales sobre imagenes medicas (por ejemplo, radiografias de torax).
- Respuesta a preguntas visuales (VQA) y tareas de imagen-pregunta-respuesta medica, con muestra incluida del conjunto VQA-RAD.
- Procesamiento de instrucciones con prompt de sistema opcional y prompt de usuario.
- Acepta como maximo una imagen por peticion, con un limite de 1120 tokens suaves por imagen.
- Interfaz HTTP propia: `POST /predict` (una peticion, respuesta greedy) y subconjunto no streaming de `POST /v1/chat/completions`.
- Endpoints de soporte: `GET /health`, `GET /info` y `GET /v1/models`.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Prototipado de VQA medica: enviar una radiografia y una pregunta con `POST /predict` obtiene una respuesta corta; el servidor devuelve la salida greedy y admite un prompt de sistema, lo que permite iterar rapidamente sobre formulaciones de pregunta.
- Evaluacion offline frente a referencia CPU: el paquete esta pensado para comparar la salida servida en p150 con una ejecucion fp32 en CPU de los mismos pesos y detectar divergencias numericas entre perfiles `fast` y `accurate`.
- Desarrollo y depuracion del port a Tenstorrent: `GET /info` expone backend, perfil y estado del dispositivo (tipo de dispatch y rejilla de computo), util para diagnosticar compilacion de kernels y rendimiento del mesh P150.
- Validacion de pipelines de imagenes medicas: el cliente de ejemplo (`code/tt_medgemma2/server/client.py`, solo biblioteca estandar) construye peticiones desde PNG o JPEG, adecuado para pruebas automatizadas de carga de imagenes y preprocesado.
- Trabajo de ingenieria sin acceso a los pesos gated: los pesos publicos de Gemma-4 26B-A4B comparten arquitectura y pueden servirse con `MEDGEMMA2_SOURCE=gemma4` bajo sus propias condiciones, lo que permite ajustar el servidor antes de obtener acceso a MedGemma 2.
- Investigacion comparativa de arquitecturas MoE en aceleradores no GPU: el modelo usa 128 expertos y top-8 por capa, escenario representativo para estudiar enrutamiento y utilizacion de memoria en p150 con precisiones bajas (bfloat4_b y bfloat8_b).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico de Gemma 4 y a las model cards originales para evaluacion. No se indican valores de latencia ni de throughput; solo se documenta que la primera puesta en marcha compila kernels durante varios minutos.

## Requisitos de hardware

- Hardware obligatorio: tarjeta Tenstorrent p150 (mesh P150) con Docker y el CLI `tt` (`uv tool install tenstorrent`) o `tt-model` en solitario.
- No hay soporte documentado para GPU NVIDIA, AMD ni ejecucion en CPU (mas alla de la referencia fp32 usada para evaluacion).
- Espacio en disco: unos 52 GB para los pesos descargados en tiempo de servicio, mas la cache de tensores para cada perfil (unos 18 GB con `fast` y 29 GB con `accurate`, medido en la prueba v0.2.1 del 23 de diciembre de 2026).
- Perfiles de servicio: `accurate` (por defecto; todos los pesos de matmul en bfloat8_b, calculo en HiFi4 con acumulacion fp32) y `fast` (expertos en bfloat4_b y resto en bfloat8_b o bf16), seleccionables con `--profile`.
- Despliegue: `tt serve 1c99/medgemma-2-p150` o `tt-model serve 1c99/medgemma-2-p150`; levanta el servidor HTTP en el puerto 20000 (o el siguiente libre).
- Autenticacion: hace falta un inicio de sesion de Hugging Face (`hf auth login` o `HF_TOKEN` exportado) en una cuenta que haya aceptado las condiciones de `google/medgemma-2-26B-A4B-it`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/medgemma-2-p150` | 25,8B totales / ~3,8B activos | 262 000 tokens | imagen + texto | Health AI Developer Foundations | Paquete para Tenstorrent p150, sobre pesos gated de MedGemma 2 |
| `google/medgemma-2-26B-A4B-it` | 25,8B totales / ~3,8B activos | 262 000 tokens | imagen + texto | Health AI Developer Foundations | Checkpoint original de Google; acceso con aceptacion de condiciones |
| `google/gemma-4-26B-A4B-it` | 25,8B totales / ~3,8B activos | 262 000 tokens | imagen + texto | Licencia propia de Google (no detallada) | Pesos publicos; misma arquitectura que MedGemma 2 |
| `medgemma-2-p150` (`MEDGEMMA2_SOURCE=gemma4`) | 25,8B totales / ~3,8B activos | 262 000 tokens | imagen + texto | Depende de la licencia de Gemma 4 | Servido desde el mismo paquete, sin acceso a los pesos gated |

Los tres primeros comparten arquitectura y tamano; las diferencias son de post-entrenamiento (dominio medico) y de empaquetado (servidor y perfiles para p150). No se dispone de resultados de benchmarks para comparar rendimiento real.

## Limitaciones y advertencias

- Es un paquete de investigacion, prototipado y evaluacion offline; no se declara apto para uso clinico ni para toma de decisiones medicas.
- Un solo mensaje por peticion y como maximo una imagen; no hay soporte de conversaciones multi-turno documentado.
- La API no es compatible con OpenAI completos: expone un formato propio y solo un subconjunto no streaming de `/v1/chat/completions`.
- La generacion es greedy, sin muestreo configurable segun la documentacion disponible.
- Los pesos estan sujetos a acceso restringido: es necesario aceptar las condiciones de MedGemma 2, y el servidor debe arrancarse con `HF_TOKEN` o con una cache de Hugging Face autenticada montada en el contenedor.
- La licencia Health AI Developer Foundations no es una licencia open source generica; deben revisarse sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada; en un modelo de 3,8B parametros activos y dominio medico, la verificacion humana es imprescindible.
- Idiomas soportados no documentados.
- La primera ejecucion requiere varios minutos de compilacion de kernels y un consumo importante de disco para la cache de tensores.
- No hay que confundir el tamanio del repositorio (1,0 GB, con codigo y muestras) con el tamanio real de los pesos (unos 52 GB descargados aparte).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1c99/medgemma-2-p150
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Modelo de partida de Google DeepMind: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Terminos de la licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos del CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestra VQA-RAD incluida en el paquete: https://huggingface.co/1c99/medgemma-2-p150/resolve/main/code/tt_medgemma2/samples/vqa_rad_test_0000.png
