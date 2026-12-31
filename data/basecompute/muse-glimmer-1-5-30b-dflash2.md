# basecompute/Muse-Glimmer-1.5-30B-DFlash2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2 es un modelo borrador (drafter) de decodificación especulativa publicado por basecompute, empaquetado en formato `.base` para el runtime baseRT. Deriva del drafter DFlash 2 de Meta asociado al modelo objetivo Muse-Glimmer-1.5-30B-assistant, y está cuantizado a Q4_K en todas sus matrices de pesos (atención, MLP, capas `fc`, convolucional y selector), manteniendo las normalizaciones en 16 bits. Ocupa 1,71 GB en un único archivo.

Su función es acelerar la inferencia del modelo objetivo cuantizado `basecompute/Muse-Glimmer-1.5-30B-BaseQuant-V1` generando borradores de tokens que el modelo objetivo valida antes de aceptarlos; no funciona de forma autónoma ni dispone de tabla de embeddings ni de cabeza de salida propias. Es relevante porque ofrece tasas de aceptación equivalentes al drafter BF16 (2,72/2,69 tokens aceptados por ronda frente a 2,66/2,71) con un peso de 1,71 GB, y porque está orientado explícitamente a Apple Silicon, con mejoras de hasta 2,03× en decodificación con un solo request.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 (atencion, MLP, capa fc, convolucional y selector); requiere modelo objetivo |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con contextos de 512, 4096 y 16384 tokens en el modelo objetivo) |
| Tipos de cuantizacion | Q4_K (matrices de pesos); normalizaciones en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeta a la politica de uso de Meta |
| Formato de pesos | `.base` (formato de baseRT 0.6.4 o superior); archivo `Muse-Glimmer-1.5-30B-DFlash2-Q4_K.base` |

Otros datos del repositorio: tamano total del repo de 1,7 GB; un unico archivo de 1,71 GB con SHA-256 `a8842a373dab9703a6f5ef3eaaeebf99159ae528012e123a19f3aca0a7364381`; convertido desde `meta-models/Muse-Glimmer-1.5-30B-assistant` en la revision `f8417c127ef82fd30337acd210ea2a89c9f9f65c`; libreria `basert`; pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa, no un generador independiente. Su arquitectura corresponde a DFlash 2, con bloques de atencion, MLP, una capa `fc`, modulos convolucionales y un selector; el autor indica que todas las matrices de pesos de estos componentes se han cuantizado a Q4_K y que las normalizaciones permanecen en 16 bits. El drafter no incluye tabla de embeddings ni cabeza de salida: reutiliza las del modelo objetivo. El autor no publica datos de entrenamiento (tokens, composicion del dataset ni si hubo RLHF o DPO) para este repositorio, que es una conversion cuantizada del drafter de Meta mas que un modelo entrenado de nuevo.

El mecanismo de decodificacion especulativa propone hasta 15 borradores por ronda y el modelo objetivo comprueba cada token antes de aceptarlo. Segun el autor, la tasa de aceptacion es equivalente a la del drafter BF16: 2,72 tokens aceptados por ronda en validacion y 2,69 en test, frente a 2,66 y 2,71 respectivamente. La ventaja practica es una ganancia de velocidad y una huella de memoria muy reducida (1,71 GB) para el componente especulativo.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa sobre el modelo objetivo Muse-Glimmer-1.5-30B (cuantizado, variante BaseQuant-V1).
- Aceleracion de decodificacion autoregresiva en Apple Silicon mediante baseRT: hasta 2,03× con un request y contexto de 512 tokens.
- Funcionamiento con contextos largos del modelo objetivo: evaluado con 512, 4096 y 16384 tokens de contexto.
- Compatibilidad con servidores que solo activen especulacion donde compense; con 4 requests la ganancia es pequena y variable.
- No realiza generacion autonoma, tool calling, razonamiento multietapa ni capacidades multimodales por si mismo.
- No dispone de soporte multilingue propio documentado; depende del modelo objetivo.
- Solo funciona con baseRT 0.6.4 o superior.

## Casos de uso

- Servidor local de inferencia acelerada en Apple Silicon: desplegando baseRT con `basert serve  --speculate dflash:./Muse-Glimmer-1.5-30B-DFlash2-Q4_K.base`, se obtienen entre 42,9 y 65,6 tok/s con un request frente a 27,4-32,3 tok/s sin drafter en un M5 Max.
- Inferencia interactiva de baja concurrencia: con un unico usuario y contexto de 512 tokens, la mejora de 2,03× reduce la latencia percibida en generacion de texto, chat o asistencia en local.
- Asistente de codigo de un solo usuario en estacion de trabajo Mac: el modelo objetivo de 30B汹 se sirve con el drafter para mantener respuestas interactivas por debajo de latencia aceptable en equipos sin GPU discreta.
- Investigacion sobre decodificacion especulativa: comparar tasas de aceptacion y throughput con la variante BF16 del drafter en prompts de validacion y test (2,72/2,69 frente a 2,66/2,71).
- Despliegue con presupuesto de memoria: el componente especulativo ocupa solo 1,71 GB frente al tamano del drafter BF16 equivalente, lo que permite sumarlo a un servidor baseRT ya configurado.
- Servidores mixtos con activacion selectiva de especulacion: planificando por longitud de contexto y concurrencia, se aplica el drafter en regimen de 1 request (mejoras de 1,57×-2,03×) y se desactiva con 4 requests si el contexto es de 4096 tokens, donde la medicion cae a 0,96×.
- Evaluacion comparativa de cuantizacion de borradores: medir la perdida de aceptacion al pasar de BF16 a Q4_K en el componente especulativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de velocidad de decodificacion en un M5 Max con el objetivo Medium, temperatura de muestreo 1,0, en tok/s:

| Requests | Contexto | Sin drafter | Con este drafter | Factor |
|---|---:|---:|---:|---:|
| 1 | 512 | 32,3 | 65,6 | 2,03× |
| 1 | 4096 | 28,9 | 45,4 | 1,57× |
| 1 | 16384 | 27,4 | 42,9 | 1,57× |
| 4 | 512 | 86,3 | 91,7 | 1,06× |
| 4 | 4096 | 83,8 | 80,4 | 0,96× |
| 4 | 16384 | 76,9 | 81,2 | 1,06× |

En los casos de 4 requests las cifras son el total agregado de las cuatro peticiones. Tasa de aceptacion con 15 borradores por ronda: 2,72 (validacion) y 2,69 (test), frente a 2,66 y 2,71 del drafter BF16.

## Requisitos de hardware

- Almacenamiento: 1,71 GB para el archivo del drafter; el modelo objetivo BaseQuant-V1 se descarga aparte.
- Memoria: el drafter suma un uso de memoria mucho menor que el objetivo; no se ha publicado una cifra de VRAM ni de memoria unificada concreta.
- Apple Silicon: mediciones publicadas en un M5 Max con el objetivo Medium; el autor indica soporte orientado a Apple Silicon mediante baseRT 0.6.4 o superior.
- GPU de otros fabricantes: no disponible; el repositorio no documenta despliegue fuera de baseRT/Apple Silicon.
- Opciones de despliegue: `basert serve` con la bandera `--speculate dflash:<ruta>`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: de 42,9 a 65,6 tok/s con un request segun contexto (512 a 16384 tokens) y de 80,4 a 91,7 tok/s agregados con cuatro requests en M5 Max.

## Comparativa con modelos similares

No se dispone de datos sobre drafters alternativos cuantizados de la misma familia en la informacion proporcionada. Como unica referencia directa dentro de la documentacion aparece la variante BF16 del drafter DFlash 2 de Meta, comparada solo por tasa de aceptacion (2,72/2,69 frente a 2,66/2,71 tokens por ronda) y no por tamano en disco ni por velocidad.

| Modelo | Formato / cuantizacion | Tamano | Tasa de aceptacion (val/test) | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2 (este) | `.base`, Q4_K | 1,71 GB | 2,72 / 2,69 | Apache-2.0 |
| Drafter DFlash 2 de Meta (BF16) | No disponible | No disponible | 2,66 / 2,71 | Apache-2.0 |

## Limitaciones y advertencias

- No es un modelo autonomo: no puede ejecutarse sin el modelo objetivo Muse-Glimmer-1.5-30B-BaseQuant-V1 y sin baseRT 0.6.4 o superior.
- Solo se documenta soporte en baseRT y Apple Silicon; no hay informacion de funcionamiento en NVIDIA, AMD u otros backends.
- La ganancia de velocidad desaparece o es marginal con concurrencia: con 4 requests y contexto de 4096 tokens se midio 0,96×, es decir, el drafter ralentiza ligeramente.
- No hay informacion de idiomas soportados ni de sesgos; al reutilizar embeddings y cabeza del modelo objetivo, hereda sus sesgos y errores de generacion.
- La licencia Apache-2.0 del repositorio cubre el repaquetado, pero los pesos son de Meta y el uso queda sujeto a la politica de uso de Meta, que debe revisarse antes de un despliegue comercial.
- No se publican datos de entrenamiento, parametros ni contexto del drafter.
- Riesgo de reproducibilidad limitado: el archivo esta fijado a una revision concreta del modelo base y depende de la compatibilidad entre versiones de baseRT.
- Cualquier cifra de rendimiento mostrada corresponde a un M5 Max con el objetivo Medium; no debe extrapolarse a otros equipos sin medir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/basecompute/Muse-Glimmer-1.5-30B-DFlash2
- Modelo base / drafter original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo objetivo cuantizado para baseRT: https://huggingface.co/basecompute/Muse-Glimmer-1.5-30B-BaseQuant-V1
- Licencia (Apache-2.0) y politica de uso de Meta: archivos `LICENSE` y `USAGE_POLICY.md` del repositorio
