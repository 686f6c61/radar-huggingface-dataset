# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen4-35B-A3B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo Qwen4-35B-A3B (arquitectura Mixture of Experts de 256 expertos con 8 activos, y 35B de parametros) sobre los aceleradores NPU AX8860 y AX8860P de AXERA mediante una integracion de llama.cpp con backend ggml-axera. El modelo base es multimodal (image-text-to-text), soporta contextos de hasta 256K tokens y esta orientado a inferencia local en placa con memoria LPDDR5X y CMM.

El paquete anade tecnicas de optimizacion especificas para NPU: decodificacion especulativa DFlash2 integrada en el propio acelerador (kernel draft de 5 capas y kernel Verify8 de 40 capas fusionadas), cache de prefijos multirronda con LCP y RAM Cache, y cuantizacion NVFP4/Q4E. Segun la model card del autor, esto permite alcanzar entre 61 y 209,5 tokens/s en un solo usuario segun la tarea, y 341-401 tokens/s agregados con 4 peticiones concurrentes.

Su relevancia actual radica en que demuestra un caso de produccion de un MoE grande (56,4 mil millones de parametros almacenados) ejecutado integramente en un SoC de borde con 64 GiB de CMM, con servidor compatible con la API de OpenAI y seis perfiles preconfigurados para distintos compromisos de contexto, concurrencia y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 256 expertos con 8 activos; multimodal image-text-to-text |
| Parametros totales | 56.376.731.520 (56,4B, segun metadatos del Hub) |
| Parametros activos | 35B-A3B: 8 expertos activos de 256; el numero exacto de parametros activos no esta detallado en la informacion disponible |
| Longitud de contexto | Hasta 256K tokens (262.144); perfiles por defecto de 32K y 128K |
| Tipos de cuantizacion | NVFP4 / Q4E (PLE en CMM o en SSD via page cache); GGUF como formato de empaquetado |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (unico fichero con carga directa a CMM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos y 8 activos por token, lo que reduce el coste de computo por token respecto a un modelo denso de tamano equivalente. El paquete de AXERA no modifica los pesos del modelo base, sino que los cuantiza a NVFP4/Q4E y los empaqueta en un unico GGUF que se carga de forma directa en la memoria CMM del NPU, eliminando los 20,8 GB de ficheros `.bin` offline que requerian las versiones anteriores (el tamano del repositorio baja de 70,2 a 49,3 GB y el arranque en frio pasa de ~42 s a ~15-20 s).

Sobre esa base, AXERA anade tres innovaciones tecnicas destacadas. La primera es DFlash2, una decodificacion especulativa ejecutada en el propio NPU: un kernel draft de 5 capas (~3,2 ms) propone 7 tokens por paso y un kernel Verify8 fusionado de 40 capas valida 8 posiciones en paralelo, con un mecanismo adaptativo que revierte a decodificacion nativa cuando la tasa de aceptacion cae o la entropia es alta. La segunda es una cache de prefijos multirronda basada en LCP y RAM Cache, con puntos de control de 61,6 MiB, que reduce el TTFT de 10,1 s a 590 ms en continuaciones sobre 23,5K tokens. La tercera es un pool unificado de KV cache (`-kvu`) que permite servir 8 peticiones concurrentes con 256K de contexto ocupando 28 GB de CMM, y una tabla de embeddings n-gram (PLE) de 20,3 GiB que puede mantenerse residente o dejarse en page cache de SSD.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles, con soporte de razonamiento matematico y generacion de codigo (se miden 209,5 t/s en derivaciones matematicas y 168 t/s en generacion de SVG).
- Comprension de imagenes: el pipeline declarado es image-text-to-text y se documenta el ejemplo `sh run.sh -i bus.jpg "请描述这张图片。"`.
- Tool calling y function calling: la model card documenta un perfil `agent-think-low` recomendado para Agent, MCP y WorkBuddy, con velocidades de 122-150 t/s en llamadas a herramientas con gramatica activada.
- Razonamiento multi-paso y modo de pensamiento configurable (`--reasoning off`, `on/low`, `auto`), con etiquetas think en el formato de chat.
- Contexto largo de hasta 256K tokens con 100% de recuperacion en pruebas de aguja en un pajar entre 31K y 200K.
- Servicio multiusuario: 1, 4 u 8 peticiones concurrentes con KV cache unificada.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), con soporte de plantillas Jinja.

## Casos de uso

- Atencion al cliente automatizada en dispositivo: con 128K de contexto y cache LCP, el modelo mantiene conversaciones multi-turno largas y reduce el TTFT a 186-299 ms al retomar sesiones de 56K-86K tokens, lo que hace viable un asistente local sin depender de la nube.
- Agentes de codigo y llamadas a herramientas: el perfil `agent-think-low` combina 128K de contexto, razonamiento ligero y DFlash2 para alcanzar 122-150 t/s con gramatica activada, adecuado para bucles de tool calling en pipelines de CI/CD o asistentes de edicion de codigo.
- Generacion de codigo en produccion: con 112,5 t/s a 128K y 85,5 t/s a 255K de contexto, el modelo puede generar codigo condicionado por repositorios completos en un entorno de borde sin GPU dedicada.
- Analisis de documentos extensos con imagenes: al ser multimodal y soportar 256K tokens, permite resumir informes, contratos o manuales tecnicos con figuras, manteniendo todo el documento en una sola ventana.
- Despliegue multiusuario en servidor de borde: con `-np 4` o `-np 8` y KV cache unificada, un unico AX8860P puede servir 4 u 8 usuarios concurrentes con 341-401 t/s agregados, util en entornos industriales o de oficina sin infraestructura cloud.
- Razonamiento matematico asistido: la decodificacion especulativa DFlash2 alcanza 209,5 t/s con 85,8% de aceptacion en derivaciones simbolicas, lo que permite iterar sobre demostraciones paso a paso de forma interactiva.
- Asistentes de voz o chat de baja latencia: el arranque en frio de 15-20 s y el TTFT de cientos de milisegundos con cache de prefijos permiten integrar el modelo en interfaces conversacionales locales con requisitos de privacidad.

## Benchmarks y rendimiento

Los datos siguientes provienen de las mediciones publicadas por el autor en la model card, realizadas sobre AX8860P / A256S Kit (4 nucleos NPU, LPDDR5X-8533, 64 GiB CMM, SDK V0.12.0) con `--jinja --reasoning off` y temperatura 0 salvo indicacion.

| Escenario | Configuracion | Rendimiento |
|---|---|---|
| Matematica (serie de Maclaurin) | DFlash2 activado | 209,5 t/s (3,43x, aceptacion 85,8%) |
| Generacion de codigo (SVG) | DFlash2 activado | 168,0 t/s (2,72x, aceptacion 66,6%) |
| Pregunta tecnica en chino | DFlash2 activado | 101,8 t/s (1,63x, aceptacion 32,4%) |
| Prosa tecnica en ingles | DFlash2 activado | 61,3 t/s (0,98x, gating adaptativo) |
| Llamada a herramienta (Agent) | tools + grammar, temp 0.0-1.0 | 122,3-150,2 t/s |
| Prefill 4K / 8K / 32K | Sin especulacion | 3.245 / 3.111 / 2.610 t/s |
| Decode corto / 32K | Sin especulacion | 63,5 / 60,6 t/s |
| Prefill 128K / 255K | 256K activado | 1.903 / 1.714 t/s |
| Generacion de codigo 1K en 128K / 255K | DFlash2 | 112,5 / 85,5 t/s |
| 4 peticiones concurrentes | `-np 4` | 341-401 t/s agregados (87-109 t/s por usuario) |
| 8 peticiones concurrentes | `-np 8` | 212-377 t/s agregados (sin especulacion 174-181 t/s) |
| Recuperacion en 31K-200K | Aguja en pajar | 100% de acierto |
| TTFT en continuacion de 23,5K | LCP + RAM Cache | 10,1 s -> 590 ms |
| Consumo de KV cache a 256K | Pool unificado | 5,2 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son mediciones de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- Plataforma objetivo: placas AX8860 / AX8860P con SDK V0.9.0 o superior (validado en V0.12.0). No se documenta ejecucion en GPU convencional.
- Memoria: 64 GiB de CMM con LPDDR5X-8533 en la configuracion de referencia; compatible con placas de 48 GiB CMM y LPDDR5X-7500.
- Peso en memoria: el GGUF ocupa 49,3 GB tras eliminar los ficheros `.bin`; la tabla de embeddings PLE anade 20,3 GiB si se mantiene residente (`PLE_CMM=auto`) o se sirve desde page cache de SSD con `GGML_AXERA_Q4E_PLE_CMM=0`.
- KV cache: 5,2 GB para 256K en un solo usuario; 28 GB de CMM para el perfil `multi-8-256k` con 8 concurrentes.
- Arranque: ~14,9 s con `llama-completion` y ~20,0 s con `run.sh -s` en modo `PLE_CMM=0`, con pico de memoria del sistema operativo de 1,72 GiB.
- Despliegue: llama.cpp con backend ggml-axera, servidor compatible con OpenAI, y gestion mediante `ax-model-manager` >= v0.8.5 (v0.8.6 con Web UI para cambiar `PLE_CMM`).
- No cabe en GPU de consumo: el modelo requiere la NPU AX8860 y su memoria CMM, por lo que no aplica la comparativa habitual de VRAM en RTX 4090 o similar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AX8860-llama.cpp | 56,4B totales (MoE 256/8) | 256K | no disponible | NPU AX8860 / AX8860P | Cuantizado NVFP4/Q4E, DFlash2, multimodal |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | no disponible en la informacion | no disponible | GPU generica | Modelo base sin cuantizar; referencia del paquete AXERA |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Derivado del base | no disponible | no disponible | GPU generica | Cabezal de decodificacion especulativa usado por AXERA |

La informacion disponible no permite comparar con otras alternativas de la misma categoria (por ejemplo, otros MoE de ~35B activos) ni con paquetes de despliegue equivalentes en otras plataformas de borde; se indica como no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base y del paquete antes de produccion.
- Hardware propietario: solo funciona en placas AX8860 / AX8860P con SDK V0.9.0 o superior; no hay ruta de ejecucion en GPU o CPU documentada.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta medido y podria degradarse.
- Los benchmarks publicados miden velocidad, no calidad; no hay datos de MMLU, HumanEval o GSM8K que permitan evaluar la precision del modelo.
- La decodificacion especulativa DFlash2 depende de la tasa de aceptacion: en textos de alta entropia (prosa tecnica en ingles) el rendimiento cae a 0,98x, por lo que la ganancia no es uniforme.
- El modo de razonamiento esta desactivado por defecto en los benchmarks; las cifras de velocidad no incluyen el coste de las etiquetas think.
- La carga completa del PLE anade 20,3 GiB de CMM y ~22 s de arranque; en placas de 48 GiB puede ser necesario usar `PLE_CMM=0` y aceptar acceso a SSD.
- La cuantizacion NVFP4/Q4E introduce perdida de precision respecto al modelo base; no se documenta una evaluacion de degradacion de calidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se han publicado tasas de error ni evaluaciones de fidelidad.
- El paquete se actualiza con frecuencia (creado el 2026-12-04, actualizado el 2026-12-20) y las cifras de rendimiento corresponden a commits concretos (`320d29834` / `08b4527`); conviene fijar version.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabezal de decodificacion especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Gestor de despliegue ax-model-manager: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles: README_EN.md dentro del repositorio del modelo
