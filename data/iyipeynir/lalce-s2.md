# iyipeynir/Lalce-S2

## Resumen

Lalce-S2 es un modelo de traducción automática inglés-turco y turco-inglés desarrollado por el usuario iyipeynir como ajuste fino del modelo Töz-Cevir-1 de Töz AI. Se trata de un encoder-decoder de 74 millones de parámetros con un vocabulario compartido de 32.000 piezas SentencePiece, entrenado sobre pares filtrados del dataset Tuguberk-EN-TR-Translation-Distill-Bilge-gemma3-27b-80k durante 1.500 pasos adicionales. Su relevancia radica en que ofrece traducción bidireccional de calidad competitiva en un tamaño muy reducido (78,79 MB en GGUF Q8), apto para ejecutarse en navegador mediante WebAssembly y en CPU convencional.

El modelo se distribuye exclusivamente en formato GGUF personalizado (requiere un runtime específico, no es compatible con llama.cpp estándar ni con AutoModel de Transformers) e incluye dos cuantizaciones publicadas: Q8 y Q4. Su licencia es una licencia personalizada denominada gemma-and-bilge, con restricciones de uso definidas en el archivo TERMS.md del repositorio.

El interés actual de Lalce-S2 es demostrar que un modelo de 74M puede lograr puntuaciones COMET de 86,84 / 84,94 (EN-TR / TR-EN) en WMT18 y WMT24++, cercanas a sistemas mucho más grandes como Orkhon Bilge 27B o Apple Translation, con un coste de memoria inferior a 1 GiB en ejecución nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) |
| Parametros totales | 74.078.976 (74M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tokenizador con vocabulario de 32.000 piezas SentencePiece) |
| Tipos de cuantizacion | GGUF Q8 (78,79 MB) y GGUF Q4 (41,76 MB) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | gemma-and-bilge (other, con restricciones vinculantes en TERMS.md) |
| Formato de pesos | GGUF personalizado (toz-cevir GGUF), requiere runtime específico |
| Modelo base | TozAI/Toz-Cevir-1 (Apache 2.0), revisión 6476d3e0b4b189891fcc07a262ec2d6473c69ae2 |
| Dataset de ajuste | Tuguberk/Tuguberk-EN-TR-Translation-Distill-Bilge-gemma3-27b-80k (revisión 359d82bbc2fa9fa5666cadfcfdfa7cb38da33539) |

## Arquitectura y entrenamiento

Lalce-S2 es un encoder-decoder transformer de 74 millones de parámetros que hereda la arquitectura de Töz-Cevir-1, incluyendo su vocabulario compartido de 32.000 piezas SentencePiece. El ajuste se realizó durante 1.500 pasos sobre pares filtrados del dataset Tuguberk-EN-TR-Translation-Distill-Bilge-gemma3-27b-80k, que contiene traducciones destiladas de gemma3-27b, junto con pares invertidos (reversed pairs) para reforzar la dirección TR-EN. El autor no detalla hiperparámetros como tasa de aprendizaje, tamaño de lote o composición exacta del filtrado.

La innovación más destacable no está en la arquitectura sino en el formato de distribución: los GGUF personalizados se empaquetan con el tokenizador (0,83 MB) e incluyen una notificación de modificación en los metadatos. Los bytes de los tensores cuantizados son idénticos a los usados durante la evaluación. El modelo no emplea RLHF ni DPO; el proceso de selección se hizo sobre datos de desarrollo, escogiendo la revisión S2 con mejores métricas COMET.

## Capacidades

- Traducción bidireccional inglés-turco y turco-inglés (pipeline: translation).
- Traducción por lotes y en streaming de frases largas: el texto largo se traduce localmente en orden de frase preservando saltos de línea, con división de frases excesivamente largas en fronteras de palabra.
- Retención de fragmentos no traducibles dentro de delimitadores ⟦…⟧ para su revisión posterior.
- Ejecución en navegador mediante WebAssembly SIMD (espacio estático de Chrome) sin envío de datos al servidor.
- Ejecución nativa en macOS (Metal) y en CPU convencional mediante el runtime toz-cevir.
- Capacidad de decodificación greedy y beam search (beam 4 en las evaluaciones nativas).
- No se reportan capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción en navegador sin conexión: el modelo Q4 o Q8 se integra en un espacio estático que traduce en local sin peticiones HTTP adicionales tras la carga, útil para usuarios que no quieren enviar texto a servicios en la nube.
- Traducción de correos y mensajes cortos inglés-turco en aplicaciones de escritorio: el Q8 nativo ocupa 0,765 GiB de RSS pico en un Apple M6, lo que permite incrustarlo en clientes de correo o chat.
- Procesamiento por lotes en servidores sin GPU: en CPU GGUF Q8 se obtiene una mediana de 57,9 ms por segmento (amortización por hardware modesto), suficiente para pipelines de localización a volumen medio.
- Herramientas de accesibilidad para desarrolladores turcos o angloparlantes: la ejecución completamente local hace innecesaria la conexión a servicios externos.
- Mejora de traducciones en plugins de editor de texto: el tamaño reducido (78,79 MB en Q8) permite distribuirlo dentro de extensiones de IDE o editores de código.
- Evaluación y experimentación académica en traducción automática de bajo presupuesto: la comparativa COMET y chrF++ publicada en la model card sirve como referencia reproducible para modelos de menos de 100M.

## Benchmarks y rendimiento

Resultados de la model card sobre 405 ejemplos WMT18 y 95 de WMT24++ por dirección (el primer valor es EN-TR y el segundo TR-EN). COMET es WMT22 COMET-DA × 100:

| Sistema | chrF++ | COMET | Mediana ms | RSS pico GiB | mJ/segmento | Cortes / 1000 |
|---|---:|---:|---:|---:|---:|---:|
| Töz Metal on-load Q8 | 53,93 / 56,14 | 86,33 / 84,79 | 60,5 | 0,765 | 121,9 | 2 |
| S2 Metal on-load Q8 | 54,19 / 56,32 | 86,84 / 84,94 | 61,4 | 0,765 | 122,7 | 0 |
| S2 Metal GGUF Q8 | 54,22 / 56,29 | 86,82 / 84,94 | 62,1 | 0,290 | 124,0 | 0 |
| S2 CPU GGUF Q8 | 54,19 / 56,34 | 86,82 / 84,92 | 57,9 | 0,286 | 477,5 | 0 |
| S2 Metal GGUF Q4 | 54,15 / 56,16 | 86,67 / 84,70 | 59,2 | 0,249 | 126,1 | 3 |
| S2 CPU GGUF Q4 | 54,15 / 56,15 | 86,79 / 84,67 | 54,6 | 0,200 | 485,3 | 3 |
| Hy-MT3-1.8B BF16 | 53,64 / 57,08 | 88,64 / 86,16 | — | — | — | 0 |

Frente a Töz en Q8 on-load, S2 mejora COMET en +0,52 [0,21; 0,82] en EN-TR y +0,15 [−0,13; 0,41] en TR-EN (intervalos bootstrap al 95% con 1.000 réplicas). También se compara con Apple Translation highFidelity (COMPET 88,13 / 86,29; chrF++ 54,01 / 57,17), que supera a S2 en COMET pero no en BLEU (S2: 24,35 / 30,68 frente a 23,10 / 28,94). En 200 ejemplos de desarrollo, Orkhon Bilge 27B MLX 4-bit lideró a S2 Metal on-load Q8 en 2,80 / 1,23 puntos COMET.

## Requisitos de hardware

- RAM/VRAM estimada: 0,200 GiB de RSS pico con Q4 (CPU) y 0,286 GiB con Q8 (CPU); en Metal, 0,249 GiB (Q4) y 0,290 GiB (Q8). On-load Q8 nativo requiere 0,765 GiB.
- GPU recomendadas: no requiere GPU; funciona en CPU y en Apple Silicon con Metal. El autor midió Apple M6 con 32 GiB.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) por su tamaño inferior a 100 MB en disco.
- Opciones de despliegue: runtime toz-cevir (GGUF personalizado) para macOS/CPU; WebAssembly SIMD en Chrome 159 (viewport 360×780, worker único). No es compatible con llama.cpp estándar ni con Transformers AutoModel.
- Latencia: 57,9 ms (CPU Q8) y 54,6 ms (CPU Q4) por segmento nativo con beam 4; en navegador (greedy) 32,5 ms Q4 y 33 ms Q8 para seis frases cortas.
- Memoria lineal máxima en navegador: 48,7 MiB (Q4) y 84,0 MiB (Q8), excluyendo buffers de descarga.
- Consumo energético: 477,5 mJ/segmento en CPU Q8 y 485,3 mJ en CPU Q4 (excluyendo GPU y sistema completo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET (EN-TR / TR-EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lalce-S2 | 74M | No disponible | 86,84 / 84,94 | gemma-and-bilge | GGUF personalizado (requiere runtime toz-cevir) |
| Töz-Cevir-1 | 74M (mismo backbone) | No disponible | 86,33 / 84,79 | Apache 2.0 | Original de Töz AI |
| Hy-MT3-1.8B | 1.8B | No disponible | 88,64 / 86,16 | No disponible | Tencent (BF16) |
| Orkhon Bilge 27B MLX 4-bit | 27B | No disponible | +2,80 / +1,23 sobre S2 (muestra diferente) | No disponible | Bilge / MLX |
| Apple Translation highFidelity | No disponible | No disponible | 88,13 / 86,29 | Propietaria (macOS 27.2.1) | Integrado en macOS |

## Limitaciones y advertencias

- Riesgo de traducción literal de modismos: "It is raining cats and dogs" se tradujo como "Kedi ve köpek yağmuru yağıyor" en lugar de "Bardaktan boşanırcasına yağmur yağıyor".
- Repeticiones en entradas triviales: "Hello." generó saludos repetidos en pruebas del autor.
- Deriva de registro: en 12 pares escritos a mano, el registro turco varió entre formal e informal.
- Omisiones de contenido: una frase sobre personas que soportan una carga se tradujo como "The people are swept away".
- La cuantización Q4 produjo cortes por límite de salida tres veces por dirección en 500 pares, frente a cero del Q8; se recomienda Q8 para uso general.
- La traducción de textos largos en el espacio de navegador pierde contexto entre partes al dividir por frases; revisar manualmente los fragmentos entre ⟦…⟧.
- Licencia gemma-and-bilge: contiene restricciones de uso vinculantes en TERMS.md que deben revisarse antes de cualquier uso comercial; no es equivalente a Apache 2.0 del modelo base.
- Compatibilidad rota con llama.cpp y Transformers: requiere el runtime toz-cevir emparejado y el tokenizador incluido (0,83 MB).
- Los benchmarks de navegador son observaciones de una sola ejecución en Chrome 159 sobre Apple M6; Safari y dispositivos móviles físicos no están verificados.
- No se realizó evaluación humana; las comparativas se basan exclusivamente en métricas automáticas (COMET, chrF++, BLEU).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iyipeynir/Lalce-S2
- Archivos Q4 y Q8: https://huggingface.co/iyipeynir/Lalce-S2/tree/main
- Demo en navegador (Static Space): https://huggingface.co/spaces/iyipeynir/Lalce-S2
- Términos de uso (TERMS.md): https://huggingface.co/iyipeynir/Lalce-S2/blob/main/TERMS.md
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base Töz-Cevir-1: https://huggingface.co/TozAI/Toz-Cevir-1
- Dataset Tuguberk EN-TR: https://huggingface.co/datasets/Tuguberk/Tuguberk-EN-TR-Translation-Distill-Bilge-gemma3-27b-80k
- Licencia Apache 2.0 del modelo base: https://huggingface.co/iyipeynir/Lalce-S2/blob/main/APACHE.txt
