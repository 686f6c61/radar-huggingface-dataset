# ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM

## Resumen

DFlash2-Muse-Glimmer-1.5-30B-LowVRAM es una recuantización del modelo borrador (draft model) oficial de decodificación especulativa DFlash-2 para el modelo denso Muse Glimmer 1.5 30B, publicada por el usuario ARRANCORE en Hugging Face. No es un modelo entrenado desde cero ni un fine-tuning: los pesos son los del borrador oficial reasignados tensor a tensor con precisión mixta y una matriz de importancia propia para el FFN, orientada a reducir el consumo de VRAM del borrador en tarjetas de 16 GB (tarjeta L3: 849 MiB frente a 1 557 MiB del Q4_K oficial, −45,5 %).

El problema que resuelve es concreto: en un trunk denso de 30B cuantizado a IQ2_S que ya ocupa casi toda una GPU de 16 GB, cada megabyte del borrador es contexto perdido o margen de ejecución. El repositorio incluye cuatro tarjetas GGUF (L3, L1b, L1a, L2b) pensadas para ejecutarse con llama.cpp estándar mediante `--spec-type draft-dflash`.

Es relevante ahora porque muestra una metodología reproducible de cuantización mixta sensible a grupos de tensores (tablas selectoras en Q6_K, atención/fc/conv en Q3_K, FFN calibrado en IQ2_XXS) con mediciones de paridad de tasa de aceptación (tau) frente al borrador oficial. El repo ocupa 4,6 GB y acumula 12 557 descargas en dos días de vida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador (draft model) para decodificacion especulativa DFlash-2; transformer de 81 tensores, sin embeddings de tokens ni cabeza de salida propios (los toma prestados del modelo objetivo) |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Determinada por el trunk; con las tarjetas LowVRAM el autor indica al menos 327 680 tokens con KV f16, 393 216 con `q8_0` y 524 288 con `q4_0` |
| Tipos de cuantizacion | GGUF con precision mixta: FFN en IQ2_XXS calibrado con matriz de importancia, atencion/fc/conv en Q3_K, tablas selectoras en Q6_K, normas en F32; tarjetas alternativas con FFN Q3_K / Q2_K y selectores Q8_0 / Q3_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un borrador de decodificación especulativa para un trunk denso. Según la model card, el borrador no dispone de embedding de tokens ni de cabeza de salida propios: los reutiliza del modelo objetivo Muse Glimmer 1.5 30B, de modo que el coste completo del borrador es el fichero GGUF más unos 45 MiB de KV cache propia. El trunk declara 13 capas globales con un KV de 13,3 KiB por token en f16.

No hay entrenamiento: se parte de los pesos publicados del borrador oficial DFlash-2 y se reasigna la precisión por grupos de tensores. Las dos tablas selectoras se mantienen en Q6_K y las normas en F32; atención, fc y conv_proj bajan a Q3_K; el FFN (75 % de los pesos) pasa a IQ2_XXS con una matriz de importancia recogida por el autor sobre prompts propios en una sesión especulativa en vivo, archivo `imatrix-ffn-onpolicy.dat`. El autor compara una cuantización uniforme Q8_0 (2 810 MiB, sin ganancia medible en tau) con la asignación mixta, y señala que un FFN Q2_K sin calibrar pierde un 7–10 % de tau, mientras que el calibrado no pierde nada.

El perfil de ejecución recomendado usa `--spec-type draft-dflash`, `--spec-draft-n-max 4`, `--spec-draft-p-min 0` y muestreo probabilístico; el autor indica que este perfil es entre un 18 % (código) y un 45 % (prosa) más rápido que el `n_max 15` citado en los README del trunk.

## Capacidades

- Generación de texto asistida por decodificación especulativa: acelera la inferencia del trunk Muse Glimmer 1.5 30B con llama.cpp.
- Reducción de huella de VRAM del borrador (849 MiB en la tarjeta L3) para liberar contexto en GPUs de 16 GB.
- Compatible con el perfil de ejecución medido por el autor en escenarios de código y prosa.
- Proporciona soporte de decodificación especulativa con muestreo probabilístico (`--spec-draft-sampling probabilistic`).
- Preserva el comportamiento en trayectorias de tool calling de agente, según el autor (+1 % / +0,6 % frente al drafter oficial).
- No es un modelo generativo autónomo: requiere el trunk Muse Glimmer 1.5 30B y una build de llama.cpp que conozca la arquitectura `muse-glimmer`.

## Casos de uso

- Aceleración de inferencia en local con 16 GB de VRAM: sirve como borrador de DFlash-2 junto al trunk IQ2_S para obtener ganancias de velocidad manteniendo el contexto en la misma tarjeta, ya que recupera 708 MiB frente al borrador oficial.
- Servidores de chat en producción con llama-server: el perfil `n_max 4` y muestreo probabilístico reduce la latencia en código (18 %) y prosa (45 %) frente al ajuste `n_max 15` del trunk.
- Despliegues de contexto muy largo en GPUs de 16 GB: según el autor, el borrador cabe en 849 MiB y permite ventanas de al menos 327 680 tokens con KV f16, 393 216 con `q8_0` y 524 288 con `q4_0`.
- Agentes con tool calling: el autor reporta que las trayectorias de llamada a herramientas no degradan respecto al borrador oficial (+1 % / +0,6 %), útil para pipelines de agente locales.
- Evaluación y replicabilidad de cuantización mixta: el repo incluye la matriz de importancia (`imatrix-ffn-onpolicy.dat`) y la asignación de tipos de los 81 tensores (`tensor-allocation/`), permitiendo reconstruir la tarjeta L3.
- Fallback sin calibración: la tarjeta L1b (1 285 MiB, FFN Q3_K sin matriz de importancia) permite desplegar sin el fichero imatrix cuando no se quiere una tarjeta calibrada.
- Investigación sobre decodificación especulativa con `n_max` bajo: la tarjeta L2b (986 MiB) y las mediciones de tau sirven para estudiar el compromiso entre tamaño del borrador y tasa de aceptación.

## Benchmarks y rendimiento

| Metrica | Resultado (segun autor) |
|---|---|
| VRAM del borrador L3 | 849 MiB (−45,5 % vs Q4_K oficial, 1 557 MiB) |
| Tau vs borrador oficial | +3,4 % sobre 12 pares (9+/3−, considerado ruido) |
| Tau vs tarjeta 1.0.0, 1.2 | −1,2 % |
| Decode | +4,9 % vs borrador oficial |
| Trayectorias de tool calling de agente | +1 % / +0,6 % |
| Tarjeta L1b | 1 285 MiB, tau −1,3 % (ruido, 8 pares) |
| Tarjeta L1a | 1 223 MiB, tau −3,7 % (ruido) |
| Tarjeta L2b | 986 MiB, tau −6,9 % (tendencia visible) |
| Ahorro de contexto en 16 GB | ~54 000 tokens de contexto f16 adicionales por 708 MiB liberados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las cifras anteriores son mediciones internas del autor sobre la tasa de aceptación (tau) y la velocidad de decodificación.

## Requisitos de hardware

- VRAM del borrador: 849 MiB en L3, 985 MiB en L2b, 1 223 MiB en L1a, 1 285 MiB en L1b, más ~45 MiB de KV cache propia y medio gigabyte libre tras la carga recomendado por el autor.
- GPU objetivo: configuraciones de 16 GB (caso LowVRAM), con margen para el trunk Muse Glimmer 1.5 30B en IQ2_S; en tarjetas de mayor capacidad (A100, H100) el ahorro se puede dedicar a contexto, batch o un trunk más grande.
- Cabe en GPU consumer de 16 GB junto al trunk; el autor no detalla modelos concretos de RTX.
- Opciones de despliegue: llama.cpp estándar (build 12345 probada), `llama-server` con `--spec-type draft-dflash`; requiere una build que conozca la arquitectura `muse-glimmer`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras absolutas; comparativamente, el perfil medido es 18 % más rápido en código y 45 % más rápido en prosa que el `n_max 15` citado en el trunk.

## Comparativa con modelos similares

| Elemento | DFlash2 LowVRAM L3 | Borrador oficial DFlash-2 Q4_K | DFlash2 LowVRAM L1b | LowVRAM L2b |
|---|---|---|---|---|
| VRAM del borrador | 849 MiB | 1 557 MiB | 1 285 MiB | 986 MiB |
| Tipo de FFN | IQ2_XXS calibrado | Q4_K | Q3_K | Q2_K sin calibrar |
| Tau vs oficial | +3,4 % | referencia | −1,3 % (ruido) | −6,9 % |
| Licencia | Apache 2.0 | no disponible | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face (repo ARRANCORE) | repo oficial de Muse Glimmer | Hugging Face | Hugging Face |

No se dispone de datos de otros modelos borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es autónomo: necesita el trunk Muse Glimmer 1.5 30B y una build de llama.cpp que soporte la arquitectura `muse-glimmer` y `--spec-type draft-dflash`.
- Las causas de mejora en tau están en el rango de ruido según el propio autor (12 pares, 9+/3−); no hay evidencia de mejora real de calidad, solo de VRAM.
- Las mediciones de tau y velocidad son internas del autor y no están contrastadas con benchmarks estándar publicados.
- La calibración L3 depende de una matriz de importancia colectada sobre prompts propios del autor; su comportamiento fuera de esa distribución no está medido.
- No se han publicado idiomas soportados; el borrador hereda el comportamiento lingüístico del trunk.
- Riesgo de alucinación: no aplica como modelo generativo, pero hereda las limitaciones del trunk en producción.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales declaradas; conviene comprobar los términos del trunk Muse Glimmer 1.5 30B para uso comercial combinado.
- El `n_max` por defecto (15) citado en el README del trunk es más lento que el perfil medido; una configuración incorrecta puede dar rendimientos peores que el borrador oficial.
- El tamaño del repo (4,6 GB) incluye varias tarjetas y archivos auxiliares; el fichero GGUF concreto descargado no ocupa eso.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio con licencia (citado en el card): https://github.com/vmfu/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Archivo de perfil y mediciones: `profile.md` (en el repo)
- Matriz de importancia para reconstruir L3: `DFlash2-Muse-Glimmer-1.5-30B-LowVRAM-imatrix-ffn-onpolicy.dat` (en el repo)
- Asignación de tipos de los 81 tensores: carpeta `tensor-allocation/` (en el repo)
