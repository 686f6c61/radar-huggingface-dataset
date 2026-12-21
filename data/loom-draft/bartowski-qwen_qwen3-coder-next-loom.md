# loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom

## Resumen

Qwen_Qwen3-Coder-Next (Q4_K_M) for AMD Loom es un paquete de despliegue en formato Loom (`.loom` y un `model.json` de tarjeta) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3-Coder-Next-GGUF`, en su variante Q4_K_M. El modelo subyacente es Qwen3-Coder-Next, un modelo orientado a programación de la familia Qwen3, distribuido bajo licencia MIT.

El paquete no es un modelo nuevo ni un fine-tune: reempaqueta los pesos GGUF originales en programas Loom compatibles con el runtime `hrx-loom` sobre GPUs AMD (ROCm), con pruebas de rendimiento realizadas en Strix Halo a 85 W. Es relevante porque permite ejecutar un modelo de código de gran tamaño en hardware AMD de consumo o integrado mediante un runtime alternativo a llama.cpp, con comparativas directas frente a `llamacpp-rocm/b1412`.

El repositorio es un borrador (autor `loom-draft`), con 53 descargas y 0 likes en el momento de la consulta, y el propio autor advierte de que los programas requieren una revisión concreta de `hrx-loom` todavía no publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-Coder-Next; no se detalla en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom se genera a partir de `Qwen_Qwen3-Coder-Next-Q4_K_M.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tool calling | no determinado |
| Decodificación especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |
| Entrada de imagen / audio | no aplicable |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros, el volumen de tokens de entrenamiento ni el proceso de alineación (RLHF/DPO) del modelo base Qwen3-Coder-Next en la documentación proporcionada. El paquete Loom no modifica los pesos: únicamente los reempaqueta mediante `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime. La generación es puramente mecánica ("the generator alone, no LLM in the loop").

La innovación técnica relevante está en el runtime, no en el modelo: `loom-serve` expone una API compatible con OpenAI, admite `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de un backing elástico creciente). La decodificación especulativa no está disponible porque el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto y código: heredadas del modelo base Qwen3-Coder-Next (no detalladas en la información disponible).
- Servidor HTTP con endpoint `/v1/chat/completions` de estilo OpenAI, invocable con `curl` o clientes compatibles.
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y repositorios medianos.
- Concurrencia limitada a una petición simultánea en el preset publicado.
- Límite de 4.096 tokens de salida por petición.
- Tool calling / function calling: no determinado en la información proporcionada.
- Modo de razonamiento o etiquetas think: no aplicable según la tabla de características del autor.
- Entrada de imagen y audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en estación de trabajo AMD: servir el modelo con `loom-serve` en una GPU Strix Halo y consumirlo desde un IDE o CLI mediante el endpoint `/v1/chat/completions`, aprovechando los ~54 tok/s de decodificación en contexto corto medidos por el autor.
- Procesamiento de documentos largos de hasta ~32k tokens: el modelo mantiene ~39 tok/s de decodificación tras un contexto de 32k y ~692 tok/s de prefill en documentos de 32k, lo que permite resumir o analizar ficheros extensos en una sola petición.
- Evaluación de runtimes alternativos a llama.cpp en ROCm: el paquete incluye comparativas frente a `llamacpp-rocm/b1412` con la misma GGUF, útil para equipos que quieran medir Loom en su propio hardware antes de adoptarlo.
- Prototipado local en Lemonade: `lemonade pull loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom` permite integrar el modelo en el flujo de Lemonade para pruebas de generación de código sin infraestructura cloud.
- Reproducción de benchmarks en CI: el autor publica el job de DevLab Dispatch (run 50538256383) y los datos brutos en `info.json`, lo que facilita replicar las mediciones en pipelines internos.
- Despliegue en entornos con requisito de licencia permisiva: al ser MIT, el paquete puede integrarse en productos comerciales sin restricciones copyleft, siempre que se cumpla la atribución.
- No es adecuado para servicios con múltiples usuarios concurrentes: el preset solo admite 1 petición simultánea.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con la misma GGUF y los mismos prompts. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 54,1 | +6 % | no disponible |
| Decode tok/s, contexto 2k | 52,6 | +5 % | no disponible |
| Decode tok/s, contexto 32k | 39,0 | -9 % | no disponible |
| Prefill tok/s, documento 1k | 739,5 | -21 % | no disponible |
| Prefill tok/s, documento 2k | 804,6 | -18 % | no disponible |
| Prefill tok/s, documento 8k | 786,6 | -22 % | no disponible |
| Prefill tok/s, documento 16k | 783,2 | -16 % | no disponible |
| Prefill tok/s, documento 32k | 691,6 | -17 % | no disponible |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no disponible |

Metodología declarada: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para `decode_2k` y una para el resto), sin ajuste fino en ninguno de los dos motores, decodificación especulativa desactivada en ambos (sin cabeza MTP ni drafter), y un margen dentro de ±3 % considerado empate. Loom se cronometra desde el cliente y llama.cpp desde su servidor. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-19 en el runner X2-LA05-S01-D01, Linux, con `loom-serve` de `loom-port 85a695125d` (`hrx-system cffb8e5`). El roofline no se calculó ("not computed").

En cuanto a corrección, la tabla de compuertas del autor marca `kernel_tests`, `golden`, `compare` y `kl` como "no evidence" (sin evidencia), lo que significa que no se ha verificado la equivalencia numérica frente a llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del tamaño del modelo base Qwen3-Coder-Next, que no se detalla.
- GPU objetivo: AMD Strix Halo (ROCm), plataforma sobre la que se han realizado todas las mediciones.
- GPUs recomendadas: no disponibles; el paquete está orientado a GPUs AMD con ROCm, no a NVIDIA.
- Cabe en GPU de consumo: sí, en Strix Halo (APU de AMD con memoria unificada), según las pruebas del autor.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` o compilado desde `loom-port` commit `85a695125d`), Lemonade (`lemonade pull`) y `loom-fetch` para descarga. llama.cpp se usa solo como referencia de comparación, no como runtime del paquete.
- Latencia y throughput estimados: 54,1 tok/s de decodificación en prompt corto, 52,6 tok/s a 2k de contexto, 39,0 tok/s a 32k, y prefill entre 691,6 y 804,6 tok/s según el tamaño del documento, todo a 85 W en Strix Halo.
- Advertencia de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom | no disponible | 40.960 tokens por petición | 54,1 tok/s decode (Strix Halo, 85 W); prefill 691,6-804,6 tok/s | MIT | Hugging Face (53 descargas, 0 likes) |
| bartowski/Qwen_Qwen3-Coder-Next-GGUF | no disponible | no disponible | referencia usada en la comparativa (llama.cpp ROCm) | no disponible | Hugging Face |
| Qwen3-Coder-Next (modelo original, familia Qwen3) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros modelos de código de tamaño similar); la única comparación publicada es de runtime (Loom frente a llama.cpp) sobre la misma GGUF.

## Limitaciones y advertencias

- Es un borrador (`loom-draft`) con 53 descargas y 0 likes; el autor lo etiqueta explícitamente como "Draft runtime" y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía.
- Sin evidencia de corrección: las compuertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay verificación de que la salida coincida con la de llama.cpp.
- Concurrencia de 1 petición: no apto para servicios multiusuario sin cambiar el preset.
- Límite de 4.096 tokens de salida por petición en el preset publicado.
- Decodificación especulativa no disponible (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Tool calling y muestreo sin determinar: no se puede asumir soporte de function calling en producción sin validarlo.
- Sin datos de sesgos, alucinación ni cobertura idiomática del modelo base en la información proporcionada.
- Rendimiento inferior a llama.cpp en prefill (entre -16 % y -22 % en todos los tamaños de documento medidos) y en decodificación con contexto de 32k (-9 %); solo supera a llama.cpp en decodificación con contexto corto y 2k (+6 % y +5 %).
- Las mediciones proceden de runners de DevLab Dispatch que varían entre sesiones, con una sola muestra en la mayoría de las filas, lo que limita la reproducibilidad.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen3-Coder-Next puede tener condiciones adicionales no reflejadas en esta tarjeta; conviene verificar la licencia del modelo original antes de desplegar.
- Dependencia de ROCm y de una revisión concreta de `hrx-system` (`cffb8e5e85`), lo que complica el mantenimiento y las actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-Coder-Next-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-Coder-Next-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50538256383
