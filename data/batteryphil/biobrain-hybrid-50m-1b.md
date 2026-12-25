# batteryphil/BioBrain-Hybrid-50M-1B

## Resumen

BioBrain-Hybrid-50M-1B es un modelo de lenguaje de 50,37 millones de parámetros desarrollado por batteryphil, con una arquitectura híbrida 3:1 que combina nueve capas de Plasticidad a Corto Plazo (STP) con compuerta de vesículas y doble escaneo temporal, junto con tres capas de atención RoPE tipo CA3. Está orientado a generación de texto en inglés y se entrenó con 1.000 millones de tokens reales (84,4 % FineWeb-Edu y 15,6 % FineMath-4plus) en una única GPU de consumo AMD Radeon RX 9060 XT de 16 GB durante 9,64 horas.

Su relevancia técnica reside en la reducción de la caché KV: las capas STP tienen coste O(1) y las tres capas de atención mantienen una caché de 6,75 KB por token en BF16, cuatro veces menor que un transformer estándar. En una comparativa controlada a 50,38 M de parámetros y 104,9 M de tokens, el modelo híbrido resolvió 92/120 problemas de matemáticas de ocho dominios no vistos frente a 84/120 de un transformer Llama-style de 12 capas, empatando en perplejidad matemática (1,249).

El proyecto incluye kernels Triton personalizados para ROCm/CUDA, está liberado bajo Apache 2.0 y publica benchmarks zero-shot sobre splits completos sin submuestreo. La etapa 2 de entrenamiento (de 1.000 a 3.000 millones de tokens nuevos con Cosmopedia-v2) está en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3:1: 9 capas STP (linear attention O(1) con compuerta de vesículas y doble escaneo temporal) + 3 capas de atención RoPE tipo CA3 |
| Parametros totales | 50,37 M (50.370.000 aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se documentan formatos cuantizados) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (repositorio de 0,2 GB; no se indica safetensors) |

## Arquitectura y entrenamiento

El modelo rompe el patrón de transformer denso mediante un diseño híbrido 3:1: nueve capas de Plasticidad a Corto Plazo (STP) con compuerta de vesículas y doble escaneo temporal, de coste lineal O(1) en longitud de secuencia, intercaladas con tres capas de atención RoPE tipo CA3. La consecuencia directa es una caché KV de 6,75 KB por token en BF16, cuatro veces menor que los 27,0 KB/token de un transformer Llama-style de 12 capas y tamaño comparable. Los kernels Triton personalizados para ROCm y CUDA están disponibles en el repositorio del proyecto.

El entrenamiento se realizó sobre 1.000 millones de tokens reales (84,4 % FineWeb-Edu, 15,6 % FineMath-4plus) durante 9,64 horas en una única AMD Radeon RX 9060 XT de 16 GB. No se documenta uso de RLHF, DPO ni etapas de alineación posteriores. La model card reporta un experimento de lesión de la STP que degrada la perplejidad entre 9,4 y 11,4 veces según el conjunto, lo que evidencia la dependencia del mecanismo de plasticidad. Una etapa 2 de entrenamiento con 3.000 millones de tokens adicionales frescos y Cosmopedia-v2 está en curso en el momento de la publicación.

## Capacidades

- Generación de texto en inglés.
- Modelado de lenguaje con perplejidades competitivas para su escala (36,01 en FineWeb-Edu Val, 13,032 en FineMath-4plus Val, 63,988 en WikiText-2 Test).
- Razonamiento matemático básico: 92/120 (76,67 %) en matemáticas de ocho dominios no vistos en la comparativa controlada.
- Capacidad de contexto largo con memoria constante gracias a las capas STP O(1) y a la caché KV reducida.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de arquitecturas híbridas en investigación: el diseño 3:1 con STP permite medir el impacto de mecanismos lineales frente a atención completa a una escala asequible y reproducible en una GPU de consumo de 16 GB.
- Despliegue en entornos con memoria limitada: la caché KV de 6,75 KB/token en BF16 reduce el coste de memoria en inferencia de secuencias largas, útil en procesos donde el presupuesto de VRAM es escaso.
- Procesamiento por lotes en streaming: el coste O(1) de las capas STP evita el crecimiento cuadrático de coste con la longitud de secuencia en tareas de clasificación o etiquetado de texto largo.
- Experimentación educativa sobre plasticidad sináptica: el modelo reproduce conceptos de plasticidad a corto plazo con compuerta de vesículas, útil como banco de pruebas didáctico para arquitecturas bioinspiradas.
- Base para fine-tuning ligero: con 50,37 M de parámetros y licencia Apache 2.0, se puede adaptar a dominios concretos en una única GPU de consumo, aunque la calidad del punto de partida es limitada.
- Corrección y completado de texto en inglés dentro de herramientas locales: el modelo se puede integrar en pipelines de completado autocompletado o perplejidad scoring en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Se publican resultados zero-shot sobre splits completos sin submuestreo:

| Benchmark | Split | Resultado |
|---|---:|---:|
| FineWeb-Edu Val PPL | 524K tokens | 36,01 (lesión STP: 337,85) |
| FineMath-4plus Val PPL | 262K tokens | 13,032 (lesión STP: 148,83) |
| WikiText-2 Test PPL | 305K tokens | 63,988 (lesión STP: 648,41) |
| PIQA | 1.838 | 58,22 % acc; 58,11 % acc_norm |
| ARC-Easy | 2.376 | 44,49 % acc; 40,24 % acc_norm |
| ARC-Challenge | 1.172 | 23,38 % norm; 18,17 % acc |
| SciQ (con soporte) | 1.000 | 65,90 % acc; 67,10 % acc_norm |
| SciQ (sin soporte) | 1.000 | 48,20 % acc; 52,50 % acc_norm |
| HellaSwag | 10.042 | 26,84 % norm; 26,71 % acc |
| OpenBookQA | 500 | 24,20 % norm; 13,40 % acc |
| BoolQ | 3.270 | 48,01 % |
| WinoGrande (xl) | 1.267 | 51,54 % |
| LAMBADA-OpenAI | 5.153 | 16,34 % (842/5.153 exact match; last_ppl 223,02) |

Comparativa controlada a 50,38 M de parámetros y 104,9 M de tokens (±0,023 % de parámetros):

| Modelo | Caché KV | Matemáticas 8 dominios no vistos | Math PPL |
|---|---:|---:|---:|
| Std 12L Llama-style Transformer | 27,0 KB/tok | 84/120 (70,00 %) | no disponible |
| BioBrain-Hybrid 9:3 | 6,75 KB/tok | 92/120 (76,67 %) | 1,249 |

## Requisitos de hardware

- Inferencia en BF16: con 50,37 M de parámetros, el modelo ocupa aproximadamente 100 MB de pesos; la memoria adicional depende de la longitud de secuencia y de la caché KV de 6,75 KB/token.
- GPU recomendadas: cualquiera con al menos 1-2 GB de VRAM libre sirve para inferencia; el autor entrenó en una AMD Radeon RX 9060 XT de 16 GB.
- Cabe en cualquier GPU de consumo (GTX 1060, RTX 3060, RX 6600), e incluso en CPU con PyTorch.
- Opciones de despliegue: PyTorch directo mediante los scripts del repositorio (scripts/infer.py); no se han publicado conversiones a GGUF, vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El coste O(1) de las capas STP reduce la dependencia de la longitud de secuencia, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioBrain-Hybrid-50M-1B | 50,37 M | no disponible | 76,67 % en matemáticas (comparativa interna); HellaSwag 26,84 % | Apache-2.0 | Hugging Face y GitHub |
| Std 12L Llama-style (baseline del autor) | 50,38 M | no disponible | 70,00 % en matemáticas; math PPL 1,249 | no disponible | no disponible |
| GPT-2 124M | 124 M | 1.024 tokens | Referencia informal: ~48,7 % en HellaSwag | MIT | Hugging Face |

La comparativa con GPT-2 es orientativa: el tamaño duplica al de BioBrain-Hybrid y no se ha realizado bajo las mismas condiciones de evaluación, por lo que los números no son directamente comparables. No se han identificado otros modelos públicos de 50 M con arquitectura STP híbrida comparable.

## Limitaciones y advertencias

- El modelo solo soporta inglés y no se documenta multilingüismo.
- La longitud de contexto máxima no está especificada en la información disponible.
- El rendimiento en tareas zero-shot es propio de un modelo de 50 M entrenado con 1.000 M de tokens: HellaSwag 26,84 %, ARC-Challenge 23,38 %, BoolQ 48,01 % (cerca del azar, como reconoce el propio autor) y LAMBADA 16,34 %.
- Riesgo de alucinación alto en generación abierta: no hay datos de alineación (sin RLHF ni DPO documentados).
- Sesgos derivados de los corpus de entrenamiento (FineWeb-Edu, FineMath-4plus) y ausencia de filtrado adicional documentado.
- La model card advierte de que el split de validación de HellaSwag no está barajado y que una versión inicial con 2.000 filas daba 31,15 % frente al 26,84 % del split completo; conviene citar la cifra completa.
- La dependencia de la STP es crítica: las evaluaciones con lesión del mecanismo muestran degradaciones de 9,4x a 11,4x en perplejidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una base de investigación más que un modelo listo para producción.
- La etapa 2 de entrenamiento está en curso, por lo que los pesos actuales pueden quedar obsoletos en breve.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/BioBrain-Hybrid-50M-1B
- GitHub del proyecto (código, kernels Triton, hoja de ruta y kit para subvenciones): https://github.com/batteryphil/biobrain-hybrid
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
