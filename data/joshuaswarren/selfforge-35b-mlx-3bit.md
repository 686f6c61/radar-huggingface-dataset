# joshuaswarren/SelfForge-35B-MLX-3bit

## Resumen

SelfForge-35B-MLX-3bit es la cuantizacion en 3 bits para MLX del modelo SelfForge-35B gen-3.2, desarrollado por joshuaswarren. Se trata de un modelo de pesos abiertos orientado a programacion y trabajo de ingenieria de sistemas (kernels de GPU, codigo de bajo nivel), entrenado mediante un bucle automatizado de auto-mejora sobre tareas reales de ingenieria de sistemas. La arquitectura es un transformer MoE de tipo Qwen4 con aproximadamente 3B de parametros activos, segun indica la configuracion del paquete.

El modelo esta empaquetado especificamente para Macs con Apple Silicon de 32 GB de memoria unificada, con un tamano de repositorio de 24,7 GB repartido en cinco shards de safetensors y una cuantizacion de grupo de 3,505 bits por peso. Su relevancia radica en que permite ejecutar localmente un modelo de codigo de 35B en hardware de consumo de Apple sin depender de la nube, con pico de memoria de aproximadamente 25 GB durante una generacion de 60 tokens. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo Qwen4, `qwen4_exp` en config.json) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun config.json citado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (cuantizacion de grupo MLX, 3,505 bits por peso); existe variante 4-bit del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 3B de parametros activos sobre un total de 35B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se indica es que SelfForge-35B fue entrenado mediante un bucle automatizado de auto-mejora ("self-improvement loop") sobre trabajo real de kernels de GPU e ingenieria de sistemas, lo que explica su especializacion en generacion de codigo de bajo nivel.

Esta version concreta es una cuantizacion de grupo en 3 bits realizada con mlx-lm, que reduce el modelo base a 24,7 GB. El tokenizador y la plantilla de chat son los oficiales de Qwen4. La implementacion del tipo de modelo `qwen4_exp` requiere mlx-lm instalado desde git main (0.32.3.dev30 o superior); las versiones de PyPI hasta 0.32.2 fallan al cargar con el error "Model type qwen4_moe not supported". Tambien carga en oMLX y mlx-serve.

## Capacidades

- Generacion de codigo en Python, SQL y CUDA, verificado por el autor en entorno limpio.
- Razonamiento y generacion de texto conversacional (pipeline text-generation).
- Especializacion en kernels de GPU e ingenieria de sistemas de bajo nivel.
- Modo conversacional con plantilla de chat oficial de Qwen4.
- Servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- Capacidades multilingues: solo ingles declarado.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones, consultas SQL y kernels CUDA directamente en un Mac de 32 GB con Apple Silicon, sin conexion a la nube, usando `mlx_lm.chat` o el servidor local compatible con OpenAI.
- Integracion en editores y pipelines de desarrollo: al exponer un endpoint compatible con OpenAI en `127.0.0.1:8080`, puede conectarse a extensiones de IDE o herramientas de autocompletado que hablen ese protocolo.
- Generacion de kernels CUDA y codigo de sistemas: su entrenamiento sobre trabajo real de kernels de GPU lo hace adecuado para prototipar codigo de bajo nivel en entornos de investigacion sin GPU en red.
- Prototipado offline en portatiles: para desarrolladores que trabajan sin conectividad o con restricciones de confidencialidad, ejecutar el modelo en local evita enviar codigo propietario a servicios externos.
- Experimentacion con cuantizacion y despliegue MLX: util como referencia practica para evaluar el equilibrio calidad/memoria de una cuantizacion de 3 bits frente a la variante de 4 bits del mismo autor.
- Servidor de inferencia personal en Mac Studio: con ~14-20 tok/s en un Mac Studio M1 Ultra de 128 GB, es viable para uso interactivo individual y tareas por lotes pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio canonico de SelfForge-35B para benchmarks y changelog generacional, pero no incluye cifras. El unico dato de rendimiento reportado es de ~14-20 tokens por segundo en un Mac Studio M1 Ultra de 128 GB con el paquete de 3 bits, y un pico de memoria de ~25 GB durante una generacion de 60 tokens.

## Requisitos de hardware

- VRAM/memoria unificada: ~24,7 GB de pesos; pico de ~25 GB durante generacion de 60 tokens. Disenado para Macs de 32 GB de Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). Verificado en Mac Studio M1 Ultra de 128 GB. No es un formato para GPU NVIDIA (para ello existe la variante GGUF del modelo base).
- Cabe en GPU de consumo: si, en Macs de 32 GB o mas; en 48-64 GB+ el autor recomienda la variante 4-bit (~31,7 GB) por mejor calidad por GB.
- Opciones de despliegue: mlx-lm (desde git main, no PyPI), oMLX, mlx-serve; servidor local compatible con OpenAI via `mlx_lm.server`.
- Latencia y throughput: ~14-20 tok/s en Mac Studio M1 Ultra de 128 GB (generacion de codigo). No hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SelfForge-35B-MLX-3bit | 35B (MoE, ~3B activos) | no disponible | MLX safetensors 3-bit | Apache 2.0 | 24,7 GB, para Macs de 32 GB |
| SelfForge-35B-MLX-4bit | 35B (MoE, ~3B activos) | no disponible | MLX safetensors 4-bit | Apache 2.0 | ~31,7 GB, recomendado para 48-64 GB+ |
| SelfForge-35B (base) | 35B (MoE, ~3B activos) | no disponible | safetensors / GGUF | Apache 2.0 | Repositorio canonico con benchmarks y quants GGUF para NVIDIA |

No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de otras familias; no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La cuantizacion de 3 bits introduce perdida de calidad frente al modelo base y a la variante 4-bit; el autor recomienda 4-bit cuando la memoria lo permite.
- Requiere mlx-lm desde git main; las versiones de PyPI hasta 0.32.2 no cargan el tipo `qwen4_exp`.
- Exclusivo de Apple Silicon y macOS; no es desplegable en GPU NVIDIA en este formato.
- Riesgo de alucinacion en generacion de codigo no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Recuento de parametros no verificado por la plataforma; el tamano de 35B proviene del nombre y de la configuracion citada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y del tokenizador Qwen4.
- Modelo con pocas descargas (145) y likes (2): ecosistema y validacion comunitaria limitados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-3bit
- Modelo base canonico: https://huggingface.co/joshuaswarren/SelfForge-35B
- Variante 4-bit: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Pagina de patrocinio del autor: https://joshuawarren.com/sponsors
