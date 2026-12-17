# danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-MC-GGUF es una cuantización GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario danil-van. Se trata de un modelo de tipo Mixture of Experts (MoE) con 95.192.439.007 parámetros totales y aproximadamente 6.7B parámetros activos por token, orientado a generación de texto en el ecosistema Mistral. El repositorio ofrece dos builds cuantizados en formato GGUF: MC Fidelity (51.38 GiB) y MC Compact (45.44 GiB).

La relevancia de esta ficha radica en que documenta una cuantización experimental con selección de escalas Monte Carlo para bloques densos Q8_0, manteniendo los expertos enrutados nativos en MXFP4. El autor reporta métricas de fidelidad de distribución (Top-1 agreement y KLD) frente a una referencia GGUF en BF16/MXFP4, lo que permite evaluar el impacto de la cuantización en la selección del siguiente token.

El modelo está pensado para ejecutarse en el runtime ds4 (PR #1421, arquitectura `mistral5`), no en llama.cpp estándar, cuya compatibilidad no está verificada. La licencia es la mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `mistral5` en runtime ds4 |
| Parametros totales | 95.192.439.007 (~95.2B) |
| Parametros activos | ~6.7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: MXFP4 (expertos enrutados) + Q8_0 denso (Fidelity) o MXFP4 + 14 tensores Q2_K (Compact); tensores seleccionados en F32 |
| Idiomas soportados | no disponibles (se prueban inglés, ruso, Python y JSON en la evaluación del autor) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 95.2B parámetros totales y 6.7B parámetros activos por token, según los metadatos del repositorio. La cuantización emplea una receta Monte Carlo: para cada bloque de 32 pesos densos se parte de la escala Q8_0 de ds4, se muestrean ocho multiplicadores de escala en el rango [0.99, 1.025) con semilla 1729, se redondea cada escala propuesta a FP16 y se prueban sus códigos int8, conservando la escala original salvo que un candidato reduzca la suma de errores cuadráticos de reconstrucción. Según el autor, esto modificó 123.354.341 de 157.154.688 bloques densos, reduciendo el error cuadrático total de las matrices Q8_0 de 71.3183 a 61.8735 con el mismo número de bytes.

La build Fidelity conserva los expertos enrutados originales en MXFP4 (cada escala E8M0 original acompaña a sus 32 códigos E2M1, reordenados para GGUF sin redondeo adicional) e incluye tensores MTP. La build Compact parte de los mismos pesos densos MC y omite los tensores MTP; para seleccionar qué tensores pasar a Q2_K, el autor rastreó activaciones enrutadas sobre 49 tokens de calibración en inglés, ruso, Python y JSON, estimó la sensibilidad de cada proyección a partir de filas muestreadas y simuló 2.048 mezclas de los cuatro dominios con distribución Dirichlet(1,1,1,1), ponderando por igual el error medio estimado y la media del peor 10% de escenarios. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en modo completion y chat (el autor indica que en chat hay que permitir suficientes tokens para razonamiento).
- Razonamiento con etiquetas think: el autor usa el flag `--nothink` para pruebas de completion y recomienda omitirlo en chat.
- Capacidad multilingüe parcial: el autor verifica continuaciones correctas en inglés y ruso (por ejemplo, "Столица Италии — город" → "Рим").
- Generación de código y manejo de JSON: incluidos como dominios de calibración y de evaluación de fidelidad.
- No incluye proyector de visión: el autor indica explícitamente que ninguna de las dos builds incorpora visión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en CPU con ds4: el autor proporciona un flujo completo de compilación del runtime ds4 (revisión 0454c459cdbdb96d93840a2940fce86502085d61) y ejecución con `--cpu -m <archivo.gguf>`, lo que permite desplegar el modelo en máquinas sin GPU dedicada, a costa de la latencia propia de CPU.
- Evaluación de fidelidad de cuantizaciones: los archivos `holdout-fidelity.json`, `holdout-compact.json`, `metrics.json` y `metrics-compact.json` permiten reproducir las métricas Top-1 y KLD sobre posiciones retenidas, útil para investigadores que comparan recetas de cuantización.
- Generación de texto en inglés y ruso: el modelo produce continuaciones coherentes en ambos idiomas (verificado por el autor en pruebas de completion), adecuado para tareas de generación y resumen en esos idiomas.
- Generación de código Python: el dominio Python se incluye en la calibración y en la evaluación de fidelidad (31/31 posiciones Top-1 en Fidelity y Compact), por lo que es un caso de uso razonable para asistencia de código en local.
- Generación y transformación de JSON: el dominio JSON también se evalúa (33/34 en Fidelity, 32/34 en Compact), lo que respalda su uso en tareas estructuradas de extracción o formateo.
- Experimentación con arquitecturas MoE cuantizadas: el repositorio documenta la receta Monte Carlo y las estadísticas de build (`build.json`), lo que lo convierte en material de referencia para quienes investigan cuantización selectiva de expertos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de distribución (no de precisión en tareas) frente a una referencia GGUF con pesos densos BF16, expertos enrutados MXFP4 originales y excepciones F32, ejecutada en el mismo backend CPU de ds4 y con el mismo tokenizador. La comparación con el runtime oficial vLLM aún no se ha medido.

| Entrada retenida | Fidelity Top-1 | Fidelity KLD | Compact Top-1 | Compact KLD |
|:---|---:|---:|---:|---:|
| Inglés | 28 / 29 | 0.001314 | 28 / 29 | 0.013137 |
| Ruso | 31 / 31 | 0.000507 | 29 / 31 | 0.008185 |
| Python | 31 / 31 | 0.000716 | 31 / 31 | 0.007240 |
| JSON | 33 / 34 | 0.006609 | 32 / 34 | 0.021749 |
| **Todas las posiciones** | **123 / 125** | **0.002406** | **120 / 125** | **0.012789** |

Verificación inicial separada de 62 posiciones: Fidelity 61/62 (98.39%, KLD medio 0.002029); Compact 60/62 (96.77%, KLD medio 0.014267). Control estándar ds4 Q8_0 con los mismos expertos MXFP4: 124/125 (99.20%, KLD medio 0.001461), es decir, más cercano a la referencia que Fidelity en esta muestra pequeña.

El autor advierte que estas cuatro entradas cortas miden fidelidad de distribución y no precisión en tareas ni rendimiento en contexto largo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento para inferencia: MC Fidelity ocupa 51.38 GiB y MC Compact 45.44 GiB en disco; el tamaño total del repositorio es de 104.0 GB. No se dispone de cifra de VRAM en tiempo de ejecución.
- GPU recomendadas: no disponible. El autor solo documenta y prueba la ruta CPU de ds4.
- Cabe en GPU de consumo: no disponible; por tamaño de archivo (45-51 GiB) excede la VRAM de GPUs de consumo habituales, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: runtime ds4 (PR #1421, arquitectura `mistral5`), compilado con `make -j8 cpu` en Linux con compilador C, Make y Git. La compatibilidad con llama.cpp estándar no está verificada. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor indica que la build Compact ahorra 5.94 GiB respecto a Fidelity, pero no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MC-GGUF (este) | 95.2B totales, ~6.7B activos | no disponible | Fidelidad Top-1 98.40% (Fidelity) / 96.00% (Compact) frente a referencia | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B totales, 6.7B activos | no disponible | Referencia de comparación | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Referencia GGUF estándar ds4 Q8_0 | 95.2B totales, 6.7B activos | no disponible | Top-1 99.20%, KLD 0.001461 frente a referencia | no disponible | Generada por el autor para el control |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Compatibilidad no verificada con llama.cpp estándar: el autor indica explícitamente que la compatibilidad con llama.cpp de serie no está comprobada y que debe usarse la build concreta de ds4 (revisión 0454c459cdbdb96d93840a2940fce86502085d61).
- Sin visión: ninguna de las dos builds incluye proyector de visión.
- La build Compact omite los tensores MTP, por lo que no soporta decodificación especulativa con esos tensores.
- Las métricas publicadas se basan en 125 posiciones retenidas de cuatro entradas cortas; el propio autor advierte que no miden precisión en tareas ni rendimiento en contexto largo.
- La comparación con el runtime oficial vLLM aún no se ha medido; las métricas corresponden al backend CPU de ds4.
- En la muestra de 125 posiciones, el control estándar ds4 Q8_0 (124/125, KLD 0.001461) fue más cercano a la referencia que Fidelity (123/125, KLD 0.002406), pese a que Fidelity reduce el error de reconstrucción de pesos.
- El autor indica que solo probó decodificación de texto estándar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse sus términos antes de uso comercial.
- El modelo base es una build "Preview", lo que implica posible inestabilidad o cambios en versiones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- Perfil del autor: https://huggingface.co/danil-van
- Google Scholar del autor: https://scholar.google.com/citations?user=7sAgjtUAAAAJ&hl=en
- GitHub del autor: https://github.com/daanil-ivanov
- ds4 PR #1421: https://github.com/antirez/ds4/pull/1421
- Revisión de ds4 probada: https://github.com/devteapot/ds4/tree/0454c459cdbdb96d93840a2940fce86502085d61
- Build MC Fidelity: https://huggingface.co/danil-van/NemoChonk-Nano-MC-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-MC-MXFP4-Q8_0.gguf
- Build MC Compact: https://huggingface.co/danil-van/NemoChonk-Nano-MC-GGUF/resolve/main/NemoChonk-Nano-95B-A7B-Preview-MC-MXFP4-Q2_K-Mix.gguf
- Prompts y métricas Fidelity: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF/blob/main/holdout-fidelity.json
- Prompts y métricas Compact: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF/blob/main/holdout-compact.json
- Estadísticas de build: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF/blob/main/build.json
