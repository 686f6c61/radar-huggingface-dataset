# nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun

## Resumen

El repositorio `nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun` es un contenedor Minirun en formato `format_version: 2` (layout GGUF) publicado por el usuario nanguoyu, que reempaqueta de forma bit-exacta los pesos GGUF cuantizados del modelo base `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`, derivado a su vez de DeepSeek-V4.1-Flash-1214 en cuantización GSQ-RCO.

El repositorio no entrena ni cuantiza: copia literalmente cada superbloque GGML y cada tensor de los ficheros GGUF originales (los cinco shards `IQ1_M` más el fichero `Engram-IQ4_NL`) hacia flujos deterministas alineados a página, con 93 ficheros (85 payloads de manifest y 8 de metadatos) que suman 233,44 GB. Incorpora además bundles de expertos enrutados `EXPB` v3 (15.360 expertos repartidos en 40 capas) y páginas de filas Engram `MNRNENG1` v3 en `IQ4_NL` divididas en `engram01` y `engram14`.

Su relevancia es específica: está orientado a ejecución en Apple Silicon (tags `metal`, `macos`, `ios`) mediante el runtime Minirun, y sirve como artefacto listo para despliegue en macOS/iOS de una cuantización extremadamente agresiva (`IQ1_M` en los pesos principales, `IQ4_NL` en el módulo Engram) de un modelo de gran tamaño. La licencia MIT del upstream se mantiene en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; el repo redistribuye pesos GGUF, sin detalle de arquitectura en la informacion disponible) |
| Parametros totales | No disponible (15.360 expertos enrutados distribuidos en 40 capas segun el repacking `EXPB` v3) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_M (pesos principales) e IQ4_NL (modulo Engram) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF reempaquetado en contenedor Minirun `format_version: 2` (layout GGUF), con bundles EXPB v3 y paginas MNRNENG1 v3 |
| Tamano del repositorio | 233,44 GB en 93 ficheros (85 payloads + 8 metadatos) |
| Modelo base | ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (commit `02631ea947c2548e52b520d72a8fe63d43804bf5`) |
| Relacion con el base | Adapter (repacking de pesos) |
| Descargas / likes | 117 descargas, 0 likes |
| Plataformas objetivo | Metal, macOS, iOS (runtime Minirun) |

## Arquitectura y entrenamiento

Este repositorio no describe una arquitectura propia ni un proceso de entrenamiento: es un artefacto de redistribución. El modelo base declarado, `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`, corresponde a una cuantización GSQ-RCO de DeepSeek-V4.1-Flash-1214, y la información disponible no detalla capas, dimensiones, ventana de contexto ni datos de entrenamiento del modelo original.

El único detalle técnico estructural aportado es el formato de contenedor Minirun v2: los superbloques GGML y los payloads de tensor se copian verbatim desde los ficheros MIT originales a flujos deterministas alineados a página, empaquetados como bundles `EXPB` v3 que agrupan 15.360 expertos a lo largo de 40 capas, más páginas de filas Engram `MNRNENG1` v3 en cuantización `IQ4_NL`, divididas en dos conjuntos (`engram01` y `engram14`). No hay self-quantization: el nivel de cuantización `IQ1_M` y `IQ4_NL` viene heredado del base.

## Capacidades

- Disponibilidad de pesos cuantizados GGUF de un modelo base tipo DeepSeek-V4.1-Flash-1214 con enrutamiento de expertos (15.360 expertos en 40 capas).
- Carga nativa mediante el runtime Minirun en Apple Silicon (Metal), orientado a macOS e iOS.
- Módulo Engram en cuantización `IQ4_NL`, separado de los pesos principales en `IQ1_M`.
- Capacidades de generación de texto, razonamiento, código o tool calling: no disponibles como descripción explícita en la información proporcionada (dependen del modelo base).
- Idiomas soportados: no disponible.
- Modo de razonamiento / thinking mode, visión o audio: no disponible.

## Casos de uso

- Prototipado local en Mac con GPU Metal: empaquetar y cargar los pesos en el runtime Minirun permite disponer de una cuantización `IQ1_M` de un modelo de gran tamaño (233,44 GB totales) en un flujo reproducible alineado a página, sin depender de la nube.
- Experimentación en dispositivos macOS/iOS: los tags `macos`, `ios` y `metal` indican que el contenedor está pensado para integrarse en aplicaciones Apple Silicon y validar el desempeño de un modelo DeepSeek cuantizado a 1 bit en ese entorno.
- Evaluación de cuantización extrema: al conservar verbatim los superbloques GGML del base, sirve para medir el impacto real de `IQ1_M` en calidad respecto a versiones de mayor ancho de bits del mismo modelo.
- Benchmarking de runtimes GGUF: el formato determinista y alineado a página facilita comparar el throughput de Minirun frente a otros backends (llama.cpp, MLX) sobre el mismo payload.
- Almacenamiento y distribución en clústeres: el reempaquetado en 93 ficheros con manifest permite verificación, integridad y despliegue en infraestructura con control de versiones, dado que el bundle es bit-exacto respecto al upstream.
- Investigación de módulos Engram: la separación en `engram01` y `engram14` con `MNRNENG1` v3 permite aislar y estudiar el coste en precisión de mantener Engram en `IQ4_NL` mientras el resto baja a `IQ1_M`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 233,44 GB solo para los pesos del repositorio, más espacio para caché y runtime.
- VRAM/unified memory estimada para inferencia: no disponible en la documentación. Con 233,44 GB de pesos en disco en `IQ1_M`/`IQ4_NL`, se requiere un sistema con memoria unificada cercana o superior a esa cifra para cargar el modelo completo, lo que apunta a Mac Studio o Mac Pro de gama alta con 256 GB o más si se mantienen todos los expertos residentes.
- GPU recomendadas: no disponible; el tag `metal` indica Apple Silicon como plataforma principal.
- ¿Cabe en GPU de consumo (RTX 4090, etc.)? No de forma completa a juzgar por los 233,44 GB de pesos; no disponible un esquema de offload parcial documentado.
- Opciones de despliegue: runtime Minirun (formato nativo del contenedor); el formato GGUF subyacente podría ser consumido por backends compatibles, aunque no se documenta en la info disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun (este repo) | No disponible (233,44 GB en IQ1_M/IQ4_NL) | No disponible | MIT | Hugging Face, 117 descargas |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (base) | No disponible | No disponible | MIT | Hugging Face |
| Otras variantes cuantizadas de DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo entrenado ni original: cualquier limitación, sesgo o comportamiento del modelo base se hereda integra desde `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`.
- La cuantización `IQ1_M` es extremadamente agresiva (1 bit aproximado), con pérdida de calidad esperada frente a cuantizaciones de mayor precisión; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El módulo Engram se mantiene en `IQ4_NL` únicamente; se desconoce el impacto combinado de esa mezcla de precisiones.
- Idiomas soportados, longitud de contexto, arquitectura exacta y capacidades de tool calling no están documentados en el repositorio.
- Tamaño: 233,44 GB de pesos dificultan su uso fuera de equipos con memoria unificada o VRAM muy elevada; no hay documentación de soporte para offload o sharding de inferencia parcial.
- La licencia MIT se declara tanto para este repo como para el base, pero el aviso de licencia del DeepSeek original no se detalla en la información disponible; conviene verificar los términos del modelo maestro antes de producción.
- El runtime Minirun (`format_version: 2`, `layout: gguf`) es un requisito de facto para cargar este contenedor, lo que reduce el ecosistema de herramientas compatible.
- Riesgo de alucinación y sesgos: no disponible (dependiente del modelo base).
- La información de la ficha es del 27 de diciembre de 2026; el repositorio se creó el 26 de diciembre de 2026 y no consta validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Otros enlaces (papers, blogs, demos, repos de Minirun): no disponibles en la información proporcionada.
