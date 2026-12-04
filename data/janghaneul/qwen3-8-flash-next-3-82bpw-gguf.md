# janghaneul/Qwen3.8-Flash-Next-3.82bpw-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen (Alibaba). Esta ficha documenta una cuantización GGUF de precisión mixta publicada por el usuario janghaneul bajo el identificador `janghaneul/Qwen3.8-Flash-Next-3.82bpw-GGUF`, pensada para ejecutar el modelo en motores de inferencia como llama.cpp y Strata sin necesidad de GPUs de centro de datos.

La cuantización emplea una asignación de bits por capa y por rol inspirada en el esquema EXL3, con un promedio de 3,82 bits por peso en el cuerpo del modelo y sin capas degradadas a 2 bits (`IQ2_S`), lo que según el autor preserva mejor el razonamiento y la generación de código. El paquete completo se distribuye en tres shards GGUF con un total de 106,55 GiB y 1.224 tensores, incluyendo un shard separado para la tabla PLE y un codificador de visión F16.

El modelo base cuenta con 176.943.899.520 parámetros totales según los safetensors originales. La relevancia de esta ficha radica en que permite evaluar una alternativa cuantizada de gran tamaño para despliegue local, con benchmarks de código publicados por el autor y una licencia comunitaria específica que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención híbrida: 36 capas GDN y 12 capas QSA; incluye Hyper-Connection / Gated Residual |
| Parametros totales | 176.943.899.520 (modelo base, safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: IQ3_XXS (3,06 bpw), IQ3_S (3,44 bpw), IQ4_NL (4,50 bpw), Q8_0 (8,50 bpw), Q6_K (6,56 bpw), BF16 y F32 en tensores seleccionados |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (3 shards) y mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con dos tipos de atención: 36 capas GDN y 12 capas QSA, además de un mecanismo de Hyper-Connection / Gated Residual (`hc_*`) en 290 tensores. La cuantización conserva estos tensores `hc_*` en BF16 original sin penalización de VRAM ni de velocidad de decodificación, lo que según el autor reduce el error máximo de compatibilidad en Strata de 0,0267 a 0,00191 (unas 14 veces menos). Las 48 capas de atención y de expertos compartidos se mantienen en Q8_0, mientras que las proyecciones `ffn_down_exps` de los 48 expertos enrutados se cuantizan a IQ4_NL.

El proceso de cuantización parte de los pesos BF16 originales y utiliza una importance matrix de 4.000 chunks procedente de `AtomicChat/Qwen3.8-Flash-Next-GGUF`. La asignación de bits es simétrica en los extremos: las primeras cuatro capas (L00–L03) y las últimas cuatro (L44–L47) suben a IQ3_S, mientras que las 40 capas centrales (L04–L43) usan IQ3_XXS como suelo, eliminando por completo el uso de IQ2_S. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código en varios lenguajes, con resultados publicados en MBPP y HumanEval-C++.
- Generación de escenas 3D interactivas en HTML/WebGL a partir de una sola instrucción (demostración Voxel Pagoda).
- Capacidades de visión a través del codificador `mmproj` F16 incluido en el paquete.
- Soporte de etiquetas think para modos de razonamiento explícito (según la nomenclatura del modelo base).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar pruebas unitarias y revisar parches, apoyándose en los resultados publicados de HumanEval-C++ (94,1 % en la variante q376).
- Asistencia conversacional de contexto largo: adecuado para atención al cliente multi-turno, aunque la longitud exacta de contexto no está documentada en esta ficha.
- Creación de contenido interactivo: la demostración Voxel Pagoda muestra la capacidad de generar escenas WebGL completas (1.303.583 vóxeles, 614.964 caras, 60 FPS) en un único fichero HTML de 72 KB.
- Análisis de documentos con componente visual: el codificador `mmproj` F16 permite procesar imágenes junto a texto en tareas de extracción y descripción.
- Despliegue local en estaciones de trabajo: con 55,89 GiB de cuerpo en RAM/VRAM y el shard PLE de 50,66 GiB transmitido desde SSD, es viable en equipos con suficiente memoria y almacenamiento rápido.
- Prototipado e investigación: la licencia comunitaria y la disponibilidad de pesos GGUF facilitan experimentos reproducibles sin depender de APIs en la nube.
- Evaluación comparativa de cuantizaciones: útil para estudiar el impacto de estrategias de asignación de bits por capa en tareas de código y razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite MultiPL-E de 85 problemas (MBPP 41 + HumanEval-C++ 44, 5 ejecuciones por problema, temperatura 1,0, max_tokens 32.768). Las puntuaciones de código corresponden a la variante `q376`, idéntica en expertos enrutados y backbone, antes de actualizar `hc_*` a BF16 sin pérdida:

| Modelo | Max tokens | MBPP (%) | HE-C++ (%) | Global (%) | Tokens medios | Tiempo medio (mediana) |
|---|---:|---:|---:|---:|---:|---:|
| q376 baseline (3,76 bpw) | 32.768 | 76,6 | 94,1 | 85,6 | 7.400 | 109,9 s (48,8 s) |
| Build previo AD-404bpw / at530hc | 32.768 | 69,8 | 84,5 | 77,4 | 7.392 | 120,2 s (62,7 s) |
| Qwen Cloud Original (xhigh) | 32.768 | 66,3 | 80,5 | 73,6 | 8.002 | 134,0 s (54,7 s) |

El autor reporta un bootstrap pareado por problema (10.000 remuestreos, IC 95 %): q376 frente a at530hc, +8,2 pp [+4,0, +12,5]; q376 frente a Qwen Cloud Original, +12,0 pp [+6,1, +18,1]; at530hc frente a Qwen Cloud Original, +3,8 pp [-0,9, +8,7] (empate estadístico). No se han publicado resultados de benchmarks para la variante `q382` en la información disponible.

## Requisitos de hardware

- VRAM/RAM para el cuerpo del modelo (shards 1 y 2): 55,89 GiB, correspondientes a 125,74B parámetros a 3,82 bpw de media.
- Shard PLE (shard 3): 50,66 GiB en Q8_0, pensado para transmisión desde SSD en lugar de residir en VRAM.
- Tamaño total del paquete GGUF: 106,55 GiB en 1.224 tensores.
- GPU recomendadas: no disponible en la información proporcionada; por el volumen de memoria, se requiere hardware de clase profesional o estaciones con gran cantidad de RAM y almacenamiento NVMe rápido.
- Viabilidad en GPU de consumo: no disponible; el cuerpo de 55,89 GiB supera la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: llama.cpp y Strata (motores citados explícitamente por el autor); otros motores no están confirmados.
- Latencia y throughput: el autor reporta tiempos medios de 109,9 s (mediana 48,8 s) para 7.400 tokens generados en la suite MultiPL-E con la variante q376; no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next 3.82bpw (esta ficha) | 176,9B totales | no disponible | GGUF mixta, 3,82 bpw | qwen-community-1.0 | Hugging Face, 746 descargas |
| Qwen3.8-Flash-Next AD-404bpw / at530hc | mismo base | no disponible | GGUF, ~4,04 bpw | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next EXL3 (turboderp) | mismo base | no disponible | EXL3, 3,18 bpw | qwen-community-1.0 | Hugging Face |
| Qwen Cloud Original (xhigh) | mismo base | no disponible | API en la nube | propietaria | Servicio en la nube |

## Limitaciones y advertencias

- La cuantización a 3,82 bpw introduce pérdida de precisión frente a los pesos BF16 originales; los benchmarks de código publicados corresponden a la variante q376, no a q382.
- El shard PLE de 50,66 GiB debe transmitirse desde SSD, lo que exige almacenamiento NVMe rápido y puede afectar a la latencia en función del hardware.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- La licencia qwen-community-1.0 impone condiciones comunitarias que deben revisarse antes de cualquier uso comercial; no se garantiza un uso libre sin restricciones.
- El modelo base tiene 176,9B parámetros totales, por lo que el despliegue requiere infraestructura con memoria muy superior a la de un equipo de consumo.
- No se dispone de información sobre la longitud de contexto efectiva, los idiomas soportados ni el soporte de tool calling en esta cuantización.
- El repositorio tiene 0 likes y 746 descargas en el momento de la consulta, por lo que la validación comunitaria es todavía limitada.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-3.82bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Cuantización EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Importance matrix utilizada: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-GGUF
- Build previo del mismo autor: https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-AD-gateup-GGUF
- Demostración Voxel Pagoda: `demos/voxel-pagoda-q376.html` (incluida en el repositorio)
