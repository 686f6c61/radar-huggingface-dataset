# ahrazzle/SiliNanbeige-4.3-3B-v2

## Resumen

SiliNanbeige-4.3-3B-v2 es una variante experimental de 4 bits del modelo Nanbeige4.3-3B, desarrollada por ahrazzle (Moissanite Labs / Foundation-0). Se trata de un transformer "en bucle" (looped transformer) que reutiliza los mismos 22 bloques decodificadores en dos pasadas secuenciales (`num_loops = 2`), con 2.652.404.736 parametros en total y un checkpoint de 3.7304 GB (3.4742 GiB) en safetensors.

Sobre el checkpoint 4-bit v1 (`ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit`) se anaden dos mecanismos de estabilizacion sin recuantizar los pesos empaquetados: un proyector de entrada REM (rango 64, epsilon 0.30) en los 88 sitios de entrada de las lineales del decodificador, y un guardia en tiempo de ejecucion sin parametros (`SchmittMultiBandLoopGuard`) que vigila la frontera entre el bucle 1 y el bucle 2.

Su relevancia es acotada: esta pensado para investigacion sobre como los modelos en bucle amplifican perturbaciones fuera de la manifold de calibracion y para inferencia con poca VRAM (3.4742 GiB), no como un modelo nuevo ni como referencia general de razonamiento. Los resultados son mixtos: mejora la perplejidad en WikiText-2 (31.1992 frente a 31.8153 de v1) pero empeora en C4 (49.1356 frente a 48.1813), y la suite de 16 prompts exactos baja de 9/16 a 8/16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer), 22 bloques decodificadores reutilizados en 2 pasadas (`num_loops = 2`), con proyector de entrada REM y guardia Schmitt en runtime |
| Parametros totales | 2.652.404.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit empaquetado en lineales del decodificador (`SymInt4Linear`); embeddings, cabeza de salida y normas en 16-bit |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Nanbeige/Nanbeige4.3-3B) |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.3-3B, un transformer en bucle que ejecuta los mismos 22 bloques fisicos dos veces de forma secuencial. Sobre el checkpoint v1 de 4 bits (`PC-WSC + DRQ`, cuantizado contra el Hessiano conjunto de bucle 1 y bucle 2) se anaden dos defensas ortogonales sin tocar los 154 tensores `qweight` y `scales` empaquetados, que permanecen identicos bit a bit a v1.

La primera es REM (`REM(eps=0.30, k=64)`): en los 88 sitios donde una capa lee su entrada, una matriz fija resta el 30% de la entrada a lo largo de 64 direcciones elegidas a partir de donde el segundo bucle se desvia de los datos de calibracion. La segunda es el `SchmittMultiBandLoopGuard`, un control en runtime sin parametros que compara los estados del primer y segundo bucle buscando cuatro senales de aviso (crecimiento excesivo, cambio insuficiente, angulos repetidos y perdida de alineacion) y amortigua el segundo bucle hacia el primero solo tras varios bloques de senal mala. Se probaron controles nulos con bases de proyeccion aleatorias en el mismo complemento ortogonal: empeoraron las medidas de deriva, lo que respalda que las direcciones elegidas aportan. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento en dos pasadas mediante la recurrencia del transformer en bucle.
- Inferencia de bajo consumo de VRAM: el checkpoint ocupa 3.4742 GiB.
- Decodificacion acelerada con kernel Triton (10.59 tok/s en L4) frente a PyTorch plano (1.17 tok/s).
- Guardia en runtime frente a perturbaciones inyectadas graves en la frontera entre bucles.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre modelos en bucle: permite estudiar como la recurrencia de dos pasadas amplifica perturbaciones fuera de la manifold de calibracion, comparando contra controles nulos con bases de proyeccion aleatorias.
- Inferencia en GPU de baja VRAM: con 3.4742 GiB de checkpoint cabe en tarjetas de consumo y en GPUs de servidor modestas como la L4, donde alcanza 10.59 tok/s con el kernel Triton.
- Experimentos de robustez adversarial: el guardia Schmitt reduce DreamAmp un 9.53% y AdvGain un 17.17% frente a v1, util para evaluar defensas en tiempo de ejecucion.
- Evaluacion de cuantizacion post-entrenamiento: al mantener los pesos 4-bit identicos a v1, sirve para aislar el efecto de los proyectores y el guardia en perplejidad y divergencia KL.
- Prototipado de chat en ingles: el pipeline es text-generation y el modelo esta etiquetado como conversacional, aunque con solo 8/16 aciertos exactos en la suite de prompts su uso en produccion no esta justificado.
- Estudio de latencia y kernels: la diferencia entre 10.59 tok/s con Triton y 1.17 tok/s en PyTorch plano lo convierte en un banco de pruebas para optimizacion de kernels en arquitecturas recurrentes.

## Benchmarks y rendimiento

| Metrica | SiliNanbeige-4.3-3B-v2 | v1 (4-bit) | 16-bit (base) |
|---|---|---|---|
| Perplejidad WikiText-2 | 31.1992 | 31.8153 | 31.7334 |
| Perplejidad C4 | 49.1356 | 48.1813 | no disponible |
| Divergencia KL (WikiText-2) | 0.190704 | 0.193105 | no disponible |
| Suite de 16 prompts (exactos) | 8/16 | 9/16 | 9/16 |
| DreamAmp (vs v1) | -9.53% | referencia | no disponible |
| AdvPost (vs v1) | -5.34% | referencia | no disponible |
| AdvGain (vs v1) | -17.17% | referencia | no disponible |
| Falsos positivos del guardia en texto limpio | 0/76 | no aplica | no aplica |
| Deriva KLD en texto limpio | 0.00000000 | no aplica | no aplica |
| Supresion de chattering-flip | 93.75% | no aplica | no aplica |
| Decodificacion en L4 | 10.59 tok/s (Triton), 1.17 tok/s (PyTorch) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.4742 GiB para los pesos en 4 bits; el consumo total depende del contexto y de las activaciones, no disponible.
- GPU recomendadas: L4 (medida de referencia con 10.59 tok/s usando Triton); por tamano, cabe en GPUs de consumo con al menos 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, condicionado a disponer de al menos 6-8 GB de VRAM libres.
- Opciones de despliegue: transformers con `trust_remote_code=True` y kernel Triton; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10.59 tok/s en L4 con Triton; 1.17 tok/s en PyTorch plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliNanbeige-4.3-3B-v2 | 2.652.404.736 | no disponible | PPL WikiText-2 31.1992; 8/16 exactos | Apache 2.0 | Hugging Face, 69 descargas |
| ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit (v1) | no disponible | no disponible | PPL WikiText-2 31.8153; 9/16 exactos | Apache 2.0 (heredada) | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base 16-bit) | no disponible | no disponible | PPL WikiText-2 31.7334; 9/16 exactos | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora no es uniforme: WikiText-2 y la divergencia KL mejoran, pero C4 empeora (48.1813 a 49.1356) y la suite de 16 prompts exactos baja de 9/16 a 8/16.
- El guardia Schmitt detecta perturbaciones inyectadas graves, pero no perturbaciones leves dentro de la manifold.
- Solo soporta ingles; no hay datos de contexto maximo ni de comportamiento multilingue.
- Riesgo de alucinacion no cuantificado; el modelo no esta pensado como referencia general de razonamiento.
- Uso comercial permitido por la licencia Apache 2.0 heredada, pero el modelo es un experimento de investigacion con 69 descargas y 0 likes, sin validacion de produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- La decodificacion en PyTorch plano es muy lenta (1.17 tok/s); el uso practico depende del kernel Triton.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2
- Checkpoint padre v1: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Coleccion: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Repositorio bi0: https://github.com/Foundation-0/bi0
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/SiliNanbeige-4.3-3B-v2/blob/main/LICENSE
