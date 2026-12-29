# 1bit-MONSTER/BlackMamba-2.8B-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de BlackMamba-2.8B, un modelo base de 2.783.213.584 parámetros desarrollado originalmente por Zyphra y convertido a GGUF por el usuario 1bit-MONSTER. BlackMamba combina capas Mamba-1 (modelo de espacio de estados) con bloques MoE de tipo Switch, lo que permite un procesamiento secuencial de secuencias con coste de memoria constante frente a la atención cuadrática de los transformers clásicos.

El interés de este repositorio radica en que el soporte de BlackMamba en llama.cpp no existe en el upstream oficial: el autor mantiene un fork propio (`1bit-MONSTER/llama.cpp`, rama `1bit/vulkan-upstream`) con el código del modelo y un scan Mamba-1 para Vulkan. Por ello, estas cuantizaciones solo funcionan con el motor 1bit o con ese fork, no con binarios estándar de llama.cpp ni con Ollama convencional.

El repositorio publica una única cuantización, Q8_0 (2.831 MiB), seleccionada por superar simultáneamente los umbrales de KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 % frente al GGUF BF16 de referencia. El modelo es de tipo base: continúa texto, no mantiene conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (SSM) alternando con bloques MoE tipo Switch |
| Parametros totales | 2.783.213.584 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (publicada); IQ4_XS-imx medida pero no publicada en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

BlackMamba-2.8B, desarrollado por Zyphra, emplea capas Mamba-1 —un modelo de espacio de estados con parámetros selectivos dependientes de la entrada— intercaladas con bloques de mezcla de expertos (MoE) de estilo Switch: router sigmoide top-1 con sesgo y expertos GELU con compuerta. La combinación busca el coste lineal en longitud de secuencia de Mamba con la eficiencia de parámetros del MoE. El repositorio no documenta el proceso de entrenamiento, el volumen de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos pertenecen a la model card del modelo base de Zyphra, no a esta conversión.

La aportación técnica de este repositorio es la conversión a GGUF y su validación. El autor convirtió los pesos originales con `convert_hf_to_gguf.py --outtype f16` y cuantizó cada variante con `llama-quantize`. Como el soporte de Mamba-1 y del MoE de BlackMamba no existe en llama.cpp upstream, el código del modelo reside en el fork del autor (`src/models/blackmamba.cpp`). La validación del port se realizó contra el código PyTorch de Zyphra (FP32, CPU) con 96 de 96 posiciones teacher-forced correctas en BlackMamba-1.5B; el 2.8B no se verificó de la misma forma. Además, varias cuantizaciones nominales hacen fallback silencioso a otros formatos en esta arquitectura (Q6_K acaba siendo Q8_0 puro, IQ2/IQ3 se convierten en IQ4_NL), motivo por el cual solo se publican las variantes seleccionadas.

## Capacidades

- Generación de texto por continuación: el modelo es de tipo base, no un modelo conversacional.
- Procesamiento secuencial con estado recurrente (SSM), sin ventana de atención cuadrática.
- Capacidad MoE: activa expertos mediante router top-1 con sesgo.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia sobre hardware AMD con Vulkan: el fork del autor incluye un scan Mamba-1 para Vulkan y el modelo se ha medido en Strix Halo (Radeon 8060S), lo que permite ejecutarlo en GPUs integradas sin CUDA.
- Procesamiento de secuencias largas con memoria constante: al tratarse de un SSM, el coste de memoria no crece cuadráticamente con la longitud; en la medición pp4096 alcanza 5082 tok/s, casi idéntico a pp512 (4985 tok/s), lo que lo hace adecuado para tareas de continuación de documentos extensos.
- Experimentación con arquitecturas híbridas SSM+MoE: investigadores que quieran estudiar el comportamiento de Mamba-1 con mezcla de expertos pueden usar este GGUF junto con el fork, sin necesidad de montar el entorno PyTorch original.
- Evaluación de cuantizaciones en arquitecturas no transformer: el repositorio documenta KLD y coincidencia top-1 frente a BF16, un caso de referencia útil para medir cómo se degrada un modelo SSM al cuantizar.
- Prototipado sobre sistemas de bajo consumo: con 2.831 MiB en Q8_0, el archivo cabe en GPUs integradas y ordenadores con 4 GB de VRAM o memoria unificada, útil para demostraciones locales de continuación de texto.
- Base para fine-tuning y ajuste posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para adaptaciones, siempre que se use el stack compatible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 GGUF (Q8_0) | 0,001312 |
| Coincidencia top-1 vs BF16 GGUF (Q8_0) | 97,99 % |
| Perplejidad en wikitext-2 test, 60 chunks de 512 tokens, Vulkan (Q8_0) | 15,28 ± 0,34 |
| Prefill pp512 en Strix Halo (HRX) | 4985,27 tok/s |
| Prefill pp4096 en Strix Halo (HRX) | 5082,12 tok/s |
| Decodificación tg128 en Strix Halo (HRX) | 164,81 tok/s |
| Decodificación en Strix Halo (Vulkan), Q8_0 | 229 tok/s |
| Temperatura Tctl durante la medición | 70 C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de calidad de cuantización y de velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 3 GB de pesos (2.831 MiB) más la memoria de estado y el contexto, lo que sitúa el requisito práctico en torno a 4 GB.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM, como RTX 3050, RTX 3060, RTX 4060 y superiores.
- GPUs recomendadas: cualquier GPU NVIDIA con soporte CUDA en el fork (A100, H100, RTX 4090 sobran para este tamaño) y GPUs AMD mediante Vulkan; las mediciones publicadas son sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo).
- Opciones de despliegue: motor 1bit (`1bit serve -m BlackMamba-2.8B-Q8_0.gguf --device hrx`) o el fork `1bit-MONSTER/llama.cpp` (rama `1bit/vulkan-upstream`). No funciona con llama.cpp upstream, vLLM, TGI ni Ollama estándar, según la documentación del repositorio.
- Throughput medido en Strix Halo: 164,81 tok/s de decodificación (HRX) y 229 tok/s (Vulkan); prefill de 4985 tok/s a 512 tokens y 5082 tok/s a 4096 tokens. Latencia: no disponible de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-2.8B (GGUF, 1bit-MONSTER) | 2,78 B | Mamba-1 + MoE Switch | no disponible | Apache 2.0 | GGUF en este repo; requiere fork |
| Zyphra/BlackMamba-2.8B (original) | 2,78 B | Mamba-1 + MoE Switch | no disponible | Apache 2.0 | Pesos PyTorch en Hugging Face |
| BlackMamba-1.5B (referencia citada) | no disponible | Mamba-1 + MoE | no disponible | Apache 2.0 | Hugging Face (Zyphra) |
| Modelos transformer densos de ~3 B | ~3 B | Transformer | variable | variable | amplia en llama.cpp y Ollama |

La información disponible no permite comparar rendimiento con benchmarks estandarizados frente a modelos transformer de tamaño similar; los únicos datos comparativos son la perplejidad en wikitext-2 de BlackMamba-1.5B (17,84) frente a esta versión 2.8B (15,28) en el mismo test.

## Limitaciones y advertencias

- Es un modelo base: no está alineado para chat ni instrucciones; responde con continuación de texto.
- Restricciones de licencia: Apache 2.0, heredada del modelo base, sin restricciones documentadas para uso comercial, pero obliga a conservar avisos de atribución.
- Dependencia de un fork: la cuantización no carga en llama.cpp upstream, Ollama ni motores estándar; si el fork deja de mantenerse, el modelo queda sin soporte de ejecución.
- Validación parcial: el port se verificó en 96/96 posiciones teacher-forced sobre BlackMamba-1.5B, pero no en el 2.8B.
- Las cuantizaciones de 4 bits miden un error KLD de aproximadamente 20 veces el de Q8_0 (0,026519 frente a 0,001312) y no alcanzan el umbral de coincidencia top-1 del 95 %; solo el archivo IQ4_XS-imx se midió y ni siquiera está publicado en el repositorio.
- Varias etiquetas de cuantización nominales fallan silenciosamente a otros formatos en esta arquitectura, por lo que herramientas que soliciten tipos no soportados pueden producir resultados inesperados.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación en la documentación disponible.
- La model card menciona un modelo "Mamba-1 con bloques MoE"; no se documenta longitud de contexto máxima ni datos de entrenamiento, lo que limita la evaluación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/BlackMamba-2.8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-2.8B
- Proyecto 1bit engine: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Documentación Zyphra del autor: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Índice de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
