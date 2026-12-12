# botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF

## Resumen

Srida v2 es una familia de modelos derivados de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales y aproximadamente 3B parámetros activos por token, adaptado al tailandés y liberado de los mecanismos de rechazo. Lo desarrolla el autor independiente botnick bajo el paraguas del proyecto srida.ai, y esta ficha cubre la variante GGUF, pensada para ejecución local con llama.cpp.

El problema que resuelve es doble: por un lado, ofrece una ventana de razonamiento multilingüe th/en sin censura sobre una base capaz de procesar imagen y texto; por otro, corrige la contaminación de caracteres chinos en las respuestas en tailandés que arrastraba la versión v1. La relevancia práctica está en su perfil de despliegue: al ser MoE con solo ~3B activos, puede ejecutarse con unos 7 GB de VRAM más ~21 GB de RAM del sistema, lo que permite correr un modelo de 35B nominales en tarjetas de 8 GB.

La versión v2 no reentrena pesos respecto a v1 (mismos BF16 con el LoRA del autor): lo que añade son artefactos de cuantización propios (FP8, NVFP4 y GGUF Q4–Q8 con imatrix en tailandés) y mediciones comparativas pareadas contra v1. La licencia es Apache-2.0, heredada de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 32k (configuración de referencia en las pruebas de velocidad) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 + mmproj; también FP8 (bloques 128×128) y NVFP4 (solo expertos) en otros repos |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); FP8 y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros nominales y unos 3B activos por token, con capacidad de entrada de imagen (pipeline image-text-to-text). Sobre esa base, OpenUncensored publicó una variante sin rechazo, y botnick construyó Srida v1 añadiendo un LoRA propio y un cabezal de lectura en tailandés procedente de Qwen4-35B-A3B-TH-GGUF v3.3 de centillex-labs, generado con la herramienta Wisp. Srida v2 conserva exactamente esos pesos BF16: no hay entrenamiento adicional, sino conversión y cuantización.

La innovación técnica declarada por el autor es de despliegue más que de entrenamiento: aprovechando que el MoE solo activa ~3B parámetros por token, los expertos se mantienen en RAM y se cachean en la GPU los de uso frecuente, mientras que la tabla PLE se lee desde fichero solo cuando se necesita. Las cuantizaciones GGUF se generaron con una imatrix específica de tailandés. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en tailandés e inglés.
- Entrada de imagen y texto (pipeline image-text-to-text), con proyección multimodal mmproj en los GGUF.
- Razonamiento y respuesta a instrucciones sobre la base Qwen4, incluyendo matemáticas y código (capacidades heredadas de la base, no verificadas de forma independiente en esta ficha).
- Modo sin censura: los rechazos han sido eliminados mediante la base OpenUncensored y el LoRA del autor.
- Corrección de la mezcla de caracteres chinos en respuestas tailandesas respecto a v1.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Etiquetas think: la model card no las menciona; no disponible.

## Casos de uso

- Asistente conversacional en tailandés para atención al cliente: el modelo mantiene diálogos multi-turno con hasta 32k tokens de contexto y evita la fuga de caracteres chinos que afectaba a v1, lo que reduce correcciones posteriores en producción.
- Procesamiento de documentos con imagen en entornos bilingües th/en: al aceptar entrada image-text-to-text, puede extraer y resumir contenido de capturas, formularios o páginas escaneadas junto a instrucciones en texto.
- Despliegue en estaciones de trabajo modestas: con Q4_K_M y reparto GPU/RAM (~7 GB VRAM + ~21 GB RAM) corre a 57–64 tok/s en RTX 3070 o RTX 5060, adecuado para prototipos locales sin presupuesto de servidor.
- Generación de contenido editorial en tailandés sin restricciones temáticas: útil para redacción de ficción, guiones o material divulgativo donde los filtros de rechazo de la base resultan un obstáculo.
- Investigación sobre alineación y censura: al ser una variante explícitamente descensurada con licencia Apache-2.0, sirve para estudiar el comportamiento de modelos sin rechazo y comparar contra la base Qwen4 original.
- Servicio de inferencia en GPU de 24–32 GB: en RTX 4090, RTX 3090 o RTX 5090 el modelo completo cabe en VRAM y alcanza 91–178 tok/s, suficiente para APIs internas de baja concurrencia.
- Traducción y adaptación th↔en con contexto largo: la ventana de 32k permite traducir documentos completos manteniendo coherencia terminológica entre secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica comparaciones pareadas contra Srida v1 con el mismo conjunto de preguntas y semilla, pero no se incluyen las cifras en el material proporcionado.

Datos de velocidad medidos por el autor (Q4_K_M, llama.cpp, contexto 32k, un usuario, mediana de 10 ejecuciones):

| GPU | VRAM | Ubicación del modelo | Velocidad (tok/s) |
|---|---:|---|---:|
| RTX 5090 | 32 GB | Modelo completo en GPU | 178 (177–181) |
| RTX 5080 | 16 GB | GPU + ~21 GB RAM | 117 (113–126) |
| RTX 4090 | 24 GB | Modelo completo en GPU | 112 (111–117) |
| RTX 5070 | 12 GB | GPU + ~21 GB RAM | 92 (89–96) |
| RTX 3090 | 24 GB | Modelo completo en GPU | 91 (90–92) |
| RTX 5060 Ti | 16 GB | GPU + ~21 GB RAM | 67 (61–67) |
| RTX 5060 | 8 GB | GPU + ~21 GB RAM | 64 (61–66) |
| RTX 3070 | 8 GB | GPU + ~21 GB RAM | 57 (57–60) |
| RTX 3060 | 12 GB | GPU + ~21 GB RAM | 49 (47–50) |
| RTX 4060 Ti | 16 GB | GPU + ~21 GB RAM | 37 (36–39) |

## Requisitos de hardware

- VRAM estimada: ~7 GB en Q4_K_M con reparto GPU/RAM; el modelo completo en GPU requiere 24–32 GB según cuantización.
- RAM del sistema: ~21 GB adicionales cuando los expertos no caben en VRAM.
- GPU recomendadas: RTX 5090 o RTX 4090 para el modelo completo en GPU; RTX 5080, 5070, 5060 Ti, 5060, 3070, 3060 y 4060 Ti funcionan con descarga parcial a RAM.
- Cabe en GPU de consumo desde 8 GB (RTX 3070/5060) con el esquema de caché de expertos descrito por el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con mmproj para la parte multimodal); otros motores como vLLM, TGI u Ollama no se mencionan en la información disponible.
- Throughput: 37–178 tok/s según tarjeta, con un solo usuario y contexto de 32k; latencia no reportada de forma separada.
- Tamaño del repo: 204,3 GB, al incluir todas las cuantizaciones y el proyector multimodal.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Srida v2 GGUF (este) | 56,4B | ~3B | 32k | th, en | Apache-2.0 | Sin censura, entrada de imagen, GGUF Q4–Q8 |
| Qwen4-35B-A3B (base) | 35B nominales | ~3B | no disponible | multilingüe | Apache-2.0 | Modelo original de Alibaba Cloud, con rechazos |
| Qwen4-35B-A3B-Uncensored | 35B nominales | ~3B | no disponible | no disponible | Apache-2.0 | Base sin rechazo de OpenUncensored, sin adaptación al tailandés |
| Qwen4-35B-A3B-TH-GGUF v3.3 | 35B nominales | ~3B | no disponible | th, en | Apache-2.0 | Cabezal tailandés de centillex-labs, sin descensurar |

## Limitaciones y advertencias

- Modelo explícitamente sin censura: puede generar contenido sensible, ofensivo o inseguro; requiere filtrado y políticas de uso en cualquier despliegue público.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad ni de tasas de error en la información disponible.
- Idiomas limitados a tailandés e inglés; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea inferior.
- La corrección de caracteres chinos en tailandés se declara cualitativamente, pero no se aportan métricas en el material disponible.
- Contexto de referencia de 32k: no se confirma si la ventana nativa de la base es mayor ni cómo degrada más allá de ese valor.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar también la licencia de la base Qwen4 y de los pesos de OpenUncensored.
- El esquema de caché de expertos en RAM depende de llama.cpp y de la configuración concreta; los tok/s publicados corresponden a un solo usuario y no reflejan concurrencia.
- Repo de 204,3 GB: la descarga completa es costosa; conviene bajar solo la cuantización y el mmproj necesarios.
- Fecha de creación del repo (2026-12-09) y base Qwen4: verificar disponibilidad y estabilidad de la versión de llama.cpp compatible con el formato.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Variante FP8: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Srida Mini: https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF
- Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cabezal tailandés: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Sitio del proyecto: https://srida.ai
