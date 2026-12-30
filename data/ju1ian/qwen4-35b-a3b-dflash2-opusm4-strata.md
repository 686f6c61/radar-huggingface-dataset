# ju1ian/Qwen4-35B-A3B-DFlash2-OpusM4-Strata

## Resumen

`ju1ian/Qwen4-35B-A3B-DFlash2-OpusM4-Strata` es un drafter experimental para decodificacion especulativa derivado de `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` y empaquetado en formato Q4_0 Strata DFlash2 (`drafter-opus-m4-t70.pack`, 222.655.488 bytes). Lo publica el usuario `ju1ian` (Stickman803 en GitHub) y se apoya en el motor Strata (Niko1221/Strata) y en el modelo base `Qwen/Qwen4-35B-A3B`, del que hereda la referencia de arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos.

El artefacto no es un modelo generativo autonomo, sino un borrador (drafter) de 0,2 GB que propone tokens candidatos para que un verificador los acepte en bloque durante la decodificacion especulativa, aumentando el numero de tokens aceptados por pasada del modelo objetivo. El autor declara explicitamente que el pack solo se ha evaluado en modo offline con el script `equal.py` y que no se ha medido en GPU en vivo dentro de Strata ni Forge, por lo que debe tratarse como candidato experimental a contrastar con el drafter de referencia.

Su relevancia ahora es de nicho pero tecnica: documenta una receta de entrenamiento orientada a Q4_0-aware con calibracion de selectores (`norm.weight *= 0.70`), un factor de calibracion elegido sobre el mismo conjunto reservado que se reporta en la evaluacion, lo que limita la interpretacion de las ganancias publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un drafter DFlash2 para decodificacion especulativa; el modelo base Qwen4-35B-A3B es MoE segun el prefijo A3B) |
| Parametros totales | no disponible para el pack; modelo base: 35.000 millones (segun el ID `Qwen4-35B-A3B`) |
| Parametros activos | no disponible para el pack; modelo base: 3.000 millones (segun el ID `Qwen4-35B-A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (empaquetado en formato Strata DFlash2, `drafter-opus-m4-t70.pack`) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pack` propio de Strata (no safetensors ni GGUF); incluye `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El artefacto es un borrador de especulacion de tipo DFlash2 para el motor Strata, distribuido como un unico fichero `drafter-opus-m4-t70.pack` de 222.655.488 bytes con SHA-256 `093c9118c105ef20672ac52794b1fc9a7664129e60d0e28e00ba5ad1c1994af0`. Se parte del checkpoint `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` y se empaqueta en cuantizacion Q4_0 del motor Strata, con selectores de confianza entrenados para el control de anchura (width gating). La model card no detalla la arquitectura interna del drafter (numero de capas, dimensiones ni mecanismo de atencion), solo la receta de entrenamiento y la evaluacion.

Los datos de entrenamiento son 3,17 millones de tokens de respuesta generados por `Qwen/Qwen4-35B-A3B` en BF16 publico sobre prompts sinteticos y publicos de agentes, ofimatica (dominios ficticios), chat, matematicas y codigo, mas 0,22 millones de tokens de filas de motor del 8 de diciembre de 2026 (solo prompts publicos o sinteticos). La receta consta de una epoca a learning rate 1,5e-4 (fase m2) y otras 1,5 epocas a 1,2e-4 (fase m4) con los codebooks de los selectores entrenados y el texto general contado dos veces, todo Q4_0-aware. La funcion objetivo combina entropia cruzada frente a los 20 logits de mayor probabilidad del modelo objetivo menos la longitud esperada de tokens aceptados (`--len-coef 1`). Posteriormente se aplica `norm.weight *= 0.70` para calibrar las confianzas del selector de cara al width gating.

## Capacidades

- No genera texto de forma autonoma: actua como borrador del decodificador especulativo del motor Strata y produce candidatos que el modelo objetivo acepta o rechaza.
- Decodificacion especulativa con contrato de multiples candidatos por paso: la evaluacion reporta aceptados "de 7", es decir, hasta 7 tokens candidatos por pasada.
- Control de anchura mediante selectores de confianza calibrados (width gating).
- Orientado a filas de motor y prompts de tipo agente, ofimatica, chat, matematicas y codigo, segun la composicion del conjunto de entrenamiento.
- Cuantizacion Q4_0 pensada para motores Strata y, segun las etiquetas del repositorio, para GPU RDNA2 (`rdna2`).
- Multilingue: no disponible; la model card no declara idiomas.
- Tool calling, agentes y razonamiento multi-paso: no disponibles como capacidades declaradas del drafter.

## Casos de uso

- Aceleracion de inferencia de `Qwen4-35B-A3B` en Strata: instalar el `.pack` como drafter junto al modelo objetivo y medir tokens aceptados por pasada frente a `dari-ai/Qwen4-35B-A3B-DFlash2-Agent`. Es el uso previsto por el autor, aunque requiere validacion en GPU real.
- Flujos de agentes con prompts de ofimatica o agentes sinteticos: la evaluacion offline muestra la mayor ganancia mediana (+9,8%) en filas de motor, incluido el subconjunto de dominios no vistos (+9,8%), lo que encaja con cargas de agentes que cambian de dominio.
- Banchmarking de pipelines de decodificacion especulativa: sirve como candidato empaquetado en Q4_0 frente a `drafter-f2.pack` (+1,7% global de referencia) para reproducir la comparacion con `equal.py` a temperatura 1,0.
- Despliegue en GPU consume con arquitectura RDNA2: el paquete ocupa 0,2 GB y la etiqueta `rdna2` apunta a un escenario de consumer de AMD, aunque no se han publicado cifras de VRAM ni latencia.
- Chat general multiusuario: la ganancia en el subconjunto general es limitada (+2,1% con IC 95% de +1,3 a +3,0), por lo que solo aporta en cargas dominadas por texto general si se acepta ese margen minimo.
- Evaluacion de calibracion de selectores: el factor 0,70 sobre `norm.weight` puede replicarse o ajustarse sobre datos propios para estudiar el efecto del width gating en el numero de tokens aceptados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta la evaluacion offline con `equal.py` contra el baseline empaquetado `dari-ai`, a temperatura 1,0 y con igual numero de filas de verificacion:

| Subconjunto | Respuestas | Tokens | `dari-ai` tok/pasada | `opus-m4-t70` tok/pasada | Ganancia (IC 95%) | Aceptados de 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Filas de motor | 207 | 118.686 | 3,848 (5,73 filas) | 4,225 (filas iguales) | +9,8% (+8,9 a +10,7) | 3,869 a 4,395 |
| Filas de motor, dominios no vistos | 98 | 60.018 | 3,841 (5,73 filas) | 4,217 (filas iguales) | +9,8% (+8,6 a +10,9) | 3,817 a 4,343 |
| General | 132 | 136.850 | 2,875 (4,79 filas) | 2,936 (filas iguales) | +2,1% (+1,3 a +3,0) | 2,771 a 2,863 |
| Todos | 660 | 417.591 | 3,439 (5,33 filas) | 3,663 (filas iguales) | +6,5% (+5,6 a +7,5) | 3,495 a 3,867 |

Como referencia, `drafter-f2.pack` obtuvo +2,8% en filas de motor, +0,4% en general y +1,7% global frente al mismo baseline `dari-ai` en `equal.py`. Todas estas cifras son offline; no hay mediciones en GPU en vivo.

## Requisitos de hardware

- El pack ocupa 222.655.488 bytes (unos 0,21 GB) en disco, por lo que el almacenamiento del drafter no es limitante.
- La VRAM adicional real del drafter en inferencia no esta medida; debe sumarse a la del modelo objetivo `Qwen4-35B-A3B`, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible; la etiqueta `rdna2` del repositorio apunta a GPU AMD de arquitectura RDNA2, sin datos de latencia ni throughput.
- Cabe en GPU consumer en principio por el tamano del paquete (0,2 GB), pero no hay verificacion publicada de ejecucion en tarjetas concretas.
- Opciones de despliegue: motor Strata (Niko1221/Strata) y, segun la model card, tambien Forge; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es un `.pack` propio.
- Latencia y throughput estimados: no disponibles; el autor indica que no se ha bancheado en GPU en Strata ni Forge.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|---|
| `ju1ian/Qwen4-35B-A3B-DFlash2-OpusM4-Strata` | Drafter DFlash2 para Qwen4-35B-A3B | no disponible (pack de 0,2 GB) | no disponible | +6,5% global, +9,8% motor (offline, `equal.py`) | apache-2.0 | `.pack` Strata Q4_0 |
| `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` | Drafter DFlash2 base del fine-tune | no disponible | no disponible | Baseline de la comparacion (3,439 tok/pasada global) | no disponible | no disponible |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Drafter DFlash2 alternativo | no disponible | no disponible | no disponible | no disponible | no disponible |
| `drafter-f2.pack` | Drafter alternativo en Strata | no disponible | no disponible | +1,7% global, +2,8% motor (offline) | no disponible | `.pack` Strata |
| `Qwen/Qwen4-35B-A3B` | Modelo objetivo | 35.000 M totales / 3.000 M activos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: la model card declara que el pack no se ha bancheado en GPU en vivo en Strata ni Forge; las cifras son exclusivamente offline con `equal.py`.
- Sobreajuste de la calibracion: el factor 0,70 de `norm.weight` se eligio sobre el mismo conjunto reservado que se reporta, por lo que las ganancias publicadas pueden estar optimistas.
- No es un modelo de proposito general: no genera texto por si mismo, no tiene capacidades de tool calling ni de agentes declaradas, y solo tiene sentido junto al modelo objetivo y el motor Strata.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; el entrenamiento citado es de prompts sinteticos y publicos sin desglose linguistico.
- Dependencia de motor propietario: el formato `.pack` de Strata no es portable a vLLM, llama.cpp, Ollama ni TGI; requiere el motor Niko1221/Strata.
- Rendimiento dependiente de la carga: la ganancia global es +6,5%, pero baja a +2,1% en texto general; en cargas no dominadas por prompts de agente u ofimatica el beneficio puede ser marginal.
- Sin datos de sesgo ni de alucinacion: la model card no documenta evaluaciones de sesgo, toxicidad o fidelidad; al tratarse de un borrador, la responsabilidad de calidad recae en el verificador y en umbrales de aceptacion.
- Licencia: apache-2.0 en el repositorio del pack, pero las licencias de los checkpoints intermedios (`dari-ai`, `RadixArk`, `Qwen/Qwen4-35B-A3B`) figuran como no disponibles en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta y de creacion el 2026-12-30, lo que indica ausencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ju1ian/Qwen4-35B-A3B-DFlash2-OpusM4-Strata
- Modelo base del drafter: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Drafter alternativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Strata: https://github.com/Niko1221/Strata
- Perfil del autor/publisher: https://github.com/Stickman803
