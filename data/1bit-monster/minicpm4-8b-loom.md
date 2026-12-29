# 1bit-MONSTER/minicpm4-8b-loom

## Resumen
`1bit-MONSTER/minicpm4-8b-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue con formato Loom (`.loom` y `model.json`) que empaqueta el GGUF `MiniCPM4-8B-Q4_K_M.gguf` publicado por OpenBMB, listo para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo". Reproduce el checkpoint `OpenBMB/MiniCPM4-8B-GGUF` sin modificar sus pesos y añade una configuración optimizada para el servidor `loom-serve` con backend ROCm.

El interés del paquete es de infraestructura más que de modelado: sobre el mismo GGUF y la misma máquina, el autor reporta frente a llama.cpp ROCm un 6 % más de velocidad de decodificación en prompt corto (43,8 frente a 41,5 tok/s) y entre un 84 % y un 115 % más de throughput de prefill en documentos de 1k a 16k tokens (1.644,5 frente a 894,4 tok/s en 1k; 1.168,6 frente a 543,1 tok/s en 16k). Es relevante para quien quiera servir MiniCPM4-8B cuantizado en GPUs integradas AMD con un motor distinto de llama.cpp.

El propio autor advierte que el GGUF empaquetado **no alcanza su umbral de calidad**: mide un 92,65 % de coincidencia en top-1 (KLD media 0,0234) frente a una referencia BF16, por debajo de su barra del 95 %. Para aplicaciones sensibles a la precisión recomienda ejecutar el checkpoint en precisión completa `OpenBMB/MiniCPM4-8B`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (heredada de MiniCPM4-8B) |
| Parámetros totales | 8B (según el nombre del checkpoint base; no se detalla en la ficha) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks incluyen prompts de hasta 16k tokens; las filas de 32k aparecen como no disponibles) |
| Tipos de cuantización | Q4_K_M (único GGUF publicado por el upstream; en la escalera de medición del autor se probó además Q3_K_M local) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); referencia BF16 solo convertida y no publicada |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna ni el proceso de entrenamiento de MiniCPM4-8B: esta ficha documenta un artefacto de empaquetado sobre el GGUF oficial de OpenBMB, no las decisiones de diseño del modelo base. No constan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

Lo que sí está documentado es la validación de cuantización del paquete. El autor convirtió el checkpoint `OpenBMB/MiniCPM4-8B` (revisión `bb2ae14c`) a BF16 con `convert_hf_to_gguf.py` de llama.cpp, porque el upstream no publica un GGUF de precisión completa, y lo usó como referencia de logits (sha256 `8397b782…`, perplejidad 12,4884 ± 0,58051). Contra esa referencia, evaluada con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de `wikitext-2-raw` en CPU (`-ngl 0 -t 4`), el Q4_K_M empaquetado obtiene KLD media 0,0234 y 92,65 ± 0,41 % de mismo top-1; un Q3_K_M generado localmente sin imatrix baja a KLD 0,0722 y 87,92 ± 0,51 %. La referencia BF16 puntuada contra sus propios logits da 99,975 %. El paquete se publica con la advertencia de "below our quality bar" y la anotación `gate-waived: measured`.

## Capacidades
- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`), con el nombre de modelo `OpenBMB/MiniCPM4-8B`.
- Ejecución de prompts largos: prefill medido con documentos de 1k, 2k, 8k y 16k tokens.
- Atención a múltiples peticiones concurrentes: soporta 4 streams en paralelo con decodificación agregada de 168,2 tok/s.
- Decodificación especulativa: no disponible (ni el GGUF tiene cabeza MTP ni hay drafter para este modelo, según la ficha).
- Tool calling, function calling, agentes, visión, audio, modo de razonamiento y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Servir un asistente conversacional en hardware AMD Strix Halo: el paquete incluye la configuración de `loom-serve` con `completion_spin_ns=4294967295` y `--pool_backing=fixed`, con decodificación medida de 43,8 tok/s en prompt corto, suficiente para chat interactivo en una GPU integrada.
- Procesamiento de documentos largos en local: el prefill de 1.644,5 tok/s con 1k tokens y 1.168,6 tok/s con 16k tokens permite indexar o resumir documentos extensos en una APU, a diferencia de los 543,1 tok/s de llama.cpp a 16k.
- Inferencia multi-usuario de baja concurrencia: con 4 streams simultáneos y 168,2 tok/s agregados (frente a 126,2 tok/s en llama.cpp), es viable para pequeños equipos internos o entornos de desarrollo compartido.
- Comparativa de motores de inferencia: el paquete documenta metodología reproducible (mismo GGUF, misma máquina, mismas prompts, mediana de sesión) y sirve como banco de pruebas para evaluar Loom frente a llama.cpp ROCm en APUs AMD.
- Flujos que exigen reproducibilidad de contenido: los prompts largos y la cuantización fija Q4_K_M hacen del paquete una opción razonable para prototipos de automatización local donde la calidad no sea crítica y el requisito sea ejecutar sin GPU discreta.
- Cumplimiento de licencia permisiva: al ser Apache 2.0, puede integrarse en pipelines internos o productos sin restricciones copyleft, siempre que se asuma la advertencia de calidad de la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de validación de cuantización y de rendimiento de inferencia:

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 41,5 | 43,8 | +6 % |
| Decode tok/s, contexto 2k | 38,8 | no disponible | no disponible |
| Decode tok/s, contexto 32k | no disponible | no disponible | no disponible |
| Prefill tok/s, documento 1k | 894,4 | 1.644,5 | +84 % |
| Prefill tok/s, documento 2k | 846,4 | 1.572,7 | +86 % |
| Prefill tok/s, documento 8k | 686,2 | 1.264,7 | +84 % |
| Prefill tok/s, documento 16k | 543,1 | 1.168,6 | +115 % |
| Prefill tok/s, documento 32k | no disponible | no disponible | no disponible |
| 4 streams, decode agregado tok/s | 126,2 | 168,2 | +33 % |

Metodología declarada: misma máquina, mismo GGUF y mismas prompts; Loom con espera activa, llama.cpp con sus valores por defecto más los argumentos de servidor; mediana de 1 sesión (4 streams, mediana de 1); Loom cronometrado por cliente y llama.cpp por su servidor; sin búsqueda de hiperparámetros en ninguno de los dos.

| Fichero | Tamaño | KLD media vs BF16 | Mismo top-1 |
|---|---|---|---|
| Referencia BF16 (convertida, no publicada) | no disponible | 0,0000 | 99,975 % |
| `MiniCPM4-8B-Q4_K_M.gguf` (empaquetado) | 4,97 GB | 0,0234 | 92,65 ± 0,41 % |
| `local-Q3_K_M.gguf` (generado localmente, sin imatrix) | 4,01 GB | 0,0722 | 87,92 ± 0,51 % |

## Requisitos de hardware
- VRAM estimada: alrededor de 5 GB para el Q4_K_M de 4,97 GB, más overhead de contexto y del pool fijado (`--pool_backing=fixed`).
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con backend `amdgpu://` (ROCm). El paquete está etiquetado para esa plataforma; no hay datos de rendimiento en NVIDIA ni en otras GPUs.
- GPU consumer: no disponible. El paquete no documenta compatibilidad con RTX 4090 u otras tarjetas NVIDIA; la ejecución Loom apunta a AMD.
- Despliegue: `hrx-loom[hf]==0.3.0`, `loom-fetch huggingface:1bit-MONSTER/minicpm4-8b-loom:chat --materialize=copy`, `loom-serve --model=MiniCPM4-8B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. El GGUF subyacente es estándar y, al estar en formato GGUF, puede cargarse con llama.cpp u otros motores compatibles, aunque la ficha solo aporta configuración para Loom.
- Latencia y throughput: decodificación de 43,8 tok/s en prompt corto y prefill de 1.644,5 tok/s a 1k tokens en Strix Halo; el contexto de 32k y los datos de decodificación a 2k no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/minicpm4-8b-loom` (paquete) | 8B | no disponible | 92,65 % top-1 vs BF16; 43,8 tok/s decode en Strix Halo | Apache 2.0 | Hugging Face, 118 descargas, 0 likes |
| `OpenBMB/MiniCPM4-8B-GGUF` (upstream) | 8B | no disponible | solo publica Q4_K_M, mismo fichero empaquetado aquí | Apache 2.0 | Hugging Face |
| `OpenBMB/MiniCPM4-8B` (checkpoint) | 8B | no disponible | precisión completa; sin medición de top-1 en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con modelos de terceros no está disponible en la información proporcionada. Las únicas variantes comparables son el upstream GGUF y el checkpoint en BF16, con los datos de la tabla.

## Limitaciones y advertencias
- Calidad por debajo del umbral del propio autor: el Q4_K_M da 92,65 % de mismo top-1 y KLD 0,0234 frente a la referencia BF16, por debajo de la barra del 95 %; la ficha recomienda explícitamente usar `OpenBMB/MiniCPM4-8B` en precisión completa si la calidad es prioritaria.
- Riesgo de divergencia en generaciones largas: la medida de KLD y de top-1 se hizo sobre ventanas de 512 tokens de wikitext-2 en CPU; el comportamiento a contextos mucho más largos y a temperatura de generación real no está caracterizado.
- Sin cuantizaciones de mayor precisión publicadas por el upstream: la única opción es Q4_K_M, por lo que no se puede mitigar la pérdida de calidad con Q6 o Q8 desde el repositorio oficial.
- Alcance de hardware limitado: las mediciones pertenecen a una sola máquina (Ryzen AI Max+ 395) y una sola sesión; no es un benchmark generalizable.
- Sin datos de idiomas, sesgos, alucinación ni capacidades de tool calling; no se puede evaluar su idoneidad para producción sin pruebas propias.
- Contexto de 32k sin medir: las filas de decodificación y prefill a 32k están marcadas como no disponibles.
- Licencia Apache 2.0: permite uso comercial sin restricciones copyleft, pero la advertencia de calidad del empaquetado debe trasladarse al consumidor final.
- Repositorio con escasa validación comunitaria: 118 descargas y 0 likes, sin pipeline declarado ni idiomas listados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm4-8b-loom
- Modelo base (GGUF): https://huggingface.co/OpenBMB/MiniCPM4-8B-GGUF
- Checkpoint en precisión completa: https://huggingface.co/OpenBMB/MiniCPM4-8B
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
