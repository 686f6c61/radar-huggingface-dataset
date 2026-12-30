# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw es un checkpoint cuantizado del fine-tune sin censura `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, publicado por el usuario `karwin7664`. No es un modelo nuevo, sino una reempaquetación en formato FITQ 2.0 (`v2.0.1`) con precisión media de 4,50 bits por peso (24 GB, configuración "Balanced High-Precision"), distribuida en 6 shards de safetensors y pensada para GPUs de 24 GB de VRAM.

El modelo conserva la modalidad multimodal del original (`image-text-to-text`, pipeline con visión incluida: 1,35 GiB de pesos de visión en fq6 frente a 15,39 GiB de pesos de texto) y mantiene la licencia Apache-2.0 íntegra. La cuantización emplea redondeo trellis de doble cara (`H_out`) y, según la model card, se evaluó directamente contra el modelo BF16 original con la herramienta `fitq eval`; no se publican, en cambio, resultados numéricos de esa comparación.

Su relevancia práctica es de ingeniería de despliegue: permite ejecutar un modelo VLM conversacional de ~30B (etiqueta del autor; ~5,5B según los metadatos de pesos completos del Hub, discrepancia sin resolver) en una GPU de consumidor o profesional de gama media-alta con margen para 128k de contexto (1,701 GiB de KV en FP16 o 0,851 GiB en INT8), siempre que se use el runtime específico compatible con el formato FITQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base Muse-Glimmer-1.5-30B; transformer con torre de visión, sin detalle publicado) |
| Parametros totales | 5.504.723.856 según metadatos de pesos completos del Hub; el nombre y la model card indican 30B (dato no disponible de forma fehaciente) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card planifica 128k de caché KV (1,701 GiB FP16 / 0,851 GiB INT8) |
| Tipos de cuantizacion | FITQ 2.0 (contenedor v2, trellis de 15 códigos), 4,50 bpw efectivos; pesos de texto en FITQ y visión en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards), formato FITQ 2.0 producido con `fitq` v2.0.1 |

## Arquitectura y entrenamiento

La ficha del repositorio no documenta la arquitectura interna: describe únicamente el proceso de cuantización. El original es un modelo multimodal `image-text-to-text` con torre de visión separada (los pesos de visión se almacenan aparte en fq6, 1,35 GiB) y un backbone de lenguaje de ~30B según el nombre del checkpoint. Los metadatos del Hub reportan 5.504.723.856 parámetros en los tensores, cifra incompatible con la nomenclatura de 30B; no hay información pública que permita dirimir cuál es la correcta.

El entrenamiento del modelo base tampoco está detallado: se sabe que es un fine-tune sin censura de `Muse-Glimmer-1.5-30B` (sin nombre de organization original, número de tokens, composición del dataset ni si hubo RLHF, DPO o ajuste de alineamiento). La innovación técnica introducida en este repositorio es la cuantización: FITQ 2.0 con redondeo trellis de doble cara sobre `H_out`, verificada con `fitq eval` frente al BF16. El ecosistema declarado (CUDAXceed v1.1 y sus forks por arquitectura: Volta, Turing, Ampere, Ada, Hopper, Blackwell) ofrece ejecución nativa de FITQ 2.0, de modo que el soporte fuera de ese runtime no está garantizado.

## Capacidades

- Generación de texto y conversación multi-turno (`conversational`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Fine-tune "uncensored": el autor indica que se ha reducido el filtrado de contenido, lo que amplía el rango de respuestas generables.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información.
- Cobertura multilingüe: no disponible (no se listan idiomas).
- Longitudes de contexto largas compatibles con la configuración de caché KV para 128k.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta pares imagen-texto y puede generar descripciones, etiquetas o respuestas sobre capturas y diagramas en una GPU de 24 GB, con los pesos de visión (1,35 GiB) cargados junto al backbone de texto.
- Asistente conversacional multimodal en estación de trabajo: diálogo multi-turno con contexto largo (hasta 128k de caché KV), útil para revisar documentos extensos acompañados de figuras, siempre con el runtime CUDAXceed/FITQ.
- Generación de contenido sin filtrado editorial: al tratarse de un fine-tune "uncensored", encaja en flujos creativos o de investigación donde se requiere menor rechazo de peticiones legítimas, con la advertencia de revisar el cumplimiento legal del uso final.
- Evaluación comparativa de cuantización: el checkpoint incluye la promesa de verificación contra BF16 con `fitq eval`, por lo que sirve como referencia para estudiar la pérdida de calidad de FITQ 2.0 a 4,50 bpw frente al modelo original.
- Prototipado de pipelines VLM en entornos con VRAM limitada: los 16,74 GiB de pesos totales en GPU dejan margen para activaciones y KV en tarjetas de 24 GB (RTX 3090/4090, L4, RTX 6000 Ada o A5000).
- Archivado y distribución eficiente de un VLM de ~30B: el repositorio de 18,0 GB y 6 shards simplifica el clonado y despliegue en entornos sin espacio para el BF16 completo (que rondaría 60 GB).
- Pruebas de compatibilidad de kernels FITQ: desarrolladores que trabajen en CUDAXceed o en los forks por arquitectura pueden usar este checkpoint como banco de pruebas de ejecución nativa en Volta, Turing, Ampere, Ada, Hopper y Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con `fitq eval` frente al BF16, pero no incluye cifras; tampoco aparece un enlace concreto a resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,74 GiB de pesos en GPU (15,39 GiB de texto + 1,35 GiB de visión en fq6), más 1,701 GiB de caché KV a 128k en FP16 o 0,851 GiB en INT8, y activaciones y overhead del runtime.
- GPU recomendadas: objetivo declarado de 24 GB de VRAM. Compatible nativamente con las arquitecturas listadas por el autor: Volta (V100), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200/B300, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU de consumidor: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090, RTX 5090). No cabe en GPUs de 8, 12 o 16 GB sin descargar partes a RAM, lo cual no está soportado de forma documentada.
- Opciones de despliegue: CUDAXceed v1.1 y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) son el único runtime con soporte nativo FITQ 2.0 declarado. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; la model card solo afirma que el formato permite ejecutar "a velocidad nativa de Tensor Core" en hardware compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw (este) | 30B según nombre; 5,50B según metadatos | No disponible (KV para 128k) | Imagen-texto | Apache-2.0 | Cuantizado FITQ 2.0, 18,0 GB |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B según nombre | No disponible | Imagen-texto | Apache-2.0 | Modelo base sin cuantizar (BF16) |
| Alternativas de otros desarrolladores | No disponible (no se proporcionan modelos comparables) | — | — | — | — |

La única comparación directa documentada es con su modelo base: mismo comportamiento y licencia, pero peso de descarga y VRAM sustancialmente menores en esta versión (18,0 GB de repositorio frente a un BF16 no publicado aquí).

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre indica 30B pero los metadatos del Hub suman 5.504.723.856 parámetros de pesos completos. Conviene inspeccionar los safetensors antes de planificar capacidad de VRAM.
- Sin datos de idiomas: aunque la model card está redactada en inglés, coreano, chino y japonés, no se especifica qué idiomas domina el modelo; el rendimiento fuera del inglés es una incógnita.
- Al ser un fine-tune "uncensored", puede producir contenido sensible, ofensivo o inseguro; la ausencia de alineamiento detallado obliga a poner filtros y moderación propios en producción.
- Riesgo de alucinación alto, habitual en cuantizaciones agresivas y en modelos revisados sin control de calidad documentado; no hay estudio de degradación cuantitativa publicado.
- Licencia Apache-2.0: uso comercial permitido con atribución, pero se heredan las condiciones del modelo base; verificar la cadena de atribución con `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`.
- Dependencia de un runtime específico: el formato FITQ 2.0 no se carga en vLLM, llama.cpp, Ollama ni TGI según la información disponible; el modelo solo es utilizable en CUDAXceed v1.1 y sus forks, y esa compatibilidad se describe como objetivo para v1.1, no como estado verificado.
- 0 likes y autor individual (`karwin7664`): conviene revisar la reputación del publicador y los hashes antes de usarlo en producción.
- La cuantización trellis de doble cara no aporta garantías de calidad en tareas de visión o código; no hay benchmarks que lo demuestren.
- La tarjeta no define el contexto máximo real; la cifra de 128k solo aparece en el cálculo de la caché KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Runtime CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador/setup GPU de CUDAXceed: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Herramienta de cuantización FITQ: https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense · https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos MoE + Dense: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
