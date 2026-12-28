# guell00/Vela-E4B

## Resumen
Vela-E4B es un ajuste fino en formato GGUF derivado de NVIDIA Nemotron 3.5 Bolt E4B (arquitectura Gemma 4 E4B), publicado por el usuario guell00 el 25 de diciembre de 2026. El modelo está entrenado para generar por completo aplicaciones front-end de un solo archivo HTML, juegos jugables para navegador (incluyendo escenas tres.js con HUD y control de colisiones), dibujos SVG y conversación natural en portugués, partiendo de una única indicación.

La versión final del modelo (denominada DPOv6) se construyó mediante un ajuste fino LoRA de rango 32 sobre el modelo base en precisión BF16 con la librería Unsloth, seguido de dos etapas de optimización por preferencias directas (DPO): una centrada en conversación/SVG y otra de una época enfocada en tres.js. Se distribuye en 19 cuantizaciones GGUF calibradas con imatrix sobre el conjunto de datos CodeAtelier, con plantilla de conversación y mensaje de sistema embebidos, y acompaña un modelo borrador DFlash para decodificación especulativa.

La relevancia de Vela-E4B radica en su enfoque híbrido entre modelo pequeño de generación de código y modelos de conversación, con la particularidad de emplear un bloque de reflexión (etiquetas de razonamiento type reflection) antes de escribir código y de integrarse directamente en flujos llama.cpp sin dependencias externas por CDN.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 E4B (según model card: NVIDIA Nemotron 3.5 Bolt E4B) |
| Parametros totales | No disponible con exactitud (denominación E4B sugiere ~4B; recuento sin verificar) |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | Entrenado hasta 32 000 tokens; funciona bien hasta 40 960 tokens en llama.cpp |
| Tipos de cuantizacion | 19 variantes GGUF imatrix: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | Portugués (pt) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (con imatrix, chat template y system prompt embebidos) y mmproj F16 para visión |

## Arquitectura y entrenamiento
Modelo base: NVIDIA Nemotron 3.5 Bolt E4B, construido sobre la arquitectura Gemma 4 E4B. El ajuste se realizó mediante LoRA de rango 32 sobre BF16 con Unsloth, seguido de etapas de optimización por preferencias directas. La versión final (DPOv6) incluye una etapa DPO de conversación/SVG y una segunda época DPO específicamente enfocada en escenas de tres.js con 101 de 101 pasos completados. Los datos provienen del conjunto CodeAtelier publicado por el mismo autor.

El modelo incorpora un bloque de reflexión previo a la generación de código (etiquetas think de tipo reflection). En peticiones multiparte, relee la indicación elemento por elemento antes de escribir. La decodificación especulativa se apoya en un borrador DFlash retrenado de 240 pasos contra DPOv6, con una tasa de aceptación de 3,323 tokens por bloque frente a los 2,82 del borrador oficial (medido sobre 1 024 bloques reservados).

## Capacidades
- Generación de páginas de aterrizaje completas en un único bloque HTML cercado, con tema, paleta, tipografía y espaciado.
- Generación de juegos para navegador jugables: escenas tres.js con HUD, controles, colisión y reinicio.
- Generación de SVG para iconos e ilustraciones simples, con marcadores CSS cuando falta una imagen.
- Conversación natural con seguimiento de contexto y sin inventar hechos no aportados por el usuario.
- Reflexión previa antes de escribir código (bloque de razonamiento tipo reflection).
- Ejecución exacta de indicaciones detalladas: nombres, colores, números y precios se replican sin redondeos.
- Relleno razonable de huecos cuando la indicación es vaga.
- Visión mediante proyector mmproj separado (0,92 GiB) añadido a llama.cpp.
- No se indica soporte de tool calling, agentes multietapa, audio u otras capacidades.

## Casos de uso
- Prototipado rápido de páginas de aterrizaje: a partir de una descripción en portugués (tema, paleta, tipografía), Vela-E4B produce un HTML de un solo archivo, cerrado y sin CDN, listo para abrir en navegador.
- Generación de juegos para navegador con tres.js: el modelo completa escena 3D, HUD, controles, colisión y reinicio en una sola salida, útil para demos o experimentos de prototipado.
- Creación de iconografía e ilustraciones SVG integrables en proyectos front-end, con marcadores CSS donde debería ir una fotografía.
- Chats conversacionales en portugués con trazabilidad estricta de parámetros: nombres, precios, colores y cifras indicadas por el usuario se reproducen literalmente, lo que evita errores de transcripción en fichas y briefings.
- Asistente de desarrollo front-end offline: con llama-server y la plantilla embebida en el GGUF, funciona en LM Studio u otros runtimes GGUF sin necesidad de configuración adicional.
- Evaluación comercial y de producto mediante indicaciones con restricciones numéricas (precios, cantidades, referencias): la fidelidad de copia reduce el número de revisiones manuales.
- Despliegue con decodificación especulativa DFlash para acelerar la generación de bloques HTML extensos en entornos locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo aportado corresponde al borrador DFlash: 3,323 tokens aceptados por bloque frente a 2,82 del borrador oficial, medido offline sobre 1 024 bloques reservados.

## Requisitos de hardware
- VRAM estimada (inferencia, según tamaño de cuantización):
  - Q4_K_M: 4,94 GiB de pesos; ~6-8 GiB de VRAM recomienda contexto largo.
  - Q8_0: 7,43 GiB de pesos; ~10 GiB de VRAM.
  - IQ2_XXS: 3,27 GiB de pesos; ~4,5 GiB de VRAM.
  - Añadir 0,92 GiB si se usa el proyector mmproj (visión) y 0,21-0,69 GiB si se usa el borrador DFlash.
- GPU recomendadas: no se especifican en la información; el modelo cabe en GPU de consumo con 8-12 GiB de VRAM en Q4_K_M o inferior. Para Q8_0 y contexto 40 960 se recomienda GPU de 12 GiB o superior.
- Cabe en consumer GPU: sí, RTX 4090, RTX 3090, RTX 4080, RTX 4070 con Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp / llama-server (probado en la model card), LM Studio y otros runtimes GGUF; chat template y system prompt embebidos.
- Latencia y throughput: no disponible. El borrador DFlash reduce las pasadas del modelo objetivo, con aceptación media de 3,323 tokens por bloque.

## Comparativa con modelos similares
No disponible con datos concretos. La única referencia ofrecida es el modelo base NVIDIA Nemotron 3.5 Bolt E4B (BF16, sin cuantizar) y el propio borrador DFlash oficial, cuyos datos sí aparecen en la información.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vela-E4B (DPOv6 GGUF) | E4B (sin verificar) | 32k entrenado / 40 960 en llama.cpp | OpenMDW-1.1 | Hugging Face (GUFFF, 19 cuantizaciones) |
| NVIDIA Nemotron 3.5 Bolt E4B | E4B | No disponible | OpenMDW-1.1 | Modelo base BF16 |
| Otros modelos de generación HTML front-end | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El recuento de parámetros está sin verificar; no se debe inferir el tamaño exacto de los pesos a partir de la etiqueta E4B.
- Modelo entrenado para portugués; el comportamiento multilingüe no está documentado.
- Licencia OpenMDW-1.1: comprobar la licencia del modelo base y del dataset CodeAtelier antes de uso comercial.
- El bloque de razonamiento tipo reflection sustituye al tag de razonamiento del modelo base; se recomienda no activar el tag de razonamiento original según la model card.
- El repositorio conserva versiones previas (DPO100 y pre-DPO); el autor recomienda usar DPOv6.
- El tamaño del repositorio (246,7 GiB) recoge las 19 cuantizaciones y los borradores; no implica un único archivo de ese tamaño.
- El modelo puede fallar al generar HTML o SVG muy elaborados si la indicación es muy vaga o contiene restricciones contradictorias.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la calidad se respalda solo con datos del propio dataset y del borrador DFlash.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/guell00/Vela-E4B
- Modelo Vela (referenciado como oficial en la model card): https://huggingface.co/guell00/Vela
- Dataset CodeAtelier: https://huggingface.co/datasets/guell00/CodeAtelier
- Descarga recomendada (Q4_K_M imatrix): https://huggingface.co/guell00/Vela/resolve/main/Vela-CodeAtelier-Bolt-E4B-DPOv6-Q4_K_M-imatrix.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: NVIDIA Nemotron 3.5 Bolt E4B (BF16), referenciado como nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
