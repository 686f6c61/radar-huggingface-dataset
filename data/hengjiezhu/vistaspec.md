# HengjieZhu/VistaSpec

## Resumen

VistaSpec es un conjunto de ocho checkpoints de rectificadores de características visualmente condicionados (adaptadores residuales de rango 64) diseñados para corregir la degradación de la decodificación especulativa en agentes multimodales de horizonte largo. Lo desarrolla Hengjie Zhu junto con un equipo de investigación, y se publica bajo licencia Apache 2.0 con el identificador HengjieZhu/VistaSpec en Hugging Face. No es un modelo autónomo: es un complemento que se acopla a modelos objetivo de visión-lenguaje (Qwen2.5-VL-7B, Qwen3-VL-8B, Gemma 4 12B y Qwen3.5-9B) y a sus respectivos drafters especulativos (HiViS, MSD, EAGLE-3, DFlash y MMFlash).

El problema que resuelve es concreto: en trayectorias de agente de 50 a 64 turnos con contextos que crecen por encima de 40.000 tokens, la decodificación especulativa pierde eficacia porque el drafter se desalinea del objetivo. VistaSpec introduce dos mecanismos: compactación de contexto consciente del turno (retención del system prompt, los K turnos más recientes y la observación actual en una caché KV contigua sin huecos, con una reducción del 89,7 % al 92,0 % del KV de borrador en pico) y rectificación de características con compuerta visual (un adaptador residual de rango 64 condicionado por log-masses de atención imagen/texto estandarizadas).

La relevancia actual reside en que logra estas ganancias sin modificar los pesos del modelo objetivo ni del drafter, manteniendo una verificación voraz estrictamente sin pérdida token a token. Cada checkpoint pesa entre 466.153 y 533.273 parámetros (1,78-2,04 MB), con un total de unos 16,2 MB para los ocho pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de rango 64 con compuerta visual sobre modelos VLM transformer; mecanismo de compactación de contexto consciente del turno |
| Parametros totales | 466.153 a 533.273 parámetros por checkpoint (según modelo objetivo); ~16,2 MB en total para los 8 pares |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Diseñado para trayectorias de 50-64 turnos con contextos superiores a 40.000 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

VistaSpec se compone de dos elementos. El primero es un mecanismo de compactación de contexto consciente del turno que conserva el system prompt, los K turnos completos más recientes y la observación actual, construyendo una caché KV de drafter contigua y sin huecos; según la model card, esto reduce el KV de borrador en pico entre un 89,7 % y un 92,0 %. El segundo es un rectificador de características con compuerta visual: un adaptador residual de rango 64, r(h_t, z), condicionado por log-masses de atención imagen/texto estandarizadas (z) derivadas del historial de estados ocultos.

El entrenamiento se realiza offline con entropía cruzada multi-profundidad de cadena y de bloque paralelo, manteniendo completamente congelados tanto los pesos del modelo objetivo como los del drafter. Los checkpoints cubren cuatro familias de modelos objetivo (Qwen2.5-VL-7B con d=3584 y s=56; Qwen3-VL-8B con d=4096 y s=72; Gemma 4 12B con d=3840 y s=16; Qwen3.5-9B con d=4096 y s=16) y cinco familias de drafter (HiViS, MSD, EAGLE-3, DFlash y MMFlash). La verificación voraz resultante es sin pérdida token a token.

## Capacidades

- Rectificación de la decodificación especulativa en agentes multimodales de horizonte largo, sin alterar los pesos del objetivo ni del drafter.
- Compactación de contexto por turnos para trayectorias de 50-64 turnos con contextos superiores a 40.000 tokens.
- Compuerta visual basada en log-masses de atención imagen/texto estandarizadas.
- Compatibilidad con cinco familias de drafter: HiViS, MSD, EAGLE-3, DFlash y MMFlash.
- Compatibilidad con cuatro familias de VLM objetivo: Qwen2.5-VL-7B, Qwen3-VL-8B, Gemma 4 12B y Qwen3.5-9B.
- Verificación voraz sin pérdida token a token.
- Soporte de pipeline image-text-to-text (heredado del modelo objetivo).
- Capacidades de agente multimodal multi-paso (heredadas del modelo objetivo).

## Casos de uso

- Agentes de navegación web (OSWorld-Verified): el modelo acelera la decodificación en tareas de interacción con interfaces gráficas de múltiples pasos, donde los contextos crecen con capturas de pantalla y observaciones sucesivas; en Qwen2.5-VL-7B con HiViS, VistaSpec eleva la longitud aceptada de 2,73 a 5,18 y la velocidad de 1,42× a 2,66×.
- Agentes de razonamiento visual (BALROG): en tareas de razonamiento con imágenes que requieren decenas de turnos, el rectificador evita la degradación del drafter; con MSD sobre Qwen2.5-VL-7B la longitud aceptada pasa de 2,23 a 4,84 y la velocidad de 1,03× a 2,27×.
- Entornos de juego y planificación (VAGEN Sokoban, Crafter): en trayectorias largas de resolución de puzles y crafting, VistaSpec mantiene la aceleración donde la decodificación especulativa nativa se degrada por debajo de 1× (por ejemplo, MSD nativo en Sokoban: 0,83×; con VistaSpec: 2,37×).
- Servicio de inferencia multimodal de bajo coste: al reducir el KV de borrador en pico entre un 89,7 % y un 92,0 %, permite servir agentes VLM de horizonte largo con menor huella de memoria y mayor throughput.
- Integración en pipelines de agentes existentes: al no modificar los pesos del objetivo ni del drafter, el adaptador se añade sobre despliegues ya existentes de Qwen2.5-VL, Qwen3-VL, Gemma 4 o Qwen3.5 sin reentrenar los modelos base.
- Investigación en decodificación especulativa: los ocho checkpoints y el manifiesto con hashes SHA-256 permiten reproducir los resultados de la tabla principal del paper sobre cuatro familias de VLM y cinco drafters.

## Benchmarks y rendimiento

Resultados de la tabla principal (longitud aceptada / velocidad de decodificación frente a decodificación autorregresiva) sobre trayectorias retenidas de horizonte largo:

| Modelo objetivo y método | BALROG | VAGEN Sokoban | Crafter | OSWorld-Verified |
|---|---|---|---|---|
| Qwen2.5-VL-7B, HiViS nativo | 3,42 / 1,42× | 2,83 / 1,31× | 2,91 / 1,22× | 2,73 / 1,42× |
| Qwen2.5-VL-7B, HiViS + VistaSpec | 5,40 / 2,63× | 5,34 / 2,58× | 5,50 / 2,65× | 5,18 / 2,66× |
| Qwen2.5-VL-7B, MSD nativo | 2,23 / 1,03× | 1,48 / 0,83× | 1,72 / 0,87× | 1,99 / 1,13× |
| Qwen2.5-VL-7B, MSD + VistaSpec | 4,84 / 2,27× | 4,92 / 2,37× | 5,31 / 2,55× | 4,87 / 2,51× |
| Qwen3-VL-8B, EAGLE-3 MNN nativo | 3,61 / 1,14× | 3,33 / 0,99× | 2,56 / 0,85× | — |
| Qwen3-VL-8B, EAGLE-3 MNN + VistaSpec | 4,66 / 1,83× | 4,98 / 1,81× | 4,44 / 1,71× | — |
| Gemma 4 12B, EAGLE-3 nativo | 5,68 / 2,25× | 5,85 / 2,23× | 5,85 / 1,84× | 3,62 / 2,40× |
| Gemma 4 12B, EAGLE-3 + VistaSpec | 5,86 / 4,47× | 5,69 / 4,33× | 5,89 / 4,21× | 3,32 / 2,67× |
| Gemma 4 12B, DFlash nativo | 5,44 / 4,39× | 5,29 / 4,10× | 5,20 / 3,79× | 3,28 / 3,14× |
| Gemma 4 12B, DFlash + VistaSpec | 5,77 / 5,79× | 5,70 / 5,70× | 5,70 / 5,34× | 2,83 / 3,30× |
| Qwen3.5-9B, EAGLE-3 nativo | 6,07 / 2,42× | 5,50 / 2,18× | 5,36 / 1,89× | 4,91 / 1,92× |
| Qwen3.5-9B, EAGLE-3 + VistaSpec | 6,05 / 2,84× | 4,53 / 2,07×* | 5,29 / 2,53× | 4,76 / 2,13× |
| Qwen3.5-9B, DFlash nativo | 13,56 / 4,99× | 11,51 / 4,34× | 11,00 / 3,69× | 10,06 / 3,50× |
| Qwen3.5-9B, DFlash + VistaSpec | 13,53 / 5,52× | 11,22 / 4,65× | 11,26 / 4,38× | — |

Nota: el asterisco en VAGEN Sokoban para Qwen3.5-9B + EAGLE-3 + VistaSpec aparece en la model card sin explicación del criterio; la fila de Qwen3.5-9B + DFlash + VistaSpec en OSWorld-Verified aparece truncada en la información disponible. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Los checkpoints de VistaSpec son adaptadores de 1,78-2,04 MB; el requisito de VRAM viene determinado por el modelo objetivo y el drafter, no por el adaptador.
- Modelos objetivo de 7B a 12B de parámetros: la inferencia requiere la VRAM del VLM objetivo más la del drafter especulativo. VRAM exacta estimada no disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; los modelos objetivo de 7B-12B son compatibles con GPU de centro de datos (A100, H100) y con GPU de consumo de gama alta (RTX 4090) en cuantizaciones reducidas, aunque la model card no detalla configuraciones concretas.
- Opciones de despliegue: los checkpoints se distribuyen en formato PyTorch (.pt) con código oficial en GitHub (VistaSpec-official-code); no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: la model card reporta aceleraciones de decodificación de 1,71× a 5,79× según objetivo, drafter y benchmark; no se reportan latencias absolutas ni tokens por segundo.

## Comparativa con modelos similares

No disponible. VistaSpec no es un modelo comparable en la misma categoría que otros VLM, sino un adaptador de rectificación para decodificación especulativa; sus alternativas directas serían otros métodos de corrección de drafter (por ejemplo, los propios HiViS, MSD, EAGLE-3, DFlash y MMFlash en su versión nativa, cuyos resultados se incluyen en la tabla de benchmarks). No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen adaptadores; no se incluyen los pesos de los modelos objetivo ni de los drafters, que deben obtenerse por separado.
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas en el momento de la consulta; la disponibilidad de los archivos completos no está verificada.
- Los idiomas declarados se limitan a inglés; el comportamiento multilingüe depende del modelo objetivo.
- Los datos de entrenamiento, el número de tokens y la composición del dataset no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no evaluados específicamente en la model card; heredados del modelo objetivo.
- Los resultados de benchmarks se limitan a cuatro entornos de agente (BALROG, VAGEN Sokoban, Crafter, OSWorld-Verified) sobre trayectorias retenidas; no hay evaluación en tareas generales de VQA o generación.
- La fila de Qwen3.5-9B + EAGLE-3 + VistaSpec en VAGEN Sokoban muestra un asterisco sin explicación y una longitud aceptada inferior a la nativa (4,53 frente a 5,50), lo que indica que la mejora no es uniforme en todos los pares.
- No se detallan requisitos de hardware ni integraciones con frameworks de servicio estándar (vLLM, TGI, llama.cpp).
- La licencia Apache 2.0 permite uso comercial, pero el uso en producción depende de las licencias de los modelos objetivo y drafters asociados.

## Enlaces

- Hugging Face: https://huggingface.co/HengjieZhu/VistaSpec
- arXiv: https://arxiv.org/abs/2612.14598
- GitHub (código oficial): https://github.com/Senmo996/VistaSpec-official-code
- Manifiesto con hashes SHA-256: https://huggingface.co/HengjieZhu/VistaSpec/blob/main/manifest.json
