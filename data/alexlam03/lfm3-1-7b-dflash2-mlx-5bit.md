# alexLam03/LFM3-1.7B-DFlash2-MLX-5bit

## Resumen

LFM3-1.7B-DFlash2-MLX-5bit es una conversion no oficial a formato MLX de 5 bits del modelo borrador (draft model) DFlash2 asociado a LFM3-1.7B, desarrollado originalmente por Liquid AI. No es un modelo autonomo: se trata de un drafter de 233 MB que se usa junto a LFM3-1.7B como modelo objetivo para acelerar la inferencia mediante decodificacion especulativa en Apple Silicon. La conversion la firma el usuario alexLam03 y esta pensada para ejecutarse con `mlx-lm` o `mlx-vlm` en chips de la serie M de Apple.

El mecanismo es el de un drafter de bloques: propone 15 tokens de una sola pasada y el modelo objetivo verifica el bloque completo, descartando las predicciones erroneas. Segun las mediciones del autor en un M4 Pro de 24 GB con LFM3-1.7B-MLX-8bit como objetivo, esta variante de 5 bits alcanza hasta 275 tokens por segundo en tareas de matematicas con modo thinking activado (x2.3 frente a no usar drafter) y 130 tok/s en instrucciones cotidianas (x1.1). El modelo base DFlash2 fue creado por Liquid AI y esta orientado a chips mas recientes; el autor recomienda DSpark en chips M4 o anteriores.

La relevancia actual es practica: permite acelerar un modelo de 1.7B en Mac sin cambiar las respuestas (la verificacion del objetivo descarta los errores del drafter), con un coste de memoria de solo 233 MB adicionales. La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificacion especulativa por bloques; capas lineales y dos codebooks de selector cuantizados, normas y kernels de convolucion en BF16 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo 0.2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits, group size 64, formato affine estandar de MLX; escalas y sesgos reajustados por minimos cuadrados ponderados por la activacion media al cuadrado de cada canal de entrada |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (limitada para empresas con ingresos anuales >= 10 millones de USD); conversion no oficial no avalada por Liquid AI |
| Formato de pesos | safetensors (layout `DFlash2DraftModel` de mlx-vlm), libreria MLX |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa disenado para proponer bloques de 15 tokens en una sola pasada, que el modelo objetivo LFM3-1.7B verifica de forma conjunta. La arquitectura interna del drafter no se detalla en la informacion disponible; si se indica que la conversion cuantiza a 5 bits las capas lineales y los dos codebooks de selector, manteniendo en BF16 las normas y los kernels base de convolucion. Los tensores se renombraron al layout de `mlx-vlm` y el `config.json` se reescribio con los parametros de cuantizacion anadidos.

No se dispone de datos sobre el entrenamiento del drafter original (numero de tokens, composicion del dataset, uso de RLHF o DPO). La conversion se realizo desde `LiquidAI/LFM3-1.7B-DFlash2`, revision `2e5428869729d8afd7824b06d88c531d06593a92`. Como innovacion tecnica destacable, el autor senala que Liquid AI verifica un arbol de tokens en lugar de una cadena unica, por lo que sus cifras publicadas no son directamente comparables con las de esta conversion, que verifica una cadena de 15 tokens. La calibracion de la cuantizacion uso 36 de las 72 respuestas de la tabla de aceptacion; en las otras 36 la variacion frente a BF16 fue de -2.0%, +1.9% y -1.4% segun la columna.

## Capacidades

- Generacion de texto como drafter: propone bloques de 15 tokens que el modelo objetivo verifica, sin alterar el texto final salvo en empates o casi empates de probabilidad.
- Aceleracion de razonamiento matematico: mayor ganancia en texto predecible, como cadenas de razonamiento de GSM8K (hasta x2.3 con thinking activado).
- Aceleracion de instrucciones cotidianas: ganancia menor (x1.1) en prompts de IFEval; con `--draft-tokens 5` sube a x1.2 (144-146 tok/s).
- Modo thinking: el script `generate.py` incluye la opcion `--no-thinking` para desactivar el razonamiento del objetivo.
- Compatibilidad con `mlx-vlm` 0.8.6: `load_drafter` carga los ficheros y produce los mismos borradores (aunque esa version aun no puede usar LFM3 como objetivo).
- Soporte de tool calling, agentes, vision, audio y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Mac: usar el drafter junto a LFM3-1.7B-MLX-8bit en un M4 Pro o superior para pasar de 122 a 275 tok/s en matematicas con thinking, ideal para prototipado interactivo en portatiles Apple Silicon.
- Razonamiento matematico en local: el caso con mayor ganancia (x2.3 en GSM8K con thinking) permite resolver problemas aritmeticos de varios pasos con baja latencia sin GPU dedicada.
- Asistentes de instrucciones cotidianas: con `--draft-tokens 5` se obtienen 144-146 tok/s en prompts de IFEval, adecuado para chat y generacion de texto en tiempo real.
- Evaluacion comparativa de drafters: el script `generate.py --compare` imprime la velocidad con y sin drafter, util para medir el impacto real en un chip concreto antes de adoptar la configuracion.
- Integracion en pipelines MLX existentes: los ficheros siguen el layout `DFlash2DraftModel` de `mlx-vlm`, por lo que `load_drafter` los carga directamente en version 0.8.6.
- Pruebas de decodificacion especulativa en investigacion: permite reproducir experimentos de aceptacion de tokens (6.26 tokens aceptados por pasada en GSM8K con thinking, frente a 6.40 en BF16) con un drafter de solo 233 MB.
- Despliegue en entornos con memoria limitada: al ocupar 233 MB, se puede anadir a una instalacion de LFM3-1.7B en Mac de 24 GB sin comprometer el presupuesto de memoria.

## Benchmarks y rendimiento

Velocidad en Apple M4 Pro, 24 GB, con LFM3-1.7B-MLX-8bit como objetivo (tok/s; entre parentesis, ganancia frente al objetivo solo):

| Build | Tamano | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas |
|---|---:|---:|---:|---:|
| Sin drafter | - | 122 | 121 | 121 |
| BF16 original | 678 MB | 254 (x2.1) | 187 (x1.5) | 119 (x1.0) |
| 8-bit | 360 MB | 277 (x2.3) | 212 (x1.8) | 134 (x1.1) |
| 6-bit | 275 MB | 291 (x2.4) | 209 (x1.7) | 134 (x1.1) |
| 5-bit (este modelo) | 233 MB | 275 (x2.3) | 204 (x1.7) | 130 (x1.1) |
| 4-bit | 191 MB | 267 (x2.2) | 206 (x1.7) | 128 (x1.1) |

Aceptacion (tokens aceptados + 1 por pasada del objetivo; entre parentesis, cambio frente a BF16):

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 6.40 | 4.92 | 2.68 |
| 8-bit | 360 MB | 6.42 (+0.3%) | 4.94 (+0.5%) | 2.69 (+0.3%) |
| 6-bit | 275 MB | 6.39 (-0.2%) | 4.95 (+0.7%) | 2.69 (+0.3%) |
| 5-bit (este modelo) | 233 MB | 6.26 (-2.2%) | 4.92 (+0.0%) | 2.67 (-0.6%) |
| 4-bit | 191 MB | 6.13 (-4.3%) | 4.69 (-4.7%) | 2.63 (-1.9%) |

Metodologia: decodificacion greedy con verificacion real y rollback de cache, 15 tokens borrador por pasada, prompts de GSM8K e IFEval (6 por columna en velocidad, 24 en aceptacion), hasta 256 tokens nuevos, sin contar el procesamiento del prompt; baseline `mlx-lm`. Las diferencias de pocos puntos porcentuales entre builds estan dentro del ruido. Con `--draft-tokens 5` las instrucciones cotidianas suben a 144-146 tok/s (x1.2) en los cuatro builds, mientras matematicas baja a 243-249 y 201-207 tok/s. No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el drafter: 233 MB en 5 bits (frente a 678 MB en BF16 original, 360 MB en 8-bit, 275 MB en 6-bit y 191 MB en 4-bit).
- Hardware medido: Apple M4 Pro con 24 GB de memoria unificada, usando LFM3-1.7B-MLX-8bit como objetivo.
- GPU recomendadas: chips Apple Silicon; el autor indica que en M4 o anteriores conviene empezar con DSpark (6-bit), que fue mas rapido en todas las columnas de su prueba en M4 Pro, y que Liquid AI recomienda DFlash2 para chips mas nuevos; no hay mediciones en M5.
- Cabe en GPU consumer: si, en Mac con Apple Silicon; no hay datos para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (instalado desde git, ya que LFM3 no esta en release; comprobado con 0.32.2) mediante el script `generate.py` incluido; `mlx-vlm` 0.8.6 con `load_drafter` para cargar los borradores; soporte en oMLX mediante un pull request abierto no probado por el autor.
- Latencia y throughput: 275 tok/s en matematicas con thinking, 204 tok/s sin thinking y 130 tok/s en instrucciones cotidianas en M4 Pro (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (M4 Pro) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DFlash2 MLX 5-bit (este) | 233 MB | no disponible | 275 / 204 / 130 tok/s | LFM 1.0 | HF, conversion no oficial |
| DFlash2 MLX 6-bit | 275 MB | no disponible | 291 / 209 / 134 tok/s | LFM 1.0 | HF, conversion no oficial |
| DFlash2 MLX 8-bit | 360 MB | no disponible | 277 / 212 / 134 tok/s | LFM 1.0 | HF, conversion no oficial |
| DFlash2 MLX 4-bit | 191 MB | no disponible | 267 / 206 / 128 tok/s | LFM 1.0 | HF, conversion no oficial |
| DFlash2 BF16 original | 678 MB | no disponible | 254 / 187 / 119 tok/s | LFM 1.0 | HF (LiquidAI) |
| DSpark MLX 6-bit | no disponible | no disponible | mas rapido que DFlash2 en M4 Pro segun el autor | LFM 1.0 | HF, conversion no oficial |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-1.7B como modelo objetivo; por si solo no genera texto.
- La verificacion es por cadena de 15 tokens, no por arbol como en Liquid AI, por lo que las cifras publicadas por el fabricante no son directamente comparables.
- La aceptacion en 5 bits cae un 2.2% en GSM8K con thinking frente a BF16; el autor recomienda 6 bits como opcion mas segura por defecto.
- Diferencias de texto: el resultado coincide con decodificacion greedy salvo cuando dos tokens siguientes empatan o casi empatan, caso en que la aritmetica BF16 resuelve de forma distinta para un token y para un bloque.
- Rendimiento dependiente del chip: en M4 o anteriores DSpark fue mas rapido en todas las columnas; no hay mediciones en M5.
- Soporte de runtime incompleto: ningun runtime MLX conocido soporta LFM3 con este drafter de serie; `mlx-vlm` 0.8.6 no puede usar LFM3 como objetivo y el soporte en oMLX es un pull request sin probar.
- Licencia: LFM Open License v1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de USD; la conversion es no oficial y no esta avalada por Liquid AI.
- Idiomas soportados y contexto: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no hay datos especificos del drafter; al ser un componente de decodificacion especulativa, el texto final lo determina el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Variante 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Variante 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Alternativa DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Pull request oMLX: https://github.com/jundot/omlx/pull/6872
