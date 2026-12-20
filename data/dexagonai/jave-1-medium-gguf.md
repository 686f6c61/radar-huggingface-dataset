# DexagonAI/Jave-1-Medium-GGUF

## Resumen

Jave 1 Medium es un modelo Mixture-of-Experts experimental derivado de LiquidAI/LFM2.5-8B-A1B, publicado por DexagonAI en formato GGUF y orientado a codigo, uso de herramientas (tool calling) y tareas agenticas en dispositivos moviles de gama alta (moviles de 12 GB de RAM). El autor lo describe explicitamente como un experimento de investigacion y desaconseja su uso en entornos serios.

Se trata de una poda agresiva del modelo base: pasa de 8,5 B de parametros totales y 1,5 B activos a ~4,1 B totales y ~0,94 B activos, reduciendo los expertos enrutados por capa de 32 a 14 y el top-k de 4 a 2. Mantiene la arquitectura hibrida LFM2 de 24 capas (18 convolucionales y 6 de atencion) con hidden de 2048, y hereda un contexto nominal de 128k aunque se entreno con contextos cortos y el objetivo practico es 32k.

Es relevante como caso de estudio de tecnicas de reduccion de coste en modelos MoE (router-mass expert pruning, fusion por similitud coseno y SFT de recuperacion con LoRA en expertos) y por su despliegue en llama.cpp/Ollama sobre hardware movil, no por su calidad final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida tipo LFM2 (18 capas convolucionales + 6 de atencion), 24 capas, hidden 2048 |
| Parametros totales | ~4,1 B (4.107.066.420 segun metadatos del Hub) |
| Parametros activos | ~0,94 B (excluyendo embeddings) |
| Longitud de contexto | 32k practico en movil; 128k heredado del base pero no entrenado en contextos largos |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (enfocado en ingles; capacidad multilingue reducida respecto al base) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM2.5-8B-A1B) |
| Formato de pesos | GGUF |

Detalles adicionales de la configuracion MoE:

| Parametro | Base LFM2.5-8B-A1B | Jave 1 Medium |
|---|---|---|
| Expertos enrutados por capa | 32 | 14 |
| Top-k expertos | 4 | 2 |
| Vision | no | no |

## Arquitectura y entrenamiento

La arquitectura es una MoE hibrida de 24 capas que combina 18 capas convolucionales con 6 capas de atencion, con dimension oculta de 2048. Sobre el modelo base se aplico una poda de expertos guiada por "router-mass" calibrada con trayectorias en ingles de codigo y tareas agenticas: los expertos descartados (32 a 14 por capa) se fusionaron en los conservados mediante similitud coseno, y el enrutamiento paso de top-4 a top-2.

Posteriormente se realizo un SFT de recuperacion ("healing") con la base congelada, LoRA entrenable en expertos (r=16 sobre `gate_up_proj` y `down_proj`) y router, con perdida de entropia cruzada enmascarada sobre tokens del asistente y sin destilacion de profesor. El mix de datos incluye SFT multi-turno agentico (qwen38), trazas de razonamiento corto con respuestas verificables (wren) y trazas agenticas multi-turno (shisuiki), retokenizadas para LFM2. Tambien se ajusto la identidad: nombre Jave, creador Dexagon y corte de conocimiento a mediados de 2025. No hay vision. El autor declara que la evaluacion esta pendiente y que el modelo es de baja calidad.

## Capacidades

- Generacion de texto en ingles con foco en codigo y depuracion.
- Uso de herramientas (tool calling) y trazas agenticas multi-turno, con la advertencia explicita de verificar las llamadas antes de ejecutarlas.
- Razonamiento de cadena corta (traces de razonamiento breve) adquirido en el SFT.
- Ajuste de identidad: conoce su nombre, creador y fecha de corte de conocimiento.
- Despliegue en dispositivo (on-device) via llama.cpp y Ollama, con cuantizaciones orientadas a moviles de 12 GB de RAM.
- Capacidad multilingue reducida respecto al base; no hay soporte de vision ni audio.
- No se documenta un modo de pensamiento extendido, busqueda web ni capacidades multimodales.

## Casos de uso

- Prototipado de asistentes de codigo en movil: con Q4_K_M (2,53 GB) y contexto de 32k cabe en telefonos de 12 GB, permitiendo autocompletado y generacion de funciones en local sin red.
- Investigacion sobre poda de MoE: sirve como referencia reproducible de router-mass pruning, fusion de expertos y SFT de recuperacion para comparar con el base de 8,5 B.
- Evaluacion de pipelines de cuantizacion GGUF: los cuatro niveles (BF16, Q8_0, Q5_K_M, Q4_K_M) permiten medir el impacto de la cuantizacion en calidad y latencia en llama.cpp.
- Agentes de un solo paso en entornos controlados: su soporte de tool calling permite experimentar con bucles cortos de llamada a funciones, siempre verificando las llamadas emitidas.
- Docencia y demos de despliegue local: Ollama y llama-cli con un Modelfile sencillo permiten mostrar inferencia MoE en hardware de consumo.
- Pruebas de regresion de infraestructura: por su tamano reducido y licencia heredada, es util para validar servidores de inferencia compatibles con endpoints (tag `endpoints_compatible`) antes de pasar a modelos mayores.
- Generacion de fragmentos de codigo en tareas acotadas (utilidades, scripts cortos) con revision humana obligatoria, dado el riesgo de alucinacion declarado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation results pending" y el autor advierte de que el modelo puede quedar por debajo del base de 8,5 B en conocimiento general y en algunos benchmarks.

## Requisitos de hardware

- VRAM/RAM para inferencia segun cuantizacion: BF16 8,22 GB; Q8_0 4,37 GB; Q5_K_M 2,94 GB; Q4_K_M 2,53 GB. A contexto de 32k hay que sumar aproximadamente 0,9 GB de cache KV con Q4_K_M.
- Objetivo declarado: moviles de 12 GB de RAM con Q4_K_M y contexto de 32k.
- Escritorio: Q8_0 recomendado para equipos con 16 GB o mas de RAM; Q5_K_M para escritorio o movil de gama alta.
- Servidor: BF16 como referencia; no se especifican GPUs concretas (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue: llama.cpp (`llama-cli -m Jave-1-Medium-Q4_K_M.gguf -c 32768`) y Ollama mediante Modelfile con `num_ctx 32768`. No se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles. Al ser un MoE con ~0,94 B activos, el coste por token es bajo en teoria, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jave 1 Medium | ~4,1 B / ~0,94 B | 32k practico (128k heredado) | LFM Open License v1.0 | Poda experimental de LFM2.5-8B-A1B; calidad no evaluada |
| LiquidAI/LFM2.5-8B-A1B | 8,5 B / 1,5 B | 128k | LFM Open License v1.0 | Modelo base sin podar; referencia directa |
| LFM2 (familia, otros tamanos) | no disponible | no disponible | LFM Open License v1.0 | Misma arquitectura hibrida conv+atencion; datos no disponibles en la informacion proporcionada |
| Otros MoE pequenos on-device | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo "es realmente malo" y pide no usarlo en entornos serios; es un punto de investigacion.
- Poda agresiva (32 a 14 expertos, top-1/top-2) y SFT con presupuesto limitado: se espera perdida de calidad frente al base de 8,5 B en conocimiento general y benchmarks.
- Riesgo de alucinacion elevado; verificar siempre las llamadas a herramientas antes de ejecutarlas.
- Enfocado en ingles; el rendimiento multilingue es inferior al del base.
- Contexto de 32k es el objetivo practico; los 128k heredados no estan entrenados para contexto largo.
- Sin vision ni audio.
- Licencia LFM Open License v1.0 con terminos adicionales: revisar el LICENSE upstream antes de redistribucion comercial.
- Evaluacion pendiente: no hay datos de benchmarks que respalden su uso en produccion.
- Repositorio con muy poca traccion (163 descargas, 1 like) y creado en diciembre de 2026; no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/DexagonAI/Jave-1-Medium-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia LFM Open License v1.0: incluida en el repositorio upstream (ver LICENSE de LiquidAI/LFM2.5-8B-A1B)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
