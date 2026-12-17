# mando2222/moss-image-omni

## Resumen

MOSS-Image Omni es un paquete delgado (thin bundle) de tipo `vllm-omni` publicado por el usuario mando2222 que permite servir el modelo de generacion de imagenes OpenMOSS-Team/MOSS-Image-Base sobre hardware Tenstorrent, concretamente dos tarjetas Blackhole p150a. No contiene pesos propios: el repositorio tiene un tamano de 0.0 GB y apunta a los pesos originales de MOSS-Image-Base. Su funcion es portar el modelo a la pila `ttnn` (ttnn_moss) e integrarlo en el plugin de vLLM para Tenstorrent mediante la ruta `vllm serve --omni`.

El paquete resuelve un problema de despliegue: ejecutar un modelo de difusion transformer (DiT) de generacion texto-a-imagen en aceleradores Tenstorrent en lugar de GPUs NVIDIA, exponiendo una API compatible con OpenAI Images. Es relevante para equipos que evaluan alternativas de hardware para inferencia generativa y necesitan un punto de entrada reproducible con `tt-model serve`.

La informacion disponible no incluye detalles del modelo base (parametros, contexto, licencia ni idiomas), ya que la model card se centra exclusivamente en el despliegue en Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) del modelo base MOSS-Image-Base; inferencia con atencion qkv-head fusionada y chunk de flash-SDPA de 256 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no incluidos en el repo (bundle de 0.0 GB); apunta a los pesos de OpenMOSS-Team/MOSS-Image-Base |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: es un thin bundle v6 de tipo `vllm-omni` que incluye el port a `ttnn` (ttnn_moss) y la clase de pipeline de vLLM-Omni. El modelo base es un DiT de generacion texto-a-imagen que, en esta configuracion, se ejecuta con paralelismo tensorial sobre una malla 1x2 de dos tarjetas Blackhole p150a (`MOSS_MESH=1x2`).

La configuracion de inferencia usa la ruta de atencion qkv-head fusionada (`MOSS_DIT_FUSED_HEADS=1`) y un chunk de flash-SDPA de 256 (`MOSS_DIT_SDPA_CHUNK=256`). Requiere firmware tt-metal 0.80.0 y la version de SFPI que declara ttnn 0.80.0. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo base.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image).
- API compatible con OpenAI Images (`/v1/images/generations`) con parametros de prompt, tamano (`1024x1024`), semilla (`seed`) y formato de respuesta (`b64_json`).
- Ejecucion en aceleradores Tenstorrent Blackhole mediante el plugin de vLLM para Tenstorrent.
- Reutilizacion de kernels compilados para un mismo tamano de imagen tras la primera peticion.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en infraestructura Tenstorrent: servir MOSS-Image-Base en dos Blackhole p150a con `tt-model serve` para producir imagenes 1024x1024 desde prompts de texto sin depender de GPUs NVIDIA.
- Evaluacion de hardware alternativo: medir latencia y throughput reales de un DiT en Blackhole (aproximadamente 126 s por imagen 1024x1024 en caliente a 50 pasos) para comparar con despliegues en GPU.
- Integracion en pipelines con API OpenAI: al exponer `/v1/images/generations`, el modelo puede conectarse a clientes y orquestadores que ya hablan el estandar OpenAI Images sin cambios de codigo.
- Generacion reproducible con semilla: el parametro `seed` permite regenerar la misma imagen para pruebas de regresion o comparativas de calidad entre versiones del bundle.
- Prototipado de aplicaciones creativas: generacion de ilustraciones, fondos o conceptos visuales a partir de descripciones textuales en un entorno controlado y on-premise.
- Banco de pruebas de portabilidad: validar el port `ttnn_moss` y la clase de pipeline vLLM-Omni antes de adoptar el modelo base en produccion sobre Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la latencia de inferencia: una peticion 1024x1024 en caliente con los 50 pasos por defecto tarda aproximadamente 126 s de extremo a extremo en dos tarjetas Blackhole p150a. La primera peticion para un tamano de imagen compila kernels y tarda varios minutos.

## Requisitos de hardware

- Dos tarjetas Tenstorrent Blackhole p150a (el DiT se ejecuta con paralelismo tensorial en malla 1x2).
- Firmware tt-metal 0.80.0 y la version de SFPI que declara ttnn 0.80.0.
- No cabe en GPU consumer: el bundle esta disenado exclusivamente para Tenstorrent Blackhole.
- Despliegue mediante `tt-model serve <repo>`, que instala el bundle en un venv propio y sirve en el puerto 20000 (o el siguiente libre).
- Latencia: aproximadamente 126 s por imagen 1024x1024 en caliente a 50 pasos; la primera peticion de cada tamano tarda varios minutos por compilacion de kernels.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Hardware | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mando2222/moss-image-omni | 2x Tenstorrent Blackhole p150a | no disponible | no disponible | no disponible | Hugging Face (bundle sin pesos) |
| OpenMOSS-Team/MOSS-Image-Base | GPU (no especificado) | no disponible | no disponible | no disponible | Hugging Face (pesos upstream) |
| Otros modelos text-to-image | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base upstream, ya que la informacion proporcionada no incluye datos de otros modelos de generacion texto-a-imagen ni sus especificaciones.

## Limitaciones y advertencias

- El repositorio no contiene pesos (0.0 GB): es un bundle de despliegue que depende de los pesos de OpenMOSS-Team/MOSS-Image-Base.
- Requiere hardware especifico (dos Blackhole p150a) y versiones concretas de firmware (tt-metal 0.80.0), lo que limita su portabilidad.
- La primera peticion para cada tamano de imagen compila kernels y tarda varios minutos, lo que afecta al arranque en frio.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- No se documentan sesgos, riesgos de alucinacion visual ni limitaciones de idioma del modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-17, por lo que no hay evidencia de uso en produccion ni soporte comunitario.
- La latencia de aproximadamente 126 s por imagen puede ser insuficiente para aplicaciones interactivas en tiempo real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mando2222/moss-image-omni
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
