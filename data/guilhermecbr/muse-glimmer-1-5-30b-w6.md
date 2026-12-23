# GuilhermeCBR/Muse-Glimmer-1.5-30B-W6

## Resumen

Muse-Glimmer-1.5-30B-W6 es una cuantizacion post-entrenamiento del modelo multimodal Muse-Glimmer 1.5 30B de Meta, publicada por el usuario GuilhermeCBR. La particularidad de este checkpoint es que mantiene todas las capas MLP en 6 bits (de ahi el sufijo W6), conservando el resto de pesos en una precision mayor, lo que reduce el tamano del repositorio a 23,47 GiB frente a los 55,46 GiB del BF16 original (aproximadamente el 42 % del tamano) con una perdida de calidad muy contenida: la perplejidad frente a BF16 en el conjunto medido es de -0,3 % en el slice de asistente y +0,2 % / 0,0 % (no significativos) en texto y portugues de Brasil.

El modelo base es un modelo de imagen-texto-a-texto (pipeline image-text-to-text) con torre de vision, orientado a conversacion y con soporte para vLLM. Esta cuantizacion esta pensada especificamente para GPUs Ampere de consumo, como la RTX 3090, donde otras variantes oficiales (NVFP4) no se ejecutan de forma nativa. El checkpoint se distribuye bajo licencia Apache-2.0, aunque la model card advierte de que es una build comunitaria no afiliada a Meta y de que se aplica la politica de uso del modelo original.

Su relevancia ahora es practica: ofrece un punto intermedio en la familia de cuantizaciones del proyecto (entre W4/INT4 y W8) que permite servir un modelo de 30B con vision en 4x RTX 3090 con un contexto de 1M de tokens y una tasa de acierto Top-1 frente a BF16 del 98,15 % en el slice de asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text con torre de vision; detalles de capas no especificados en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (mencionado en la descripcion de las mediciones de velocidad) |
| Tipos de cuantizacion | W6 en todas las capas MLP (6 bits), resto de pesos en mayor precision; compatible con compressed-tensors |
| Idiomas soportados | no disponible (las evaluaciones cubren asistente, texto y portugues de Brasil) |
| Licencia | Apache-2.0 (con la politica de uso de Meta aplicable al modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 30B en la informacion proporcionada: no se especifica si emplea transformer denso, MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimensiones. Lo que si se sabe es que es un modelo multimodal que procesa imagenes y texto y genera texto (pipeline image-text-to-text), con una torre de vision que se carga de forma opcional en las configuraciones de despliegue descritas.

El checkpoint W6 no es un reentrenamiento, sino una cuantizacion post-entrenamiento del modelo BF16. La receta aplica 6 bits a todas las capas MLP y mantiene el resto de pesos en una precision superior, con el objetivo de conservar la fidelidad del modelo original. Las mediciones se realizaron offline frente a BF16 sobre 48 secuencias retenidas de 4.096 tokens, midiendo acuerdo Top-1 del siguiente token mas probable, cambio en la perplejidad (log-verosimilitud negativa del token real) y divergencia KL respecto a la distribucion del modelo BF16. No se menciona en la informacion disponible si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento.

Una innovacion destacable del ecosistema descrito es el uso de decodificacion especulativa con un drafter DFlash-2 (checkpoint Muse-Glimmer-1.5-30B-INT4-assistant-vLLM, 1,67 GiB) que alcanza 1,78 tokens por paso con INT4-vLLM, y la compatibilidad con vLLM en GPUs Ampere mediante plugins comunitarios.

## Capacidades

- Generacion de texto conversacional multi-turno, con calidad medida en slices de asistente, texto general y portugues de Brasil.
- Comprension de imagenes y texto (image-text-to-text) mediante torre de vision, cargable de forma opcional en el despliegue.
- Razonamiento matematico: se reporta un resultado de GSM8K de 0,9735 sobre 1.319 preguntas, practicamente identico al BF16 original (0,9750).
- Generacion de codigo: las mediciones de velocidad incluyen un perfil de codigo (178 tok/s en 4x RTX 3090 frente a 103 tok/s del BF16 en condiciones no directamente comparables).
- Contexto largo de hasta 1M de tokens, con prefill medido de 2.555 tok/s a 8K y 2.739 tok/s a 131K en 4x RTX 3090.
- Compatibilidad con vLLM y con el formato compressed-tensors, lo que facilita el despliegue en produccion.
- No se menciona en la informacion proporcionada soporte explicito de tool calling, function calling, modo de razonamiento (etiquetas think), audio ni agentes multi-paso.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de productos) gracias a su pipeline image-text-to-text y a una ventana de contexto de hasta 1M de tokens, que permite arrastrar historiales largos sin truncar.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, formularios o graficos escaneados, combinando la torre de vision con generacion de texto en un unico modelo.
- Asistente de codigo en local: con 178 tok/s en 4x RTX 3090 y un perfil de codigo medido, es viable como asistente de autocompletado o generacion de fragmentos en entornos con requisitos de privacidad donde no se puede enviar codigo a APIs externas.
- Razonamiento matematico y resolucion de problemas: el rendimiento en GSM8K (0,9735) lo hace adecuado para tutoria automatica o verificacion de ejercicios paso a paso en aplicaciones educativas.
- Despliegue en infraestructura de consumo: al caber en 4x RTX 3090 (23,47 GiB de pesos mas KV cache) y estar optimizado para Ampere, permite servir un modelo de 30B con vision en estaciones de trabajo o servidores economicos sin GPUs Blackwell.
- Procesamiento de contexto muy largo: con 1M de tokens de contexto y prefill de ~2.700 tok/s a 131K, es util para analisis de repositorios completos, libros o transcripciones extensas en una sola pasada.
- Generacion de contenido en portugues de Brasil: las evaluaciones especificas en PT-BR (Top-1 del 97,39 % frente a BF16) indican que el modelo mantiene calidad en ese idioma, util para aplicaciones regionales.

## Benchmarks y rendimiento

| Metrica | BF16 (original) | Meta NVFP4 (weight-only) | Meta INT4 | Este checkpoint (W6) |
|---|---:|---:|---:|---:|
| Tamano | 55,46 GiB | 16,21 GiB | 14,92 GiB | 23,47 GiB |
| Top-1 vs BF16: asistente / texto / PT-BR | 100 % | 94,19 % / 92,17 % / 91,59 % | 93,76 % / 90,13 % / 89,74 % | 98,15 % / 97,67 % / 97,39 % |
| Perplejidad vs BF16: asistente / texto / PT-BR | 0 | +5,4 % / +2,2 % / +3,8 % | -2,6 % / +2,6 % / +2,0 % | -0,3 % / +0,2 % (ns) / 0,0 % (ns) |
| KL vs BF16: asistente / texto / PT-BR | 0 | 0,0769 / 0,0492 / 0,0738 | 0,0720 / 0,0677 / 0,0867 | 0,0175 / 0,0089 / 0,0161 |
| GSM8K (1.319 preguntas) | 0,9750 | no medido | 0,9727 | 0,9735 |
| 4 tarjetas: prosa / codigo (tok/s) | 34-35 / 103 | no servido en Ampere | 82-83 / 203 | 72-81 / 178 |
| Prefill 8K / 131K (tok/s, 4 tarjetas) | no medido | no medido | no medido | 2.555 / 2.739 |

Notas de las mediciones: calidad medida offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens; Top-1 es el acuerdo del siguiente token mas probable con BF16; perplejidad es el cambio en la log-verosimilitud negativa del token real multiplicado por 100 (positivo es peor que BF16); "(ns)" indica que el intervalo de confianza al 95 % incluye cero; KL es la divergencia KL media respecto a la distribucion del siguiente token de BF16. Velocidades: decodificacion de una sola peticion con el drafter DFlash-2, contexto de 1M tokens, siete tokens draft, KV cache FP8 en las capas globales, muestreo de Meta (temperatura 1,0, top_p 0,95, top_k 64); diferencias por debajo del 10 % no se resuelven. El BF16 en 4 tarjetas se midio en una sesion anterior con quince tokens draft, KV cache BF16 y sin torre de vision, por lo que no es directamente comparable.

## Requisitos de hardware

- VRAM para pesos: 23,47 GiB solo de pesos en W6. Con KV cache FP8 en las capas globales y contexto de 1M, se reporta un pool de KV de 6,62M tokens en 4x RTX 3090.
- GPU recomendadas: RTX 3090 (Ampere) es el objetivo declarado del checkpoint; el proyecto esta optimizado para Ampere via vLLM con plugins comunitarios. En 2x RTX 3090 (tensor parallel 2, solo texto) las velocidades no se midieron para este checkpoint; en 4x RTX 3090 (tensor parallel 2 x pipeline parallel 2, con vision) se obtienen 72-81 tok/s en prosa y 178 tok/s en codigo.
- Cabe en consumer GPU: si, en configuraciones multi-GPU de 2 a 4 RTX 3090. No cabe en una unica GPU de 24 GB por el tamano de los pesos (23,47 GiB) mas el KV cache y activaciones.
- Opciones de despliegue: vLLM (soporte principal, con compressed-tensors), con drafter DFlash-2 para decodificacion especulativa. No se menciona compatibilidad con llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: prefill de 2.555 tok/s a 8K y 2.739 tok/s a 131K en 4x RTX 3090; decodificacion de 72-81 tok/s en prosa y 178 tok/s en codigo en la misma configuracion. El drafter INT4 alcanza 1,78 tokens por paso con INT4-vLLM.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Top-1 vs BF16 (asistente) | Perplejidad vs BF16 (asistente) | GSM8K | 4x RTX 3090: prosa / codigo (tok/s) | Licencia |
|---|---:|---:|---:|---:|---|---|
| Meta BF16 (original) | 55,46 | 100 % | 0 | 0,9750 | 34-35 / 103 | Apache-2.0 |
| Meta NVFP4 (weight-only) | 16,21 | 94,19 % | +5,4 % | no medido | no servido en Ampere | Apache-2.0 |
| Meta INT4 | 14,92 | 93,76 % | -2,6 % | 0,9727 | no medido | Apache-2.0 |
| Muse-Glimmer-1.5-30B-INT4-vLLM | 15,51 | 93,79 % | -2,6 % | no medido | 82-83 / 203 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4 | 16,99 | 95,14 % | +0,6 % | 0,9727 | 80-84 / 237 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4W6 | 18,38 | 95,76 % | 0,0 % (ns) | 0,9712 | 78-81 / 198 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W6 (este) | 23,47 | 98,15 % | -0,3 % | 0,9735 | 72-81 / 178 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W8 | 29,39 | 98,93 % | +0,1 % (ns) | 0,9750 | 61-64 / 126 | Apache-2.0 |

La comparativa se limita a la familia del mismo modelo base; no se dispone de datos de modelos externos comparables en la informacion proporcionada. El W6 ocupa un punto intermedio: es el segundo checkpoint mas fiel a BF16 en Top-1 (98,15 %) por detras de W8 (98,93 %), con un tamano un 20 % menor que W8 y velocidades de decodificacion superiores (72-81 tok/s frente a 61-64 tok/s en prosa en 4x RTX 3090).

## Limitaciones y advertencias

- Build comunitaria: no esta publicada, respaldada ni afiliada a Meta; los pesos derivan del modelo de Meta bajo Apache-2.0 y se aplica la politica de uso de Meta (USAGE_POLICY.md). Verificar los terminos antes de uso comercial.
- La cuantizacion introduce degradacion: aunque pequena, el Top-1 frente a BF16 baja al 98,15 % en asistente, 97,67 % en texto y 97,39 % en PT-BR; el KL respecto a BF16 es de 0,0175 en asistente, no nulo.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible; al ser un modelo de 30B cuantizado, el riesgo persiste y debe mitigarse con verificacion externa en produccion.
- Idiomas: no se especifica la lista completa de idiomas soportados; las evaluaciones solo cubren asistente, texto general y portugues de Brasil.
- Contexto: aunque se menciona 1M de tokens, las mediciones de calidad se hicieron sobre secuencias de 4.096 tokens, por lo que el comportamiento en contextos muy largos no esta validado en calidad.
- Hardware: no se ejecuta en GPUs Blackwell de forma nativa (NVFP4 no aplica); esta orientado a Ampere. Requiere al menos 2-4 GPUs de 24 GB para un despliegue funcional con vision y contexto largo.
- Compatibilidad de despliegue limitada: el soporte se documenta para vLLM con plugins comunitarios; no hay evidencia de soporte en llama.cpp, Ollama o TGI.
- Las diferencias de velocidad por debajo del 10 % no se resuelven en las mediciones, y las comparaciones con BF16 en 4 tarjetas no son directamente comparables por diferencias de configuracion (tokens draft, KV cache, torre de vision).

## Enlaces

- Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Repositorio con codigo, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Muse-Glimmer-1.5-30B-INT4-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Muse-Glimmer-1.5-30B-INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Muse-Glimmer-1.5-30B-W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Muse-Glimmer-1.5-30B-W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Muse-Glimmer-1.5-30B-W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter INT4 para decodificacion especulativa: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
