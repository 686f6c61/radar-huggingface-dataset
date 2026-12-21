# AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp es un paquete de pesos GGUF de Qwen/Qwen3.8-Flash-Next optimizado por AXERA-TECH para ejecutarse en el acelerador NPU AX8860 / AX8860P (placa A256S Kit) mediante `llama.cpp` con el backend `ggml-axera`. El modelo base es un transformer MoE multimodal (texto e imagen) de 125B parametros totales con 6B activos por token, 48 capas con atencion hibrida GDN/QSA, 512 expertos con 10 activados por token y una ventana de contexto de hasta 256K tokens.

La relevancia de esta ficha no esta en el modelo base, sino en la integracion: demuestra la ejecucion de un MoE de 125B en un SoC de borde con 128 GB de memoria unificada (16 GiB OS + 112 GiB CMM), usando cuantizacion FP8, carga directa de 4 shards GGUF a memoria CMM sin copia intermedia en disco, decodificacion especulativa DFlash2 en el propio NPU y un servidor compatible con la API de OpenAI con hasta 8 peticiones concurrentes.

El repositorio ocupa 279,8 GB en el Hub y los metadatos declaran 179.551.100.544 parametros. El pipeline es `image-text-to-text`, la libreria `llama.cpp` y los idiomas declarados en la model card son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida GDN/QSA, 48 capas, multimodal (texto + imagen) |
| Parametros totales | 125B (179.551.100.544 segun metadatos del Hub) |
| Parametros activos | ~6B por token (10 de 512 expertos) |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | FP8 (pesos GGUF); se menciona NVFP4 en las etiquetas del repositorio |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF en 4 shards, disenado para carga directa en CMM |
| Dispositivo objetivo | AX8860 / AX8860P, SDK V0.9.0 o superior (probado con V0.11.0) |
| Memoria requerida | 128 GB (16 GiB OS + 112 GiB CMM) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura Mixture-of-Experts de 48 capas con atencion hibrida que combina GDN (atención lineal/recurrente) y QSA, 512 expertos con 10 activados por token, y capacidades multimodales de entrada de texto e imagen (se menciona un codificador ViT en el servidor de inferencia). La ventana de contexto alcanza 256K tokens.

La ficha de AXERA-TECH no documenta el proceso de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o etapas de postentrenamiento. Las innovaciones tecnicas documentadas se refieren a la pila de inferencia: decodificacion especulativa DFlash2 con kernel draft no causal de 5 capas en NPU (~5,4 ms por 7 tokens propuestos) y un kernel de verificacion fusionado `Verify8 v3` sobre las 48 capas (~58,7 ms, 177-185 GB/s de ancho de banda discreto efectivo), con un mecanismo de compuerta adaptativa que evita degradar el rendimiento cuando la tasa de aceptacion es baja. Ademas, se describe una cache PLE de 10,125 GiB en CMM para filas calientes del vocabulario, con tasa de acierto del 40% al 94%, y un pool KV dinamico paginado (`-kvu`) para concurrencia.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y matematicas: la model card reporta ~97,7 t/s en derivaciones matematicas con decodificacion especulativa.
- Generacion de codigo: ~96,1-101,2 t/s en escenarios de codigo.
- Generacion de HTML y SVG animado.
- Entrada de imagen (pipeline `image-text-to-text`): descripcion e interpretacion de imagenes via ViT.
- Modo de razonamiento configurable (`--reasoning off`, `on`, `auto`) con niveles de esfuerzo (`low` recomendado para agentes); la card menciona etiquetas think para este modo.
- Soporte de agentes y tool calling: la model card recomienda el perfil `agent-think-low` para Agent / MCP / WorkBuddy.
- Concurrencia multiusuario: hasta 8 peticiones simultaneas con pool KV compartido.
- Contexto largo: recuperacion exacta en pruebas de "aguja en un pajar" a 60K, 200K y 250K tokens (100% de recall segun la card).
- Cache de prefijos multirronda con LCP y RAM cache (100% de acierto reportado).

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multiturno con contexto de hasta 256K tokens y cache de prefijos, lo que permite reutilizar el historial sin recalcular el prompt completo en cada turno.
- Generacion de codigo en produccion: con ~96-101 t/s en tareas de codigo y soporte de tool calling, puede integrarse en pipelines de asistencia de programacion o revision automatica de cambios.
- Agentes autonomos y orquestacion MCP: el perfil `agent-think-low` (128K de contexto, razonamiento ligero, DFlash2 con `n_max=5`) esta pensado para bucles de razonamiento en varios pasos con llamadas a herramientas.
- Analisis de documentos extensos en el borde: con 256K de contexto y recall del 100% en pruebas de aguja en un pajar a 250K, es adecuado para resumen y preguntas sobre contratos, informes o expedientes sin salir del dispositivo.
- Procesamiento de imagenes en local: la entrada multimodal permite describir imagenes o extraer informacion de capturas en entornos sin conexion a la nube.
- Servicio multiusuario en una placa unica: los perfiles `multi-4` y `multi-8` ofrecen 93,2 t/s agregados con 4 usuarios y 125,7 t/s con 8, adecuados para un servidor de inferencia departamental sobre hardware de borde.
- Generacion de graficos y material visual: la card reporta 53,2-58,3 t/s en la generacion de animaciones SVG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son mediciones de rendimiento de inferencia en placa AX8860P / A256S Kit (LPDDR5X-8533, 16 GiB OS + 112 GiB CMM, SDK V0.11.0, `--reasoning off`, temperatura 0 salvo indicacion):

| Escenario | Sin especulacion | Con DFlash2 (`n_max=7`) | Mejora |
|---|---:|---:|---:|
| Codigo (`short`) | 36,2 t/s | 96,1 t/s (neto 98,9-101,2) | 2,65x-2,80x |
| Matematicas (`maclaurin_t0`) | 37,6 t/s | 97,7 t/s | 2,60x |
| Muestreo no greedy (`T=0.6`) | 37,6 t/s | 85,0 t/s | 2,26x |
| SVG animado | 37,4 t/s | 53,2 t/s (neto 58,3) | 1,42x-1,56x |
| Resumen 2K | 37,6 t/s | 50,3 t/s | 1,34x |
| Resumen 4K | 37,6 t/s | 50,9 t/s | 1,35x |
| Resumen 8K | 38,0 t/s | 47,7 t/s (adaptativo 49,7) | 1,25x-1,31x |
| Aguja en un pajar 60K | 37,4 t/s | 48,6 t/s | 1,30x |
| Continuacion libre en chino | 37,3 t/s | 36,1 t/s | 0,97x |
| Media de 9 escenarios | 37,4 t/s | 62,8 t/s | 1,68x |

Datos adicionales de la model card:

| Dimension | Resultado |
|---|---|
| Prefill (sin especulacion) | 1.337 t/s a 8K; 1.212 t/s a 4K |
| Prefill 60K / 200K / 250K | 1.053 / 872 / 849 t/s |
| Decode 250K ventana completa | 33,2 t/s |
| Concurrencia 4 | 93,2 t/s agregados (25,3 t/s por usuario) |
| Concurrencia 8 | 125,7 t/s agregados (16,7 t/s por usuario); sin especulacion 81,9-86,6 t/s |
| Arranque en frio | 62-66 s, con incremento de memoria OS de 1,31 GiB |
| CMM en ejecucion (`-np 8 -c 262144`) | 91,5 de 112 GiB |

## Requisitos de hardware

- No cabe en GPU de consumo: el paquete requiere una placa AX8860 / AX8860P con 128 GB de memoria (16 GiB OS + 112 GiB CMM) y SDK V0.9.0 o superior.
- El repositorio ocupa 279,8 GB; se recomienda almacenarlo en una SSD NVMe.
- El binario de inferencia es `llama.cpp` con el backend `ggml-axera`; no hay despliegue documentado en vLLM, TGI, Ollama ni llama.cpp estandar sobre CPU/GPU.
- Opciones de despliegue: scripts `run.sh` (servidor compatible con OpenAI en el puerto 8080, modo completado, modo interactivo, inferencia de imagen) y `ax-model-manager` >= v0.8.5 con 7 perfiles predefinidos (`default`, `agent-think-low`, `long-256k`, `long-256k-think`, `multi-4`, `multi-8`, `multi-8-256k`).
- Latencia y throughput: ver la tabla de benchmarks; el prefill alcanza 1.337 t/s a 8K y el decode entre 36,2 y 101,2 t/s segun escenario y especulacion.
- El arranque en frio tarda 62-66 s y la carga es por streaming directo de los 4 shards GGUF a CMM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas frente a otras implementaciones de Qwen3.8-Flash-Next ni frente a otros MoE de tamano similar; los unicos puntos de referencia son las cifras propias con y sin decodificacion especulativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp | 125B totales / ~6B activos | 256K | No disponible | Hugging Face (GGUF, 4 shards) |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | 256K | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no puede asumirse uso comercial sin verificar los terminos del modelo base Qwen/Qwen3.8-Flash-Next.
- El modelo esta acoplado al hardware AX8860 / AX8860P y al backend `ggml-axera`; no hay evidencia de que los shards GGUF funcionen en `llama.cpp` estandar sobre GPU o CPU.
- Los idiomas documentados son solo chino e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El rendimiento depende fuertemente del perfil elegido: en continuacion libre en chino la decodificacion especulativa no aporta mejora (0,97x) y el modo de razonamiento se recomienda desactivado por defecto para maximizar velocidad.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni tasas de error en tareas abiertas.
- Los benchmarks publicados son mediciones de throughput y de recall en aguja en un pajar, no evaluaciones de calidad de respuesta; no sustituyen a MMLU, HumanEval o GSM8K.
- El consumo de memoria es elevado: 91,5 de 112 GiB de CMM con 8 usuarios y 256K de contexto, lo que deja poco margen para cargas adicionales.
- El arranque en frio de 62-66 s y el tamano de 279,8 GB del repositorio complican despliegues con reinicios frecuentes.
- Los archivos descargados del Hub no incluyen permisos de ejecucion; los scripts deben invocarse con `sh`.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Herramienta de configuracion de memoria: https://github.com/AXERA-TECH/ax-config
- Gestor de modelos: https://github.com/AXERA-TECH/ax-model-manager
