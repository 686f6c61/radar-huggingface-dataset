# BurntSynapse/oxi-terrain-diffusion

## Resumen

`oxi-terrain-diffusion` es un paquete de pesos de difusión para generación de terreno a resolución de 30 metros, publicado por BurntSynapse y pensado para el motor de inferencia `oxi-runner`, escrito íntegramente en Rust sobre Burn 0.22 sin dependencias de Python. El repositorio empaqueta tres componentes destilados —un decodificador `LowResDecoder` de 3,07 M de parámetros en FP32, y dos checkpoints base `EDMUnet2D` destilados (`96L2` de 49,71 M y `64L2` de 22,10 M)— junto al modelo Coarse 30 m original de `xandergos/terrain-diffusion-30m`, de 2,80 M de parámetros, para que una sola descarga funcione de extremo a extremo con `oxi-runner serve --model-dir`.

El problema que resuelve es la generación de mapas de elevación sintéticos coherentes (continentes, montañas, cuencas, ríos y lagos) sin depender del stack Python de `diffusers` en producción. Su relevancia radica en que combina modelos de difusión con un motor nativo en Rust capaz de servir terreno por HTTP, planificar ríos y lagos mediante un algoritmo de cuencas hidrográficas y aplicar sesgos geológicos como `--noise tectonic` o `--plains-bias`.

El modelo base subyacente es Terrain Diffusion (arXiv:2512.08309, Alexander Goslin), y los checkpoints aquí incluidos son variantes destiladas y cuantizadas en FP16/FP32, con licencia MIT y un tamaño de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (`EDMUnet2D`) con decodificador de baja resolución (`LowResDecoder`) |
| Parametros totales | 49,71 M (`96L2`, por defecto); 22,10 M (`64L2`); 3,07 M (decodificador); 2,80 M (Coarse 30 m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (decodificador y Coarse) y FP16 (`96L2` y `64L2`) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La pila consta de dos etapas de difusión más un decodificador. La etapa base es un `EDMUnet2D` que opera sobre latentes de 64×64 y que se ofrece en dos configuraciones destiladas: `96L2` (96 canales, 2 niveles, 49,71 M de parámetros) y `64L2` (64 canales, 2 niveles, 22,10 M de parámetros). La etapa de decodificación es un `LowResDecoder` de 3,07 M de parámetros que reconstruye mapas de 512×512. El modelo Coarse 30 m original se incluye sin modificar y se usa con un muestreador DPM-Solver++ de 20 pasos.

Los checkpoints destilados se entrenaron durante 100.319 pasos (decodificador), 265.068 pasos (`96L2`) y 313.610 pasos (`64L2`), con métricas de validación frente al modelo profesor: el decodificador alcanza L1 de 0,0571 y MAE de 1,89 m (2,05 m en tierra, 0,48 m en agua), con un 1,13 % de píxeles con error superior a 10 m; `96L2` logra MAE de 42,54 m y MAE de baja frecuencia de 34,78 m; `64L2` obtiene MAE de 47,39 m y MAE de baja frecuencia de 38,97 m. Ambos base destilados mantienen una relación de relieve de 0,951 y una relación de costura de 1,085–1,089. El profesor completo `192L3` de `xandergos/terrain-diffusion-30m` puede cargarse mediante `--base-weights` si se prefiere la versión sin destilar.

## Capacidades

- Generación de mapas de elevación de terreno a resolución de 30 metros en tiles de 512×512.
- Generación de continentes y relieves coherentes con control sobre el tipo de ruido (`--noise tectonic`).
- Sesgo configurable hacia llanuras (`--plains-bias`).
- Planificación de ríos y lagos mediante un algoritmo de cuencas hidrográficas (`--rivers`).
- Servidor HTTP integrado para servir terreno bajo demanda (`oxi-runner serve`).
- Caché en disco de tiles generados (`--cache-dir`).
- Ejecución en CPU (Burn Flex FP32) y en GPU NVIDIA CUDA (FP16/FP32 con `--features cuda,tuned`).
- Soporte de CUDA Graphs y de `OXI_TILES` para ajustar el rendimiento por hardware.
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingües: es exclusivamente un modelo de imagen/difusión.

## Casos de uso

- Generación de mundos para videojuegos: el modelo produce heightmaps de 512×512 a 30 m de resolución con ríos y lagos ya coherentes, listos para exportar como texturas de altura en motores como Godot o Unreal.
- Simulación y planificación geográfica: usar `--noise tectonic` y `--plains-bias` para crear terrenos de prueba reproducibles en estudios de hidrología o de visibilidad, sin depender de DEM reales.
- Servicio web de mapas procedurales: `oxi-runner serve` expone la generación por HTTP, de modo que un backend puede servir tiles de terreno a una aplicación de cartografía o a un editor de mundos.
- Entrenamiento de modelos de visión o de robótica: generar grandes volúmenes de heightmaps sintéticos para aumentar datasets de segmentación de terreno o de navegación.
- Integración en pipelines CI/CD de contenido: los checksums SHA-256 incluidos permiten verificar los pesos en cada build y generar terrenos deterministas a partir de una semilla (`--seed`).
- Prototipado de herramientas de worldgen en Rust: el motor no requiere Python, lo que simplifica el empaquetado en binarios distribuibles y en entornos con restricciones de dependencias.
- Investigación sobre destilación de modelos de difusión: el repositorio publica pares profesor/alumno (`192L3` frente a `96L2`/`64L2`) con métricas de validación, útiles para comparar técnicas de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. Sí se publican métricas de validación frente al profesor y tiempos de inferencia por hardware.

Métricas de validación frente al profesor:

| Checkpoint | MAE | MAE baja frecuencia | Relación de relieve | Relación de costura |
|---|---:|---:|---:|---:|
| `96L2.safetensors` | 42,54 m | 34,78 m | 0,951 | 1,085 |
| `64L2.safetensors` | 47,39 m | 38,97 m | 0,951 | 1,089 |
| `proposed.safetensors` (decodificador) | L1 0,0571; MAE 1,89 m | — | — | — |

Tiempos medidos en NVIDIA CMP 50HX (`sm_75`), FP16, Burn 0.22 con CUDA Graphs:

| Modelo | Batch 1 | Batch 4 | Batch 16 |
|---|---:|---:|---:|
| `proposed.safetensors` (decodificador 512×512) | 2,38 ms | 8,06 ms | — |
| `64L2.safetensors` (paso latente 64×64) | 4,15 ms | 5,16 ms | 12,68 ms |
| `96L2.safetensors` (paso latente 64×64) | 5,98 ms | 9,11 ms | 25,74 ms |
| `coarse_model` (DPM-Solver++ 20 pasos, eager) | ~68–78 ms | — | — |

## Requisitos de hardware

- El modelo completo ocupa 0,2 GB en disco (99,43 MB `96L2`, 44,21 MB `64L2`, 12,28 MB decodificador, 11,20 MB Coarse).
- Con pesos en FP16, la VRAM necesaria para los checkpoints destilados es inferior a 1 GB; el modelo Coarse en FP32 añade unos 11 MB.
- Cabe holgadamente en cualquier GPU de consumo con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090).
- Para el profesor `192L3` no growth se han publicado requisitos de VRAM en la información disponible.
- Despliegue mediante `oxi-runner` compilado con Cargo (`cargo build --locked --release` para CPU o `--features cuda,tuned` para NVIDIA CUDA).
- No se ofrece soporte oficial de vLLM, llama.cpp, Ollama ni TGI: el motor es específico del repositorio `oxi-runner`.
- Latencia por paso: 2,38 ms (decodificador, batch 1) y 5,98 ms (`96L2`, batch 1) en CMP 50HX; el modelo Coarse tarda unos 68–78 ms por muestra completa con 20 pasos.
- Throughput escalable mediante `OXI_TILES` (por ejemplo `4,8,4,2` para Base y `4,8,2` para el decodificador) y batch hasta 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurntSynapse/oxi-terrain-diffusion` (`96L2` + decodificador) | 49,71 M + 3,07 M | tiles 512×512, 30 m | MAE 42,54 m; 5,98 ms/paso en CMP 50HX | MIT | Hugging Face, 0 descargas, 0 likes |
| `xandergos/terrain-diffusion-30m` (profesor `192L3`) | No disponible en la información proporcionada | 30 m | No disponible | MIT | Hugging Face |
| `xandergos/terrain-diffusion` (Coarse 30 m) | 2,80 M | 30 m | ~68–78 ms/muestra (20 pasos DPM-Solver++) | MIT | Incluido en este repositorio |

No se dispone de información sobre otros modelos comparables de generación de terreno por difusión en la búsqueda web proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible, pero al ser un modelo de terreno sintético puede reproducir sesgos de distribución de los datos de entrenamiento del modelo original.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede generar relieves geológicamente inverosímiles (por ejemplo, cuencas sin salida o caudales incoherentes) que requieren validación posterior.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificación, siempre que se conserve el aviso de copyright original de Alexander Goslin.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y se creó el 26 de diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La arquitectura está acoplada a `oxi-runner`; no se documenta compatibilidad con el pipeline estándar de `diffusers` pese a incluir esa etiqueta, ni con llama.cpp, Ollama o vLLM.
- El modelo Coarse incluido es la versión original sin modificar; los checkpoints destilados (`96L2`, `64L2`) degradan la fidelidad frente al profesor (MAE de ~42–47 m), por lo que en aplicaciones de alta precisión conviene cargar `192L3`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurntSynapse/oxi-terrain-diffusion
- Motor de inferencia `oxi-runner`: https://github.com/KerrKerrKerr/oxi-runner
- Modelo base original: https://huggingface.co/xandergos/terrain-diffusion-30m
- Repositorio del modelo original: https://github.com/xandergos/terrain-diffusion
- Paper Terrain Diffusion: https://arxiv.org/abs/2512.08309
