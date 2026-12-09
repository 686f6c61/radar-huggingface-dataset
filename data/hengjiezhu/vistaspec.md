# HengjieZhu/VistaSpec

## Resumen

VistaSpec es un conjunto de ocho checkpoints de rectificadores de características residuales con compuerta visual, publicados por HengjieZhu, que se acoplan a parejas de modelo objetivo y drafter especulativo para evitar la degradación de la decodificación especulativa en agentes multimodales de horizonte largo (50-64 turnos, contextos que crecen por encima de 40k tokens). No es un modelo de lenguaje autónomo: es un componente auxiliar de aproximadamente 0,47-0,53 millones de parámetros (1,78-2,04 MB por checkpoint, unos 16,2 MB en total) que se entrena con los pesos del objetivo y del drafter completamente congelados, preservando una verificación greedy estrictamente sin pérdida token a token.

El problema que resuelve es concreto: en bucles agénticos multimodales prolongados, los drafters de decodificación especulativa (HiViS, MSD, EAGLE-3, DFlash, MMFlash) ven caer drásticamente su longitud aceptada y su aceleración conforme el contexto se llena de observaciones visuales y texto acumulado. VistaSpec combina dos mecanismos: una compactación de contexto consciente del turno que retiene el system prompt, los K turnos completos más recientes y la observación actual en una caché KV del drafter contigua y sin huecos (reducción del 89,7 % al 92,0 % del pico de KV de drafting), y una rectificación de características con compuerta visual mediante un adaptador residual de rango 64 condicionado por log-masses de atención imagen/texto estandarizadas.

La relevancia actual reside en que cubre cuatro familias de VLM objetivo (Qwen2.5-VL-7B, Qwen3-VL-8B, Gemma 4 12B y Qwen3.5-9B) y cinco familias de drafter, con licencia Apache 2.0, lo que permite integrar aceleración especulativa en pipelines agénticos multimodales sin reentrenar los modelos base ni sacrificar la fidelidad de la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de rango 64 con compuerta visual sobre decodificacion especulativa (rectificador de caracteristicas); modelos objetivo transformer VLM |
| Parametros totales | 466.153-533.273 por checkpoint (segun pareja objetivo-drafter) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Diseñado para contextos agénticos que crecen por encima de 40k tokens (50-64 turnos) |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante, formato .pt) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), no safetensors ni GGUF |

## Arquitectura y entrenamiento

VistaSpec no modifica los pesos del modelo objetivo ni del drafter: ambos permanecen congelados durante todo el proceso. El componente entrenado es un adaptador residual ligero de rango 64 que actúa sobre los estados ocultos del drafter, condicionado por un vector z de log-masses de atención imagen/texto estandarizadas provenientes del historial oculto. La dimensión del adaptador varía según la familia objetivo: d=3584 con s=56 para Qwen2.5-VL-7B, d=4096 con s=72 para Qwen3-VL-8B, d=3840 con s=16 para Gemma 4 12B y d=4096 con s=16 para Qwen3.5-9B.

El entrenamiento se realiza offline con entropía cruzada sobre cadenas multi-profundidad y bloques paralelos, es decir, se supervisa la predicción del drafter en varios puntos de la secuencia de borrador simultáneamente. A esto se suma la compactación de contexto consciente del turno, que reconstruye una caché KV del drafter contigua eliminando huecos entre turnos y reduciendo el pico de memoria KV entre un 89,7 % y un 92,0 %. La verificación greedy se mantiene sin pérdida token a token, de modo que la salida final coincide exactamente con la del modelo objetivo sin especulación.

## Capacidades

- Aceleración de decodificación especulativa en agentes multimodales de horizonte largo, con incrementos de velocidad de hasta 5,79x en la tabla principal.
- Rectificación de características del drafter condicionada visualmente mediante log-masses de atención imagen/texto.
- Compactación de contexto por turnos con retención del system prompt, los K turnos recientes y la observación actual.
- Compatibilidad con cinco familias de drafter: HiViS, MSD, EAGLE-3, DFlash y MMFlash.
- Compatibilidad con cuatro familias de VLM objetivo: Qwen2.5-VL-7B, Qwen3-VL-8B, Gemma 4 12B y Qwen3.5-9B.
- Verificación greedy sin pérdida: la salida verificada es idéntica a la del modelo objetivo.
- No incluye generación de texto, visión, tool calling ni razonamiento por sí mismo; hereda las capacidades del VLM objetivo al que se acopla.

## Casos de uso

- Agentes de navegación web automatizada: acoplado a Qwen2.5-VL-7B con HiViS, permite sostener sesiones de decenas de turnos sobre OSWorld-Verified con una aceleración de 2,66x y una longitud aceptada de 5,18, frente a 1,42x y 2,73 del drafter nativo.
- Automatización de escritorio y tareas GUI de varios pasos: en OSWorld-Verified con Gemma 4 12B y DFlash se alcanza 3,30x de velocidad, adecuado para pipelines que encadenan capturas de pantalla y acciones sobre la interfaz.
- Agentes de razonamiento visual en entornos de juego o simulación: en VAGEN Sokoban con Qwen3.5-9B y DFlash se obtiene 4,65x con longitud aceptada de 11,22, útil para bucles de planificación con realimentación visual constante.
- Evaluación de modelos en benchmarks agénticos de horizonte largo: permite ejecutar BALROG, Crafter o Sokoban con decodificación especulativa sin degradar la calidad, reduciendo el coste de evaluación.
- Despliegue de asistentes multimodales con latencia ajustada: al recortar entre un 89,7 % y un 92,0 % el pico de KV del drafter, habilita contextos de 40k+ tokens en GPUs con memoria limitada.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar la degradación de drafters en contextos largos y comparar estrategias de rectificación con pesos congelados.
- Integración en pilotes de agentes con Gemma 4 12B y EAGLE-3: alcanza 4,47x en BALROG y 4,33x en Sokoban, adecuado para entornos donde ya se usa ese drafter.

## Benchmarks y rendimiento

Resultados sobre trayectorias de horizonte largo retenidas, en formato longitud aceptada / aceleración de decodificación frente a decodificación autorregresiva. En negrita, el valor superior de cada pareja.

| Objetivo y metodo | BALROG | VAGEN Sokoban | Crafter | OSWorld-Verified |
|---|---|---|---|---|
| Qwen2.5-VL-7B, HiViS nativo | 3,42 / 1,42x | 2,83 / 1,31x | 2,91 / 1,22x | 2,73 / 1,42x |
| Qwen2.5-VL-7B, HiViS + VistaSpec | 5,40 / 2,63x | 5,34 / 2,58x | 5,50 / 2,65x | 5,18 / 2,66x |
| Qwen2.5-VL-7B, MSD nativo | 2,23 / 1,03x | 1,48 / 0,83x | 1,72 / 0,87x | 1,99 / 1,13x |
| Qwen2.5-VL-7B, MSD + VistaSpec | 4,84 / 2,27x | 4,92 / 2,37x | 5,31 / 2,55x | 4,87 / 2,51x |
| Qwen3-VL-8B, EAGLE-3 MNN nativo | 3,61 / 1,14x | 3,33 / 0,99x | 2,56 / 0,85x | no disponible |
| Qwen3-VL-8B, EAGLE-3 MNN + VistaSpec | 4,66 / 1,83x | 4,98 / 1,81x | 4,44 / 1,71x | no disponible |
| Gemma 4 12B, EAGLE-3 nativo | 5,68 / 2,25x | 5,85 / 2,23x | 5,85 / 1,84x | 3,62 / 2,40x |
| Gemma 4 12B, EAGLE-3 + VistaSpec | 5,86 / 4,47x | 5,69 / 4,33x | 5,89 / 4,21x | 3,32 / 2,67x |
| Gemma 4 12B, DFlash nativo | 5,44 / 4,39x | 5,29 / 4,10x | 5,20 / 3,79x | 3,28 / 3,14x |
| Gemma 4 12B, DFlash + VistaSpec | 5,77 / 5,79x | 5,70 / 5,70x | 5,70 / 5,34x | 2,83 / 3,30x |
| Qwen3.5-9B, EAGLE-3 nativo | 6,07 / 2,42x | 5,50 / 2,18x | 5,36 / 1,89x | 4,91 / 1,92x |
| Qwen3.5-9B, EAGLE-3 + VistaSpec | 6,05 / 2,84x | 4,53 / 2,07x | 5,29 / 2,53x | 4,76 / 2,13x |
| Qwen3.5-9B, DFlash nativo | 13,56 / 4,99x | 11,51 / 4,34x | 11,00 / 3,69x | 10,06 / 3,50x |
| Qwen3.5-9B, DFlash + VistaSpec | 13,53 / 5,52x | 11,22 / 4,65x | 11,26 / 4,38x | 10,07 / 3,94x |
| Qwen3.5-9B, MMFlash nativo | 7,69 / 2,11x | 5,77 / 1,70x | 5,82 / 1,65x | 5,77 / 1,63x |
| Qwen3.5-9B, MMFlash + VistaSpec | 12,22 / 4,52x | 6,29 / 2,35x | 9,47 / 3,54x | 8,17 / 2,92x |

En Qwen3.5-9B con Sokoban, ampliar la retención a repeticiones de 3-7 turnos eleva MMFlash + VistaSpec (K=4) a 9,27 / 3,43x y EAGLE-3 + VistaSpec (K=8) a 5,69 / 2,84x.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints del rectificador ocupan entre 1,78 y 2,04 MB, pero el consumo real lo determina el VLM objetivo (7B a 12B) y el drafter asociado; no se especifica VRAM total en la informacion disponible.
- GPU recomendadas: no disponible. El tamaño del objetivo (Qwen2.5-VL-7B, Qwen3-VL-8B, Gemma 4 12B, Qwen3.5-9B) sugiere GPUs de centro de datos tipo A100 o H100 para ejecutar el VLM completo con drafter, pero el autor no publica una lista de GPUs.
- Cabe en GPU de consumo: no disponible; depende del VLM objetivo y de su cuantización, no del rectificador.
- Opciones de despliegue: los checkpoints son archivos PyTorch (.pt) que se cargan junto al drafter; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la aceleración de decodificación reportada oscila entre 1,71x y 5,79x según pareja y benchmark; no se publican latencias absolutas ni tokens por segundo.

## Comparativa con modelos similares

| Componente | Parametros | Contexto | Aceleracion maxima reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VistaSpec (este repo) | 0,47-0,53 M | 40k+ tokens en agentes | 5,79x (Gemma 4 12B + DFlash, BALROG) | Apache 2.0 | Hugging Face, 8 checkpoints |
| Drafter nativo HiViS | no disponible | no disponible | 1,42x (Qwen2.5-VL-7B) | no disponible | repo de terceros |
| Drafter nativo EAGLE-3 | no disponible | no disponible | 2,42x (Qwen3.5-9B) | no disponible | repo de terceros |
| Drafter nativo DFlash | no disponible | no disponible | 4,99x (Qwen3.5-9B) | no disponible | repo de terceros |

La comparación relevante es contra los drafters sin rectificar: VistaSpec eleva la longitud aceptada y la aceleración en la mayoría de parejas, aunque en algunos casos aislados reduce ligeramente la longitud aceptada (por ejemplo, EAGLE-3 + VistaSpec en Qwen3.5-9B Sokoban, 4,53 frente a 5,50) a cambio de mayor velocidad.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un VLM objetivo y un drafter compatibles de la lista publicada; no genera respuestas por sí mismo.
- Solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Los benchmarks se limitan a cuatro entornos agénticos (BALROG, VAGEN Sokoban, Crafter, OSWorld-Verified); no hay datos de MMLU, HumanEval ni GSM8K.
- En varias parejas la longitud aceptada disminuye con VistaSpec aunque la aceleración aumente; conviene evaluar ambos métricas según el caso de uso.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de los entornos evaluados.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base y drafters de terceros tienen sus propias licencias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere una publicación muy reciente y sin validación comunitaria.
- No se especifican requisitos de hardware, latencias absolutas ni opciones de cuantización, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HengjieZhu/VistaSpec
- Manifiesto con hashes SHA-256: https://huggingface.co/HengjieZhu/VistaSpec/blob/main/manifest.json
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter HiViS: https://huggingface.co/Irisssme/HiViS-Qwen2.5-VL-7B-Instruct
- Drafter MSD: https://huggingface.co/Cloudriver/MSD-Qwen2.5-VL-7B-Instruct
- Drafter EAGLE-3 para Qwen3-VL-8B: https://huggingface.co/taobao-mnn/Qwen3-VL-8B-Instruct-Eagle3
- Drafter EAGLE-3 para Gemma 4 12B: https://huggingface.co/deepseek-ai/eagle3_gemma4_12b_ttt7
- Drafter DFlash para Gemma 4 12B: https://huggingface.co/deepseek-ai/dflash_gemma4_12b_block7
- Drafter EAGLE-3 para Qwen3.5-9B: https://huggingface.co/yuyijiong/Qwen3.5-9B-Eagle3
- Drafter DFlash para Qwen3.5-9B: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Drafter MMFlash para Qwen3.5-9B: https://huggingface.co/FSCCS/Qwen3.5-9B-MMFlash
