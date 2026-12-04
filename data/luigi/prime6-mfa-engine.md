# Luigi/Prime6-mfa-engine

## Resumen

Prime6 mfa engine no es un modelo de lenguaje, sino un motor de inferencia en C++ publicado por el usuario Luigi bajo el identificador `Luigi/Prime6-mfa-engine`. Su función es ejecutar los grafos "split-cache" de la familia Prime6 (concretamente Prime6-3.5GB y Prime6-2GB, modelos LiteRT de resumen de reuniones) sobre CPU mediante LiteRT y XNNPACK, principalmente en Android arm64-v8a. Se trata, por tanto, del componente de ejecución (`mfa::Engine`) de la aplicación Prime Minutes, adaptado para soportar el diseño de caché dividida.

El motor implementa una caché KV int8 por token y por cabeza escrita por el propio engine, atención int8 fusionada, un anillo SWA de 512 posiciones, softcap de logits y un scatter de vocabulario reducido mediante el fichero `.ids`. El repositorio incluye código fuente, binarios precompilados para Android y sumas de verificación SHA256. El tamaño del repositorio es de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es limitada en el contexto de evaluación de modelos: no hay pesos de modelo en el repositorio, no hay model card con especificaciones de arquitectura del modelo subyacente y no hay datos de benchmarks del modelo en sí, solo del motor. Los resultados de búsqueda web disponibles corresponden al personaje de videojuegos Luigi y no guardan relación con este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene un motor de inferencia, no un modelo; ejecuta grafos LiteRT de la familia Prime6) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo; el motor reporta mediciones con prompts de 3 600 tokens y de 32k tokens |
| Tipos de cuantizacion | Caché KV int8 por token y por cabeza; atención int8 fusionada (el motor no documenta cuantizaciones de pesos) |
| Idiomas soportados | No disponible (el modelo Prime6-3.5GB referenciado se describe como `meeting-summarizer-zh`, lo que sugiere chino, pero no se confirma) |
| Licencia | GPL-3.0 (el motor); `libLiteRt.so` y `third_party/litert` bajo Apache-2.0; `libomp.so` bajo LLVM (Apache-2.0 con excepción LLVM) |
| Formato de pesos | No disponible para el modelo; el motor consume grafos `.tflite` (LiteRT) más un fichero `.ids` de vocabulario reducido |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni documenta proceso de entrenamiento alguno. Lo que describe es un motor de inferencia escrito en C++ que ejecuta grafos LiteRT sobre CPU con el backend XNNPACK. El diseño "split-cache" implica que la caché KV se gestiona de forma separada por token y por cabeza, con escritura en int8 y atención int8 fusionada, más un anillo de ventana deslizante (SWA) de 512 posiciones y softcap sobre los logits. El motor lee el fichero `<main.tflite>.ids` junto al grafo para aplicar un scatter de vocabulario reducido.

La compilación por defecto usa `-march=armv8.2-a+dotprod+fp16` y requiere el NDK r27c para Android arm64-v8a (API 28). El repositorio incluye `libmfa.so` stripped, el ejecutable de línea de comandos `mfa_host`, `libLiteRt.so` y `libomp.so`. La decodificación en `mfa_host` es greedy; el muestreo real (DRY, gramática, longitud mínima) se ejecuta fuera del motor, a través de la interfaz `prefill_prefix(ids)` y `step(tok, pos)`, que devuelve logits con softcap aplicado y dispersados al vocabulario completo. No se documenta ningún proceso de RLHF, DPO ni composición de dataset.

## Capacidades

- Ejecución de inferencia de los grafos Prime6 split-cache en CPU mediante LiteRT y XNNPACK.
- Gestión de caché KV int8 por token y por cabeza, con atención int8 fusionada.
- Ventana deslizante (SWA) en anillo de 512 posiciones.
- Softcap de logits y scatter a vocabulario completo mediante fichero `.ids`.
- Interfaz de prefill por prefijo y paso incremental (`prefill_prefix`, `step`) apta para integrar muestreadores externos con DRY, gramática y control de longitud mínima.
- Ejecución en Android arm64-v8a (API 28) y compilación para host; el autor indica que el código no tiene dependencias exclusivas de Android salvo el CMake, por lo que podría enlazarse contra los prebuilt de LiteRT para iOS arm64.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; el repositorio es un motor, no un modelo con esas funciones.

## Casos de uso

- Resumen de reuniones en dispositivo: el motor está diseñado para ejecutar los modelos Prime6-3.5GB y Prime6-2GB de resumen de reuniones en Android, con un consumo de memoria medido de 3.12 GB (VmHWM) para un prompt de 3 600 tokens.
- Integración en aplicaciones Android nativas: el binario `libmfa.so` y el contrato de integración documentado permiten incrustar el motor en una app que gestione el muestreo por su cuenta.
- Procesamiento de prompts largos en móvil: con 32k tokens el motor mantiene prefill de 14.8 tok/s y decode de 1.69 tok/s con 3.33 GB de memoria, adecuado para documentos extensos en un dispositivo de gama media.
- Evaluación de motores de inferencia on-device: sirve como referencia para comparar el rendimiento de LiteRT + XNNPACK con caché KV int8 frente a otras alternativas en CPU ARM.
- Prototipado de muestreadores personalizados: la separación entre motor y sampler permite experimentar con DRY, gramáticas y longitudes mínimas sin modificar el núcleo de inferencia.
- Despliegue en línea de comandos para pruebas: `mfa_host` acepta un fichero de prompts en ids de tokens y devuelve ids y tiempos, útil para validación automatizada en CI sobre dispositivos o hosts.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al motor sobre un Samsung Galaxy A53 con 5 hilos y chunk de prefill de 512, ejecutando Prime6-3.5GB:

| Escenario | Prefill (tok/s) | Decode (tok/s) | VmHWM |
|---|---|---|---|
| Prompt de 3 600 tokens | 22.7 | 3.27 | 3.12 GB |
| Prompt de 32k tokens | 14.8 | 1.69 | 3.33 GB |

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el motor está orientado a CPU. La memoria residente medida es de 3.12 GB (3 600 tokens) y 3.33 GB (32k tokens) en un Galaxy A53.
- GPU recomendadas: no se documenta soporte de GPU; el backend es XNNPACK sobre CPU.
- Dispositivos de consumo: el motor está pensado para SoC ARM64 con dotprod y fp16 (armv8.2-a), como el Exynos del Galaxy A53; requiere Android API 28 o superior.
- Despliegue: binario `mfa_host` en línea de comandos, biblioteca `libmfa.so` para Android y compilación para host mediante CMake; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (22.7 tok/s de prefill y 3.27 tok/s de decode para 3 600 tokens en Galaxy A53).

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje y no se han proporcionado alternativas comparables de motores de inferencia on-device con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no incluye pesos de modelo; solo código fuente, binarios y sumas de verificación. No es evaluable como modelo de lenguaje.
- La licencia GPL-3.0 del motor es copyleft y afecta a cualquier obra derivada que se distribuya; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- `libLiteRt.so` y `third_party/litert` están bajo Apache-2.0, y `libomp.so` bajo LLVM (Apache-2.0 con excepción LLVM), con condiciones distintas a las del motor.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo subyacente, porque la model card no cubre el modelo.
- El soporte de iOS no está construido ni probado por el autor; solo se indica que el código no tiene dependencias exclusivas de Android.
- El repositorio registra 0 descargas y 0 likes, y no hay evidencia de uso en producción ni de mantenimiento continuado.
- Los resultados de búsqueda web disponibles no son pertinentes (corresponden al personaje Luigi) y no aportan información técnica sobre el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luigi/Prime6-mfa-engine
- Modelo Prime6-3.5GB referenciado: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Documento de integración (secciones 11 y 12): https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
