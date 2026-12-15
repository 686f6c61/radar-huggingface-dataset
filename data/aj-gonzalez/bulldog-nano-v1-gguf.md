# AJ-Gonzalez/bulldog-nano-v1-GGUF

## Resumen

Bulldog Nano v1 es un modelo de lenguaje de 1.728.801.600 parámetros derivado de `LISNlab/Triolet-1.7B`, la destilación ternaria de `LiquidAI/LFM3-1.7B`. Lo publica AJ-Gonzalez (Observer Labs / Observer.to) como un GGUF Q2_0 de 496.578.304 bytes (473,6 MiB) para llama.cpp, con pesos de proyección ternarios en `{-1, 0, +1}` y escalas FP16 por cada 128 pesos de entrada.

El modelo está especializado en razonamiento de "blue team": análisis de trazas de reconocimiento inalámbrico, diagnósticos de red y defensa de CCTV en red. Se entrenó sobre un corpus propio de 757 filas (720 trazas de survey wireless y 60 trazas de diagnóstico/CCTV), 2.437.243 tokens de entrenamiento y contexto máximo de 4096, mediante LoRA r16 aplicado directamente en la base ternaria con estimador straight-through, en lugar de un SFT denso seguido de re-ternarización.

Su relevancia es doble: por un lado, demuestra un método de post-entrenamiento que preserva el espacio ternario (el autor midió que la re-ternarización tras SFT denso solo conservaba ~4 % de la reducción de pérdida); por otro, ofrece un modelo de seguridad de ~474 MiB ejecutable en CPU con llama.cpp stock b12887 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM3 (LiquidAI), con 142 proyecciones plegadas por Hadamard en base ternaria y embedding ligado de 128.000 filas |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento); ventana máxima del modelo base no disponible |
| Tipos de cuantizacion | Q2_0 ternario (trits en {-1, 0, +1} con escala FP16 por cada 128 pesos de entrada) |
| Idiomas soportados | en, fr |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), fichero `bulldog-nano-v1-Q2_0.gguf` de 496.578.304 bytes |
| Modelo base | LISNlab/Triolet-1.7B (destilación ternaria de LiquidAI/LFM3-1.7B) |
| Libreria | llama.cpp |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura hereda la de LFM3-1.7B en su versión destilada a ternario (Triolet 1.7B): 142 proyecciones que se descomponen en grupos de 128 canales de entrada en la base block-Hadamard con signo, `R = (W_f * D) @ H128`, con umbral por grupo de `0,5 * mean(abs(R))`, trits en `{-1, 0, +1}` y una escala FP16 por cada 128 pesos. El embedding de tokens está ligado (tied) y tiene 128.000 filas. Los pesos base en trits y escalas se congelaron durante el ajuste.

El entrenamiento no usó SFT denso seguido de re-cuantización. El autor documenta un experimento previo (`scripts/triolet_retern_check.py`) con LoRA r16 sobre las 142 proyecciones y 4 pasos en una tarea sintética de nombres en clave: la NLL media del token objetivo pasaba de 7,7235 (base densa BF16) a 0,0026 (densa + LoRA fusionada), pero al re-ternarizar volvía a 7,4172, es decir, solo sobrevivía ~4 % de la reducción de pérdida. En su lugar, Bulldog Nano v1 entrena un adaptador LoRA (rango 16, alpha 32) sobre los pesos plegados latentes: en cada forward se calcula `delta_rot = (delta_f * D) @ H128`, se suma a los trits base congelados y se re-cuantiza el resultado combinado en `{0, ±scale}` por grupo de 128 canales; los gradientes atraviesan el cuantizador con un estimador straight-through. Tras el entrenamiento, el delta LoRA se fusiona en la base de trits y se re-cuantiza con la misma receta, de modo que el GGUF final no contiene ninguna rama LoRA en coma flotante ni copia densa oculta.

El corpus es el "v3 unified corpus" de Observer Labs: 757 filas (720 trazas de survey wireless, 18 escenarios × 40, basadas en un drive real de WiGLE en Seattle con hallazgos sintéticos; y 60 prompts de diagnóstico/CCTV que cubren reconocimiento, MITM/spoofing, sniffing de paquetes, credenciales, web, C2/persistencia, movimiento lateral/nube, exfiltración, falsos positivos benignos/misconfiguración y 10 casos de defensa de vídeo en red). Se descartaron 23 prompts de las 780 filas renderizadas (18 citaban una MAC ausente del registro, 5 superaban 4096 tokens). Reparto: 661 de entrenamiento y 96 de validación, 2.437.243 tokens de entrenamiento. Receta: 3 épocas, 83 pasos de optimizador por época (249 pasos totales), lr 1e-4, warmup 10, batch 1 × acumulación de gradiente 8, fp16, AdamW 8-bit paginado, gradient checkpointing, contexto 4096. Se entrenó en una única Kaggle T4: 325,8 minutos de entrenamiento (343,2 minutos de reloj), pico de 8,32 GiB de GPU. Pérdida de entrenamiento 2,2830; pérdida de evaluación en validación 1,4906 (época 3).

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento de "blue team": interpretación de trazas de survey wireless y diagnósticos de red con hallazgos estructurados.
- Análisis de casos de seguridad: reconocimiento, MITM/spoofing, sniffing de paquetes, credenciales, C2/persistencia, movimiento lateral, exfiltración y falsos positivos.
- Defensa de CCTV y vídeo en red (10 casos específicos en el corpus).
- Ejecución local en CPU con llama.cpp stock b12887 o posterior (soporte de `prism.hadamard` de LFM3, PR ggml-org/llama.cpp#33387).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; la model card menciona un flag `-reasoning off` en el ejemplo de llama-cli, pero no describe etiquetas think ni un modo de razonamiento estructurado.

## Casos de uso

- Análisis de survey wireless: el modelo recibe trazas de reconocimiento (estilo WiGLE) y produce hallazgos clasificados; el corpus de entrenamiento está formado precisamente por 720 trazas de survey, por lo que el dominio y el formato coinciden con el uso previsto.
- Triaje de alertas de red: con 4096 tokens de contexto puede procesar un registro de diagnóstico y separar hallazgos reales de falsos positivos benignos o errores de configuración, categorías incluidas explícitamente en el corpus.
- Defensa de CCTV en red: clasificación de casos de vídeo en red comprometido (10 casos en el corpus) y generación de notas de diagnóstico para el operador.
- Asistente de seguridad en entornos air-gapped: al ocupar 473,6 MiB y ejecutarse en CPU con llama.cpp, cabe en estaciones de trabajo sin GPU y sin conexión a servicios externos.
- Clasificación de incidentes en pipelines de SIEM: el modelo puede integrarse como paso de enriquecimiento en un flujo que recibe eventos y devuelve categoría de actor y confianza, siempre que se valide antes con un benchmark de tarea propio (ver limitaciones).
- Inferencia en dispositivos de borde: con ~34 tok/s en un Apple M1 a 4 hilos de CPU, es viable para resúmenes y diagnósticos de baja latencia en Raspberry Pi o mini-PC, aunque no hay mediciones publicadas para esas plataformas.
- Evaluación de modelos ternarios: sirve como referencia reproducible del método de LoRA en base ternaria con straight-through para investigadores que quieran replicar el pipeline sobre otros modelos LFM3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la información disponible. La model card indica explícitamente que no se ha ejecutado un benchmark completo de tarea (métricas Verdict / Confidence / Actor sobre las 96 filas de holdout) y advierte de que no debe compararse su precisión de tarea con watchdog v1 ni con las etiquetas de Triolet 1.7B.

Datos medidos disponibles:

| Metrica | Valor |
|---|---|
| Pérdida de entrenamiento | 2,2830 |
| Pérdida de evaluación en validación (época 3) | 1,4906 |
| Pérdida de evaluación materializada final | 1,4906 |
| Tokens de entrenamiento | 2.437.243 |
| Pasos de optimizador | 249 |
| Tiempo de entrenamiento | 325,8 min (343,2 min de reloj) |
| Pico de memoria GPU (Kaggle T4) | 8,32 GiB |
| Velocidad de generación (Apple M1, 4 hilos CPU) | ~34 tok/s |

Experimento de re-ternarización (NLL media del token objetivo, tarea sintética `MARLIN-77`, LoRA r16, 4 pasos):

| Modelo | NLL media |
|---|---|
| Triolet denso BF16 base | 7,7235 |
| Base re-ternarizado (control) | 7,7225 |
| Denso + LoRA fusionada | 0,0026 |
| Denso + LoRA re-ternarizado | 7,4172 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero GGUF ocupa 473,6 MiB y el ejemplo de la model card usa `-ngl 0` (todo en CPU).
- GPU recomendadas: no disponibles; el autor no publica requisitos de GPU para inferencia. El entrenamiento se realizó en una Kaggle T4 con pico de 8,32 GiB.
- Cabe en cualquier GPU de consumo, incluso integradas, dado el tamaño del fichero; también en CPU.
- Opciones de despliegue: llama.cpp stock b12887 o posterior (obligatorio por el soporte de `prism.hadamard` de LFM3). No se documentan otras opciones (vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: ~34 tok/s de generación en un Apple M1 con 4 hilos de CPU, en la ejecución usada para el lanzamiento. Sin datos para otras plataformas.
- Comando de ejemplo de la model card: `llama-cli -m bulldog-nano-v1-Q2_0.gguf -ngl 0 -t 4 -c 4096 -st --temp 0 --reasoning off -n 256 -p "What is a triangle? Answer in one sentence."`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bulldog Nano v1 | 1.728.801.600 | 4096 (entrenamiento) | Q2_0 ternario | lfm-open-license-v1.0 | GGUF en Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| LISNlab/Triolet-1.7B | no disponible en la información | no disponible | denso BF16 y GGUF Q2_0 | no disponible en la información | Hugging Face |
| LiquidAI/LFM3-1.7B | ~1,7 B (por nombre del modelo) | no disponible | no disponible | lfm-open-license-v1.0 | Hugging Face |
| watchdog v1 | no disponible | no disponible | no disponible | no disponible | mencionado en la model card; sin datos |

No hay datos de benchmarks de tarea para comparar el rendimiento de Bulldog Nano v1 con Triolet 1.7B ni con watchdog v1; la propia model card desaconseja esa comparación directa. La diferenciación principal es el ajuste específico en el dominio de seguridad wireless/CCTV manteniendo el formato ternario Q2_0.

## Limitaciones y advertencias

- No existe benchmark de tarea publicado (Verdict / Confidence / Actor sobre las 96 filas de holdout); cualquier afirmación de precisión en producción sería no verificada.
- Las dos muestras de generación registradas por el kernel de entrenamiento usaron un límite de 400 tokens nuevos y se cortaron dentro de las notas WORK; no son evidencia de informes completos.
- El corpus de entrenamiento es pequeño (757 filas, 2,4 M tokens) y en gran parte sintético (hallazgos sintéticos sobre un drive real de WiGLE), por lo que el riesgo de sobreajuste a formatos concretos y de alucinación fuera de ese dominio es alto.
- Idiomas limitados a inglés y francés; no se documenta rendimiento en castellano.
- El contexto de entrenamiento es de 4096 tokens; 5 de las 780 filas renderizadas se descartaron por superarlo.
- La licencia lfm-open-license-v1.0 (etiquetada como "other" en el Hub) impone condiciones que deben revisarse antes de uso comercial; las restricciones concretas no se detallan en la información disponible.
- Requiere llama.cpp b12887 o posterior por el soporte de `prism.hadamard`; versiones anteriores no cargarán correctamente el modelo.
- El modelo está orientado a seguridad defensiva; no hay evaluación publicada de sesgos, robustez frente a jailbreaks ni comportamiento ante prompts maliciosos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AJ-Gonzalez/bulldog-nano-v1-GGUF
- Modelo base Triolet 1.7B: https://huggingface.co/LISNlab/Triolet-1.7B
- Modelo original LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Observer.to: https://observer.to
- Observer Labs en Hugging Face: https://huggingface.co/observer-labs
- PR de llama.cpp con soporte `prism.hadamard` (LFM3): ggml-org/llama.cpp#33387
