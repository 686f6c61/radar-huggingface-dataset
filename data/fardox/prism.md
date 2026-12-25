# FardoX/PRISM

## Resumen
PRISM no es un modelo de lenguaje propiamente dicho, sino un conjunto de artefactos de investigación (código C++/AVX2, scripts de evaluación, datos y mediciones en bruto) asociado a un preprint sobre inferencia eficiente en CPU para modelos de lenguaje congelados. Lo publica el usuario FardoX en Hugging Face bajo licencia CC BY 4.0 y está etiquetado para inferencia en CPU, atención dispersa (sparse attention) y cuantización de la caché KV.

El material describe motores propios (`prism_cpp`, `prism_cpp_v26`, `prism_cpp_v27`, `prism_cpp_omega`) compilados para x86-64 con AVX2, FMA y F16C, que enlazan contra las librerías `ggml` de llama.cpp (commit `868803eb`) para acelerar la inferencia de modelos congelados en CPU con menor huella de memoria. El repositorio no incluye pesos del modelo, pesos auxiliares (sidecar), binarios compilados ni cachés tokenizadas, por lo que no puede usarse de forma directa como un modelo desplegable.

Es relevante porque aborda un nicho concreto: reducir el coste de memoria y aumentar la velocidad de decodificación en CPU mediante atención dispersa y cuantización de la caché KV, con una metodología preregistrada y manifiestos SHA-256 para reproducibilidad. El tamaño del repositorio es de 0.0 GB y no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un conjunto de motores de inferencia y artefactos de investigación, no un modelo con arquitectura propia. Los motores usan `ggml` de llama.cpp (commit `868803eb`) y técnicas de atención dispersa |
| Parametros totales | no disponible (los pesos del modelo no se incluyen en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion de la caché KV (etiqueta `kv-cache-quantization`); no se especifican niveles ni bits en la información disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 (los textos derivados de WikiText-2 en `data/` mantienen CC BY-SA) |
| Formato de pesos | No se incluyen pesos (ni GGUF ni safetensors); el repositorio contiene código C++/AVX2, Python, scripts y datos |

## Arquitectura y entrenamiento
No hay información sobre un modelo entrenado. El repositorio documenta motores de inferencia en C++ con extensiones SIMD AVX2, FMA y F16C, compilados mediante `Makefile` por cada directorio de motor. Se describen cuatro variantes: `prism_cpp` (evaluación en conjunto de retención) y `prism_cpp_v26`, `prism_cpp_v27` y `prism_cpp_omega` (extensiones de desarrollo posteriores).

Las innovaciones declaradas son el uso de atención dispersa y la cuantización de la caché KV para inferencia en CPU sobre modelos congelados. El trabajo incluye preregistro (`prereg/`), manifiestos SHA-256 (`manifests/`), particiones de desarrollo y test ciego (`data/`) y registros de mediciones en bruto (`raw/`). Los scripts de evaluación y estadística están en `scripts/`, y el material de soporte (benchmarks, teoría, literatura) en `bench/`, `theory/` y `literature/`. No se detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, porque no procede: no es un modelo entrenado en este repositorio. Los scripts y Makefiles conservan la ruta original `/home/antigravity/research`; existe `relocate.py` para reescribir rutas.

## Capacidades
- Inferencia de modelos de lenguaje congelados en CPU x86-64 con instrucciones AVX2, FMA y F16C.
- Atención dispersa para reducir el coste computacional y de memoria durante la decodificación.
- Cuantización de la caché KV para disminuir la huella de memoria en inferencia.
- Evaluación reproducible con particiones de desarrollo y test ciego, preregistro y verificación por SHA-256.
- Scripts de estadística y de escalado en GPU (`scripts/`).
- No se documentan capacidades de generación, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, porque el repositorio no incluye un modelo ni una API de inferencia lista para usar.

## Casos de uso
- Investigación en eficiencia de inferencia: usar los motores y scripts para reproducir las mediciones del preprint sobre atención dispersa y cuantización de la caché KV en CPU.
- Despliegue en servidores sin GPU: compilar los motores con `ggml` y evaluar el coste de memoria y la latencia de modelos congelados en entornos x86-64 con AVX2.
- Comparativas de algoritmos de atención: emplear `prism_cpp` como motor de referencia en conjuntos de retención y contrastar con las variantes `v26`, `v27` y `omega`.
- Auditoría de reproducibilidad: verificar los artefactos frente a `manifests/*.json` y ejecutar los tests de `src/tests` para validar integridad.
- Optimización de memoria en despliegues con caché KV grande: aplicar las técnicas de cuantización de caché KV documentadas en el código para reducir el consumo en CPU.
- Escalado híbrido CPU/GPU: usar los scripts de escalado en GPU para estimar el rendimiento relativo frente a la ejecución en CPU.
- Base para prototipos de motores de inferencia: reutilizar la estructura de `Makefile` y la integración con `ggml` para construir otros motores compatibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye registros de mediciones en bruto (`raw/`), material de benchmarking (`bench/`) y un preprint en `paper/`, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware
- CPU x86-64 con AVX2, FMA y F16C (requisito explícito de los `Makefile`).
- Dependencia de `ggml` de llama.cpp en el commit `868803eb`, que debe compilarse en `third_party/llama.cpp`; no se distribuyen binarios.
- VRAM: no disponible (el repositorio no incluye pesos ni configuración de despliegue).
- GPU recomendadas: no disponible; existen scripts de escalado en GPU, pero sin datos de modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: motores C++ propios (`prism_cpp`, `prism_cpp_v26`, `prism_cpp_v27`, `prism_cpp_omega`) compilados con `Makefile`; no se documenta integración con vLLM, Ollama, TGI ni llama.cpp como servidor.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | PRISM | llama.cpp (ggml) | vLLM |
|---|---|---|---|
| Tipo de artefacto | Motores C++/AVX2 y scripts de investigación | Motor de inferencia en C/C++ | Servidor de inferencia en Python |
| Pesos incluidos | No | No (se aportan aparte) | No (se aportan aparte) |
| Licencia | CC BY 4.0 (datos WikiText-2 en CC BY-SA) | MIT (según el proyecto llama.cpp) | Apache 2.0 |
| Enfoque | Atención dispersa y cuantización de caché KV en CPU | Inferencia general en CPU y GPU | Inferencia de alto rendimiento en GPU |
| Reproducibilidad | Preregistro y manifiestos SHA-256 | No documentado en la información disponible | No documentado en la información disponible |

## Limitaciones y advertencias
- No incluye pesos GGUF, pesos auxiliares, binarios compilados ni cachés tokenizadas: no es utilizable como modelo sin añadir un modelo compatible por separado.
- Los scripts y Makefiles contienen rutas absolutas originales (`/home/antigravity/research`); hay que ejecutar `relocate.py DEST` para obtener una copia funcional.
- Debido a las omisiones y a la reescritura de rutas, dos tests de integridad de manifiestos en `src/tests` fallan en una copia reubicada (los otros 30 pasan).
- Requiere compilar `ggml` de llama.cpp en el commit `868803eb` previamente; no se distribuye.
- Requiere CPU x86-64 con AVX2, FMA y F16C; no es portable a ARM u otras arquitecturas sin adaptación.
- El idioma declarado es únicamente inglés.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero los textos derivados de WikiText-2 en `data/` quedan bajo CC BY-SA, lo que impone condiciones adicionales de compartición.
- No hay métricas de rendimiento publicadas en la información disponible, por lo que no se pueden validar afirmaciones de velocidad o memoria sin ejecutar los experimentos.
- Es un artefacto de investigación con preregistro; el preprint puede no haber pasado revisión por pares.

## Enlaces
- Hugging Face: https://huggingface.co/FardoX/PRISM
- Preprint (referenciado en el repositorio): `paper/PRISM_preprint.pdf`
- llama.cpp (dependencia `ggml`, commit `868803eb`): https://github.com/ggml-org/llama.cpp (no enlazado explícitamente en la información disponible)
