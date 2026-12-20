# bonsaiai/LFM3-Omni-2B

## Resumen

LFM3-Omni-2B es un modelo multimodal "any-to-any" desarrollado por Liquid AI, de aproximadamente 2.000 millones de parametros (1.728.801.600 segun los metadatos del Hub), que acepta imagenes de 512x512 y clips de audio de hasta 30 segundos y genera respuestas en texto. Este repositorio concreto, publicado por bonsaiai, no contiene el checkpoint original sino conversiones cuantizadas del mismo preparadas para ejecutarse directamente sobre NPUs: AMD XDNA2 (Ryzen AI), Apple Neural Engine, Qualcomm Hexagon (QNN y ggml) y un formato GGUF para Hexagon.

La relevancia de esta ficha radica en que muestra una via de despliegue de un modelo omni de 2B en hardware de consumo con acelerador neuronal, sin necesidad de convertir el modelo en tiempo de ejecucion. El repositorio pesa 30,9 GB en total, pero cada maquina descarga solo la variante que su NPU puede ejecutar (entre 2,89 GB y 6,08 GB segun plataforma).

Es importante senalar que estos archivos solo funcionan con la libreria bonsaiai: no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de ficheros de bonsaiai, no una configuracion de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; esta ficha es una conversion cuantizada para NPU) |
| Parametros totales | 1.728.801.600 (aprox. 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (variante `q4-c128000` de AMD) y 64.512 tokens (variante `q4-c64512`); el resto de variantes no especifica |
| Tipos de cuantizacion | q4 (AMD XDNA2); LUT8/Q8/Q128 (Core AI); GGUF (ggml-hexagon); QNN compilado (qnn-v73, qnn-v81) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | safetensors (tablas), Core AI, IRON (AMD NPU), QNN, GGUF, ggml-hexagon |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base en la documentacion disponible. La model card indica que LFM3-Omni-2B incluye "ambos encoders": un encoder de vision que procesa imagenes de 512x512 y un encoder de audio que procesa clips de hasta 30 segundos, con salida en texto. El repositorio de bonsaiai incluye ficheros separados para esos encoders en el formato Core AI (`lfm3-vision-r1-512x512.coreai` y `lfm3-audio-encoder-r1-3000.coreai`), lo que confirma una arquitectura multimodal con torres de entrada independientes.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion de arquitectura relevante es la del proceso de conversion: las variantes AMD usan exportacion IRON con cuantizacion q4 y dos tamanos de contexto (64.512 y 128.000), y la variante Core AI usa cuantizacion LUT8 agrupada con Q8/Q128.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y audio).
- Comprension de imagenes de 512x512 mediante el encoder de vision.
- Comprension de clips de audio de hasta 30 segundos mediante el encoder de audio.
- Pipeline "any-to-any": acepta imagen, audio o texto y responde en texto.
- Modo conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de voz en local para portatiles con NPU: el modelo puede transcribir y responder a clips de audio de hasta 30 segundos sin salir del dispositivo, aprovechando el encoder de audio y la ejecucion en Hexagon o Neural Engine con 3,1-3,8 GB de memoria.
- Descripcion de imagenes en aplicaciones de accesibilidad: con el encoder de vision de 512x512, se puede generar texto alternativo o descripciones para imagenes fijas en un Mac con Core AI o en un Ryzen AI, sin conexion a la nube.
- Analisis de capturas de pantalla en herramientas de productividad: el modelo puede procesar una captura de 512x512 y devolver texto estructurado, util en flujos de automatizacion de escritorio.
- Clasificacion y resumen de audio corto en dispositivos Windows on Arm: clips de hasta 30 segundos (notas de voz, fragmentos de reunion) procesados en el NPU Hexagon con 3,8 GB de memoria y 6,08 GB de descarga.
- Prototipado de interfaces conversacionales multimodales: el pipeline any-to-any permite construir demos que reciben imagen o audio y responden en texto, con contexto de hasta 128.000 tokens en la variante AMD `q4-c128000`.
- Evaluacion de modelos omni en hardware de consumo: investigadores pueden comparar el comportamiento de LFM3-Omni-2B en NPU frente a GPU usando las mismas entradas de 512x512 y 30 segundos, con la ventaja de que la conversion ya esta hecha.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el NPU local (3,1-3,9 GB de memoria en ejecucion), es adecuado para procesar audio e imagen que no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria en ejecucion: 3,9 GB en AMD Ryzen AI NPU (XDNA2), 3,1 GB en Apple Neural Engine, 3,8 GB en Qualcomm Hexagon (QNN o ggml).
- Memoria minima de la maquina: 8 GB en todas las plataformas soportadas.
- Descarga por plataforma: 3,2 GB en AMD XDNA2, 2,89 GB en Apple Neural Engine, 6,08 GB en Qualcomm Hexagon (QNN y ggml).
- GPU recomendadas: no aplica; el modelo esta disenado para NPUs, no para GPU. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: si, en portatiles y equipos con AMD Ryzen AI (Strix Point y posteriores), Mac con Core AI (macOS 27 o superior) y Windows on Arm con Snapdragon X o X2.
- Opciones de despliegue: exclusivamente la libreria bonsaiai (`bonsaiai-chat -m LFM3-Omni-2B`). No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad en NPU |
|---|---|---|---|---|---|
| LFM3-Omni-2B (bonsaiai) | 1,73B | 64.512 / 128.000 (segun variante) | imagen 512x512, audio 30 s, texto | lfm-open-1.0 (comercial < 10 M USD) | AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon |
| LiquidAI/LFM3-Omni-2B (original) | 1,73B | no disponible | imagen, audio, texto | lfm-open-1.0 | no disponible (checkpoint original, sin conversion NPU) |
| Alternativas de 2B omni | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos omni de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita al modelo base original y a esta conversion.

## Limitaciones y advertencias

- Los archivos solo funcionan con la libreria bonsaiai; no son cargables con transformers, llama.cpp ni ONNX, y el `config.json` no es una configuracion de transformers.
- La licencia lfm-open-1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de USD (considerando todo el grupo). Esta conversion deriva de los pesos originales y hereda la misma licencia.
- La resolucion de imagen esta fijada en 512x512 y la duracion de audio en 30 segundos como maximo; no se documenta soporte para entradas mayores.
- El contexto maximo depende de la variante: 64.512 tokens en `q4-c64512` y 128.000 en `q4-c128000`; el resto de variantes no especifica.
- No hay datos sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- La ejecucion en Windows a traves de XRT para AMD XDNA2 no esta verificada segun la model card.
- Las variantes Apple Core AI requieren macOS 27 o superior; un Mac sin carpeta `coreai-<chip>` compila el modelo la primera vez, lo que anade tiempo de arranque inicial.
- El repositorio completo ocupa 30,9 GB, aunque cada maquina descarga solo su variante; es necesario usar la descarga selectiva (`hf download --include`) si se quiere evitar el resto.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines complejos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
