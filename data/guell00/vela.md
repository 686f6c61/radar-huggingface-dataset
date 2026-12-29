# guell00/Vela

## Resumen

Vela es un ajuste fino (fine-tune) del modelo NVIDIA Nemotron 3.5 Bolt E4B (arquitectura Gemma 4 E4B, segun la model card) especializado en generacion de front-end completo en un solo archivo HTML, videojuegos de navegador y conversacion natural. Lo publica el usuario guell00 en Hugging Face y se distribuye exclusivamente en formato GGUF para ejecutarse con llama.cpp, LM Studio y otros runtimes compatibles.

El modelo esta pensado para resolver un problema concreto: pasar de un prompt a una pagina HTML autocontenida y funcional (con tema, tipografia, espaciado, SVG y, en juegos, escenas Three.js con HUD y controles), sin dependencias de CDN y con las etiquetas correctamente cerradas. Se entrena sobre el dataset propio guell00/CodeAtelier mediante LoRA r32 en BF16 y varias rondas de DPO, siendo DPOv6 la version final.

Su relevancia actual radica en que ofrece una alternativa compacta (build recomendado Q4_K_M de 4,94 GiB) con 40.960 tokens de contexto en llama.cpp, decodificacion especulativa DFlash retrenada para el modelo final y un proyector visual separado, lo que permite desplegarlo en GPU de consumo para tareas de generacion de codigo web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 E4B (NVIDIA Nemotron 3.5 Bolt E4B) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | Entrenado hasta 32k tokens; 40.960 tokens funciona bien en llama.cpp |
| Tipos de cuantizacion | 19 builds DPOv6: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | Portugues (pt) segun metadatos; no disponible informacion sobre otros idiomas |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (con plantilla de chat y system prompt embebidos); proyector multimodal mmproj GGUF en F16; drafter DFlash en GGUF |

## Arquitectura y entrenamiento

Vela parte del modelo NVIDIA Nemotron 3.5 Bolt E4B, que segun la model card emplea la arquitectura Gemma 4 E4B. El ajuste se realiza con LoRA de rango 32 sobre BF16 mediante Unsloth, seguido de varias etapas de DPO (optimizacion por preferencias directa). La version final es DPOv6, que incluye una etapa de DPO de conversacion y SVG y, posteriormente, una epoca de DPO centrada en Three.js (101 de 101 pasos).

El dataset de entrenamiento es guell00/CodeAtelier, orientado a codigo front-end, HTML, juegos de navegador y conversacion. Todas las cuantizaciones DPOv6 se generan a partir del modelo fusionado con una matriz de importancia (imatrix) calibrada sobre datos de CodeAtelier. El autor proporciona ademas un drafter DFlash retrenado contra el modelo DPOv6 durante 240 pasos para decodificacion especulativa, lo que eleva los tokens aceptados por bloque (tau) de 2,82 en el drafter oficial a 3,323 en el drafter DPOv6, medido offline sobre 1.024 bloques reservados.

## Capacidades

- Generacion de paginas HTML completas en un solo archivo y en un unico bloque de codigo, con etiquetas cerradas y sin dependencias de CDN.
- Creacion de landing pages con tema, paleta, tipografia, espaciado y acabado visual.
- Generacion de videojuegos de navegador jugables, incluidas escenas Three.js con HUD, controles, colisiones y reinicio.
- Dibujo de SVG para iconos e ilustraciones simples, con marcadores CSS cuando corresponde una fotografia.
- Conversacion natural que mantiene el contexto y evita inventar hechos que el usuario no ha dicho.
- Reflexion previa a la construccion: en peticiones con varias partes, relee el prompt elemento por elemento antes de escribir codigo.
- Fidelidad a datos explicitos del prompt (nombres, colores, numeros y precios se copian sin redondear ni sustituir).
- Capacidad visual mediante proyector mmproj separado (0,92 GiB en F16).
- Integracion con llama.cpp, LM Studio y otros runtimes GGUF gracias a la plantilla de chat embebida.
- Compatibilidad con decodificacion especulativa DFlash mediante un drafter dedicado.
- No disponible informacion sobre tool calling, function calling ni uso en agentes multi-paso.

## Casos de uso

- Generacion de landing pages en produccion: a partir de un brief en texto, el modelo produce una pagina HTML autocontenida con tipografia, paleta y estructura listas para revisar y publicar, gracias a su entrenamiento especifico en front-end.
- Creacion de minijuegos para la web: permite obtener en un solo prompt un juego jugable en navegador, incluidas escenas Three.js con controles y colisiones, sin necesidad de ensamblar multiples archivos.
- Prototipado rapido de interfaces: ideal para generar maquetas funcionales en una sola pasada y validar ideas con clientes antes de llevarlas a un framework de desarrollo.
- Generacion de iconografia e ilustraciones SVG: util para producir iconos ligeros y escalables o marcadores CSS cuando falta una imagen, integrables directamente en el HTML generado.
- Asistente conversacional tecnico: su etapa de DPO en conversacion y SVG le permite mantener hilos multi-turno y responder sin inventar datos no aportados, con hasta 40.960 tokens de contexto en llama.cpp.
- Asistencia a desarrolladores front-end en editor local: desplegado en llama.cpp o LM Studio, puede servir como complemento offline para redactar componentes HTML/CSS completos en equipos sin acceso a APIs en la nube.
- Educacion y aprendizaje: permite a estudiantes ver ejemplos completos y funcionales de HTML, CSS y JavaScript generados a partir de una descripcion, con el requisito de cerrar todas las etiquetas.
- Despliegue con aceleracion especulativa: con el drafter DFlash DPOv6 se reduce el numero de pasadas del modelo objetivo, relevante en entornos de baja latencia con una GPU.

## Benchmarks y rendimiento

Resultados aportados en la model card (tamanos de muestra reducidos en varios casos):

| Benchmark | Puntuacion | Aciertos |
|---|---|---|
| ARC-Easy | 96,0 % | 192/200 |
| GSM8K | 95,0 % | 95/100 |
| ARC-Challenge | 88,0 % | 176/200 |
| OpenBookQA | 87,0 % | 174/200 |
| HumanEval pass@1 | 82,0 % | 41/50 |
| IFEval | 82,0 % | 82/100 |
| MMLU | 68,0 % | 136/200 |
| WinoGrande | 62,0 % | 124/200 |
| HellaSwag | 53,5 % | 107/200 |

Rendimiento de decodificacion especulativa (DFlash):

| Metrica | Drafter oficial | Drafter DPOv6 |
|---|---:|---:|
| Tokens aceptados por bloque (tau) | 2,82 | 3,323 |

No se han publicado en la informacion disponible comparativas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el build recomendado Q4_K_M ocupa 4,94 GiB, por lo que cabe en GPUs de consumo con 6-8 GB de VRAM; con Q8_0 (7,43 GiB) se recomienda al menos 8-10 GB; las variantes IQ2_XXS (3,27 GiB) permiten entornos muy limitados.
- GPU recomendadas: no hay datos especificos en la model card; por tamano de pesos, GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores son adecuadas, y GPUs de datacenter (A100, H100) sobran para este tamano.
- Cabe en GPU de consumo: si, para builds Q4_K_M e inferiores.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y otros runtimes compatibles con GGUF, gracias a la plantilla de chat embebida. No se menciona soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles de forma directa. Se dispone de la metrica de decodificacion especulativa (tau de 3,323 con el drafter DPOv6), que reduce las pasadas del modelo objetivo, pero no se publican tokens por segundo.
- Requisitos adicionales: el proyector multimodal mmproj F16 anade 0,92 GiB; el drafter DFlash DPOv6 Q8_0 anade 0,37 GiB (o 0,21 GiB en Q4_K_M).

## Comparativa con modelos similares

No se dispone de datos de comparativas con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el propio modelo esta basado en NVIDIA Nemotron 3.5 Bolt E4B, pero no se han facilitado parametros, contexto, rendimiento ni licencia de ese modelo base para compararlos.

| Modelo | Parametros | Contexto | Benchmark disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vela (DPOv6, GGUF) | No disponible | 32k entrenado; 40.960 en llama.cpp | ARC-Easy 96 %, GSM8K 95 %, HumanEval 82 %, IFEval 82 %, MMLU 68 % | openmdw-1.1 | Hugging Face (guell00/Vela) |
| NVIDIA Nemotron 3.5 Bolt E4B | No disponible | No disponible | No disponible | No disponible | Hugging Face (nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta orientado principalmente al portugues y a front-end, lo que puede limitar su comportamiento en otros dominios e idiomas.
- Riesgo de alucinacion: aunque el ajuste DPO busca evitar inventar hechos no mencionados por el usuario, el modelo sigue siendo probabilista y no hay evaluacion publicada de tasa de alucinacion.
- Limitaciones de contexto o idioma: la unica lengua declarada en metadatos es el portugues (pt); no hay informacion sobre calidad en castellano u otros idiomas. El entrenamiento llega a 32k tokens, si bien 40.960 funciona en llama.cpp sin garantia oficial.
- Restricciones de licencia: openmdw-1.1; se debe revisar antes de uso comercial. Al ser un derivado de un modelo de NVIDIA, conviene verificar tambien las condiciones del modelo base.
- Repo de 246,7 GB con multiples builds historicos (DPO100 y pre-DPO); el autor recomienda usar exclusivamente DPOv6.
- Los benchmarks publicados emplean muestras pequenas (200 ejemplos en varios, 50 en HumanEval), lo que reduce la significacion estadistica de las cifras.
- El recuento de parametros del repo no esta verificado y no se debe utilizar para estimar tamano o VRAM.
- La capacidad de vision requiere el proyector mmproj separado y no esta comprobada su integracion en todos los runtimes.
- No hay informacion sobre soporte de tool calling, agentes o function calling, por lo que no debe asumirse en pipelines que lo requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guell00/Vela
- Dataset CodeAtelier: https://huggingface.co/datasets/guell00/CodeAtelier
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Build recomendado Q4_K_M: https://huggingface.co/guell00/Vela/resolve/main/Vela-CodeAtelier-Bolt-E4B-DPOv6-Q4_K_M-imatrix.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
