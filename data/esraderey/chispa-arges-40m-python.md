# esraderey/chispa-arges-40m-python

## Resumen

CHISPA-Arges-40M-python es un modelo de generacion de codigo Python de 39,7 millones de parametros desarrollado por el usuario esraderey, segundo miembro de la serie CHISPA. Esta entrenado desde cero con la arquitectura de Qwen3 y especializado en completado de codigo mediante fill-in-the-middle (FIM) con contexto a nivel de repositorio. Su proposito no es actuar como asistente conversacional, sino como artefacto de investigacion que rellena el hueco entre un prefijo y un sufijo de codigo.

El modelo se entreno sobre 6.000 millones de tokens de codigo Python extraidos de `codeparrot/codeparrot-clean`, filtrados por licencia permisiva y calidad, con un tokenizador BPE propio (Arges-BPE-16k) de 16.384 piezas y 8 tokens de control para FIM y contexto de repositorio. La relevancia actual reside en su tamano minimo: con 39,7M de parametros y menos de 43 MB en cuantizacion Q8_0, permite ejecutar completado de codigo en CPU o GPUs de consumo, y sirve como banco de pruebas reproducible para tecnicas de entrenamiento en modelos diminutos (Muon, MTP, WSD, contexto de repositorio).

No es un asistente de codigo: no sigue instrucciones ni genera funciones a partir de un enunciado; unicamente completa el hueco entre prefijo y sufijo dado un contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer decoder-only con GQA, QK-Norm, SwiGLU, RMSNorm, RoPE (theta 100.000) |
| Parametros totales | 39.733.120 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF: Q8_0 (recomendado por defecto, 42,82 MB), F16, Q4_K_M; pesos originales en bf16 |
| Idiomas soportados | codigo Python (no se declara soporte de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

Detalles adicionales de arquitectura: dimension d=384, 20 capas, atencion GQA con 8 cabezas de consulta y 2 de clave/valor (dimension de cabeza 64), feed-forward SwiGLU de 1.024, embeddings atados y una cache KV de 10.240 bytes por token en bf16. Tokenizador Arges-BPE-16k: BPE a nivel de byte de 16.384 piezas, pretokenizacion compatible con Qwen2 (`chkhsh` = `9215583042809e1ddcc49b760cd2dd433d021f358e189bffa25bb61faf06e3e5`), 7 piezas de sangria de 2 a 24 espacios e IDs de control 0..7.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (`Qwen3ForCausalLM`) con 20 capas, atencion GQA con QK-Norm, SwiGLU de 1.024 y RoPE con theta=100.000. Conviente del formato interno del laboratorio con una diferencia maxima de logits de 7,6e-05 (fp32) y 5,8e-05 al recargar en bf16. La cabeza auxiliar de prediccion multitoken (MTP) usada durante el entrenamiento no se incluye en los pesos publicados.

El entrenamiento consumio 6.000 millones de tokens en 22.889 pasos de 262.144 tokens, ejecutados en una unica H100 SXM durante 4,4 horas. Se optimizo con Muon para las matrices y AdamW para los embeddings, con calendario WSD: calentamiento de 0,15B, tramo estable de 4,65B con ventana de 2.048 (75 % archivos sueltos, 25 % Repo-Packs) y decaimiento de 1,2B con ventana de 4.096 (60 % / 40 %). La atencion se enmascaro por documento con FlexAttention y posiciones reiniciadas en cada documento. Se empleo una perdida auxiliar MTP (t+2) con peso 0,15, que decae a 0 durante el decaimiento; en esa fase la perdida pondera x1,35 los identificadores y x0,25 los comentarios y docstrings. La perdida final de entrenamiento fue de 1,207 nats por token (entropia cruzada sin ponderar, ventana de 4.096).

Los datos provienen de `codeparrot/codeparrot-clean`, restringidos a repositorios con licencia permisiva (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC) y filtrados por parseo correcto con Python 3.12, menos del 65 % de literales, ausencia de archivos autogenerados, caracteres de control o anidamiento patologico, quedando 2.406.925 archivos de 226.119 repositorios (23.300 millones de caracteres). El 3 % de los repositorios se reservo para evaluacion (6.958 repositorios, 75.138 archivos). Se aplico descontaminacion por AST contra HumanEval+ y MBPP+, y un filtro educativo con `HuggingFaceTB/python-edu-scorer` (umbral 2,0 sobre 5) para la corriente de archivos sueltos (1,75M documentos, 2.540 millones de tokens). La mitad de los archivos sueltos van en FIM (PSM y SPM a partes iguales, 85 % de huecos alineados a nodos del AST); los Repo-Packs encadenan modulos en orden topologico de imports, con dependencias enteras o resumidas a firmas (`<|sym_stub|>`) y el archivo objetivo al final. No se emplearon datos sinteticos.

## Capacidades

- Completado de codigo Python en modo fill-in-the-middle (PSM y SPM) entre un prefijo y un sufijo.
- Contexto a nivel de repositorio: encadenado de modulos por orden topologico de imports, con firmas de dependencias via `<|sym_stub|>`.
- 8 tokens de control: `<|endoftext|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`, `<|repo_name|>`, `<|file_sep|>` y `<|sym_stub|>`.
- Tokenizacion consciente de sangria (piezas de 2 a 24 espacios).
- Generacion de codigo Python puramente textual; no tiene modo pensamiento ni capacidad de vision o audio.
- No dispone de tool calling, function calling ni soporte de agentes: no sigue instrucciones.
- Multilingue: limitado a Python; tags del Hub declaran `language: [code]`.

## Casos de uso

- Autocompletado en editor (IDE/LSP): integrado como motor de prediccion local que recibe prefijo y sufijo y devuelve el contenido del hueco gracias a sus tokens FIM. Su tamano minimo permite ejecutarlo en la misma maquina del desarrollador sin GPU dedicada.
- Sugerencia en funcion pequeña y repetitiva: el modelo rellena lineas o expresiones (por ejemplo, `with open(...)`, retornos de funciones) en menos de un segundo con `do_sample=False`, ejecutando cuantizado Q8_0 o Q4_K_M en `llama.cpp`.
- Completado consciente de repositorio en herramientas CI: en un pipeline, se preprocesa el arbol de imports del proyecto para generar un prompt con `<|repo_name|>`, `<|file_sep|>` y firmas `<|sym_stub|>`, y se obtiene la firma o el cuerpo faltante del modulo objetivo.
- Banco de pruebas de investigacion: la serie CHISPA publica arquitectura, tokenizador y particion de evaluacion reproducibles; el modelo sirve para comparar tecnicas de entrenamiento (Muon, MTP, WSD, atencion enmascarada por documento, filtros educativos) a escala H100-horas.
- Generacion masiva de completados para evaluacion offline: permite ejecutar HumanEval+ y MBPP+ en hardware de consumo para estudios comparativos rapidos, aunque el modelo no esta pensado como asistente generador de funciones completas.
- Prototipado educativo de tokenizadores: el Arges-BPE-16k con piezas de sangria y control permite experimentar con preprocesado y alineacion FIM/AST sin costo de GPU.
- Servicios de baja latencia con `text-generation-inference`/endpoints compatibles: el repo declara tags de endpoints compatibles, adecuado para pruebas de inferencia en entornos limitados de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento final: 1,207 nats por token en ventana de 4.096. El autor declara descontaminacion frente a HumanEval+ y MBPP+ pero no publica puntuaciones en esas pruebas. La paridad evaluada en `llama.cpp` (13/13, 100 % en `llama-tokenize`) es de tokenizacion, no de calidad de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en bf16 ~80 MB; GGUF F16 ~80 MB; Q8_0 ~43 MB; Q4_K_M ~25-30 MB. A ello hay que sumar la cache KV: 10.240 bytes por token en bf16, es decir, ~42 MB para 4.096 tokens.
- GPU recomendadas: cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) de forma trivial; el entrenamiento original se hizo en una H100 SXM.
- Cabe en CPU: si, tanto en CPU x86/ARM como en portatiles modestos; en Raspberry Pi y similares es viable con Q8_0 o Q4_K_M.
- Opciones de despliegue: `transformers` (probado con 5.2), `llama.cpp` (GGUF exportados con la build `b13813`), TGI/endpoints compatibles segun tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (< 43 MB en Q8_0), se esperan latencias de milisegundos por token en CPU moderna, aunque no se ofrecen cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Notas |
|---|---|---|---|---|---|
| CHISPA-Arges-40M-python | 39,7M | 4.096 | Completado FIM de Python | MIT | GGUF Q8_0/F16/Q4_K_M; contexto de repo |
| CHISPA-20M | ~20M | no disponible | Completado FIM de Python | no disponible | Mismo autor y particion; Arges-BPE-16k usa un 4,6 % mas de tokens que este |
| Qwen3 (modelos base) | Varios (0,6B+) | hasta 32.768+ | Uso general | Apache-2.0 | CHISPA-Arges-40M reutiliza la arquitectura Qwen3, no pesos preentrenados |
| CodeQwen / StarCoderBase-3B | 3B+ | 8.192-16.384 | Asistente/completado de codigo | Apache-2.0 / otros | Mucho mayores; requieren GPU dedicada |

No se dispone de resultados de benchmarks publicados que permitan comparar calidad de completado frente a estos modelos.

## Limitaciones y advertencias

- Artefacto de investigacion, no asistente de codigo: no sigue instrucciones ni escribe funciones a partir de un enunciado. Solo completa huecos entre prefijo y sufijo.
- Tamano muy reducido (39,7M): la calidad del codigo generado sera limitada; errores sintacticos o semanticos son probables fuera de patrones simples.
- Riesgo de alucinacion: puede generar APIs o funciones inexistentes en el contexto del repositorio.
- Contexto maximo de 4.096 tokens: los repos con modulos extensos requieren resumir dependencias a firmas (`<|sym_stub|>`).
- Solo Python y solo codigo: no se garantiza soporte de otros lenguajes ni de lenguaje natural.
- Sesgos: los datos provienen de repositorios publicos con licencia permisiva; no se han publicado analisis de sesgos ni de memorizacion.
- Licencia MIT permite uso comercial, pero la naturaleza experimental y la ausencia de benchmarks recomiendan no desplegar en produccion sin evaluacion interna.
- La cabeza MTP usada en entrenamiento no esta incluida en los pesos; no se puede usar decodificacion especulativa con ella tal cual.
- Los GGUF publicados se validaron con una build concreta (`b13813`); otras versiones de `llama.cpp` podrian requerir conversiones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/esraderey/chispa-arges-40m-python
- Repositorio de la serie y RFCs: https://github.com/esraderey/chispa
- Dataset utilizado: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Scorer educativo: https://huggingface.co/HuggingFaceTB/python-edu-scorer
- `llama.cpp`: https://github.com/ggerganov/llama.cpp
